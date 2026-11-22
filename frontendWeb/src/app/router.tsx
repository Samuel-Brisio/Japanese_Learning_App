import { createBrowserRouter, Navigate, Outlet } from "react-router-dom";

import { ReaderTextPage } from "../features/reader/pages/ReaderTextPage";
import { ReaderCatalogPage } from "../features/reader/pages/ReaderCatalogPage";

function AppLayout() {
  return <Outlet />;
}

export const router = createBrowserRouter([
  {
    path: "/",
    element: <AppLayout />,
    children: [
      {
        index: true,
        element: <Navigate to="/texts" replace />,
      },
      {
        path: "texts",
        element: <ReaderCatalogPage />,
      },
      {
        path: "texts/:textId",
        element: <ReaderTextPage />,
      },
    ],
  },
]);