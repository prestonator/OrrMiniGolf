import { Outlet, createBrowserRouter } from 'react-router-dom'
import { KioskLayout } from './layouts/KioskLayout'
import { KioskStationCapture } from './components/KioskStationCapture'
import { Suspense, lazy } from 'react'

const Home = lazy(() => import('./pages/Home'))
const Game = lazy(() => import('./pages/Game'))
const Login = lazy(() => import('./pages/Login'))
const MapPage = lazy(() => import('./pages/Map'))
const Payment = lazy(() => import('./features/payment/components/Payment'))
const AdminTerminals = lazy(() => import('./pages/AdminTerminals'))

function RootLayout() {
  return (
    <>
      <KioskStationCapture />
      <Outlet />
    </>
  )
}

export const router = createBrowserRouter([
  {
    element: <RootLayout />,
    children: [
      {
        element: <KioskLayout />,
        children: [
          { path: '/', element: <Home /> },
          { path: '/game', element: <Game /> },
          { path: '/login', element: <Login /> },
          { path: '/map', element: <MapPage /> },
          { path: '/quick-round-payment', element: <Payment mode="quick-round" /> },
          { path: '/visit-payment', element: <Payment mode="visit" /> },
        ],
      },
      {
        path: '/admin/terminals',
        element: (
          <Suspense
            fallback={
              <div className="min-h-screen bg-cream text-dark-blue flex items-center justify-center p-6 font-sans">
                <div className="text-center">
                  <div className="w-8 h-8 border-2 border-dark-blue/25 border-t-[#2B5434] rounded-full animate-spin mx-auto mb-3" />
                  <p className="text-sm font-medium tracking-wide">Loading Square Terminal Admin…</p>
                </div>
              </div>
            }
          >
            <AdminTerminals />
          </Suspense>
        ),
      },
    ],
  },
])

