"use client";

import { useState } from "react";
import { useTranslation } from "react-i18next";

type Props = {
  onSubmit: (bidPrice: number) => void;
};

export function BidForm({ onSubmit }: Props) {
  const { t } = useTranslation();
  const [bidPrice, setBidPrice] = useState("");

  return (
    <form
      onSubmit={(e) => {
        e.preventDefault();
        onSubmit(Number(bidPrice));
      }}
      style={{ display: "grid", gap: "var(--space-3)" }}
    >
      <h3>{t("bidForm.title")}</h3>
      <label htmlFor="bid-price">{t("bidForm.bidPrice")}</label>
      <input
        id="bid-price"
        type="number"
        min={0}
        value={bidPrice}
        onChange={(e) => setBidPrice(e.target.value)}
      />
      <button
        type="submit"
        style={{
          border: "none",
          borderRadius: "var(--radius-md)",
          background: "var(--color-primary)",
          color: "var(--color-text)",
          padding: "0 var(--space-4)"
        }}
      >
        {t("bidForm.submit")}
      </button>
    </form>
  );
}
