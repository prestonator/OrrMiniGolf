import { useEffect, useRef } from "react";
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
    receiptCode,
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

  useEffect(() => {
    if (mode !== "visit" && checkoutStatus === "completed") {
      const timer = setTimeout(() => {
        navigate("/");
      }, 30000);
      return () => clearTimeout(timer);
    }
  }, [mode, checkoutStatus, navigate]);

  const handleStartVisitPayment = (rounds: number) => {
    if (!session?.pioneerId) {
      navigate("/");
      return;
    }
    void startCheckout(session.pioneerId, rounds, "visit");
  };

  const handleStartQuickRoundPayment = (rounds: number) => {
    void startCheckout(null, rounds, "quick_round");
  };

  const handleCancel = () => {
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

  const resolvedReceiptCode =
    receiptCode ?? (checkoutId ? checkoutId.slice(-5).toUpperCase() : "");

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
          onCancel={handleCancel}
        />
      ) : (
        <QuickRoundCheckout
          status={checkoutStatus}
          unitPriceCents={unitPriceCents}
          receiptCode={resolvedReceiptCode}
          errorMessage={errorMessage}
          onStartPayment={handleStartQuickRoundPayment}
          onCancelPayment={() => void cancelCheckout()}
          onReset={resetCheckout}
          onCancel={handleCancel}
        />
      )}
    </PaymentLayout>
  );
}
