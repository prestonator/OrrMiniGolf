import {
  getCheckoutStatusRank,
  getSquareClient,
  serializeSquareObject,
} from '../_lib/square.js';
import { supabaseAdmin } from '../_lib/supabase-admin.js';

const FALLBACK_POLL_DELAY_MS = 8000;

export async function GET(request: Request): Promise<Response> {
  const checkoutId = new URL(request.url).searchParams.get('checkoutId')?.trim();

  if (!checkoutId) {
    return Response.json(
      { error: 'Missing required checkoutId query parameter.' },
      { status: 400 },
    );
  }

  try {
    const { data: payment, error: fetchError } = await supabaseAdmin
      .from('kiosk_payments')
      .select(
        'id, profile_id, payment_type, idempotency_key, status, cancel_reason, amount_cents, rounds_purchased, credited_to_homestead, created_at',
      )
      .eq('square_checkout_id', checkoutId)
      .maybeSingle();

    if (fetchError) {
      console.error('Failed to look up kiosk payment:', fetchError);
      return Response.json({ error: 'Failed to look up payment.' }, { status: 500 });
    }

    if (!payment) {
      return Response.json({ error: 'Payment not found.' }, { status: 404 });
    }

    let status: string = payment.status?.toUpperCase() ?? payment.status;
    let cancelReason: string | null = payment.cancel_reason ?? null;
    let creditedToHomestead: boolean = Boolean(payment.credited_to_homestead);

    const isAlreadyCompleted =
      status === 'COMPLETED' || creditedToHomestead === true;

    if (isAlreadyCompleted) {
      status = 'COMPLETED';
      creditedToHomestead = true;
    } else {
      const createdAtMs = Date.parse(payment.created_at);
      const shouldPollSquare =
        (status === 'PENDING' || status === 'IN_PROGRESS') &&
        Number.isFinite(createdAtMs) &&
        Date.now() - createdAtMs > FALLBACK_POLL_DELAY_MS;

      if (shouldPollSquare) {
        try {
          const client = getSquareClient();
          const remote = await client.terminal.checkouts.get({ checkoutId });
          const checkout = remote.checkout;
          const remoteStatus =
            typeof checkout?.status === 'string'
              ? checkout.status.toUpperCase()
              : null;

          if (remoteStatus === 'COMPLETED' && checkout) {
            const { error: rpcError } = await supabaseAdmin.rpc(
              'complete_kiosk_payment',
              {
                p_square_checkout_id: checkoutId,
                p_square_payment_id: checkout.paymentIds?.[0] ?? null,
                p_raw_webhook: serializeSquareObject(checkout),
              },
            );

            if (rpcError) {
              console.error(
                'complete_kiosk_payment RPC failed during status poll:',
                rpcError,
              );
            }

            const { data: refreshed, error: refreshError } = await supabaseAdmin
              .from('kiosk_payments')
              .select('status, cancel_reason, credited_to_homestead')
              .eq('square_checkout_id', checkoutId)
              .maybeSingle();

            if (!refreshError && refreshed) {
              status = refreshed.status?.toUpperCase() ?? 'COMPLETED';
              cancelReason = refreshed.cancel_reason ?? null;
              creditedToHomestead = Boolean(refreshed.credited_to_homestead);
            } else {
              status = 'COMPLETED';
              cancelReason = checkout.cancelReason ?? null;
            }
          } else if (checkout && remoteStatus) {
            const existingRank = getCheckoutStatusRank(status);
            const remoteRank = getCheckoutStatusRank(remoteStatus);

            if (remoteRank > existingRank) {
              const nextCancelReason = checkout.cancelReason ?? null;
              const { data: updated, error: updateError } = await supabaseAdmin
                .from('kiosk_payments')
                .update({
                  status: remoteStatus,
                  cancel_reason: nextCancelReason,
                  raw_last_webhook: serializeSquareObject(checkout),
                  updated_at: new Date().toISOString(),
                })
                .eq('square_checkout_id', checkoutId)
                .neq('status', 'COMPLETED')
                .eq('credited_to_homestead', false)
                .select('status, cancel_reason, credited_to_homestead')
                .maybeSingle();

              if (updateError) {
                console.error(
                  'Failed to sync polled checkout status:',
                  updateError,
                );
              } else if (updated) {
                status = updated.status?.toUpperCase() ?? remoteStatus;
                cancelReason = updated.cancel_reason ?? null;
                creditedToHomestead = Boolean(updated.credited_to_homestead);
              } else {
                // Guarded update matched 0 rows (e.g., webhook completed it concurrently); re-fetch.
                const { data: refreshed, error: refreshError } =
                  await supabaseAdmin
                    .from('kiosk_payments')
                    .select('status, cancel_reason, credited_to_homestead')
                    .eq('square_checkout_id', checkoutId)
                    .maybeSingle();

                if (!refreshError && refreshed) {
                  status = refreshed.status?.toUpperCase() ?? status;
                  cancelReason = refreshed.cancel_reason ?? null;
                  creditedToHomestead = Boolean(refreshed.credited_to_homestead);
                }
              }
            }
          }
        } catch (pollErr) {
          console.warn('Fallback Square checkout poll failed:', pollErr);
        }
      }
    }

    let totalVisits: number | undefined;
    let hasPlot: boolean | undefined;
    let unclaimedVisitId: string | null | undefined;

    if (status === 'COMPLETED' && payment.profile_id) {
      const { count, error: countError } = await supabaseAdmin
        .from('visits')
        .select('*', { count: 'exact', head: true })
        .eq('user_id', payment.profile_id);

      if (countError) {
        console.error('Failed to count visits:', countError);
      } else {
        totalVisits = count ?? 0;
      }

      const { data: plots, error: plotError } = await supabaseAdmin
        .from('plots')
        .select('id')
        .eq('owner_id', payment.profile_id)
        .limit(1);

      if (plotError) {
        console.error('Failed to check plots:', plotError);
      } else {
        hasPlot = Boolean(plots && plots.length > 0);
      }

      if (hasPlot === false) {
        const { data: unclaimedVisit, error: unclaimedError } = await supabaseAdmin
          .from('visits')
          .select('id')
          .eq('user_id', payment.profile_id)
          .eq('plot_claimed', false)
          .order('visit_date', { ascending: false })
          .limit(1)
          .maybeSingle();

        if (unclaimedError) {
          console.error('Failed to look up unclaimed visit:', unclaimedError);
        } else {
          unclaimedVisitId = unclaimedVisit?.id ?? null;
        }
      } else if (hasPlot === true) {
        unclaimedVisitId = null;
      }
    }

    const isQuickRound =
      payment.payment_type === 'quick_round' || !payment.profile_id;
    const receiptCode =
      isQuickRound && typeof payment.idempotency_key === 'string'
        ? payment.idempotency_key.replace(/-/g, '').slice(0, 5).toUpperCase()
        : undefined;

    return Response.json(
      {
        checkoutId,
        paymentId: payment.id,
        status,
        cancelReason,
        amountCents: payment.amount_cents,
        roundsPurchased: payment.rounds_purchased,
        credited: creditedToHomestead,
        creditedToHomestead,
        ...(receiptCode ? { receiptCode } : {}),
        ...(status === 'COMPLETED' && payment.profile_id
          ? { totalVisits, hasPlot, unclaimedVisitId }
          : {}),
      },
      { status: 200 },
    );
  } catch (err) {
    console.error('Error in GET /api/square/status:', err);
    const message = err instanceof Error ? err.message : 'Unexpected server error.';
    return Response.json({ error: message }, { status: 500 });
  }
}
