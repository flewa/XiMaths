// @vitest-environment jsdom
import { cleanup, render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";

import type { Level } from "@/lib/api";
import { apiPost } from "@/lib/client-api";
import { keptCopy } from "@/lib/kept-copy";

import { VerifyEmailNotice } from "./AccountControls";
import { VerifyEmail } from "./AuthForms";
import { ChoixNiveau } from "./ChoixNiveau";

const router = { push: vi.fn(), refresh: vi.fn() };
vi.mock("next/navigation", () => ({ useRouter: () => router, usePathname: () => "/defi" }));
vi.mock("@/lib/client-api", () => ({ apiPost: vi.fn() }));
vi.mock("@/lib/kept-copy", () => ({ keptCopy: vi.fn() }));

const photo = new File(["copie"], "copie.jpg", { type: "image/jpeg" });

beforeEach(() => {
  vi.mocked(apiPost).mockResolvedValue({ ok: true, data: null });
  vi.mocked(keptCopy).mockResolvedValue([]);
});
afterEach(() => {
  cleanup();
  vi.clearAllMocks();
});

describe("l'adresse confirmée", () => {
  const exercice = "/exercices/12#ta-solution";

  it("ramène à la copie qui attend dans le navigateur", async () => {
    vi.mocked(keptCopy).mockResolvedValue([photo]);
    render(<VerifyEmail token="jeton" next={exercice} />);
    const link = await screen.findByRole("link", { name: "Envoyer ma copie" });
    expect(link.getAttribute("href")).toBe(exercice);
    expect(keptCopy).toHaveBeenCalledWith(12);
  });

  it.each([
    [exercice, "Revenir à l'exercice"],
    ["/defi", "Voir le défi du jour"],
    ["/", "Choisir un exercice"],
    ["/relectures", "Continuer"],
  ])("sinon ramène à %s : « %s »", async (next, label) => {
    render(<VerifyEmail token="jeton" next={next} />);
    expect((await screen.findByRole("link", { name: label })).getAttribute("href")).toBe(next);
  });

  it("demande de se connecter quand le lien s'ouvre dans un autre navigateur", async () => {
    render(<VerifyEmail token="jeton" next={exercice} signedIn={false} />);
    expect((await screen.findByRole("link", { name: "Me connecter" })).getAttribute("href")).toBe(
      "/connexion?suivant=%2Fexercices%2F12%23ta-solution",
    );
  });
});

describe("l'adresse à confirmer", () => {
  it("dit que la photo est gardée, et renvoie le lien vers l'exercice", async () => {
    vi.mocked(keptCopy).mockResolvedValue([photo]);
    render(<VerifyEmailNotice email="a@exemple.fr" action="envoyer ta copie" next="/exercices/12" exerciseId={12} />);
    expect(await screen.findByText(/Ta photo est gardée dans ce navigateur/)).toBeTruthy();
    await userEvent.click(screen.getByRole("button", { name: "Renvoyer l'email" }));
    expect(apiPost).toHaveBeenCalledWith("/auth/resend-verification", { next: "/exercices/12" });
  });

  it("ne parle pas de photo quand il n'y en a pas, et ramène à la page où l'on est", async () => {
    render(<VerifyEmailNotice email="a@exemple.fr" action="commencer le défi" />);
    expect(screen.queryByText(/gardée/)).toBeNull();
    await userEvent.click(screen.getByRole("button", { name: "Renvoyer l'email" }));
    expect(apiPost).toHaveBeenCalledWith("/auth/resend-verification", { next: "/defi" });
  });
});

describe("le choix du niveau", () => {
  const levels = [
    { code: "L1", name: "Licence 1", track: "universite" },
    { code: "MPSI", name: "MPSI", track: "prepa" },
  ] as Level[];

  it("s'enregistre en un geste, et ramène où l'on était", async () => {
    render(<ChoixNiveau levels={levels} next="/exercices/12" />);
    await userEvent.click(screen.getByRole("button", { name: "MPSI" }));
    expect(apiPost).toHaveBeenCalledWith("/auth/preferences", { declared_level: "MPSI" });
    expect(router.push).toHaveBeenCalledWith("/exercices/12");
  });

  it("dit ce qui ne va pas, et laisse recommencer", async () => {
    vi.mocked(apiPost).mockResolvedValue({ ok: false, status: 0, error: "Connexion impossible.", fields: {} });
    render(<ChoixNiveau levels={levels} next="/" />);
    await userEvent.click(screen.getByRole("button", { name: "L1" }));
    expect(screen.getByRole("alert").textContent).toBe("Connexion impossible.");
    expect(router.push).not.toHaveBeenCalled();
    expect((screen.getByRole("button", { name: "L1" }) as HTMLButtonElement).disabled).toBe(false);
  });
});
