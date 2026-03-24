"use client";

import { useTranslation } from "react-i18next";
import type { LoadStatus } from "./types";

type Props = {
  status: LoadStatus;
  contactInfo?: string;
};

export function ContactUnlockButton({ status, contactInfo }: Props) {
  const { t } = useTranslation();
  const unlocked = status === "MATCHED";

  return (
    <button
      type="button"
      disabled={!unlocked}
      style={{
        minWidth: 220,
        border: "none",
        borderRadius: "var(--radius-md)",
        background: unlocked ? "var(--color-primary)" : "var(--color-surface-alt)",
        color: "var(--color-text)",
        padding: "0 var(--space-4)"
      }}
    >
      {unlocked ? `${t("carrier.call")}: ${contactInfo ?? "-"}` : t("carrier.bidToUnlock")}
    </button>
  );
}
