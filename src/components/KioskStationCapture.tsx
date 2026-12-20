import { useEffect, useState } from "react";
import { useLocation } from "react-router-dom";

const STATION_STORAGE_KEY = "kiosk_station_code";
const DEFAULT_STATION_CODE = "KIOSK-1";

function captureStationFromSearch(search: string): string {
  if (typeof window === "undefined") {
    return DEFAULT_STATION_CODE;
  }

  try {
    const param = new URLSearchParams(search)
      .get("station")
      ?.trim()
      .toUpperCase();
    if (param) {
      try {
        window.localStorage.setItem(STATION_STORAGE_KEY, param);
      } catch {
        // Ignore storage write failures (e.g. restricted kiosk contexts).
      }
      window.dispatchEvent(
        new CustomEvent("kiosk-station-change", { detail: param }),
      );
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

export function KioskStationCapture() {
  const location = useLocation();
  const [stationCode, setStationCode] = useState<string>(() =>
    captureStationFromSearch(location.search),
  );

  useEffect(() => {
    const captured = captureStationFromSearch(location.search);
    setStationCode(captured);
  }, [location.search]);

  useEffect(() => {
    const handleStorage = (event: StorageEvent) => {
      if (event.key && event.key !== STATION_STORAGE_KEY) {
        return;
      }
      setStationCode(captureStationFromSearch(""));
    };

    const handleCustom = (event: Event) => {
      const custom = event as CustomEvent<string>;
      if (typeof custom.detail === "string" && custom.detail.trim()) {
        setStationCode(custom.detail.trim().toUpperCase());
      }
    };

    window.addEventListener("storage", handleStorage);
    window.addEventListener("kiosk-station-change", handleCustom);
    return () => {
      window.removeEventListener("storage", handleStorage);
      window.removeEventListener("kiosk-station-change", handleCustom);
    };
  }, []);

  if (location.pathname.startsWith("/admin")) {
    return null;
  }

  return (
    <div
      aria-label={`Active station ${stationCode}`}
      className="fixed bottom-2 right-3 z-40 pointer-events-none select-none rounded bg-dark-blue/65 px-2 py-0.5 font-mono text-[11px] font-medium text-cream/85 backdrop-blur-[2px]"
    >
      Station: {stationCode}
    </div>
  );
}
