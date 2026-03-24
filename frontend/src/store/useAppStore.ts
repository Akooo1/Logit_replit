import { create } from "zustand";

type UserRole = "SHIPPER" | "CARRIER" | "ADMIN" | null;
type Language = "uz" | "ru" | "en";

type AppState = {
  token: string | null;
  role: UserRole;
  language: Language;
  setAuth: (token: string, role: Exclude<UserRole, null>) => void;
  clearAuth: () => void;
  setLanguage: (language: Language) => void;
};

export const useAppStore = create<AppState>((set) => ({
  token: null,
  role: null,
  language: "uz",
  setAuth: (token, role) => set({ token, role }),
  clearAuth: () => set({ token: null, role: null }),
  setLanguage: (language) => set({ language })
}));
