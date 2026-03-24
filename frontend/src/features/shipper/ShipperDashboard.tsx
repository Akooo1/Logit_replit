"use client";

import { useTranslation } from "react-i18next";
import { useLoadsQuery } from "../loads/api";
import { LoadTable } from "../loads/LoadTable";

export function ShipperDashboard() {
  const { t } = useTranslation();
  const { data = [] } = useLoadsQuery();

  return (
    <section style={{ display: "grid", gap: "var(--space-4)" }}>
      <h1 style={{ fontSize: "var(--font-size-title)" }}>{t("shipper.title")}</h1>
      {data.length === 0 ? (
        <p>{t("shipper.noLoads")}</p>
      ) : (
        <LoadTable
          loads={data}
          onAcceptBid={(loadId) => {
            console.log("accept bid for load", loadId);
          }}
        />
      )}
    </section>
  );
}
