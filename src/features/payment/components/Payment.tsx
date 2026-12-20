import { useState, useEffect, useRef } from "react";
import { useLocation, useNavigate } from "react-router-dom";
import { useQueryClient } from "@tanstack/react-query";
import { useKioskStore } from "../../../store/useKioskStore";
import { useSquareCheckout } from "../../../hooks/useSquareCheckout";
import { PaymentLayout } from "../Payment/PaymentLayout";
import { VisitCheckout } from "../Payment/VisitCheckout";
import { QuickRoundCheckout } from "../Payment/QuickRoundCheckout";

export interface PaymentProps {
  mode?: "quick-round" | "visit";
}

export default function Payment({ mode = "quick-round" }: PaymentProps) {
  const [paymentStatus, setPaymentStatus] = useState<"idle" | "success">(
    "idle",
  );
  const [receiptCode, setReceiptCode] = useState<string>("");
  const [isProcessing, setIsProcessing] = useState(false);

  const paymentTimerRef = useRef<ReturnType<typeof setTimeout> | null>(null);
  const paymentCancelledRef = useRef(false);
  const invalidatedCheckoutRef = useRef<string | null>(null);

  const location = useLocation();
  const navigate = useNavigate();
  const queryClient = useQueryClient();
  const session = useKioskStore((state) => state.session);
  const setTimerPaused = useKioskStore((state) => state.setTimerPaused);

  const isNewUser = Boolean(
    (location.state as { isNewUser?: boolean } | null)?.isNewUser,
  );

  const {
    startCheckout,
    cancelCheckout,
    resetCheckout,
    status: checkoutStatus,
    errorMessage,
    checkoutId,
    totalVisits,
    unclaimedVisitId,
    hasPlot,
    unitPriceCents,
  } = useSquareCheckout();

  useEffect(() => {
    setTimerPaused(true);
    return () => setTimerPaused(false);
  }, [setTimerPaused]);

  useEffect(() => {
    return () => {
      paymentCancelledRef.current = true;
      if (paymentTimerRef.current) {
        clearTimeout(paymentTimerRef.current);
        paymentTimerRef.current = null;
      }
    };
  }, []);

  useEffect(() => {
    if (mode === "visit" && !session?.pioneerId) {
      navigate("/");
    }
  }, [mode, session, navigate]);

  // For visit mode, invalidate cached homestead/map queries and navigate once Square confirms payment.
  useEffect(() => {
    if (mode !== "visit" || checkoutStatus !== "completed") {
      return;
    }

    const key = checkoutId ?? "completed";
    if (invalidatedCheckoutRef.current !== key) {
      invalidatedCheckoutRef.current = key;
      void queryClient.invalidateQueries({ queryKey: ["mapState"] });
      void queryClient.invalidateQueries({ queryKey: ["gameState"] });
    }

    const needsPlot =
      hasPlot === false ||
      !!unclaimedVisitId ||
      (hasPlot === undefined && isNewUser);
    const destination = needsPlot ? "/map" : "/game";
    const timer = setTimeout(() => {
      navigate(destination);
    }, 1800);

    return () => clearTimeout(timer);
  }, [
    mode,
    checkoutStatus,
    checkoutId,
    hasPlot,
    unclaimedVisitId,
    isNewUser,
    queryClient,
    navigate,
  ]);

  // Quick-round simulated receipt flow (keeps QuickRoundCheckout functional without touching it).
  const handleSimulateQuickRoundPayment = (_quantity: number) => {
    if (paymentTimerRef.current) {
      clearTimeout(paymentTimerRef.current);
      paymentTimerRef.current = null;
    }
    paymentCancelledRef.current = false;
    setIsProcessing(true);
    paymentTimerRef.current = setTimeout(() => {
      paymentTimerRef.current = null;
      if (paymentCancelledRef.current) return;
      setIsProcessing(false);
      const code = Math.random().toString(36).substring(2, 7).toUpperCase();
      setReceiptCode(code);
      setPaymentStatus("success");
    }, 1500);
  };

  useEffect(() => {
    if (mode !== "visit" && paymentStatus === "success") {
      const timer = setTimeout(() => {
        navigate("/");
      }, 30000);
      return () => clearTimeout(timer);
    }
  }, [mode, paymentStatus, navigate]);

  const handleStartVisitPayment = (rounds: number) => {
    if (!session?.pioneerId) {
      navigate("/");
      return;
    }
    void startCheckout(session.pioneerId, rounds);
  };

  const handleCancelQuickRoundPayment = () => {
    paymentCancelledRef.current = true;
    if (paymentTimerRef.current) {
      clearTimeout(paymentTimerRef.current);
      paymentTimerRef.current = null;
    }
    setIsProcessing(false);
  };

  const handleCancelVisit = () => {
    if (
      checkoutStatus === "creating" ||
      checkoutStatus === "waiting_terminal"
    ) {
      void cancelCheckout();
    } else {
      resetCheckout();
    }
    navigate("/");
  };

  const handleCancelQuickRound = () => {
    paymentCancelledRef.current = true;
    if (paymentTimerRef.current) {
      clearTimeout(paymentTimerRef.current);
      paymentTimerRef.current = null;
    }
    navigate("/");
  };

  return (
    <PaymentLayout isProcessing={false}>
      {mode === "visit" ? (
        <VisitCheckout
          alias={session?.alias}
          isNewUser={isNewUser}
          status={checkoutStatus}
          unitPriceCents={unitPriceCents}
          errorMessage={errorMessage}
          totalVisits={totalVisits}
          unclaimedVisitId={unclaimedVisitId}
          hasPlot={hasPlot}
          onStartPayment={handleStartVisitPayment}
          onCancelPayment={() => void cancelCheckout()}
          onReset={resetCheckout}
          onCancel={handleCancelVisit}
        />
      ) : (
        <QuickRoundCheckout
          paymentStatus={paymentStatus}
          receiptCode={receiptCode}
          isProcessing={isProcessing}
          onSimulatePayment={handleSimulateQuickRoundPayment}
          onCancel={handleCancelQuickRound}
          onCancelPayment={handleCancelQuickRoundPayment}
        />
      )}
    </PaymentLayout>
  );
}
