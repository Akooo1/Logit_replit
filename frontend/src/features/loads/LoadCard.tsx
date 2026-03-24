"use client";

import { useTranslation } from "react-i18next";
import type { Load } from "./types";

type Props = {
  load: Load;
};

export function LoadCard({ load }: Props) {
  const { t } = useTranslation();

  return (
    <article
      style={{
        borderRadius: "var(--radius-lg)",
        background: "var(--color-surface)",
        padding: "var(--space-5)",
        display: "grid",
        gap: "var(--space-3)"
      }}
    >
      <strong>{`${load.origin_city} -> ${load.destination_city}`}</strong>
      <span>{`${t("common.weight")}: ${load.weight} kg`}</span>
      <span>{`${t("common.priceOffered")}: ${load.price_offered}`}</span>
      <span>{`${t("common.truckType")}: ${load.required_truck_type}`}</span>
      <span>{`${t("common.status")}: ${t(`status.${load.status}`)}`}</span>
    </article>
  );
}
