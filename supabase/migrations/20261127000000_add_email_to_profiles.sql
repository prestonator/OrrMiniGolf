ALTER TABLE public.profiles
ADD COLUMN IF NOT EXISTS email text;

CREATE OR REPLACE FUNCTION public.login_with_phone(p_phone text)
RETURNS json
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = public
AS $function$
DECLARE
  user_record RECORD;
BEGIN
  SELECT id, first_name, email
  INTO user_record
  FROM public.profiles
  WHERE phone = p_phone
  LIMIT 1;

  IF NOT FOUND THEN
    RETURN json_build_object('success', false, 'error', 'Phone number not found');
  END IF;

  PERFORM public.create_visit_for_user(user_record.id);

  RETURN json_build_object(
    'success', true,
    'user', json_build_object(
      'id', user_record.id,
      'first_name', user_record.first_name,
      'email', user_record.email
    )
  );
END;
$function$;

CREATE OR REPLACE FUNCTION public.register_with_phone(
  p_first_name text,
  p_phone text,
  p_email text
)
RETURNS json
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = public
AS $function$
DECLARE
  new_user_id UUID;
  normalized_email text;
BEGIN
  IF EXISTS (SELECT 1 FROM public.profiles WHERE phone = p_phone) THEN
    RETURN json_build_object('success', false, 'error', 'Phone number already registered');
  END IF;

  normalized_email := NULLIF(lower(trim(p_email)), '');
  new_user_id := gen_random_uuid();

  INSERT INTO public.profiles (id, first_name, phone, email)
  VALUES (new_user_id, p_first_name, p_phone, normalized_email);

  PERFORM public.create_visit_for_user(new_user_id);

  RETURN json_build_object(
    'success', true,
    'user', json_build_object(
      'id', new_user_id,
      'first_name', p_first_name,
      'email', normalized_email
    )
  );
END;
$function$;

CREATE OR REPLACE FUNCTION public.register_with_phone(
  p_first_name text,
  p_phone text
)
RETURNS json
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = public
AS $function$
BEGIN
  RETURN public.register_with_phone(p_first_name, p_phone, NULL);
END;
$function$;

GRANT EXECUTE ON FUNCTION public.login_with_phone(text) TO anon, authenticated, service_role;
GRANT EXECUTE ON FUNCTION public.register_with_phone(text, text, text) TO anon, authenticated, service_role;
GRANT EXECUTE ON FUNCTION public.register_with_phone(text, text) TO anon, authenticated, service_role;
