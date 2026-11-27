import { useState } from "react";
import { CreditCard, Home } from "lucide-react";

interface VisitCheckoutProps {
  alias?: string;
  isProcessing: boolean;
  onSimulatePayment: (quantity: number) => void;
  onCancel: () => void;
  onCancelPayment?: () => void;
}

function SquareMark({ className = "w-4 h-4 shrink-0" }: { className?: string }) {
  return (
    <svg
      viewBox="0 0 24 24"
      fill="none"
      className={className}
      aria-hidden="true"
    >
      <rect
        x="3"
        y="3"
        width="18"
        height="18"
        rx="4"
        stroke="currentColor"
        strokeWidth="2.5"
      />
      <rect x="9" y="9" width="6" height="6" rx="1" fill="currentColor" />
    </svg>
  );
}

export function VisitCheckout({
  alias,
  isProcessing,
  onSimulatePayment,
  onCancel,
  onCancelPayment,
}: VisitCheckoutProps) {
  const [quantity, setQuantity] = useState(1);
  const pricePerRound = 15.0;
  const total = quantity * pricePerRound;
  const visitLabel = quantity === 1 ? "Visit" : "Visits";

  return (
    <>
      <div className="mb-6">
        <h2 className="text-3xl font-bold text-dark-blue font-serif uppercase tracking-wider mb-2">
          Return Visit
        </h2>
        <p className="text-dark-blue/90 text-lg font-medium">
          Welcome back
          {alias ? (
            <>
              , <strong className="font-bold text-dark-blue">{alias}</strong>
            </>
          ) : null}
          !
        </p>
        <p className="text-dark-blue/75 text-sm font-medium mt-1">
          Ready to build your homestead?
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
                onClick={() => setQuantity(Math.max(1, quantity - 1))}
                disabled={quantity <= 1 || isProcessing}
                className="w-12 h-12 text-xl font-bold rounded-md flex items-center justify-center text-dark-blue bg-[#FCF9F2] border border-[#D6C7B2] shadow-xs hover:bg-[#EFE6D5] active:bg-[#E5D7BF] active:scale-95 transition-all cursor-pointer disabled:opacity-40 disabled:cursor-not-allowed disabled:active:scale-100 select-none touch-manipulation"
              >
                -
              </button>
              <input
                type="number"
                aria-label="Quantity"
                min="1"
                max="100"
                value={quantity || ""}
                onChange={(e) => {
                  const val = parseInt(e.target.value, 10);
                  if (isNaN(val)) {
                    setQuantity(0); // allow empty state briefly while typing
                  } else {
                    setQuantity(Math.min(100, Math.max(1, val)));
                  }
                }}
                onBlur={(e) => {
                  const val = parseInt(e.target.value, 10);
                  if (isNaN(val) || val < 1) setQuantity(1);
                }}
                disabled={isProcessing}
                className="w-14 h-12 font-mono tabular-nums text-xl font-bold text-center text-dark-blue bg-transparent border-none focus:outline-none focus:ring-2 focus:ring-dark-blue/20 rounded-md px-1 appearance-none [&::-webkit-inner-spin-button]:appearance-none [&::-webkit-outer-spin-button]:appearance-none m-0"
              />
              <button
                type="button"
                aria-label="Increase quantity"
                onClick={() => setQuantity(Math.min(100, quantity + 1))}
                disabled={quantity >= 100 || isProcessing}
                className="w-12 h-12 text-xl font-bold rounded-md flex items-center justify-center text-dark-blue bg-[#FCF9F2] border border-[#D6C7B2] shadow-xs hover:bg-[#EFE6D5] active:bg-[#E5D7BF] active:scale-95 transition-all cursor-pointer disabled:opacity-40 disabled:cursor-not-allowed disabled:active:scale-100 select-none touch-manipulation"
              >
                +
              </button>
            </div>
          </div>

          <div className="border-t border-dashed border-[#D6C7B2] my-4" />

          <div className="text-dark-blue/90 font-semibold text-base sm:text-lg flex items-center justify-between gap-2">
            <span>
              {quantity}x Homestead {visitLabel}
            </span>
            <span className="tabular-nums">${total.toFixed(2)}</span>
          </div>

          <div className="mt-3 flex items-center justify-center gap-2 rounded-full bg-[#2B5434]/10 border border-[#2B5434]/20 px-3 py-1.5 text-xs sm:text-sm font-medium text-[#2B5434]">
            <Home className="w-4 h-4 shrink-0" aria-hidden="true" />
            <span>
              +{quantity || 0} Homestead {visitLabel} added to your plot
            </span>
          </div>

          <div className="border-t border-dashed border-[#D6C7B2] my-4" />

          <div className="text-dark-blue font-bold text-xl flex items-center justify-between gap-2">
            <span>Total</span>
            <span className="tabular-nums">${total.toFixed(2)}</span>
          </div>
        </div>

        {isProcessing ? (
          <div className="flex flex-col items-center gap-3">
            <div
              role="status"
              aria-live="polite"
              className="w-full bg-dark-blue text-[#FDFBF7] border-2 border-[#2B5434] rounded-lg p-5 shadow-md text-center space-y-2"
            >
              <div className="flex items-center justify-center gap-2 text-xs uppercase tracking-widest font-semibold text-[#FDFBF7]/80">
                <span className="relative flex h-3 w-3" aria-hidden="true">
                  <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-[#4ADE80] opacity-75" />
                  <span className="relative inline-flex rounded-full h-3 w-3 bg-[#4ADE80]" />
                </span>
                <SquareMark className="w-4 h-4 shrink-0" />
                <span>Awaiting Square Terminal</span>
              </div>
              <p className="text-base sm:text-lg font-medium leading-snug">
                Check the Square Terminal to complete your{" "}
                <span className="font-bold tabular-nums">
                  ${total.toFixed(2)}
                </span>{" "}
                payment
              </p>
            </div>
            <button
              type="button"
              onClick={onCancelPayment ?? onCancel}
              className="inline-flex items-center justify-center py-2.5 px-4 rounded-md text-sm font-semibold text-red/90 hover:text-red hover:bg-red/10 active:bg-red/15 transition-colors cursor-pointer touch-manipulation"
            >
              Cancel Terminal Request
            </button>
          </div>
        ) : (
          <div className="flex flex-col items-center gap-3">
            <button
              type="button"
              onClick={() => onSimulatePayment(quantity)}
              disabled={isProcessing || quantity < 1}
              className="w-full py-4 px-5 rounded-lg bg-[#2B5434] hover:bg-[#224329] active:scale-[0.99] text-[#FDFBF7] font-bold text-lg sm:text-xl uppercase tracking-wide shadow-md shadow-[#2B5434]/25 transition-all flex items-center justify-center gap-2.5 cursor-pointer disabled:opacity-50 disabled:cursor-not-allowed disabled:active:scale-100 touch-manipulation"
            >
              <CreditCard
                className="w-5 h-5 shrink-0"
                strokeWidth={2.25}
                aria-hidden="true"
              />
              <span className="tabular-nums">
                PAY ${total.toFixed(2)} WITH SQUARE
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
