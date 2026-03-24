"use client";

import { useTranslation } from "react-i18next";
import { useAppStore } from "../store/useAppStore";

export function LanguageSwitcher() {
  const { t } = useTranslation();
  const language = useAppStore((s) => s.language);
  const setLanguage = useAppStore((s) => s.setLanguage);

  return (
    <div style={{ marginBottom: "var(--space-5)" }}>
      <label htmlFor="lang-select">{t("common.language")}</label>
      <select
        id="lang-select"
        value={language}
        onChange={(e) => setLanguage(e.target.value as "uz" | "ru" | "en")}
        style={{ marginLeft: "var(--space-3)" }}
      >
        <option value="uz">UZ</option>
        <option value="ru">RU</option>
        <option value="en">EN</option>
      </select>
    </div>
  );
}
