import { getSquareClient, serializeSquareObject } from '../_lib/square.js';
import { supabaseAdmin } from '../_lib/supabase-admin.js';

export async function POST(request: Request): Promise<Response> {
  let body: Record<string, unknown>;
  try {
    const parsed: unknown = await request.json();
    if (!parsed || typeof parsed !== 'object' || Array.isArray(parsed)) {
      return Response.json({ error: 'Invalid JSON request body.' }, { status: 400 });
    }
    body = parsed as Record<string, unknown>;
  } catch {
    return Response.json({ error: 'Invalid JSON request body.' }, { status: 400 });
  }

  const checkoutId =
    typeof body.checkoutId === 'string' ? body.checkoutId.trim() : '';

  if (!checkoutId) {
    return Response.json(
      { error: 'checkoutId must be a non-empty string.' },
      { status: 400 },
    );
  }

  try {
    const { data: payment, error: fetchError } = await supabaseAdmin
      .from('kiosk_payments')
      .select('id, status, credited_to_homestead')
      .eq('square_checkout_id', checkoutId)
      .maybeSingle();

    if (fetchError) {
      console.error('Failed to look up kiosk payment:', fetchError);
      return Response.json({ error: 'Failed to look up payment.' }, { status: 500 });
    }

    if (!payment) {
      return Response.json({ error: 'Payment not found.' }, { status: 404 });
    }

    if (payment.credited_to_homestead === true || payment.status === 'COMPLETED') {
      return Response.json(
        {
          checkoutId,
          status: 'COMPLETED',
          alreadyFinal: true,
        },
        { status: 200 },
      );
    }

    if (payment.status === 'CANCELED') {
      return Response.json(
        {
          checkoutId,
          status: 'CANCELED',
          alreadyFinal: true,
        },
        { status: 200 },
      );
    }

    const client = getSquareClient();

    try {
      const result = await client.terminal.checkouts.cancel({ checkoutId });
      if (result.errors?.length) {
        throw new Error(
          JSON.stringify(serializeSquareObject(result.errors)),
        );
      }

      const status = result.checkout?.status || 'CANCELED';
      const cancelReason = result.checkout?.cancelReason ?? 'CANCELED_BY_SELLER';

      const { error: updateError } = await supabaseAdmin
        .from('kiosk_payments')
        .update({
          status,
          cancel_reason: cancelReason,
          raw_last_webhook: serializeSquareObject(result.checkout ?? result),
          updated_at: new Date().toISOString(),
        })
        .eq('square_checkout_id', checkoutId)
        .neq('status', 'COMPLETED')
        .eq('credited_to_homestead', false);

      if (updateError) {
        console.error('Failed to update canceled payment:', updateError);
      }

      return Response.json({ checkoutId, status }, { status: 200 });
    } catch (cancelErr) {
      console.warn('Square cancel failed, checking current checkout state:', cancelErr);
      try {
        const current = await client.terminal.checkouts.get({ checkoutId });
        const remoteCheckout = current.checkout;

        if (remoteCheckout?.status === 'COMPLETED') {
          const { error: rpcError } = await supabaseAdmin.rpc(
            'complete_kiosk_payment',
            {
              p_square_checkout_id: checkoutId,
              p_square_payment_id: remoteCheckout.paymentIds?.[0] ?? null,
              p_raw_webhook: serializeSquareObject(remoteCheckout),
            },
          );
          if (rpcError) {
            console.error('Failed to complete payment during cancel sync:', rpcError);
          }
          return Response.json(
            {
              checkoutId,
              status: 'COMPLETED',
              alreadyFinal: true,
            },
            { status: 200 },
          );
        }

        if (remoteCheckout?.status === 'CANCELED') {
          const { error: syncError } = await supabaseAdmin
            .from('kiosk_payments')
            .update({
              status: 'CANCELED',
              cancel_reason: remoteCheckout.cancelReason ?? null,
              raw_last_webhook: serializeSquareObject(remoteCheckout),
              updated_at: new Date().toISOString(),
            })
            .eq('square_checkout_id', checkoutId)
            .neq('status', 'COMPLETED')
            .eq('credited_to_homestead', false);
          if (syncError) {
            console.error('Failed to sync canceled payment:', syncError);
          }
          return Response.json(
            {
              checkoutId,
              status: 'CANCELED',
              alreadyFinal: true,
            },
            { status: 200 },
          );
        }
      } catch (getErr) {
        console.error('Failed to retrieve checkout after cancel error:', getErr);
      }

      const message =
        cancelErr instanceof Error
          ? cancelErr.message
          : 'Failed to cancel Square checkout.';
      return Response.json({ error: message }, { status: 500 });
    }
  } catch (err) {
    console.error('Error in POST /api/square/cancel:', err);
    const message = err instanceof Error ? err.message : 'Unexpected server error.';
    return Response.json({ error: message }, { status: 500 });
  }
}
