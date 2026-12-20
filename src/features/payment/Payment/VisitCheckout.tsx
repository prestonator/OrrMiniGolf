import { useState } from "react";
import {
  AlertCircle,
  Check,
  CreditCard,
  Home,
  Nfc,
  RotateCcw,
} from "lucide-react";
import type { SquareCheckoutStatus } from "../../../hooks/useSquareCheckout";
import { getRoundPriceCents } from "../../../lib/pricing";
import { SquareMark } from "./SquareMark";

const MIN_ROUNDS = 1;
const MAX_ROUNDS = 20;

interface VisitCheckoutProps {
  alias?: string;
  isNewUser?: boolean;
  status: SquareCheckoutStatus;
  unitPriceCents: number;
  errorMessage: string | null;
  totalVisits?: number;
  unclaimedVisitId?: string | null;
  hasPlot?: boolean;
  onStartPayment: (rounds: number) => void;
  onCancelPayment: () => void;
  onReset: () => void;
  onCancel: () => void;
}

export function VisitCheckout({
  alias,
  isNewUser = false,
  status,
  unitPriceCents,
  errorMessage,
  totalVisits,
  unclaimedVisitId,
  hasPlot,
  onStartPayment,
  onCancelPayment,
  onReset,
  onCancel,
}: VisitCheckoutProps) {
  const [quantity, setQuantity] = useState(1);

  const safeUnitPriceCents =
    Number.isFinite(unitPriceCents) && unitPriceCents > 0
      ? unitPriceCents
      : getRoundPriceCents();
  const clampedQuantity = Math.min(
    MAX_ROUNDS,
    Math.max(MIN_ROUNDS, quantity || MIN_ROUNDS),
  );
  const totalFormatted = ((clampedQuantity * safeUnitPriceCents) / 100).toFixed(
    2,
  );
  const displayTotalFormatted = (
    ((quantity > 0 ? quantity : 0) * safeUnitPriceCents) /
    100
  ).toFixed(2);
  const visitLabel = quantity === 1 ? "Visit" : "Visits";

  const isWaiting = status === "creating" || status === "waiting_terminal";
  const isCompleted = status === "completed";
  const isCanceled = status === "canceled";
  const isError = status === "error";
  const needsPlotClaim =
    hasPlot === false ||
    !!unclaimedVisitId ||
    (hasPlot === undefined && isNewUser);

  if (isCompleted) {
    return (
      <div className="py-4" role="status" aria-live="polite">
        <div className="w-16 h-16 bg-[#2B5434] rounded-full flex items-center justify-center mx-auto mb-5 text-[#FDFBF7] shadow-md">
          <Check className="w-8 h-8" strokeWidth={3} aria-hidden="true" />
        </div>
        <h2 className="text-3xl font-bold text-dark-blue mb-2 font-serif uppercase tracking-wider">
          Payment Confirmed!
        </h2>
        <p className="text-dark-blue/80 text-base font-medium mb-5">
          {needsPlotClaim
            ? `Thank you${alias ? `, ${alias}` : ""}. Your rounds are credited — time to claim your plot!`
            : `Thank you${alias ? `, ${alias}` : ""}. Your homestead has been updated.`}
        </p>

        {typeof totalVisits === "number" && (
          <div className="bg-[#FCF9F2] border border-[#D6C7B2] rounded-lg shadow-sm p-4 mb-5">
            <div className="flex items-center justify-center gap-2 text-[#2B5434] font-semibold text-sm uppercase tracking-wider mb-1">
              <Home className="w-4 h-4 shrink-0" aria-hidden="true" />
              <span>Total Homestead Visits</span>
            </div>
            <p className="text-4xl font-mono tabular-nums font-bold text-dark-blue">
              {totalVisits}
            </p>
          </div>
        )}

        <p className="text-sm font-medium text-dark-blue/70 animate-pulse">
          {needsPlotClaim
            ? "Opening map to claim your plot..."
            : "Heading to your homestead..."}
        </p>
      </div>
    );
  }

  return (
    <>
      <div className="mb-6">
        <h2 className="text-3xl font-bold text-dark-blue font-serif uppercase tracking-wider mb-2">
          {isNewUser ? "Stake Your Claim" : "Return Visit"}
        </h2>
        <p className="text-dark-blue text-lg font-semibold leading-snug">
          {isNewUser
            ? alias
              ? `Welcome, ${alias}!`
              : "Welcome, Pioneer!"
            : alias
              ? `Welcome back, ${alias}!`
              : "Welcome back!"}
        </p>
        <p className="text-dark-blue/75 text-sm font-medium mt-1">
          {isNewUser
            ? "Choose your rounds to claim your homestead plot."
            : "Ready to build your homestead?"}
        </p>
      </div>

      <div className="text-left">
        <div className="bg-[#FCF9F2] border border-[#D6C7B2] rounded-lg shadow-sm p-5 sm:p-6 mb-6">
          <div className="flex items-center justify-between gap-3">
            <span className="text-dark-blue font-bold text-lg">Quantity</span>
            <div className="flex items-center gap-1.5 bg-[#F4EDE1] border border-[#D6C7B2] rounded-lg p-1">
              <button
                type="button"
                aria-label="Decrease quantity"
                onClick={() =>
                  setQuantity((prev) =>
                    Math.max(MIN_ROUNDS, (prev || MIN_ROUNDS) - 1),
                  )
                }
                disabled={quantity <= MIN_ROUNDS || isWaiting}
                className="w-12 h-12 text-xl font-bold rounded-md flex items-center justify-center text-dark-blue bg-[#FCF9F2] border border-[#D6C7B2] shadow-xs hover:bg-[#EFE6D5] active:bg-[#E5D7BF] active:scale-95 transition-all cursor-pointer disabled:opacity-40 disabled:cursor-not-allowed disabled:active:scale-100 select-none touch-manipulation"
              >
                -
              </button>
              <input
                type="number"
                aria-label="Quantity"
                min={MIN_ROUNDS}
                max={MAX_ROUNDS}
                value={quantity || ""}
                onChange={(e) => {
                  const val = parseInt(e.target.value, 10);
                  if (isNaN(val)) {
                    setQuantity(0);
                  } else {
                    setQuantity(Math.min(MAX_ROUNDS, Math.max(MIN_ROUNDS, val)));
                  }
                }}
                onBlur={(e) => {
                  const val = parseInt(e.target.value, 10);
                  if (isNaN(val) || val < MIN_ROUNDS) {
                    setQuantity(MIN_ROUNDS);
                  } else if (val > MAX_ROUNDS) {
                    setQuantity(MAX_ROUNDS);
                  }
                }}
                disabled={isWaiting}
                className="w-14 h-12 font-mono tabular-nums text-xl font-bold text-center text-dark-blue bg-transparent border-none focus:outline-none focus:ring-2 focus:ring-dark-blue/20 rounded-md px-1 appearance-none [&::-webkit-inner-spin-button]:appearance-none [&::-webkit-outer-spin-button]:appearance-none m-0"
              />
              <button
                type="button"
                aria-label="Increase quantity"
                onClick={() =>
                  setQuantity((prev) =>
                    Math.min(MAX_ROUNDS, (prev || 0) + 1),
                  )
                }
                disabled={quantity >= MAX_ROUNDS || isWaiting}
                className="w-12 h-12 text-xl font-bold rounded-md flex items-center justify-center text-dark-blue bg-[#FCF9F2] border border-[#D6C7B2] shadow-xs hover:bg-[#EFE6D5] active:bg-[#E5D7BF] active:scale-95 transition-all cursor-pointer disabled:opacity-40 disabled:cursor-not-allowed disabled:active:scale-100 select-none touch-manipulation"
              >
                +
              </button>
            </div>
          </div>

          <div className="border-t border-dashed border-[#D6C7B2] my-4" />

          <div className="text-dark-blue/90 font-semibold text-base sm:text-lg flex items-center justify-between gap-2">
            <span>
              {quantity || 0}x Homestead {visitLabel}
            </span>
            <span className="tabular-nums">${displayTotalFormatted}</span>
          </div>

          <div className="mt-3 flex items-center justify-center gap-2 rounded-full bg-[#2B5434]/10 border border-[#2B5434]/20 px-3 py-1.5 text-xs sm:text-sm font-medium text-[#2B5434]">
            <Home className="w-4 h-4 shrink-0" aria-hidden="true" />
            <span>
              +{quantity || 0} Homestead {visitLabel}{" "}
              {isNewUser ? "& claim your plot" : "added to your plot"}
            </span>
          </div>

          <div className="border-t border-dashed border-[#D6C7B2] my-4" />

          <div className="text-dark-blue font-bold text-xl flex items-center justify-between gap-2">
            <span>Total</span>
            <span className="tabular-nums">${displayTotalFormatted}</span>
          </div>
        </div>

        {isWaiting ? (
          <div className="flex flex-col items-center gap-3">
            <div
              role="status"
              aria-live="polite"
              className="w-full bg-dark-blue text-[#FDFBF7] border-2 border-[#2B5434] rounded-lg p-5 shadow-md text-center space-y-3"
            >
              <div className="flex items-center justify-center gap-2 text-xs uppercase tracking-widest font-semibold text-[#FDFBF7]/85">
                <span className="relative flex h-3 w-3" aria-hidden="true">
                  <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-[#4ADE80] opacity-75" />
                  <span className="relative inline-flex rounded-full h-3 w-3 bg-[#4ADE80]" />
                </span>
                <SquareMark className="w-4 h-4 shrink-0" />
                <span>
                  {status === "creating"
                    ? "Connecting to Square Terminal…"
                    : "Awaiting Square Terminal"}
                </span>
              </div>

              <div className="flex items-center justify-center py-1">
                <div className="w-12 h-12 rounded-full bg-[#2B5434]/35 border border-[#4ADE80]/40 flex items-center justify-center animate-pulse">
                  <Nfc
                    className="w-6 h-6 text-[#4ADE80]"
                    strokeWidth={2}
                    aria-hidden="true"
                  />
                </div>
              </div>

              <p className="text-base sm:text-lg font-medium leading-snug">
                Check the Square Terminal to complete your{" "}
                <span className="font-bold tabular-nums">
                  ${totalFormatted}
                </span>{" "}
                payment
              </p>
            </div>

            <button
              type="button"
              onClick={onCancelPayment}
              className="inline-flex items-center justify-center py-2.5 px-4 rounded-md text-sm font-semibold text-red/90 hover:text-red hover:bg-red/10 active:bg-red/15 transition-colors cursor-pointer touch-manipulation"
            >
              Cancel Terminal Request
            </button>
          </div>
        ) : isCanceled || isError ? (
          <div className="flex flex-col items-center gap-3">
            <div
              role="alert"
              className={`w-full rounded-lg border p-4 text-center space-y-1.5 ${
                isError
                  ? "bg-red/8 border-red/30 text-dark-blue"
                  : "bg-[#F4EDE1] border-[#D6C7B2] text-dark-blue"
              }`}
            >
              <div
                className={`flex items-center justify-center gap-2 font-bold text-sm uppercase tracking-wider ${
                  isError ? "text-red" : "text-dark-blue"
                }`}
              >
                <AlertCircle className="w-4 h-4 shrink-0" aria-hidden="true" />
                <span>
                  {isError ? "Payment Error" : "Payment Canceled"}
                </span>
              </div>
              <p className="text-sm text-dark-blue/80 font-medium leading-snug">
                {errorMessage ||
                  (isError
                    ? "Unable to complete the Square Terminal request. Please try again."
                    : "The Square Terminal payment was canceled.")}
              </p>
            </div>

            <button
              type="button"
              onClick={onReset}
              className="w-full py-4 px-5 rounded-lg bg-[#2B5434] hover:bg-[#224329] active:scale-[0.99] text-[#FDFBF7] font-bold text-lg uppercase tracking-wide shadow-md shadow-[#2B5434]/25 transition-all flex items-center justify-center gap-2.5 cursor-pointer touch-manipulation"
            >
              <RotateCcw
                className="w-5 h-5 shrink-0"
                strokeWidth={2.25}
                aria-hidden="true"
              />
              <span>Try Again</span>
            </button>

            <button
              type="button"
              onClick={onCancel}
              className="inline-flex items-center justify-center gap-1.5 py-2.5 px-4 rounded-md text-sm font-semibold text-dark-blue/70 hover:text-dark-blue hover:bg-dark-blue/5 active:bg-dark-blue/10 transition-colors cursor-pointer touch-manipulation"
            >
              ← Cancel &amp; Return
            </button>
          </div>
        ) : (
          <div className="flex flex-col items-center gap-3">
            <button
              type="button"
              onClick={() => onStartPayment(clampedQuantity)}
              disabled={quantity < MIN_ROUNDS || quantity > MAX_ROUNDS}
              className="w-full py-4 px-5 rounded-lg bg-[#2B5434] hover:bg-[#224329] active:scale-[0.99] text-[#FDFBF7] font-bold text-lg sm:text-xl uppercase tracking-wide shadow-md shadow-[#2B5434]/25 transition-all flex items-center justify-center gap-2.5 cursor-pointer disabled:opacity-50 disabled:cursor-not-allowed disabled:active:scale-100 touch-manipulation"
            >
              <CreditCard
                className="w-5 h-5 shrink-0"
                strokeWidth={2.25}
                aria-hidden="true"
              />
              <span className="tabular-nums">
                PAY ${totalFormatted} WITH SQUARE
              </span>
            </button>

            <div className="flex flex-col items-center justify-center gap-0.5 text-dark-blue/70 pt-0.5">
              <div className="flex items-center gap-1.5 text-xs sm:text-sm font-semibold tracking-wide">
                <SquareMark className="w-4 h-4 shrink-0" />
                <span>Securely processed by Square</span>
              </div>
              <p className="text-xs text-dark-blue/60">
                Tap, insert, or swipe on the Square terminal
              </p>
            </div>

            <button
              type="button"
              onClick={onCancel}
              className="inline-flex items-center justify-center gap-1.5 py-2.5 px-4 rounded-md text-sm font-semibold text-dark-blue/70 hover:text-dark-blue hover:bg-dark-blue/5 active:bg-dark-blue/10 transition-colors cursor-pointer touch-manipulation"
            >
              ← Cancel &amp; Return
            </button>
          </div>
        )}
      </div>
    </>
  );
}
