"use client";

import { useTranslation } from "react-i18next";
import type { Load } from "./types";

const statusColor: Record<string, string> = {
  PENDING: "var(--color-text-muted)",
  BIDDING: "var(--color-warning)",
  MATCHED: "var(--color-info)",
  IN_TRANSIT: "var(--color-primary)",
  DELIVERED: "var(--color-primary)"
};

type Props = {
  loads: Load[];
  onAcceptBid: (loadId: string) => void;
};

export function LoadTable({ loads, onAcceptBid }: Props) {
  const { t } = useTranslation();

  return (
    <div style={{ overflowX: "auto" }}>
      <table style={{ width: "100%", borderCollapse: "collapse" }}>
        <thead>
          <tr>
            <th>{t("common.route")}</th>
            <th>{t("common.status")}</th>
            <th>{t("common.activeBids")}</th>
            <th>{t("common.actions")}</th>
          </tr>
        </thead>
        <tbody>
          {loads.map((load) => (
            <tr key={load.id}>
              <td style={{ padding: "var(--space-3)" }}>{`${load.origin_city} -> ${load.destination_city}`}</td>
              <td style={{ color: statusColor[load.status], padding: "var(--space-3)" }}>
                {t(`status.${load.status}`)}
              </td>
              <td style={{ padding: "var(--space-3)" }}>{load.activeBidCount ?? 0}</td>
              <td style={{ padding: "var(--space-3)" }}>
                <button
                  type="button"
                  onClick={() => onAcceptBid(load.id)}
                  style={{
                    border: "none",
                    borderRadius: "var(--radius-md)",
                    background: "var(--color-primary)",
                    color: "var(--color-text)",
                    padding: "0 var(--space-4)"
                  }}
                >
                  {t("shipper.acceptBid")}
                </button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
