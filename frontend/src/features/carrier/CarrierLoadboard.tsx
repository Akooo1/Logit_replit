"use client";

import { useMemo, useState } from "react";
import { useTranslation } from "react-i18next";

import { useLoadsQuery } from "../loads/api";
import { BidForm } from "../loads/BidForm";
import { ContactUnlockButton } from "../loads/ContactUnlockButton";
import { LoadCard } from "../loads/LoadCard";
import type { TruckType } from "../loads/types";

const truckTypes: TruckType[] = ["REEFER", "TILT", "FLATBED", "BOX", "TANKER"];

export function CarrierLoadboard() {
  const { t } = useTranslation();
  const { data = [] } = useLoadsQuery();
  const [filterType, setFilterType] = useState<TruckType | "ALL">("ALL");

  const filteredLoads = useMemo(
    () => (filterType === "ALL" ? data : data.filter((l) => l.required_truck_type === filterType)),
    [data, filterType]
  );

  return (
    <section style={{ display: "grid", gap: "var(--space-4)" }}>
      <h1 style={{ fontSize: "var(--font-size-title)" }}>{t("carrier.title")}</h1>
      <label htmlFor="truck-type-filter">{t("carrier.filterTruckType")}</label>
      <select id="truck-type-filter" value={filterType} onChange={(e) => setFilterType(e.target.value as TruckType | "ALL")}>
        <option value="ALL">{t("carrier.allTruckTypes")}</option>
        {truckTypes.map((item) => (
          <option key={item} value={item}>
            {item}
          </option>
        ))}
      </select>

      <div
        style={{
          display: "grid",
          gap: "var(--space-4)",
          gridTemplateColumns: "repeat(auto-fit, minmax(280px, 1fr))"
        }}
      >
        {filteredLoads.map((load) => (
          <div
            key={load.id}
            style={{
              background: "var(--color-surface-alt)",
              borderRadius: "var(--radius-lg)",
              padding: "var(--space-4)",
              display: "grid",
              gap: "var(--space-3)"
            }}
          >
            <LoadCard load={load} />
            <ContactUnlockButton status={load.status} contactInfo={load.contactInfo} />
            <BidForm onSubmit={(value) => console.log("bid", load.id, value)} />
          </div>
        ))}
      </div>
    </section>
  );
}
