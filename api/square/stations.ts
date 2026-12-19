import { getSquareEnvironment } from '../_lib/square.js';
import { supabaseAdmin } from '../_lib/supabase-admin.js';

export async function GET(_request: Request): Promise<Response> {
  try {
    const { data, error } = await supabaseAdmin
      .from('kiosk_stations')
      .select('*')
      .order('station_code', { ascending: true });

    if (error) {
      console.error('Failed to fetch kiosk stations:', error);
      return Response.json(
        { error: 'Failed to load kiosk stations.' },
        { status: 500 },
      );
    }

    return Response.json(
      {
        environment: getSquareEnvironment(),
        stations: data ?? [],
      },
      { status: 200 },
    );
  } catch (err) {
    console.error('Error in GET /api/square/stations:', err);
    const message = err instanceof Error ? err.message : 'Unexpected server error.';
    return Response.json({ error: message }, { status: 500 });
  }
}
