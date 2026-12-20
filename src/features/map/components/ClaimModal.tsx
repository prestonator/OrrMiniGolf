import { Home } from "lucide-react";
import { Modal } from "../../../components/ui/Modal";
import { Button } from "../../../components/ui/Button";
import { Spinner } from "../../../components/ui/Spinner";

interface ClaimModalProps {
  activePlot: number | null;
  isProcessing: boolean;
  errorMsg: string;
  userTier?: number;
  onCancel: () => void;
  onConfirm: () => void;
}

export function ClaimModal({
  activePlot,
  isProcessing,
  errorMsg,
  userTier,
  onCancel,
  onConfirm,
}: ClaimModalProps) {
  if (activePlot === null) return null;

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/60 backdrop-blur-md transition-opacity animate-in fade-in duration-200 p-4">
      <div className="w-full max-w-md transform animate-in zoom-in-95 duration-200">
        <Modal innerClassName="text-center">
          {isProcessing && (
            <div className="absolute inset-0 z-50 flex items-center justify-center bg-white/60 backdrop-blur-sm">
              <Spinner size="lg" />
            </div>
          )}
          <h2 className="text-2xl font-bold text-dark-blue mb-3 font-serif uppercase tracking-wider">
            Confirm Claim
          </h2>
          <p className="text-dark-blue/90 mb-5 font-medium text-base">
            You are about to claim{" "}
            <strong className="font-bold text-red font-serif">
              Plot #{activePlot}
            </strong>
            . <br />
            Confirm your claim to stake your homestead on this plot.
          </p>

          {typeof userTier === "number" && userTier > 0 && (
            <div className="mb-6 flex items-center justify-center gap-2 rounded-full bg-[#2B5434]/10 border border-[#2B5434]/20 px-4 py-2 text-sm font-semibold text-[#2B5434]">
              <Home className="w-4 h-4 shrink-0" aria-hidden="true" />
              <span>
                {userTier} Homestead {userTier === 1 ? "Visit" : "Visits"}{" "}
                credited
              </span>
            </div>
          )}

          {errorMsg && (
            <div className="mb-4 p-3 bg-red/10 text-red text-sm rounded font-bold border border-red/30">
              {errorMsg}
            </div>
          )}

          <div className="flex gap-3 justify-center">
            <Button
              variant="outline"
              onClick={onCancel}
              disabled={isProcessing}
              className="flex-1"
            >
              Cancel
            </Button>
            <Button
              variant="primary"
              onClick={onConfirm}
              disabled={isProcessing}
              className="flex-[2]"
            >
              Claim Plot #{activePlot}
            </Button>
          </div>
        </Modal>
      </div>
    </div>
  );
}
