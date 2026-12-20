import { useCallback, useEffect, useRef, useState } from "react";
import type { RealtimeChannel } from "@supabase/supabase-js";
import type {
  CheckoutResponse,
  CheckoutStatusResponse,
  KioskPaymentType,
} from "../types/square";
import { getRoundPriceCents } from "../lib/pricing";
import { supabase } from "../utils/supabase";

const STATION_STORAGE_KEY = "kiosk_station_code";
const DEFAULT_STATION_CODE = "KIOSK-1";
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
  startCheckout: (
    profileId: string | null,
    rounds: number,
    mode?: KioskPaymentType,
  ) => Promise<void>;
  cancelCheckout: () => Promise<void>;
  resetCheckout: () => void;
  status: SquareCheckoutStatus;
  errorMessage: string | null;
  checkoutId: string | null;
  receiptCode: string | null;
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
      ?.trim()
      .toUpperCase();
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
    const stored = window.localStorage
      .getItem(STATION_STORAGE_KEY)
      ?.trim()
      .toUpperCase();
    if (stored) {
      return stored;
    }
  } catch {
    // Ignore storage read failures.
  }

  return DEFAULT_STATION_CODE;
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
  const statusPrefix = `HTTP ${response.status}`;
  let rawText = "";
  try {
    rawText = await response.text();
  } catch {
    return `${fallback} (${statusPrefix})`;
  }

  const trimmed = rawText.trim();
  if (!trimmed) {
    return `${fallback} (${statusPrefix})`;
  }

  try {
    const body = JSON.parse(trimmed) as {
      error?: string;
      message?: string;
    };
    const msg = body?.error || body?.message;
    if (typeof msg === "string" && msg.trim().length > 0) {
      return `${msg.trim()} (${statusPrefix})`;
    }
  } catch {
    // Response was not JSON; surface concise non-HTML plain text when available.
    if (!trimmed.startsWith("<")) {
      const snippet =
        trimmed.length > 160 ? `${trimmed.slice(0, 160)}…` : trimmed;
      return `${fallback} (${statusPrefix}: ${snippet})`;
    }
  }

  return `${fallback} (${statusPrefix})`;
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
  const [stationCode, setStationCode] = useState<string>(() =>
    resolveStationCode(),
  );
  const [unitPriceCents] = useState<number>(() => getRoundPriceCents());

  const [status, setStatus] = useState<SquareCheckoutStatus>("idle");
  const [errorMessage, setErrorMessage] = useState<string | null>(null);
  const [checkoutId, setCheckoutId] = useState<string | null>(null);
  const [receiptCode, setReceiptCode] = useState<string | null>(null);
  const [totalVisits, setTotalVisits] = useState<number | undefined>(undefined);
  const [unclaimedVisitId, setUnclaimedVisitId] = useState<string | null>(null);
  const [hasPlot, setHasPlot] = useState<boolean | undefined>(undefined);

  const channelRef = useRef<RealtimeChannel | null>(null);
  const pollIntervalRef = useRef<ReturnType<typeof setInterval> | null>(null);
  const settledRef = useRef(false);
  const isCompletedRef = useRef(false);
  const activeCheckoutIdRef = useRef<string | null>(null);
  const attemptIdRef = useRef(0);
  const isMountedRef = useRef(true);
  const isPollingStatusRef = useRef(false);

  useEffect(() => {
    const syncStation = () => {
      setStationCode(resolveStationCode());
    };

    const handleStationEvent = (event: Event) => {
      const custom = event as CustomEvent<string>;
      if (typeof custom.detail === "string" && custom.detail.trim()) {
        setStationCode(custom.detail.trim().toUpperCase());
      } else {
        syncStation();
      }
    };

    window.addEventListener("storage", syncStation);
    window.addEventListener("kiosk-station-change", handleStationEvent);
    return () => {
      window.removeEventListener("storage", syncStation);
      window.removeEventListener("kiosk-station-change", handleStationEvent);
    };
  }, []);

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
        isCompletedRef.current ||
        settledRef.current ||
        attemptId !== attemptIdRef.current ||
        !isMountedRef.current
      ) {
        return;
      }

      isCompletedRef.current = true;
      settledRef.current = true;
      cleanupListeners();

      const statusData =
        prefetched ?? (await fetchCheckoutStatus(targetCheckoutId));

      if (attemptId !== attemptIdRef.current || !isMountedRef.current) {
        return;
      }

      if (statusData?.receiptCode) {
        setReceiptCode(statusData.receiptCode);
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
        isCompletedRef.current ||
        settledRef.current ||
        attemptId !== attemptIdRef.current ||
        !isMountedRef.current
      ) {
        return;
      }

      settledRef.current = true;
      cleanupListeners();
      setErrorMessage(formatCancelReason(reason));
      setStatus((prev) => (prev === "completed" ? prev : "canceled"));
    },
    [cleanupListeners],
  );

  const startCheckout = useCallback(
    async (
      profileId: string | null,
      rounds: number,
      mode?: KioskPaymentType,
    ) => {
      cleanupListeners();
      const attemptId = ++attemptIdRef.current;
      settledRef.current = false;
      isCompletedRef.current = false;
      activeCheckoutIdRef.current = null;
      isPollingStatusRef.current = false;

      const resolvedMode: KioskPaymentType =
        mode ?? (profileId ? "visit" : "quick_round");
      const resolvedStation = resolveStationCode();
      setStationCode(resolvedStation);

      setCheckoutId(null);
      setReceiptCode(null);
      setErrorMessage(null);
      setTotalVisits(undefined);
      setUnclaimedVisitId(null);
      setHasPlot(undefined);
      setStatus("creating");

      let response: Response;
      try {
        response = await fetch("/api/square/checkout", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            ...(resolvedMode === "visit" && profileId ? { profileId } : {}),
            mode: resolvedMode,
            stationCode: resolvedStation,
            rounds,
          }),
        });
      } catch {
        if (attemptId === attemptIdRef.current && isMountedRef.current) {
          setErrorMessage(
            "Network error connecting to the payment service. Please try again.",
          );
          setStatus("error");
        }
        return;
      }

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

      let rawBody = "";
      let checkoutData: CheckoutResponse;
      try {
        rawBody = await response.text();
        checkoutData = JSON.parse(rawBody) as CheckoutResponse;
      } catch {
        if (attemptId === attemptIdRef.current && isMountedRef.current) {
          setErrorMessage(
            `Payment service returned an unexpected non-JSON response (HTTP ${response.status}).`,
          );
          setStatus("error");
        }
        return;
      }

      if (!checkoutData?.checkoutId) {
        if (attemptId === attemptIdRef.current && isMountedRef.current) {
          setErrorMessage(
            `Payment service returned an invalid checkout response (HTTP ${response.status}).`,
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
      setReceiptCode(checkoutData.receiptCode ?? null);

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
            if (
              isCompletedRef.current ||
              settledRef.current ||
              attemptId !== attemptIdRef.current
            ) {
              return;
            }
            const nextRow = payload.new as {
              status?: string;
              cancel_reason?: string | null;
              credited_to_homestead?: boolean;
            };
            const rowStatus = nextRow?.status?.toUpperCase();
            if (
              rowStatus === "COMPLETED" ||
              nextRow?.credited_to_homestead === true
            ) {
              void finalizeCompleted(createdCheckoutId, attemptId);
            } else if (rowStatus === "CANCELED") {
              finalizeCanceled(nextRow.cancel_reason, attemptId);
            }
            // Ignore late PENDING / IN_PROGRESS / CANCEL_REQUESTED updates.
          },
        )
        .subscribe();

      channelRef.current = channel;

      pollIntervalRef.current = setInterval(() => {
        if (
          isCompletedRef.current ||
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
              isCompletedRef.current ||
              settledRef.current ||
              attemptId !== attemptIdRef.current ||
              !isMountedRef.current
            ) {
              return;
            }
            const remoteStatus = statusData.status?.toUpperCase();
            if (
              remoteStatus === "COMPLETED" ||
              statusData.credited === true ||
              statusData.creditedToHomestead === true
            ) {
              return finalizeCompleted(
                createdCheckoutId,
                attemptId,
                statusData,
              );
            }
            if (remoteStatus === "CANCELED") {
              finalizeCanceled(statusData.cancelReason, attemptId);
            }
            // Ignore late PENDING / IN_PROGRESS / CANCEL_REQUESTED responses.
          })
          .finally(() => {
            isPollingStatusRef.current = false;
          });
      }, POLL_INTERVAL_MS);
    },
    [cleanupListeners, finalizeCanceled, finalizeCompleted],
  );

  const cancelCheckout = useCallback(async () => {
    if (isCompletedRef.current || settledRef.current) {
      return;
    }

    const activeId = activeCheckoutIdRef.current;
    cleanupListeners();

    if (!activeId) {
      const attemptId = ++attemptIdRef.current;
      settledRef.current = true;
      if (attemptId === attemptIdRef.current && isMountedRef.current) {
        setErrorMessage(formatCancelReason("SELLER_CANCELED"));
        setStatus((prev) => (prev === "completed" ? prev : "canceled"));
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

    if (isCompletedRef.current || settledRef.current) {
      return;
    }

    finalizeCanceled("SELLER_CANCELED", attemptId);
  }, [cleanupListeners, finalizeCanceled, finalizeCompleted]);

  const resetCheckout = useCallback(() => {
    attemptIdRef.current += 1;
    settledRef.current = false;
    isCompletedRef.current = false;
    activeCheckoutIdRef.current = null;
    isPollingStatusRef.current = false;
    cleanupListeners();

    setCheckoutId(null);
    setReceiptCode(null);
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
    receiptCode,
    totalVisits,
    unclaimedVisitId,
    hasPlot,
    stationCode,
    unitPriceCents,
  };
}
