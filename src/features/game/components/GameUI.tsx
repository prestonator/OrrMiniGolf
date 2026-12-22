import { useState, useRef, useEffect, useCallback } from "react";
import { useNavigate } from "react-router-dom";
import { useKioskStore, type UserSession } from "../../../store/useKioskStore";
import { DeedCertificate } from "./DeedCertificate";
import { toJpeg } from "html-to-image";
import { jsPDF } from "jspdf";
import { supabase } from "../../../utils/supabase";

const getItemNameForTier = (tier: number) => {
  const items: Record<number, string> = {
    1: "Base Land",
    2: "Wild Grass",
    3: "Settler's Tent",
    4: "Bonfire",
    5: "Outhouse",
    6: "Shovel",
    7: "Cleared Land",
    8: "Water Well & Barrels",
    9: "Tilled Soil",
    10: "Watering Equipment",
    11: "Lumber & Crates",
    12: "Chicken Coop",
    13: "Lantern",
    14: "Crop Seedlings",
    15: "Perimeter Fence & Gates",
    16: "Well Bucket",
    17: "Chickens",
    18: "Wheelbarrow & Growing Crops",
    19: "Windmill",
    20: "Hay Storage & Wooden Platforms",
    21: "Horse, Wagon, Hitching Posts & Troughs",
    22: "Completed Residence & Mature Crops",
    23: "Storm Shelter",
    24: "Clothesline",
    25: "Big Red Barn",
    26: "Pitchforks",
  };
  return items[tier] || "Mystery Item";
};

interface GameUIProps {
  currentStage: number;
  totalStages: number;
  session: UserSession | null;
}

export function GameUI({ currentStage, totalStages, session }: GameUIProps) {
  const navigate = useNavigate();
  const clearSession = useKioskStore((state) => state.clearSession);

  // Email state
  const [resolvedEmail, setResolvedEmail] = useState<string>(
    session?.email || "",
  );
  const [email, setEmail] = useState<string>(session?.email || "");
  const [isSending, setIsSending] = useState(false);
  const [sendSuccess, setSendSuccess] = useState(false);
  const [sentToEmail, setSentToEmail] = useState<string | null>(null);
  const [sendError, setSendError] = useState<string | null>(null);
  const [showEmailPrompt, setShowEmailPrompt] = useState(false);
  const [showDeed, setShowDeed] = useState(false);
  const deedRef = useRef<HTMLDivElement>(null);
  const hasAutoSentRef = useRef(false);

  useEffect(() => {
    if (session?.email) {
      setResolvedEmail(session.email);
      setEmail((prev) => prev || session.email || "");
      return;
    }

    if (!session?.pioneerId) return;

    let cancelled = false;
    supabase
      .from("profiles")
      .select("email")
      .eq("id", session.pioneerId)
      .maybeSingle()
      .then(({ data }) => {
        if (cancelled) return;
        const dbEmail = data?.email?.trim();
        if (dbEmail) {
          setResolvedEmail(dbEmail);
          setEmail((prev) => prev || dbEmail);
        }
      });

    return () => {
      cancelled = true;
    };
  }, [session?.email, session?.pioneerId]);

  useEffect(() => {
    if (currentStage >= totalStages) {
      const timer = setTimeout(() => setShowDeed(true), 7000);
      return () => clearTimeout(timer);
    } else {
      setShowDeed(false);
    }
  }, [currentStage, totalStages]);

  const handleLogout = () => {
    clearSession();
    navigate("/");
  };

  const sendDeedToEmail = useCallback(
    async (targetEmail: string) => {
      const trimmedTarget = targetEmail.trim();
      if (!trimmedTarget || !deedRef.current) return;

      setSendError(null);
      setIsSending(true);
      try {
        // 1. Capture the DOM node using html-to-image which handles modern CSS (like oklch) better
        const width = deedRef.current.offsetWidth;
        const height = deedRef.current.offsetHeight;
        const imgData = await toJpeg(deedRef.current, {
          quality: 0.8,
          pixelRatio: 1,
        });

        // 2. Create PDF
        const pdf = new jsPDF({
          orientation: "landscape",
          unit: "px",
          format: [width, height],
        });
        pdf.addImage(imgData, "JPEG", 0, 0, width, height);
        const pdfBase64 = pdf.output("datauristring").split(",")[1];

        // 3. Send to Edge Function using Supabase client
        const { error } = await supabase.functions.invoke("send-deed", {
          body: {
            email: trimmedTarget,
            pdfBase64,
            name: session?.alias || "Pioneer",
          },
        });

        if (error) throw error;
        setSendSuccess(true);
        setSentToEmail(trimmedTarget);
        setShowEmailPrompt(false);
      } catch (e: unknown) {
        const errorMessage =
          e instanceof Error
            ? e.message
            : typeof e === "object" && e !== null && "message" in e
            ? String((e as { message: unknown }).message)
            : JSON.stringify(e);
        setSendError(errorMessage || "Failed to send certificate.");
      } finally {
        setIsSending(false);
      }
    },
    [session?.alias],
  );

  useEffect(() => {
    if (
      currentStage < totalStages ||
      !showDeed ||
      !resolvedEmail ||
      hasAutoSentRef.current
    ) {
      return;
    }

    let cancelled = false;
    let settleTimer: ReturnType<typeof setTimeout> | null = null;

    const triggerAutoSend = async () => {
      try {
        if (typeof document !== "undefined" && document.fonts?.ready) {
          await document.fonts.ready;
        }
      } catch {
        // Ignore font loading check failures
      }

      if (cancelled || !deedRef.current) return;

      const images = Array.from(deedRef.current.querySelectorAll("img"));
      await Promise.all(
        images.map((img) => {
          if (img.complete) return Promise.resolve();
          return new Promise<void>((resolve) => {
            const onDone = () => {
              img.removeEventListener("load", onDone);
              img.removeEventListener("error", onDone);
              resolve();
            };
            img.addEventListener("load", onDone);
            img.addEventListener("error", onDone);
          });
        }),
      );

      if (cancelled) return;

      settleTimer = setTimeout(() => {
        if (cancelled || hasAutoSentRef.current || !deedRef.current) return;
        hasAutoSentRef.current = true;
        void sendDeedToEmail(resolvedEmail);
      }, 700);
    };

    void triggerAutoSend();

    return () => {
      cancelled = true;
      if (settleTimer) clearTimeout(settleTimer);
    };
  }, [currentStage, totalStages, showDeed, resolvedEmail, sendDeedToEmail]);

  return (
    <>
      {/* 1. Welcome Banner (Top Header) */}
      <div className="absolute top-4 sm:top-6 left-1/2 -translate-x-1/2 z-20 flex flex-col items-center gap-2 max-w-xl w-[95vw] sm:w-auto pointer-events-auto">
        <div className="bg-cream border border-dark-blue/60 p-[3px] shadow-2xl rounded-sm w-full">
          <div className="border border-dark-blue/60 p-3 sm:p-4 bg-cream text-center flex flex-col sm:flex-row items-center justify-between gap-4">
            <div className="text-center sm:text-left">
              <h1 className="text-lg sm:text-xl font-bold text-dark-blue font-serif uppercase tracking-wide">
                Welcome to your Stage {currentStage} Homestead,{" "}
                {session?.alias || "Pioneer"}
              </h1>
              <p className="text-xs sm:text-sm font-semibold text-dark-blue/80">
                Stage {currentStage} / {totalStages}
              </p>
            </div>
            <button
              onClick={handleLogout}
              className="px-4 py-2 text-xs sm:text-sm bg-dark-blue hover:bg-dark-blue/90 text-cream font-bold rounded border border-dark-blue transition-colors shadow uppercase tracking-wide shrink-0"
            >
              Done (Log Out)
            </button>
          </div>
        </div>
      </div>

      {/* 2 & 3. Bottom Unlock Banner & Next Milestone Tease */}
      {currentStage < totalStages && (
        <div className="absolute bottom-6 sm:bottom-10 left-1/2 -translate-x-1/2 z-20 flex flex-col items-center gap-2 pointer-events-auto text-center px-4 w-full max-w-md">
          {currentStage > 0 && (
            <div className="bg-[#99182a] border-2 border-[#e69e45] text-[#f2e3da] px-6 py-3 rounded-xl shadow-2xl animate-in zoom-in-95 duration-300 w-full">
              <p className="font-rye text-xl sm:text-2xl uppercase tracking-wider text-center">
                Tier {currentStage} Achieved! +1{" "}
                {getItemNameForTier(currentStage)}
              </p>
            </div>
          )}
          <div className="bg-[#132c3f]/90 backdrop-blur-sm px-4 py-1.5 rounded-full border border-white/20 text-amber-200 text-xs sm:text-sm font-medium tracking-wide shadow-md">
            Reach Tier {currentStage + 1} to unlock the{" "}
            {getItemNameForTier(currentStage + 1)}!
          </div>
        </div>
      )}

      {/* Final Tier Reward Sequence */}
      {currentStage >= totalStages && showDeed && (
        <div className="absolute inset-0 z-30 flex flex-col items-center justify-center pointer-events-none p-4 bg-black/60 backdrop-blur-sm overflow-y-auto pt-24 sm:pt-4">
          <div className="pointer-events-auto flex flex-col items-center w-full max-w-5xl animate-[pop-up_0.6s_cubic-bezier(0.16,1,0.3,1)_forwards]">
            {/* The Deed */}
            <div className="w-full flex justify-center transform scale-90 sm:scale-100 origin-top">
              <DeedCertificate
                ref={deedRef}
                name={session?.alias || "Pioneer"}
              />
            </div>

            {/* Actions below the deed */}
            <div className="mt-8 bg-white/95 p-6 rounded-xl shadow-2xl w-full max-w-md text-center border-4 border-[#8b5a2b]">
              {showEmailPrompt ? (
                <div className="flex flex-col gap-3">
                  <h3 className="text-lg font-bold text-gray-800">
                    Send to Email
                  </h3>
                  <input
                    type="email"
                    placeholder="Enter your email address"
                    value={email}
                    onChange={(e) => {
                      setEmail(e.target.value);
                      setSendError(null);
                    }}
                    className="w-full p-3 border-2 border-gray-300 rounded text-black focus:border-[#8b5a2b] focus:outline-none"
                    disabled={isSending}
                  />
                  {sendError && (
                    <p className="text-sm text-red-700 bg-red-50 border border-red-200 rounded p-2 font-medium">
                      {sendError}
                    </p>
                  )}
                  <div className="flex gap-2">
                    <button
                      type="button"
                      onClick={() => {
                        setShowEmailPrompt(false);
                        setSendError(null);
                      }}
                      className="w-1/3 bg-gray-200 hover:bg-gray-300 text-gray-800 font-bold py-3 rounded transition-colors"
                      disabled={isSending}
                    >
                      Cancel
                    </button>
                    <button
                      type="button"
                      onClick={() => void sendDeedToEmail(email)}
                      className="w-2/3 bg-[#8b5a2b] hover:bg-[#6b441f] text-white font-bold py-3 rounded transition-colors disabled:opacity-50"
                      disabled={isSending || !email.includes("@")}
                    >
                      {isSending ? "Generating PDF..." : "Send Email"}
                    </button>
                  </div>
                </div>
              ) : isSending ? (
                <div className="space-y-3 py-2" role="status" aria-live="polite">
                  <h2 className="text-2xl font-bold text-gray-800 font-serif">
                    Congratulations!
                  </h2>
                  <p className="text-gray-700 font-medium animate-pulse">
                    Automatically sending your official Certificate of Homestead
                    to <strong>{resolvedEmail || email}</strong>...
                  </p>
                </div>
              ) : sendSuccess ? (
                <div className="space-y-4">
                  <h2 className="text-2xl font-bold text-gray-800 font-serif">
                    Congratulations!
                  </h2>
                  <div className="text-green-800 font-medium p-4 bg-green-50 border border-green-200 rounded">
                    <p className="text-sm">
                      Your official Certificate of Homestead has been sent to{" "}
                      <strong>{sentToEmail || resolvedEmail || email}</strong>.
                    </p>
                  </div>
                  <button
                    type="button"
                    onClick={handleLogout}
                    className="w-full bg-[#8b5a2b] hover:bg-[#6b441f] text-white font-bold py-3 rounded transition-colors uppercase tracking-widest"
                  >
                    Done (Log Out)
                  </button>
                  <button
                    type="button"
                    onClick={() => {
                      setSendError(null);
                      setShowEmailPrompt(true);
                    }}
                    className="w-full text-gray-500 hover:text-gray-800 underline text-sm"
                  >
                    Send a copy to a different email
                  </button>
                </div>
              ) : sendError !== null ? (
                <div className="space-y-3">
                  <h2 className="text-2xl font-bold text-gray-800 font-serif">
                    Congratulations!
                  </h2>
                  <div className="text-red-800 text-sm font-medium p-3 bg-red-50 border border-red-200 rounded">
                    Could not automatically deliver your certificate:{" "}
                    {sendError}
                  </div>
                  <button
                    type="button"
                    onClick={() => void sendDeedToEmail(resolvedEmail || email)}
                    className="w-full bg-[#8b5a2b] hover:bg-[#6b441f] text-white font-bold py-3 rounded transition-colors uppercase tracking-widest"
                  >
                    Retry Sending
                  </button>
                  <button
                    type="button"
                    onClick={() => {
                      setSendError(null);
                      setShowEmailPrompt(true);
                    }}
                    className="w-full bg-gray-200 hover:bg-gray-300 text-gray-800 font-bold py-2.5 rounded transition-colors text-sm"
                  >
                    Use a different email
                  </button>
                  <button
                    type="button"
                    onClick={handleLogout}
                    className="w-full text-gray-500 hover:text-gray-800 underline text-sm"
                  >
                    Done (Log Out)
                  </button>
                </div>
              ) : (
                <>
                  <h2 className="text-2xl font-bold text-gray-800 mb-2 font-serif">
                    Congratulations!
                  </h2>
                  <p className="text-gray-600 mb-6">
                    You have proven up your 160-acre plot! Claim your official
                    Certificate of Homestead.
                  </p>
                  <button
                    type="button"
                    onClick={() => setShowEmailPrompt(true)}
                    className="w-full bg-[#8b5a2b] hover:bg-[#6b441f] text-white font-bold py-3 rounded transition-colors uppercase tracking-widest"
                  >
                    Email My Deed
                  </button>
                  <button
                    type="button"
                    onClick={handleLogout}
                    className="w-full mt-3 text-gray-500 hover:text-gray-800 underline text-sm"
                  >
                    No thanks, just log out
                  </button>
                </>
              )}
            </div>
          </div>
        </div>
      )}
    </>
  );
}
