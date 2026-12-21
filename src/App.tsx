import { RouterProvider } from "react-router-dom";
import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import { useGLTF } from "@react-three/drei";
import { HOMESTEAD_URL } from "./features/game/modelUrl";
import { router } from "./routes";

// Preload 3D asset at module scope
useGLTF.preload(HOMESTEAD_URL);

const queryClient = new QueryClient();

function App() {
  return (
    <QueryClientProvider client={queryClient}>
      <RouterProvider router={router} />
    </QueryClientProvider>
  );
}

export default App;
