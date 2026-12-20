ALTER TABLE public.kiosk_payments
  ALTER COLUMN profile_id DROP NOT NULL;

ALTER TABLE public.kiosk_payments
  ADD COLUMN IF NOT EXISTS payment_type text NOT NULL DEFAULT 'visit';

ALTER TABLE public.kiosk_payments
  DROP CONSTRAINT IF EXISTS kiosk_payments_payment_type_check;
ALTER TABLE public.kiosk_payments
  ADD CONSTRAINT kiosk_payments_payment_type_check
  CHECK (payment_type IN ('visit', 'quick_round'));

ALTER TABLE public.kiosk_payments
  DROP CONSTRAINT IF EXISTS kiosk_payments_profile_for_type_check;
ALTER TABLE public.kiosk_payments
  ADD CONSTRAINT kiosk_payments_profile_for_type_check
  CHECK (
    (payment_type = 'quick_round' AND profile_id IS NULL)
    OR (payment_type = 'visit' AND profile_id IS NOT NULL)
  );

CREATE OR REPLACE FUNCTION public.complete_kiosk_payment(
  p_square_checkout_id text,
  p_square_payment_id text DEFAULT NULL::text,
  p_raw_webhook jsonb DEFAULT NULL::jsonb
)
RETURNS TABLE(
  payment_id uuid,
  profile_id uuid,
  rounds_added integer,
  total_visits integer,
  created_visit_ids uuid[],
  newly_credited boolean
)
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = public
AS $function$
DECLARE
  v_payment public.kiosk_payments%ROWTYPE;
  v_has_plot BOOLEAN;
  v_inserted_ids UUID[];
  v_total_visits INTEGER;
BEGIN
  -- Lock the payment row so concurrent webhook deliveries cannot race
  SELECT * INTO v_payment
  FROM public.kiosk_payments
  WHERE square_checkout_id = p_square_checkout_id
  FOR UPDATE;

  IF NOT FOUND THEN
    RETURN;
  END IF;

  -- Already credited: return current visit count without inserting duplicates
  IF v_payment.credited_to_homestead THEN
    IF v_payment.profile_id IS NULL THEN
      RETURN QUERY
        SELECT v_payment.id, NULL::UUID, 0, 0, ARRAY[]::UUID[], false;
      RETURN;
    END IF;

    SELECT COUNT(*)::INTEGER INTO v_total_visits
    FROM public.visits
    WHERE user_id = v_payment.profile_id;

    RETURN QUERY
      SELECT v_payment.id, v_payment.profile_id, 0, v_total_visits, ARRAY[]::UUID[], false;
    RETURN;
  END IF;

  -- Mark payment completed
  UPDATE public.kiosk_payments
  SET
    status = 'COMPLETED',
    square_payment_id = COALESCE(p_square_payment_id, square_payment_id),
    credited_to_homestead = true,
    raw_last_webhook = COALESCE(p_raw_webhook, raw_last_webhook)
  WHERE id = v_payment.id;

  -- Accountless quick round payments do not create visits or check plots
  IF v_payment.profile_id IS NULL THEN
    RETURN QUERY
      SELECT
        v_payment.id,
        NULL::UUID,
        v_payment.rounds_purchased,
        0,
        ARRAY[]::UUID[],
        true;
    RETURN;
  END IF;

  -- Check whether this profile already owns a plot in public.plots
  SELECT EXISTS (
    SELECT 1 FROM public.plots WHERE owner_id = v_payment.profile_id
  ) INTO v_has_plot;

  -- Insert one row per purchased round into public.visits
  -- Existing plot owners get plot_claimed = true; new users leave visit #1 false so they can claim a plot
  WITH inserted AS (
    INSERT INTO public.visits (user_id, plot_claimed, visit_date)
    SELECT
      v_payment.profile_id,
      CASE
        WHEN v_has_plot THEN true
        WHEN gs = 1 THEN false
        ELSE true
      END,
      now()
    FROM generate_series(1, v_payment.rounds_purchased) AS gs
    RETURNING id
  )
  SELECT COALESCE(array_agg(id), ARRAY[]::UUID[]) INTO v_inserted_ids
  FROM inserted;

  SELECT COUNT(*)::INTEGER INTO v_total_visits
  FROM public.visits
  WHERE user_id = v_payment.profile_id;

  RETURN QUERY
    SELECT
      v_payment.id,
      v_payment.profile_id,
      v_payment.rounds_purchased,
      v_total_visits,
      v_inserted_ids,
      true;
END;
$function$;
