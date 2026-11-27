import { useState, useEffect, useRef } from "react";
import { useNavigate } from "react-router-dom";
import { useKioskStore } from "../../../store/useKioskStore";
import { PaymentLayout } from "../Payment/PaymentLayout";
import { VisitCheckout } from "../Payment/VisitCheckout";
import { QuickRoundCheckout } from "../Payment/QuickRoundCheckout";
import { usePurchaseRounds } from "../api/usePurchaseRounds";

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

  const navigate = useNavigate();
  const session = useKioskStore((state) => state.session);
  const setTimerPaused = useKioskStore((state) => state.setTimerPaused);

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

  const { mutateAsync: purchaseRounds } = usePurchaseRounds();

  const handleSimulatePayment = (quantity: number) => {
    if (paymentTimerRef.current) {
      clearTimeout(paymentTimerRef.current);
      paymentTimerRef.current = null;
    }
    paymentCancelledRef.current = false;
    setIsProcessing(true);
    paymentTimerRef.current = setTimeout(async () => {
      paymentTimerRef.current = null;
      if (paymentCancelledRef.current) return;
      if (mode === "visit" && session?.pioneerId) {
        try {
          await purchaseRounds({ userId: session.pioneerId, quantity });
        } catch (error) {
          console.error("Failed to purchase rounds", error);
        }
      }
      if (paymentCancelledRef.current) return;
      setIsProcessing(false);
      handleSuccess();
    }, 1500);
  };

  const handleSuccess = () => {
    if (mode === "visit") {
      navigate("/map");
    } else {
      const code = Math.random().toString(36).substring(2, 7).toUpperCase();
      setReceiptCode(code);
      setPaymentStatus("success");
    }
  };

  useEffect(() => {
    if (mode !== "visit" && paymentStatus === "success") {
      const timer = setTimeout(() => {
        navigate("/");
      }, 30000);
      return () => clearTimeout(timer);
    }
  }, [mode, paymentStatus, navigate]);

  const handleCancelPayment = () => {
    paymentCancelledRef.current = true;
    if (paymentTimerRef.current) {
      clearTimeout(paymentTimerRef.current);
      paymentTimerRef.current = null;
    }
    setIsProcessing(false);
  };

  const handleCancel = () => {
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
          isProcessing={isProcessing}
          onSimulatePayment={handleSimulatePayment}
          onCancel={handleCancel}
          onCancelPayment={handleCancelPayment}
        />
      ) : (
        <QuickRoundCheckout
          paymentStatus={paymentStatus}
          receiptCode={receiptCode}
          isProcessing={isProcessing}
          onSimulatePayment={handleSimulatePayment}
          onCancel={handleCancel}
          onCancelPayment={handleCancelPayment}
        />
      )}
    </PaymentLayout>
  );
}
