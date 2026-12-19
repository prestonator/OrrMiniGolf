import { randomUUID } from 'node:crypto';
import {
  SANDBOX_TEST_DEVICES,
  getSquareClient,
  getSquareEnvironment,
  serializeSquareObject,
} from '../_lib/square.js';
import { supabaseAdmin } from '../_lib/supabase-admin.js';

const PLACEHOLDER_LOCATION_ID = 'REPLACE_WITH_YOUR_SANDBOX_LOCATION_ID';
const ALLOWED_SANDBOX_DEVICE_IDS: ReadonlySet<string> = new Set(
  Object.values(SANDBOX_TEST_DEVICES),
);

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

  const stationCode =
    typeof body.stationCode === 'string' ? body.stationCode.trim() : '';
  const sandboxDeviceId =
    typeof body.sandboxDeviceId === 'string' ? body.sandboxDeviceId.trim() : '';

  if (!stationCode) {
    return Response.json(
      { error: 'stationCode must be a non-empty string.' },
      { status: 400 },
    );
  }

  try {
    const { data: station, error: fetchError } = await supabaseAdmin
      .from('kiosk_stations')
      .select('*')
      .eq('station_code', stationCode)
      .maybeSingle();

    if (fetchError) {
      console.error('Failed to look up kiosk station:', fetchError);
      return Response.json({ error: 'Failed to look up station.' }, { status: 500 });
    }

    if (!station) {
      return Response.json(
        { error: `Kiosk station "${stationCode}" not found.` },
        { status: 404 },
      );
    }

    const environment = getSquareEnvironment();

    if (environment === 'sandbox') {
      if (!sandboxDeviceId || !ALLOWED_SANDBOX_DEVICE_IDS.has(sandboxDeviceId)) {
        return Response.json(
          {
            error: 'Invalid sandboxDeviceId. Must be one of the Square sandbox test devices.',
          },
          { status: 400 },
        );
      }

      const { data: updatedStation, error: updateError } = await supabaseAdmin
        .from('kiosk_stations')
        .update({
          square_device_id: sandboxDeviceId,
          pairing_status: 'SANDBOX',
          updated_at: new Date().toISOString(),
        })
        .eq('station_code', stationCode)
        .select('*')
        .single();

      if (updateError || !updatedStation) {
        console.error('Failed to update sandbox kiosk station:', updateError);
        return Response.json(
          { error: 'Failed to update station pairing.' },
          { status: 500 },
        );
      }

      return Response.json(
        {
          environment: 'sandbox',
          station: updatedStation,
        },
        { status: 200 },
      );
    }

    const stationLocationId =
      typeof station.square_location_id === 'string'
        ? station.square_location_id.trim()
        : '';
    const locationId =
      stationLocationId && stationLocationId !== PLACEHOLDER_LOCATION_ID
        ? stationLocationId
        : process.env.SQUARE_LOCATION_ID?.trim() || '';

    if (!locationId) {
      return Response.json(
        {
          error:
            'Missing Square location ID. Set square_location_id on the station or SQUARE_LOCATION_ID in env.',
        },
        { status: 400 },
      );
    }

    const client = getSquareClient();
    const response = await client.devices.codes.create({
      idempotencyKey: randomUUID(),
      deviceCode: {
        name: station.display_name || stationCode,
        productType: 'TERMINAL_API',
        locationId,
      },
    });

    const deviceCode = response.deviceCode;
    if (response.errors?.length || !deviceCode?.id || !deviceCode?.code) {
      return Response.json(
        {
          error: 'Failed to create Square device pairing code.',
          details: serializeSquareObject(response.errors ?? null),
        },
        { status: 502 },
      );
    }

    const { data: updatedStation, error: updateError } = await supabaseAdmin
      .from('kiosk_stations')
      .update({
        square_device_code_id: deviceCode.id,
        pairing_status: 'PENDING',
        updated_at: new Date().toISOString(),
      })
      .eq('station_code', stationCode)
      .select('*')
      .single();

    if (updateError || !updatedStation) {
      console.error('Failed to save device code on kiosk station:', updateError);
      return Response.json(
        { error: 'Device code created but failed to update station.' },
        { status: 500 },
      );
    }

    return Response.json(
      {
        environment: 'production',
        station: updatedStation,
        code: deviceCode.code,
        deviceCodeId: deviceCode.id,
      },
      { status: 200 },
    );
  } catch (err) {
    console.error('Error in POST /api/square/pair-device:', err);
    const message = err instanceof Error ? err.message : 'Unexpected server error.';
    return Response.json({ error: message }, { status: 500 });
  }
}
