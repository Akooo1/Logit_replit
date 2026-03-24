"use client";

import "../app/globals.css";
import "../i18n";

import { ReactNode, useEffect } from "react";
import { QueryClientProvider } from "@tanstack/react-query";
import i18n from "i18next";

import { queryClient } from "../lib/queryClient";
import { useAppStore } from "../store/useAppStore";
import { LanguageSwitcher } from "./language-switcher";

export default function RootLayout({ children }: { children: ReactNode }) {
  const language = useAppStore((s) => s.language);

  useEffect(() => {
    i18n.changeLanguage(language);
  }, [language]);

  return (
    <html lang={language}>
      <body style={{ padding: "var(--space-6)" }}>
        <QueryClientProvider client={queryClient}>
          <LanguageSwitcher />
          {children}
        </QueryClientProvider>
      </body>
    </html>
  );
}
