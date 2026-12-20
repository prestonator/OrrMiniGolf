import { randomUUID } from 'node:crypto';
import { getSquareClient, serializeSquareObject } from '../_lib/square.js';
import { supabaseAdmin } from '../_lib/supabase-admin.js';

const UUID_REGEX =
  /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

function resolveUnitPriceCents(): number {
  const raw = Number(
    process.env.VITE_ROUND_PRICE_CENTS || process.env.ROUND_PRICE_CENTS || 1500,
  );
  return Number.isFinite(raw) && Number.isInteger(raw) && raw > 0 ? raw : 1500;
}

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

  const rawMode = body.mode;
  let mode: 'visit' | 'quick_round';
  if (rawMode === undefined || rawMode === null) {
    mode = 'visit';
  } else if (rawMode === 'visit' || rawMode === 'quick_round') {
    mode = rawMode;
  } else {
    return Response.json(
      { error: 'mode must be either "visit" or "quick_round".' },
      { status: 400 },
    );
  }

  const profileId = typeof body.profileId === 'string' ? body.profileId.trim() : '';
  const stationCode =
    typeof body.stationCode === 'string' ? body.stationCode.trim() : '';
  const rounds = body.rounds;

  if (mode === 'visit' && (!profileId || !UUID_REGEX.test(profileId))) {
    return Response.json(
      { error: 'profileId must be a valid non-empty UUID.' },
      { status: 400 },
    );
  }

  if (!stationCode) {
    return Response.json(
      { error: 'stationCode must be a non-empty string.' },
      { status: 400 },
    );
  }

  if (
    typeof rounds !== 'number' ||
    !Number.isInteger(rounds) ||
    rounds < 1 ||
    rounds > 20
  ) {
    return Response.json(
      { error: 'rounds must be an integer between 1 and 20.' },
      { status: 400 },
    );
  }

  try {
    if (mode === 'visit') {
      const { data: profile, error: profileError } = await supabaseAdmin
        .from('profiles')
        .select('id')
        .eq('id', profileId)
        .maybeSingle();

      if (profileError) {
        console.error('Failed to look up profile:', profileError);
        return Response.json({ error: 'Failed to verify profile.' }, { status: 500 });
      }

      if (!profile) {
        return Response.json({ error: 'Profile not found.' }, { status: 404 });
      }
    }

    const { data: station, error: stationError } = await supabaseAdmin
      .from('kiosk_stations')
      .select('station_code, square_device_id, is_active')
      .eq('station_code', stationCode)
      .eq('is_active', true)
      .maybeSingle();

    if (stationError) {
      console.error('Failed to look up kiosk station:', stationError);
      return Response.json({ error: 'Failed to look up station.' }, { status: 500 });
    }

    if (!station) {
      return Response.json(
        { error: `Active kiosk station "${stationCode}" not found.` },
        { status: 404 },
      );
    }

    if (!station.square_device_id) {
      return Response.json(
        {
          error: `Kiosk station "${stationCode}" is not paired to a Square Terminal device.`,
        },
        { status: 400 },
      );
    }

    const unitPriceCents = resolveUnitPriceCents();
    const amountCents = unitPriceCents * rounds;
    const idempotencyKey = randomUUID();
    const receiptCode =
      mode === 'quick_round'
        ? idempotencyKey.replace(/-/g, '').slice(0, 5).toUpperCase()
        : undefined;

    const client = getSquareClient();
    const squareResponse = await client.terminal.checkouts.create({
      idempotencyKey,
      checkout: {
        amountMoney: {
          amount: BigInt(amountCents),
          currency: 'USD',
        },
        referenceId: mode === 'quick_round' ? `QUICK-${receiptCode}` : profileId,
        note:
          mode === 'quick_round'
            ? `Quick Round Mini-Golf - ${rounds} round(s) (Receipt ${receiptCode})`
            : `Homestead Mini-Golf - ${rounds} round(s)`,
        deviceOptions: {
          deviceId: station.square_device_id,
          skipReceiptScreen: true,
          tipSettings: {
            allowTipping: false,
          },
        },
      },
    });

    if (squareResponse.errors?.length || !squareResponse.checkout?.id) {
      return Response.json(
        {
          error: 'Square Terminal checkout creation failed.',
          details: serializeSquareObject(squareResponse.errors ?? null),
        },
        { status: 502 },
      );
    }

    const checkout = squareResponse.checkout;
    const checkoutId = checkout.id;
    if (!checkoutId) {
      return Response.json(
        { error: 'Square Terminal checkout did not return a checkout ID.' },
        { status: 502 },
      );
    }

    const { data: inserted, error: insertError } = await supabaseAdmin
      .from('kiosk_payments')
      .insert({
        profile_id: mode === 'quick_round' ? null : profileId,
        payment_type: mode,
        station_code: stationCode,
        idempotency_key: idempotencyKey,
        square_checkout_id: checkoutId,
        rounds_purchased: rounds,
        amount_cents: amountCents,
        status: 'PENDING',
      })
      .select('id')
      .single();

    if (insertError || !inserted) {
      console.error('Failed to insert kiosk_payments row:', insertError);
      return Response.json(
        { error: 'Checkout created but failed to record payment.' },
        { status: 500 },
      );
    }

    return Response.json(
      {
        checkoutId,
        paymentId: inserted.id,
        status: checkout.status || 'PENDING',
        amountCents,
        ...(receiptCode ? { receiptCode } : {}),
      },
      { status: 200 },
    );
  } catch (err) {
    console.error('Error in POST /api/square/checkout:', err);
    const message = err instanceof Error ? err.message : 'Unexpected server error.';
    return Response.json({ error: message }, { status: 500 });
  }
}
