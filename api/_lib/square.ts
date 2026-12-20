import { SquareClient, SquareEnvironment, WebhooksHelper } from 'square';

export type SquareEnvironmentMode = 'sandbox' | 'production';

export const SANDBOX_TEST_DEVICES = {
  SUCCESS: '9fa747a2-25ff-48ee-b078-04381f7c828f',
  BUYER_CANCELED: '841100b9-ee60-4537-9bcf-e30b2ba5e215',
  TIMEOUT: '0a956d49-619a-4530-8e5e-8eac603ffc5e',
  OFFLINE_PENDING: 'da40d603-c2ea-4a65-8cfd-f42e36dab0c7',
} as const;

export const CHECKOUT_STATUS_RANK: Record<string, number> = {
  PENDING: 1,
  IN_PROGRESS: 2,
  CANCEL_REQUESTED: 3,
  CANCELED: 4,
  COMPLETED: 5,
};

export function getCheckoutStatusRank(
  status: string | null | undefined,
): number {
  if (!status) {
    return 0;
  }
  return CHECKOUT_STATUS_RANK[status.toUpperCase()] ?? 0;
}

/**
 * Resolves the active Square environment mode from `SQUARE_ENVIRONMENT`.
 * Defaults to `'sandbox'` when unset or unrecognized.
 */
export function getSquareEnvironment(): SquareEnvironmentMode {
  return process.env.SQUARE_ENVIRONMENT?.trim().toLowerCase() === 'production'
    ? 'production'
    : 'sandbox';
}

/**
 * Creates a Square SDK v40+ client configured for the active environment.
 * Throws a clear error if `SQUARE_ACCESS_TOKEN` is missing.
 */
export function getSquareClient(): SquareClient {
  const token = process.env.SQUARE_ACCESS_TOKEN;

  if (!token) {
    throw new Error('Missing SQUARE_ACCESS_TOKEN environment variable.');
  }

  const environment =
    getSquareEnvironment() === 'production'
      ? SquareEnvironment.Production
      : SquareEnvironment.Sandbox;

  return new SquareClient({
    token,
    environment,
  });
}

/**
 * Verifies a Square webhook `x-square-hmacsha256-signature` header using HMAC-SHA256.
 * Returns `false` if the header or required webhook env vars are missing, or if verification fails.
 */
export async function verifySquareWebhookSignature(
  rawBody: string,
  signatureHeader: string | null,
): Promise<boolean> {
  const signatureKey = process.env.SQUARE_WEBHOOK_SIGNATURE_KEY;
  const notificationUrl = process.env.SQUARE_WEBHOOK_URL;

  if (!signatureHeader || !signatureKey || !notificationUrl) {
    return false;
  }

  try {
    return await WebhooksHelper.verifySignature({
      requestBody: rawBody,
      signatureHeader,
      signatureKey,
      notificationUrl,
    });
  } catch {
    return false;
  }
}

/**
 * Recursively converts `BigInt` values into safe `number`s (or `string`s if outside
 * safe integer range) so Square SDK responses serialize cleanly in `Response.json()`
 * and Supabase JSONB columns.
 */
export function serializeSquareObject<T>(obj: T): unknown {
  if (typeof obj === 'bigint') {
    const asNumber = Number(obj);
    return Number.isSafeInteger(asNumber) ? asNumber : obj.toString();
  }

  if (obj === null || typeof obj !== 'object') {
    return obj;
  }

  if (obj instanceof Date) {
    return obj.toISOString();
  }

  if (Array.isArray(obj)) {
    return obj.map((item) => serializeSquareObject(item));
  }

  const result: Record<string, unknown> = {};
  for (const [key, value] of Object.entries(obj)) {
    if (value !== undefined) {
      result[key] = serializeSquareObject(value);
    }
  }
  return result;
}
