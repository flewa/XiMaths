// @vitest-environment jsdom
import { cleanup, render, screen } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";

import type { Progress } from "@/lib/api";

import { CarteCompte } from "./CarteCompte";
import type { NavAccount } from "./SidebarNav";

vi.mock("next/navigation", () => ({ useRouter: () => ({}), usePathname: () => "/" }));
afterEach(cleanup);

const account = {
  username: "camille",
  avatar: { color: "sable", symbol: "∂", custom_symbol: true },
  points: 78,
  level: 2,
  pendingQuestions: 1,
  levelName: "Master 1",
  bio: "",
  banner: "geometrie",
  badges: [],
} as unknown as NavAccount;

const progress = {
  contributor: { level: 2, points: 78, floor: 20, next: 80 },
  summary: { validated_exercises: 1, reviews_done: 4 },
  streak: 0,
  days: [{ date: "2026-12-21", active: true, future: false }],
} as unknown as Progress;

describe("la carte du compte", () => {
  it("dit où l'on en est, au singulier comme au pluriel", () => {
    render(<CarteCompte account={account} progress={progress} />);
    expect(screen.getByRole("link", { name: /Niveau 2\s*78 points sur 80/ }).getAttribute("href")).toBe("/membres/camille");
    expect(screen.getByText("exercice réussi")).toBeTruthy();
    expect(screen.getByText("relectures rendues")).toBeTruthy();
    expect(screen.getByText("semaine d'affilée")).toBeTruthy();
  });

  it("sans ses chiffres, garde le niveau, les points et les pages", () => {
    render(<CarteCompte account={account} progress={null} />);
    expect(screen.getByRole("link", { name: /Niveau 2\s*78 points$/ })).toBeTruthy();
    expect(screen.queryByText(/semaine/)).toBeNull();
    expect(document.querySelector(".barre-pleine")).toBeNull();
    expect(screen.getByRole("link", { name: "Réglages" })).toBeTruthy();
    expect(screen.getByRole("button", { name: "Déconnexion" })).toBeTruthy();
  });

  it("annonce le rôle dans l'équipe, et rien pour les autres membres", () => {
    const { rerender } = render(<CarteCompte account={account} progress={null} />);
    expect(document.querySelector(".pastille-role")).toBeNull();
    rerender(<CarteCompte account={{ ...account, team: true, levelName: null }} progress={null} />);
    expect(screen.getByText("Modérateur")).toBeTruthy();
    // Un administrateur modère aussi : son rôle le plus haut.
    rerender(<CarteCompte account={{ ...account, team: true, staff: true }} progress={null} />);
    expect(screen.getByText("Administrateur")).toBeTruthy();
    expect(screen.queryByText("Modérateur")).toBeNull();
  });
});
