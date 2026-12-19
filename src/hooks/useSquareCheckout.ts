import { useCallback, useEffect, useRef, useState } from "react";
import type { RealtimeChannel } from "@supabase/supabase-js";
import type {
  CheckoutResponse,
  CheckoutStatusResponse,
} from "../types/square";
import { supabase } from "../utils/supabase";

const STATION_STORAGE_KEY = "kiosk_station_code";
const DEFAULT_STATION_CODE = "KIOSK-1";
const DEFAULT_UNIT_PRICE_CENTS = 1500;
const POLL_INTERVAL_MS = 2500;

export type SquareCheckoutStatus =
  | "idle"
  | "creating"
  | "waiting_terminal"
  | "completed"
  | "canceled"
  | "error";

interface CancelCheckoutResponse {
  checkoutId: string;
  status: string;
  alreadyFinal?: boolean;
}

export interface UseSquareCheckoutResult {
  startCheckout: (profileId: string, rounds: number) => Promise<void>;
  cancelCheckout: () => Promise<void>;
  resetCheckout: () => void;
  status: SquareCheckoutStatus;
  errorMessage: string | null;
  checkoutId: string | null;
  totalVisits: number | undefined;
  unclaimedVisitId: string | null;
  hasPlot: boolean | undefined;
  stationCode: string;
  unitPriceCents: number;
}

function resolveStationCode(): string {
  if (typeof window === "undefined") {
    return DEFAULT_STATION_CODE;
  }

  try {
    const param = new URLSearchParams(window.location.search)
      .get("station")
      ?.trim();
    if (param) {
      try {
        window.localStorage.setItem(STATION_STORAGE_KEY, param);
      } catch {
        // Ignore storage write failures (e.g. restricted kiosk contexts).
      }
      return param;
    }
  } catch {
    // Ignore URL parsing failures.
  }

  try {
    const stored = window.localStorage.getItem(STATION_STORAGE_KEY)?.trim();
    if (stored) {
      return stored;
    }
  } catch {
    // Ignore storage read failures.
  }

  return DEFAULT_STATION_CODE;
}

function resolveUnitPriceCents(): number {
  const raw = Number(import.meta.env.VITE_ROUND_PRICE_CENTS || 1500);
  if (!Number.isFinite(raw) || raw <= 0) {
    return DEFAULT_UNIT_PRICE_CENTS;
  }
  return Math.round(raw);
}

function formatCancelReason(reason: string | null | undefined): string {
  switch (reason?.toUpperCase()) {
    case "BUYER_CANCELED":
      return "Payment was canceled on the Square Terminal.";
    case "TIMED_OUT":
      return "The Square Terminal request timed out before payment was completed.";
    case "SELLER_CANCELED":
      return "The terminal payment request was canceled.";
    default:
      return reason
        ? `Payment was canceled (${reason.replace(/_/g, " ").toLowerCase()}).`
        : "Payment was canceled.";
  }
}

async function readApiError(
  response: Response,
  fallback: string,
): Promise<string> {
  try {
    const body = (await response.json()) as {
      error?: string;
      message?: string;
    };
    const msg = body?.error || body?.message;
    if (typeof msg === "string" && msg.trim().length > 0) {
      return msg.trim();
    }
  } catch {
    // Fall back to default message if response is not JSON.
  }
  return fallback;
}

async function fetchCheckoutStatus(
  checkoutId: string,
): Promise<CheckoutStatusResponse | null> {
  try {
    const response = await fetch(
      `/api/square/status?checkoutId=${encodeURIComponent(checkoutId)}`,
    );
    if (!response.ok) {
      return null;
    }
    return (await response.json()) as CheckoutStatusResponse;
  } catch {
    return null;
  }
}

export function useSquareCheckout(): UseSquareCheckoutResult {
  const [stationCode] = useState<string>(() => resolveStationCode());
  const [unitPriceCents] = useState<number>(() => resolveUnitPriceCents());

  const [status, setStatus] = useState<SquareCheckoutStatus>("idle");
  const [errorMessage, setErrorMessage] = useState<string | null>(null);
  const [checkoutId, setCheckoutId] = useState<string | null>(null);
  const [totalVisits, setTotalVisits] = useState<number | undefined>(undefined);
  const [unclaimedVisitId, setUnclaimedVisitId] = useState<string | null>(null);
  const [hasPlot, setHasPlot] = useState<boolean | undefined>(undefined);

  const channelRef = useRef<RealtimeChannel | null>(null);
  const pollIntervalRef = useRef<ReturnType<typeof setInterval> | null>(null);
  const settledRef = useRef(false);
  const activeCheckoutIdRef = useRef<string | null>(null);
  const attemptIdRef = useRef(0);
  const isMountedRef = useRef(true);
  const isPollingStatusRef = useRef(false);

  const cleanupListeners = useCallback(() => {
    if (pollIntervalRef.current !== null) {
      clearInterval(pollIntervalRef.current);
      pollIntervalRef.current = null;
    }
    if (channelRef.current) {
      const channel = channelRef.current;
      channelRef.current = null;
      void supabase.removeChannel(channel);
    }
  }, []);

  useEffect(() => {
    isMountedRef.current = true;
    return () => {
      isMountedRef.current = false;
      cleanupListeners();
    };
  }, [cleanupListeners]);

  const finalizeCompleted = useCallback(
    async (
      targetCheckoutId: string,
      attemptId: number,
      prefetched?: CheckoutStatusResponse,
    ) => {
      if (
        settledRef.current ||
        attemptId !== attemptIdRef.current ||
        !isMountedRef.current
      ) {
        return;
      }

      settledRef.current = true;
      cleanupListeners();

      const statusData =
        prefetched ?? (await fetchCheckoutStatus(targetCheckoutId));

      if (attemptId !== attemptIdRef.current || !isMountedRef.current) {
        return;
      }

      setTotalVisits(statusData?.totalVisits);
      setUnclaimedVisitId(statusData?.unclaimedVisitId ?? null);
      setHasPlot(statusData?.hasPlot);
      setErrorMessage(null);
      setStatus("completed");
    },
    [cleanupListeners],
  );

  const finalizeCanceled = useCallback(
    (reason: string | null | undefined, attemptId: number) => {
      if (
        settledRef.current ||
        attemptId !== attemptIdRef.current ||
        !isMountedRef.current
      ) {
        return;
      }

      settledRef.current = true;
      cleanupListeners();
      setErrorMessage(formatCancelReason(reason));
      setStatus("canceled");
    },
    [cleanupListeners],
  );

  const startCheckout = useCallback(
    async (profileId: string, rounds: number) => {
      cleanupListeners();
      const attemptId = ++attemptIdRef.current;
      settledRef.current = false;
      activeCheckoutIdRef.current = null;
      isPollingStatusRef.current = false;

      setCheckoutId(null);
      setErrorMessage(null);
      setTotalVisits(undefined);
      setUnclaimedVisitId(null);
      setHasPlot(undefined);
      setStatus("creating");

      let checkoutData: CheckoutResponse;
      try {
        const response = await fetch("/api/square/checkout", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ profileId, stationCode, rounds }),
        });

        if (!response.ok) {
          const msg = await readApiError(
            response,
            "Unable to start Square Terminal checkout. Please try again.",
          );
          if (attemptId === attemptIdRef.current && isMountedRef.current) {
            setErrorMessage(msg);
            setStatus("error");
          }
          return;
        }

        checkoutData = (await response.json()) as CheckoutResponse;
      } catch {
        if (attemptId === attemptIdRef.current && isMountedRef.current) {
          setErrorMessage(
            "Network error connecting to the payment service. Please try again.",
          );
          setStatus("error");
        }
        return;
      }

      if (!checkoutData?.checkoutId) {
        if (attemptId === attemptIdRef.current && isMountedRef.current) {
          setErrorMessage(
            "Payment service returned an invalid checkout response.",
          );
          setStatus("error");
        }
        return;
      }

      // If the user canceled or reset while the checkout was being created,
      // cancel the orphaned terminal request so the device does not stay stuck.
      if (attemptId !== attemptIdRef.current || !isMountedRef.current) {
        void fetch("/api/square/cancel", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ checkoutId: checkoutData.checkoutId }),
        }).catch(() => {});
        return;
      }

      const createdCheckoutId = checkoutData.checkoutId;
      activeCheckoutIdRef.current = createdCheckoutId;
      setCheckoutId(createdCheckoutId);

      const initialStatus = checkoutData.status?.toUpperCase();
      if (initialStatus === "COMPLETED") {
        await finalizeCompleted(createdCheckoutId, attemptId);
        return;
      }
      if (initialStatus === "CANCELED") {
        finalizeCanceled(null, attemptId);
        return;
      }

      setStatus("waiting_terminal");

      const channel = supabase
        .channel(`kiosk_payment_${createdCheckoutId}_${attemptId}`)
        .on(
          "postgres_changes",
          {
            event: "UPDATE",
            schema: "public",
            table: "kiosk_payments",
            filter: `square_checkout_id=eq.${createdCheckoutId}`,
          },
          (payload) => {
            if (settledRef.current || attemptId !== attemptIdRef.current) {
              return;
            }
            const nextRow = payload.new as {
              status?: string;
              cancel_reason?: string | null;
            };
            const rowStatus = nextRow?.status?.toUpperCase();
            if (rowStatus === "COMPLETED") {
              void finalizeCompleted(createdCheckoutId, attemptId);
            } else if (rowStatus === "CANCELED") {
              finalizeCanceled(nextRow.cancel_reason, attemptId);
            }
          },
        )
        .subscribe();

      channelRef.current = channel;

      pollIntervalRef.current = setInterval(() => {
        if (
          settledRef.current ||
          attemptId !== attemptIdRef.current ||
          !isMountedRef.current ||
          isPollingStatusRef.current
        ) {
          return;
        }

        isPollingStatusRef.current = true;
        void fetchCheckoutStatus(createdCheckoutId)
          .then((statusData) => {
            if (
              !statusData ||
              settledRef.current ||
              attemptId !== attemptIdRef.current ||
              !isMountedRef.current
            ) {
              return;
            }
            const remoteStatus = statusData.status?.toUpperCase();
            if (remoteStatus === "COMPLETED") {
              return finalizeCompleted(
                createdCheckoutId,
                attemptId,
                statusData,
              );
            }
            if (remoteStatus === "CANCELED") {
              finalizeCanceled(statusData.cancelReason, attemptId);
            }
          })
          .finally(() => {
            isPollingStatusRef.current = false;
          });
      }, POLL_INTERVAL_MS);
    },
    [cleanupListeners, finalizeCanceled, finalizeCompleted, stationCode],
  );

  const cancelCheckout = useCallback(async () => {
    const activeId = activeCheckoutIdRef.current;
    cleanupListeners();

    if (!activeId) {
      const attemptId = ++attemptIdRef.current;
      settledRef.current = true;
      if (attemptId === attemptIdRef.current && isMountedRef.current) {
        setErrorMessage(formatCancelReason("SELLER_CANCELED"));
        setStatus("canceled");
      }
      return;
    }

    const attemptId = attemptIdRef.current;
    try {
      const response = await fetch("/api/square/cancel", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ checkoutId: activeId }),
      });

      if (response.ok) {
        const data = (await response.json()) as CancelCheckoutResponse;
        if (data?.status?.toUpperCase() === "COMPLETED") {
          await finalizeCompleted(activeId, attemptId);
          return;
        }
      }
    } catch {
      // Transition gracefully to canceled below if the cancel request fails.
    }

    finalizeCanceled("SELLER_CANCELED", attemptId);
  }, [cleanupListeners, finalizeCanceled, finalizeCompleted]);

  const resetCheckout = useCallback(() => {
    attemptIdRef.current += 1;
    settledRef.current = false;
    activeCheckoutIdRef.current = null;
    isPollingStatusRef.current = false;
    cleanupListeners();

    setCheckoutId(null);
    setErrorMessage(null);
    setTotalVisits(undefined);
    setUnclaimedVisitId(null);
    setHasPlot(undefined);
    setStatus("idle");
  }, [cleanupListeners]);

  return {
    startCheckout,
    cancelCheckout,
    resetCheckout,
    status,
    errorMessage,
    checkoutId,
    totalVisits,
    unclaimedVisitId,
    hasPlot,
    stationCode,
    unitPriceCents,
  };
}
