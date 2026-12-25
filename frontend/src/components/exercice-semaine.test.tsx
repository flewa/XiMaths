// @vitest-environment jsdom
import { cleanup, fireEvent, render, screen, waitFor } from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";

import type { Level } from "@/lib/api";
import { apiPost } from "@/lib/client-api";

import { WeeklyExerciseConfirm, WeeklyExerciseForm } from "./WeeklyExercise";

vi.mock("@/lib/client-api", () => ({ apiPost: vi.fn() }));
const post = vi.mocked(apiPost);

beforeEach(() => post.mockReset());
afterEach(cleanup);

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
