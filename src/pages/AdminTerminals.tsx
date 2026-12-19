import { useCallback, useEffect, useRef, useState } from 'react'
import { Link } from 'react-router-dom'
import {
  ArrowLeft,
  Check,
  CheckCircle2,
  CircleAlert,
  Clock,
  KeyRound,
  Loader2,
  MonitorSmartphone,
  RefreshCw,
  ShieldCheck,
  Terminal,
  WifiOff,
  XCircle,
} from 'lucide-react'
import type {
  KioskStation,
  PairDeviceResponse,
  SquareEnvironmentMode,
  StationsResponse,
} from '../types/square'

interface SandboxTestDevice {
  id: string
  label: string
  description: string
  accent: 'success' | 'cancel' | 'timeout' | 'offline'
}

interface ActivePairingCode {
  code: string
  deviceCodeId?: string
  createdAt: string
}

interface StationFeedback {
  type: 'success' | 'error'
  message: string
}

const SANDBOX_TEST_DEVICES: readonly SandboxTestDevice[] = [
  {
    id: '9fa747a2-25ff-48ee-b078-04381f7c828f',
    label: 'Success ($25 max)',
    description: 'Approves card payments up to $25.00',
    accent: 'success',
  },
  {
    id: '841100b9-ee60-4537-9bcf-e30b2ba5e215',
    label: 'Buyer Canceled',
    description: 'Simulates a guest canceling on terminal',
    accent: 'cancel',
  },
  {
    id: '0a956d49-619a-4530-8e5e-8eac603ffc5e',
    label: 'Timeout',
    description: 'Simulates terminal checkout timeout',
    accent: 'timeout',
  },
  {
    id: 'da40d603-c2ea-4a65-8cfd-f42e36dab0c7',
    label: 'Offline Pending',
    description: 'Simulates an unreachable terminal',
    accent: 'offline',
  },
] as const

const POLL_INTERVAL_MS = 3000

function normalizeStatus(status: string | null | undefined): string {
  return (status ?? 'UNPAIRED').trim().toUpperCase()
}

function formatPairedAt(value: string | null): string {
  if (!value) return 'Never'
  const date = new Date(value)
  if (Number.isNaN(date.getTime())) return value
  return new Intl.DateTimeFormat(undefined, {
    dateStyle: 'medium',
    timeStyle: 'short',
  }).format(date)
}

function getErrorMessage(data: unknown, fallback: string): string {
  if (data && typeof data === 'object') {
    const record = data as Record<string, unknown>
    if (typeof record.error === 'string' && record.error.trim()) {
      return record.error
    }
    if (typeof record.message === 'string' && record.message.trim()) {
      return record.message
    }
  }
  return fallback
}

function StatusBadge({ status }: { status: string }) {
  const normalized = normalizeStatus(status)

  if (normalized === 'PAIRED') {
    return (
      <span className="inline-flex items-center gap-1.5 rounded-full border border-[#2B5434]/30 bg-[#2B5434]/12 px-2.5 py-1 text-xs font-bold tracking-wider text-[#2B5434] uppercase">
        <CheckCircle2 className="h-3.5 w-3.5" aria-hidden="true" />
        PAIRED
      </span>
    )
  }

  if (normalized === 'SANDBOX') {
    return (
      <span className="inline-flex items-center gap-1.5 rounded-full border border-light-blue/35 bg-light-blue/12 px-2.5 py-1 text-xs font-bold tracking-wider text-dark-blue uppercase">
        <Terminal className="h-3.5 w-3.5 text-light-blue" aria-hidden="true" />
        SANDBOX
      </span>
    )
  }

  if (normalized === 'PENDING') {
    return (
      <span className="inline-flex items-center gap-1.5 rounded-full border border-amber-700/30 bg-amber-100 px-2.5 py-1 text-xs font-bold tracking-wider text-amber-900 uppercase">
        <span className="relative flex h-2 w-2" aria-hidden="true">
          <span className="absolute inline-flex h-full w-full animate-ping rounded-full bg-amber-600 opacity-75" />
          <span className="relative inline-flex h-2 w-2 rounded-full bg-amber-700" />
        </span>
        PENDING
      </span>
    )
  }

  return (
    <span className="inline-flex items-center gap-1.5 rounded-full border border-dark-blue/25 bg-dark-blue/8 px-2.5 py-1 text-xs font-bold tracking-wider text-dark-blue/75 uppercase">
      <XCircle className="h-3.5 w-3.5" aria-hidden="true" />
      {normalized || 'UNPAIRED'}
    </span>
  )
}

function DeviceAccentIcon({ accent, selected }: { accent: SandboxTestDevice['accent']; selected: boolean }) {
  const baseClass = selected ? 'h-4 w-4 text-cream' : 'h-4 w-4'
  switch (accent) {
    case 'success':
      return <CheckCircle2 className={selected ? baseClass : `${baseClass} text-[#2B5434]`} aria-hidden="true" />
    case 'cancel':
      return <XCircle className={selected ? baseClass : `${baseClass} text-red`} aria-hidden="true" />
    case 'timeout':
      return <Clock className={selected ? baseClass : `${baseClass} text-amber-700`} aria-hidden="true" />
    case 'offline':
      return <WifiOff className={selected ? baseClass : `${baseClass} text-dark-blue/70`} aria-hidden="true" />
  }
}

export default function AdminTerminals() {
  const [environment, setEnvironment] = useState<SquareEnvironmentMode | null>(null)
  const [stations, setStations] = useState<KioskStation[]>([])
  const [isLoading, setIsLoading] = useState(true)
  const [isRefreshing, setIsRefreshing] = useState(false)
  const [fetchError, setFetchError] = useState<string | null>(null)
  const [lastUpdated, setLastUpdated] = useState<Date | null>(null)
  const [updatingStations, setUpdatingStations] = useState<Record<string, boolean>>({})
  const [stationFeedback, setStationFeedback] = useState<Record<string, StationFeedback>>({})
  const [pairingCodes, setPairingCodes] = useState<Record<string, ActivePairingCode>>({})

  const mountedRef = useRef(true)
  const fetchInFlightRef = useRef(false)
  const hasLoadedRef = useRef(false)
  const pairingCodesRef = useRef<Record<string, ActivePairingCode>>({})

  useEffect(() => {
    mountedRef.current = true
    return () => {
      mountedRef.current = false
    }
  }, [])

  useEffect(() => {
    pairingCodesRef.current = pairingCodes
  }, [pairingCodes])

  const fetchStations = useCallback(async (mode: 'initial' | 'manual' | 'poll') => {
    if (fetchInFlightRef.current) return
    fetchInFlightRef.current = true

    if (mode === 'initial') {
      setIsLoading(true)
    } else if (mode === 'manual') {
      setIsRefreshing(true)
    }

    try {
      const response = await fetch('/api/square/stations', {
        method: 'GET',
        headers: { Accept: 'application/json' },
      })

      let payload: unknown = null
      try {
        payload = await response.json()
      } catch {
        payload = null
      }

      if (!response.ok) {
        throw new Error(getErrorMessage(payload, `Failed to load stations (HTTP ${response.status})`))
      }

      const data = payload as StationsResponse
      if (!data || !Array.isArray(data.stations)) {
        throw new Error('Unexpected response format from /api/square/stations.')
      }

      if (!mountedRef.current) return

      hasLoadedRef.current = true
      setEnvironment(data.environment === 'production' ? 'production' : 'sandbox')
      setStations(data.stations)
      setFetchError(null)
      setLastUpdated(new Date())

      // Clear any active pairing codes for stations that have finished pairing.
      const currentCodes = pairingCodesRef.current
      const newlyPaired: string[] = []
      for (const station of data.stations) {
        if (currentCodes[station.station_code] && normalizeStatus(station.pairing_status) === 'PAIRED') {
          newlyPaired.push(station.station_code)
        }
      }

      if (newlyPaired.length > 0) {
        const nextCodes: Record<string, ActivePairingCode> = { ...currentCodes }
        for (const code of newlyPaired) {
          delete nextCodes[code]
        }
        pairingCodesRef.current = nextCodes
        setPairingCodes(nextCodes)
        setStationFeedback((feedbackPrev) => {
          const feedbackNext = { ...feedbackPrev }
          for (const code of newlyPaired) {
            feedbackNext[code] = {
              type: 'success',
              message: 'Square Terminal paired successfully.',
            }
          }
          return feedbackNext
        })
      }
    } catch (error) {
      if (!mountedRef.current) return
      const message = error instanceof Error ? error.message : 'Unable to reach /api/square/stations.'
      // Preserve existing station data during background polls or refreshes.
      if (mode !== 'poll' || !hasLoadedRef.current) {
        setFetchError(message)
      }
    } finally {
      fetchInFlightRef.current = false
      if (mountedRef.current) {
        setIsLoading(false)
        setIsRefreshing(false)
      }
    }
  }, [])

  useEffect(() => {
    void fetchStations('initial')
  }, [fetchStations])

  const hasPendingStation = stations.some((s) => normalizeStatus(s.pairing_status) === 'PENDING')
  const hasActivePairingCode = Object.keys(pairingCodes).length > 0
  const shouldAutoPoll = hasPendingStation || hasActivePairingCode

  useEffect(() => {
    if (!shouldAutoPoll) return

    const timer = window.setInterval(() => {
      void fetchStations('poll')
    }, POLL_INTERVAL_MS)

    return () => {
      window.clearInterval(timer)
    }
  }, [shouldAutoPoll, fetchStations])

  const handleSandboxSelect = async (station: KioskStation, device: SandboxTestDevice) => {
    const code = station.station_code
    setUpdatingStations((prev) => ({ ...prev, [code]: true }))
    setStationFeedback((prev) => {
      const next = { ...prev }
      delete next[code]
      return next
    })

    try {
      const response = await fetch('/api/square/pair-device', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          Accept: 'application/json',
        },
        body: JSON.stringify({
          stationCode: code,
          sandboxDeviceId: device.id,
        }),
      })

      let payload: unknown = null
      try {
        payload = await response.json()
      } catch {
        payload = null
      }

      if (!response.ok) {
        throw new Error(getErrorMessage(payload, `Failed to assign sandbox device (HTTP ${response.status})`))
      }

      const data = payload as PairDeviceResponse
      if (!mountedRef.current) return

      setEnvironment(data.environment === 'production' ? 'production' : 'sandbox')
      setStations((prev) =>
        prev.map((item) => (item.station_code === code ? data.station : item)),
      )
      setStationFeedback((prev) => ({
        ...prev,
        [code]: {
          type: 'success',
          message: `Assigned sandbox device: ${device.label}`,
        },
      }))
      setLastUpdated(new Date())
    } catch (error) {
      if (!mountedRef.current) return
      const message = error instanceof Error ? error.message : 'Unable to assign sandbox device.'
      setStationFeedback((prev) => ({
        ...prev,
        [code]: {
          type: 'error',
          message,
        },
      }))
    } finally {
      if (mountedRef.current) {
        setUpdatingStations((prev) => ({ ...prev, [code]: false }))
      }
    }
  }

  const handleGeneratePairingCode = async (station: KioskStation) => {
    const code = station.station_code
    setUpdatingStations((prev) => ({ ...prev, [code]: true }))
    setStationFeedback((prev) => {
      const next = { ...prev }
      delete next[code]
      return next
    })

    try {
      const response = await fetch('/api/square/pair-device', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          Accept: 'application/json',
        },
        body: JSON.stringify({ stationCode: code }),
      })

      let payload: unknown = null
      try {
        payload = await response.json()
      } catch {
        payload = null
      }

      if (!response.ok) {
        throw new Error(getErrorMessage(payload, `Failed to generate pairing code (HTTP ${response.status})`))
      }

      const data = payload as PairDeviceResponse
      if (!mountedRef.current) return

      setEnvironment(data.environment === 'production' ? 'production' : 'sandbox')
      setStations((prev) =>
        prev.map((item) => (item.station_code === code ? data.station : item)),
      )

      if (data.code) {
        const nextEntry: ActivePairingCode = {
          code: data.code,
          deviceCodeId: data.deviceCodeId,
          createdAt: new Date().toISOString(),
        }
        pairingCodesRef.current = { ...pairingCodesRef.current, [code]: nextEntry }
        setPairingCodes((prev) => ({ ...prev, [code]: nextEntry }))
        setStationFeedback((prev) => ({
          ...prev,
          [code]: {
            type: 'success',
            message: 'Pairing code generated. Waiting for terminal sign-in…',
          },
        }))
      } else {
        setStationFeedback((prev) => ({
          ...prev,
          [code]: {
            type: 'success',
            message: 'Pairing request sent to Square.',
          },
        }))
      }

      setLastUpdated(new Date())
    } catch (error) {
      if (!mountedRef.current) return
      const message = error instanceof Error ? error.message : 'Unable to generate pairing code.'
      setStationFeedback((prev) => ({
        ...prev,
        [code]: {
          type: 'error',
          message,
        },
      }))
    } finally {
      if (mountedRef.current) {
        setUpdatingStations((prev) => ({ ...prev, [code]: false }))
      }
    }
  }

  return (
    <div className="min-h-screen bg-cream text-dark-blue font-sans">
      <div className="mx-auto max-w-5xl px-4 py-8 sm:px-6 sm:py-10">
        {/* Top Bar / Header */}
        <header className="mb-8 rounded-md bg-[#FCF9F2] p-1 shadow-lg border border-[#D6C7B2]">
          <div className="rounded-sm border border-dark-blue/20 p-5 sm:p-6">
            <div className="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
              <div>
                <Link
                  to="/"
                  className="mb-3 inline-flex items-center gap-1.5 text-sm font-semibold text-dark-blue/75 transition-colors hover:text-[#2B5434]"
                >
                  <ArrowLeft className="h-4 w-4" aria-hidden="true" />
                  Back to Kiosk Home
                </Link>
                <div className="flex flex-wrap items-center gap-3">
                  <div className="flex h-10 w-10 items-center justify-center rounded-md bg-[#2B5434] text-cream shadow-sm">
                    <MonitorSmartphone className="h-5 w-5" aria-hidden="true" />
                  </div>
                  <h1 className="font-serif text-2xl font-bold tracking-tight text-dark-blue sm:text-3xl">
                    Square Terminal Admin
                  </h1>
                  {environment && (
                    <span
                      className={
                        environment === 'production'
                          ? 'inline-flex items-center gap-1.5 rounded-full border border-red/35 bg-red px-3 py-1 text-xs font-bold tracking-widest text-cream uppercase shadow-xs'
                          : 'inline-flex items-center gap-1.5 rounded-full border border-amber-700/35 bg-amber-100 px-3 py-1 text-xs font-bold tracking-widest text-amber-900 uppercase'
                      }
                    >
                      <ShieldCheck className="h-3.5 w-3.5" aria-hidden="true" />
                      {environment === 'production' ? 'PRODUCTION' : 'SANDBOX'}
                    </span>
                  )}
                </div>
                <p className="mt-2 text-sm text-dark-blue/75">
                  Pair kiosk stations with Square Terminals or switch simulated sandbox test devices.
                </p>
              </div>

              <div className="flex flex-col items-start gap-2 sm:items-end">
                <button
                  type="button"
                  onClick={() => void fetchStations('manual')}
                  disabled={isLoading || isRefreshing}
                  className="inline-flex items-center justify-center gap-2 rounded-md border border-dark-blue/25 bg-cream px-4 py-2.5 text-sm font-bold text-dark-blue shadow-xs transition-colors hover:bg-dark-blue hover:text-cream disabled:cursor-not-allowed disabled:opacity-60"
                >
                  <RefreshCw
                    className={`h-4 w-4 ${isRefreshing ? 'animate-spin' : ''}`}
                    aria-hidden="true"
                  />
                  Refresh
                </button>
                <div className="flex items-center gap-2 text-xs text-dark-blue/65">
                  {shouldAutoPoll && (
                    <span className="inline-flex items-center gap-1.5 font-medium text-[#2B5434]">
                      <span className="relative flex h-2 w-2" aria-hidden="true">
                        <span className="absolute inline-flex h-full w-full animate-ping rounded-full bg-[#2B5434] opacity-75" />
                        <span className="relative inline-flex h-2 w-2 rounded-full bg-[#2B5434]" />
                      </span>
                      Auto-refreshing every 3s
                    </span>
                  )}
                  {lastUpdated && (
                    <span className="tabular-nums">
                      Updated {lastUpdated.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', second: '2-digit' })}
                    </span>
                  )}
                </div>
              </div>
            </div>
          </div>
        </header>

        {/* Inline error banner when stations are already loaded */}
        {fetchError && stations.length > 0 && (
          <div
            role="alert"
            className="mb-6 flex items-start justify-between gap-4 rounded-md border border-red/30 bg-red/10 px-4 py-3 text-sm text-red"
          >
            <div className="flex items-start gap-2.5">
              <CircleAlert className="mt-0.5 h-4 w-4 shrink-0" aria-hidden="true" />
              <span>{fetchError}</span>
            </div>
            <button
              type="button"
              onClick={() => void fetchStations('manual')}
              className="shrink-0 font-bold underline hover:opacity-80"
            >
              Retry
            </button>
          </div>
        )}

        {/* Loading State */}
        {isLoading && (
          <div className="rounded-md border border-[#D6C7B2] bg-[#FCF9F2] p-12 text-center shadow-md">
            <Loader2 className="mx-auto mb-3 h-8 w-8 animate-spin text-[#2B5434]" aria-hidden="true" />
            <p className="font-serif text-lg font-bold text-dark-blue">Loading kiosk stations…</p>
            <p className="mt-1 text-sm text-dark-blue/70">Fetching current Square Terminal assignments.</p>
          </div>
        )}

        {/* Initial Error State */}
        {!isLoading && fetchError && stations.length === 0 && (
          <div
            role="alert"
            className="rounded-md border border-red/35 bg-[#FCF9F2] p-8 text-center shadow-md sm:p-10"
          >
            <CircleAlert className="mx-auto mb-3 h-9 w-9 text-red" aria-hidden="true" />
            <h2 className="font-serif text-xl font-bold text-dark-blue">Could not load stations</h2>
            <p className="mx-auto mt-2 max-w-md text-sm text-dark-blue/80">{fetchError}</p>
            <button
              type="button"
              onClick={() => void fetchStations('initial')}
              className="mt-5 inline-flex items-center gap-2 rounded-md bg-[#2B5434] px-5 py-2.5 text-sm font-bold text-cream shadow-sm transition-colors hover:bg-[#23452A]"
            >
              <RefreshCw className="h-4 w-4" aria-hidden="true" />
              Try Again
            </button>
          </div>
        )}

        {/* Empty State */}
        {!isLoading && !fetchError && stations.length === 0 && (
          <div className="rounded-md border border-[#D6C7B2] bg-[#FCF9F2] p-10 text-center shadow-md">
            <Terminal className="mx-auto mb-3 h-9 w-9 text-dark-blue/45" aria-hidden="true" />
            <h2 className="font-serif text-xl font-bold text-dark-blue">No kiosk stations found</h2>
            <p className="mx-auto mt-2 max-w-md text-sm text-dark-blue/75">
              No stations are registered yet. Add a row to the kiosk stations table and click Refresh.
            </p>
            <button
              type="button"
              onClick={() => void fetchStations('manual')}
              className="mt-5 inline-flex items-center gap-2 rounded-md border border-dark-blue/25 bg-cream px-4 py-2 text-sm font-bold text-dark-blue transition-colors hover:bg-dark-blue hover:text-cream"
            >
              <RefreshCw className="h-4 w-4" aria-hidden="true" />
              Refresh
            </button>
          </div>
        )}

        {/* Station Cards */}
        {!isLoading && stations.length > 0 && (
          <div className="grid grid-cols-1 gap-6">
            {stations.map((station) => {
              const code = station.station_code
              const isUpdating = Boolean(updatingStations[code])
              const feedback = stationFeedback[code]
              const activeCode = pairingCodes[code]
              const statusNormalized = normalizeStatus(station.pairing_status)
              const showPairingCode =
                environment === 'production' &&
                Boolean(activeCode) &&
                statusNormalized !== 'PAIRED'

              return (
                <section
                  key={station.id || code}
                  className="rounded-md border border-[#D6C7B2] bg-[#FCF9F2] p-1 shadow-md"
                >
                  <div className="rounded-sm border border-dark-blue/20 p-5 sm:p-6">
                    {/* Card Header */}
                    <div className="flex flex-col gap-3 border-b border-dashed border-[#D6C7B2] pb-4 sm:flex-row sm:items-start sm:justify-between">
                      <div className="min-w-0">
                        <div className="flex flex-wrap items-center gap-2.5">
                          <span className="rounded bg-dark-blue px-2.5 py-0.5 font-mono text-xs font-bold tracking-wider text-cream">
                            {station.station_code}
                          </span>
                          <span
                            className={`inline-flex items-center gap-1.5 text-xs font-semibold ${
                              station.is_active ? 'text-[#2B5434]' : 'text-dark-blue/55'
                            }`}
                          >
                            <span
                              className={`h-2 w-2 rounded-full ${
                                station.is_active ? 'bg-[#2B5434]' : 'bg-dark-blue/35'
                              }`}
                              aria-hidden="true"
                            />
                            {station.is_active ? 'Active' : 'Inactive'}
                          </span>
                        </div>
                        <h2 className="mt-2 font-serif text-xl font-bold text-dark-blue sm:text-2xl">
                          {station.display_name}
                        </h2>
                      </div>
                      <div className="flex items-center gap-2">
                        <StatusBadge status={station.pairing_status} />
                      </div>
                    </div>

                    {/* Metadata Grid */}
                    <dl className="mt-4 grid grid-cols-1 gap-4 rounded-md border border-[#D6C7B2]/80 bg-cream/45 p-4 sm:grid-cols-3">
                      <div className="min-w-0">
                        <dt className="text-xs font-bold tracking-wider text-dark-blue/60 uppercase">
                          Square Device ID
                        </dt>
                        <dd className="mt-1 break-all font-mono text-xs font-medium text-dark-blue sm:text-[13px]">
                          {station.square_device_id ? (
                            station.square_device_id
                          ) : (
                            <span className="font-sans italic text-dark-blue/55">Not assigned</span>
                          )}
                        </dd>
                      </div>

                      <div className="min-w-0">
                        <dt className="text-xs font-bold tracking-wider text-dark-blue/60 uppercase">
                          Square Location ID
                        </dt>
                        <dd className="mt-1 break-all font-mono text-xs font-medium text-dark-blue sm:text-[13px]">
                          {station.square_location_id ? (
                            station.square_location_id
                          ) : (
                            <span className="font-sans italic text-dark-blue/55">Not assigned</span>
                          )}
                        </dd>
                      </div>

                      <div>
                        <dt className="text-xs font-bold tracking-wider text-dark-blue/60 uppercase">
                          Paired At
                        </dt>
                        <dd className="mt-1 text-sm font-medium text-dark-blue tabular-nums">
                          {formatPairedAt(station.paired_at)}
                        </dd>
                      </div>
                    </dl>

                    {/* Inline Feedback */}
                    {feedback && (
                      <div
                        role={feedback.type === 'error' ? 'alert' : 'status'}
                        className={`mt-4 flex items-center gap-2 rounded-md border px-3.5 py-2.5 text-sm font-medium ${
                          feedback.type === 'success'
                            ? 'border-[#2B5434]/30 bg-[#2B5434]/10 text-[#2B5434]'
                            : 'border-red/30 bg-red/10 text-red'
                        }`}
                      >
                        {feedback.type === 'success' ? (
                          <CheckCircle2 className="h-4 w-4 shrink-0" aria-hidden="true" />
                        ) : (
                          <CircleAlert className="h-4 w-4 shrink-0" aria-hidden="true" />
                        )}
                        <span>{feedback.message}</span>
                      </div>
                    )}

                    {/* Sandbox Controls */}
                    {environment === 'sandbox' && (
                      <div className="mt-5">
                        <div className="mb-3 flex flex-wrap items-center justify-between gap-2">
                          <h3 className="text-xs font-bold tracking-wider text-dark-blue/75 uppercase">
                            Sandbox Test Device Quick-Select
                          </h3>
                          {isUpdating && (
                            <span className="inline-flex items-center gap-1.5 text-xs font-semibold text-[#2B5434]">
                              <Loader2 className="h-3.5 w-3.5 animate-spin" aria-hidden="true" />
                              Updating station…
                            </span>
                          )}
                        </div>
                        <div className="grid grid-cols-1 gap-3 sm:grid-cols-2 lg:grid-cols-4">
                          {SANDBOX_TEST_DEVICES.map((device) => {
                            const isSelected = station.square_device_id === device.id
                            return (
                              <button
                                key={device.id}
                                type="button"
                                disabled={isUpdating}
                                aria-pressed={isSelected}
                                onClick={() => void handleSandboxSelect(station, device)}
                                className={`group flex flex-col items-start rounded-md border p-3.5 text-left transition-all disabled:cursor-not-allowed disabled:opacity-60 ${
                                  isSelected
                                    ? 'border-[#2B5434] bg-[#2B5434] text-cream shadow-md'
                                    : 'border-[#D6C7B2] bg-cream/40 text-dark-blue hover:border-[#2B5434]/60 hover:bg-cream'
                                }`}
                              >
                                <div className="flex w-full items-center justify-between gap-2">
                                  <DeviceAccentIcon accent={device.accent} selected={isSelected} />
                                  {isSelected && (
                                    <span className="inline-flex items-center gap-1 rounded-full bg-cream/20 px-2 py-0.5 text-[10px] font-bold tracking-wider text-cream uppercase">
                                      <Check className="h-3 w-3" aria-hidden="true" />
                                      Selected
                                    </span>
                                  )}
                                </div>
                                <span className="mt-2.5 text-sm font-bold leading-snug">
                                  {device.label}
                                </span>
                                <span
                                  className={`mt-1 text-xs leading-snug ${
                                    isSelected ? 'text-cream/85' : 'text-dark-blue/65'
                                  }`}
                                >
                                  {device.description}
                                </span>
                                <span
                                  className={`mt-2 font-mono text-[10px] truncate w-full ${
                                    isSelected ? 'text-cream/70' : 'text-dark-blue/45'
                                  }`}
                                  title={device.id}
                                >
                                  {device.id}
                                </span>
                              </button>
                            )
                          })}
                        </div>
                      </div>
                    )}

                    {/* Production Pairing Controls */}
                    {environment === 'production' && (
                      <div className="mt-5">
                        {showPairingCode && activeCode && (
                          <div className="mb-4 rounded-md border-2 border-[#2B5434] bg-cream/65 p-5 text-center shadow-inner">
                            <p className="text-xs font-bold tracking-widest text-[#2B5434] uppercase">
                              Device Pairing Code
                            </p>
                            <div
                              className="mt-3 font-mono text-4xl font-extrabold text-dark-blue tracking-[0.35em] pl-[0.35em] sm:text-5xl tabular-nums select-all"
                              aria-label={`Pairing code ${activeCode.code.split('').join(' ')}`}
                            >
                              {activeCode.code}
                            </div>
                            <ol className="mx-auto mt-4 max-w-md space-y-1.5 text-left text-sm text-dark-blue/90">
                              <li className="flex items-start gap-2">
                                <span className="mt-0.5 flex h-5 w-5 shrink-0 items-center justify-center rounded-full bg-dark-blue text-[11px] font-bold text-cream">
                                  1
                                </span>
                                <span>
                                  On the Square Terminal, follow:{' '}
                                  <strong className="font-bold text-dark-blue">
                                    Sign Out → Sign In → Device Code
                                  </strong>
                                </span>
                              </li>
                              <li className="flex items-start gap-2">
                                <span className="mt-0.5 flex h-5 w-5 shrink-0 items-center justify-center rounded-full bg-dark-blue text-[11px] font-bold text-cream">
                                  2
                                </span>
                                <span>Enter the 6-digit code shown above.</span>
                              </li>
                              <li className="flex items-start gap-2">
                                <span className="mt-0.5 flex h-5 w-5 shrink-0 items-center justify-center rounded-full bg-dark-blue text-[11px] font-bold text-cream">
                                  3
                                </span>
                                <span>This page checks automatically every 3 seconds until status becomes PAIRED.</span>
                              </li>
                            </ol>
                          </div>
                        )}

                        <div className="flex flex-wrap items-center gap-3">
                          <button
                            type="button"
                            disabled={isUpdating}
                            onClick={() => void handleGeneratePairingCode(station)}
                            className="inline-flex items-center justify-center gap-2 rounded-md bg-[#2B5434] px-5 py-3 text-sm font-bold text-cream shadow-sm transition-colors hover:bg-[#23452A] disabled:cursor-not-allowed disabled:opacity-60"
                          >
                            {isUpdating ? (
                              <Loader2 className="h-4 w-4 animate-spin" aria-hidden="true" />
                            ) : (
                              <KeyRound className="h-4 w-4" aria-hidden="true" />
                            )}
                            Generate 6-Digit Pairing Code
                          </button>

                          {statusNormalized === 'PENDING' && !showPairingCode && (
                            <span className="inline-flex items-center gap-1.5 text-xs font-medium text-amber-900">
                              <Loader2 className="h-3.5 w-3.5 animate-spin" aria-hidden="true" />
                              Pairing pending — checking every 3 seconds…
                            </span>
                          )}
                        </div>
                      </div>
                    )}
                  </div>
                </section>
              )
            })}
          </div>
        )}
      </div>
    </div>
  )
}
