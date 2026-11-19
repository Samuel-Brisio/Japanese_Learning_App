import { createBrowserRouter, Navigate, Outlet } from "react-router-dom";

import { TextListPage } from "../features/reader/pages/CatalogPage";
import { ReadTextPage } from "../features/reader/pages/ReaderPage";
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
        element: <ReadTextPage />,
      },
    ],
  },
]);