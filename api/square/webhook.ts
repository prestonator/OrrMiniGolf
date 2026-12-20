import {
  getCheckoutStatusRank,
  verifySquareWebhookSignature,
} from '../_lib/square.js';
import { supabaseAdmin } from '../_lib/supabase-admin.js';

interface SquareWebhookEvent {
  event_id?: string;
  type?: string;
  data?: {
    object?: {
      device_code?: {
        id?: string;
        device_id?: string;
      };
      checkout?: {
        id?: string;
        status?: string;
        cancel_reason?: string | null;
        payment_ids?: string[];
      };
    };
  };
}

export async function POST(request: Request): Promise<Response> {
  const rawBody = await request.text();
  const signatureHeader = request.headers.get('x-square-hmacsha256-signature');
  const isValid = await verifySquareWebhookSignature(rawBody, signatureHeader);

  if (!isValid) {
    return new Response('Invalid signature', { status: 401 });
  }

  let event: SquareWebhookEvent;
  try {
    event = JSON.parse(rawBody) as SquareWebhookEvent;
  } catch {
    return new Response('Invalid JSON', { status: 400 });
  }

  const eventId = typeof event?.event_id === 'string' ? event.event_id : null;
  const eventType = typeof event?.type === 'string' ? event.type : null;

  try {
    if (eventId) {
      const { error: dedupError } = await supabaseAdmin
        .from('square_webhook_events')
        .insert({
          event_id: eventId,
          event_type: eventType ?? 'unknown',
        });

      if (dedupError) {
        if (dedupError.code === '23505') {
          return new Response('OK', { status: 200 });
        }
        console.error('Failed to record webhook event:', dedupError);
      }
    }

    if (eventType === 'device.code.paired') {
      const deviceCode = event?.data?.object?.device_code;
      if (deviceCode?.id && deviceCode?.device_id) {
        const now = new Date().toISOString();
        const { error: pairError } = await supabaseAdmin
          .from('kiosk_stations')
          .update({
            square_device_id: deviceCode.device_id,
            pairing_status: 'PAIRED',
            paired_at: now,
            updated_at: now,
          })
          .eq('square_device_code_id', deviceCode.id);

        if (pairError) {
          console.error('Failed to update paired kiosk station:', pairError);
        }
      }
    }

    if (eventType === 'terminal.checkout.updated') {
      const checkout = event?.data?.object?.checkout;
      if (checkout?.id) {
        const incomingStatus =
          typeof checkout.status === 'string'
            ? checkout.status.toUpperCase()
            : null;

        if (incomingStatus === 'COMPLETED') {
          const { error: rpcError } = await supabaseAdmin.rpc(
            'complete_kiosk_payment',
            {
              p_square_checkout_id: checkout.id,
              p_square_payment_id: checkout.payment_ids?.[0] ?? null,
              p_raw_webhook: event,
            },
          );

          if (rpcError) {
            console.error('complete_kiosk_payment RPC failed on webhook:', rpcError);
          }
        } else {
          const { data: existing, error: fetchError } = await supabaseAdmin
            .from('kiosk_payments')
            .select('status, credited_to_homestead')
            .eq('square_checkout_id', checkout.id)
            .maybeSingle();

          if (fetchError) {
            console.error(
              'Failed to inspect existing kiosk payment before webhook update:',
              fetchError,
            );
            return new Response('OK', { status: 200 });
          }

          const existingStatus =
            typeof existing?.status === 'string'
              ? existing.status.toUpperCase()
              : null;
          const existingRank = getCheckoutStatusRank(existingStatus);
          const incomingRank = getCheckoutStatusRank(incomingStatus);

          if (
            !existing ||
            existingStatus === 'COMPLETED' ||
            existing.credited_to_homestead === true ||
            incomingRank === 0 ||
            incomingRank <= existingRank
          ) {
            console.log(
              '[square webhook] Ignoring stale/out-of-order checkout event',
              {
                checkoutId: checkout.id,
                existingStatus,
                creditedToHomestead: Boolean(existing?.credited_to_homestead),
                incomingStatus,
              },
            );
            return new Response('OK', { status: 200 });
          }

          const { error: updateError } = await supabaseAdmin
            .from('kiosk_payments')
            .update({
              status: incomingStatus,
              cancel_reason: checkout.cancel_reason ?? null,
              raw_last_webhook: event,
              updated_at: new Date().toISOString(),
            })
            .eq('square_checkout_id', checkout.id)
            .neq('status', 'COMPLETED')
            .eq('credited_to_homestead', false);

          if (updateError) {
            console.error('Failed to update kiosk payment from webhook:', updateError);
          }
        }
      }
    }
  } catch (err) {
    console.error('Error processing Square webhook:', err);
  }

  return new Response('OK', { status: 200 });
}
