"use client";

import { CarrierLoadboard } from "../features/carrier/CarrierLoadboard";
import { ShipperDashboard } from "../features/shipper/ShipperDashboard";
import { useAppStore } from "../store/useAppStore";

export default function HomePage() {
  const role = useAppStore((s) => s.role);

  if (role === "SHIPPER") {
    return <ShipperDashboard />;
  }

  return <CarrierLoadboard />;
}
