export const DEFAULT_ROUND_PRICE_CENTS = 1500;

/**
 * Returns the configured mini-golf round price in cents from `VITE_ROUND_PRICE_CENTS`,
 * falling back to `1500` ($15.00) when unset or invalid.
 */
export function getRoundPriceCents(): number {
  const rawValue = import.meta.env.VITE_ROUND_PRICE_CENTS;
  if (
    rawValue === undefined ||
    rawValue === null ||
    String(rawValue).trim() === ""
  ) {
    return DEFAULT_ROUND_PRICE_CENTS;
  }

  const parsed = Number(rawValue);
  if (!Number.isFinite(parsed) || parsed <= 0) {
    return DEFAULT_ROUND_PRICE_CENTS;
  }

  return Math.round(parsed);
}
