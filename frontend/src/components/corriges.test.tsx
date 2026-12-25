// @vitest-environment jsdom
import { cleanup, fireEvent, render, screen, waitFor } from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";

import type { Level } from "@/lib/api";
import { apiPost } from "@/lib/client-api";

import { Correction } from "./Correction";
import { WeeklyExerciseConfirm, WeeklyExerciseForm } from "./WeeklyExercise";

vi.mock("@/lib/client-api", () => ({ apiPost: vi.fn() }));
const post = vi.mocked(apiPost);

beforeEach(() => post.mockReset());
afterEach(cleanup);

function toggle(open: boolean) {
  const details = screen.getByRole("group") as HTMLDetailsElement;
  details.open = open;
  fireEvent(details, new Event("toggle"));
}

describe("Correction", () => {
  it("prévient un membre avant l'ouverture, et la note une seule fois", () => {
    post.mockResolvedValue({ ok: true, data: undefined });
    render(
      <Correction exerciseId={7} member opened={false}>
        Texte du corrigé
      </Correction>,
    );
    expect(screen.getByText(/ne rapporte plus de points/)).toBeTruthy();
    toggle(true);
    toggle(false);
    toggle(true);
    expect(post.mock.calls).toEqual([["/exercises/7/correction/open"]]);
    expect(screen.getByText(/Tu l'as ouvert/)).toBeTruthy();
  });

  it("n'envoie rien pour un visiteur, ni pour qui l'a déjà ouvert", () => {
    render(
      <Correction exerciseId={7} member={false} opened={false}>
        Texte
      </Correction>,
    );
    toggle(true);
    cleanup();
    render(
      <Correction exerciseId={7} member opened>
        Texte
      </Correction>,
    );
    toggle(true);
    expect(post).not.toHaveBeenCalled();
  });
});

describe("Exercice de la semaine", () => {
  const levels = [{ code: "MPSI", name: "Prépa MPSI", track: "prepa_1" } as unknown as Level];

  it("demande de confirmer dans la boîte mail", async () => {
    post.mockResolvedValue({ ok: true, data: undefined });
    render(<WeeklyExerciseForm levels={levels} />);
    fireEvent.change(screen.getByLabelText("Adresse email"), { target: { value: "camille@example.com" } });
    fireEvent.submit(screen.getByRole("button").closest("form")!);
    await waitFor(() => expect(screen.getByText(/un lien t'attend pour confirmer/)).toBeTruthy());
  });

  it("n'abonne qu'au clic, pas à l'ouverture du lien", async () => {
    post.mockResolvedValue({ ok: true, data: { level: "Prépa MPSI" } });
    render(<WeeklyExerciseConfirm token="abc" />);
    expect(post).not.toHaveBeenCalled();
    fireEvent.submit(screen.getByRole("button", { name: "Confirmer mon inscription" }).closest("form")!);
    await waitFor(() => expect(screen.getByText(/chaque lundi matin/)).toBeTruthy());
    expect(post).toHaveBeenCalledWith("/weekly-exercise/confirm", { token: "abc" });
  });
});
