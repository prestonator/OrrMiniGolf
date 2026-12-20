export type SquareEnvironmentMode = 'sandbox' | 'production';

export type KioskPaymentType = 'visit' | 'quick_round';

export type KioskStationPairingStatus =
  | 'UNPAIRED'
  | 'PENDING'
  | 'PAIRED'
  | 'SANDBOX'
  | (string & {});

export type KioskPaymentStatus =
  | 'PENDING'
  | 'IN_PROGRESS'
  | 'CANCEL_REQUESTED'
  | 'COMPLETED'
  | 'CANCELED'
  | (string & {});

export interface KioskStation {
  id: string;
  station_code: string;
  display_name: string;
  square_device_id: string | null;
  square_device_code_id: string | null;
  square_location_id: string | null;
  pairing_status: KioskStationPairingStatus;
  paired_at: string | null;
  is_active: boolean;
  created_at: string;
  updated_at: string;
}

export interface KioskPayment {
  id: string;
  profile_id: string | null;
  payment_type?: KioskPaymentType;
  station_code: string;
  idempotency_key: string;
  square_checkout_id: string | null;
  square_payment_id: string | null;
  rounds_purchased: number;
  amount_cents: number;
  status: KioskPaymentStatus;
  cancel_reason: string | null;
  credited_to_homestead: boolean;
  raw_last_webhook: Record<string, unknown> | null;
  created_at: string;
  updated_at: string;
}

export interface CompleteKioskPaymentResult {
  payment_id: string;
  profile_id: string;
  rounds_added: number;
  total_visits: number;
  created_visit_ids: string[];
  newly_credited: boolean;
}

export interface CheckoutResponse {
  checkoutId: string;
  paymentId: string;
  status: string;
  amountCents: number;
  receiptCode?: string;
}

export interface CheckoutStatusResponse {
  checkoutId: string;
  paymentId: string;
  status: string;
  cancelReason: string | null;
  amountCents: number;
  roundsPurchased: number;
  credited?: boolean;
  creditedToHomestead: boolean;
  receiptCode?: string;
  totalVisits?: number;
  unclaimedVisitId?: string | null;
  hasPlot?: boolean;
}

export interface StationsResponse {
  environment: SquareEnvironmentMode;
  stations: KioskStation[];
}

export interface PairDeviceResponse {
  environment: SquareEnvironmentMode;
  station: KioskStation;
  code?: string;
  deviceCodeId?: string;
}
