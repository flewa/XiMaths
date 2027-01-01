// @vitest-environment jsdom
import { cleanup, fireEvent, render, screen, waitFor } from "@testing-library/react";
import { afterEach, beforeEach, expect, it, vi } from "vitest";

import { ReviewForm, VolunteerButton } from "./ContributionForms";
import { ExpectedAnswer } from "./CopyPhotos";

const refresh = vi.fn();
const push = vi.fn();
const apiPost = vi.fn();
vi.mock("next/navigation", () => ({ useRouter: () => ({ refresh, push }) }));
vi.mock("@/lib/client-api", () => ({ apiPost: (...args: unknown[]) => apiPost(...args) }));

beforeEach(() => {
  window.scrollTo = vi.fn();
  apiPost.mockResolvedValue({ ok: true, data: { solution_status: "under_review" } });
});
afterEach(() => {
  cleanup();
  vi.clearAllMocks();
});

const verdict = (name: RegExp) => screen.getByRole<HTMLInputElement>("radio", { name });
const comment = () => screen.getByLabelText<HTMLTextAreaElement>("Ton commentaire pour l'auteur");

it("n'a pas de verdict d'avance, et le conseil suit le verdict choisi", () => {
  render(<ReviewForm reviewId={7} />);
  expect(screen.getAllByRole<HTMLInputElement>("radio").some((radio) => radio.checked)).toBe(false);
  expect(screen.getByText(/Ce qui est juste, ce qui manque, ce qui est faux/)).toBeTruthy();
  fireEvent.click(verdict(/^Correcte avec lacunes/));
  expect(screen.getByText(/Cite l'étape à justifier/)).toBeTruthy();
  fireEvent.click(verdict(/^Incorrecte/));
  expect(screen.getByText(/Cite la ligne de la première erreur/)).toBeTruthy();
});

it("montre ce que l'auteur a reçu, puis mène à la copie suivante", async () => {
  render(<ReviewForm reviewId={7} more />);
  fireEvent.click(verdict(/^Incorrecte/));
  fireEvent.change(comment(), { target: { value: "L'avant-dernière ligne est fausse." } });
  fireEvent.submit(comment().form!);
  const sent = await screen.findByRole("status");
  expect(apiPost).toHaveBeenCalledWith("/reviews/7", {
    verdict: "incorrecte",
    feedback: "L'avant-dernière ligne est fausse.",
  });
  expect(sent.textContent).toContain("Incorrecte");
  expect(sent.textContent).toContain("L'avant-dernière ligne est fausse.");
  // Le focus se pose juste après l'affichage du message.
  await waitFor(() => expect(document.activeElement).toBe(sent));
  fireEvent.click(screen.getByRole("button", { name: "Copie suivante" }));
  expect(refresh).toHaveBeenCalledOnce();
});

it("garde le texte écrit quand l'envoi échoue", async () => {
  apiPost.mockResolvedValue({ ok: false, error: "Cette solution n'est plus en relecture." });
  render(<ReviewForm reviewId={7} />);
  fireEvent.click(verdict(/^Correcte Complète/));
  fireEvent.change(comment(), { target: { value: "Très clair." } });
  fireEvent.submit(comment().form!);
  await waitFor(() => expect(screen.getByRole("alert").textContent).toContain("plus en relecture"));
  expect(comment().value).toBe("Très clair.");
});

it("écrit le résultat attendu en maths, ou tel quel s'il ne se lit pas", () => {
  const { container, rerender } = render(<ExpectedAnswer value="-1/((4) + 1)^2" latex="- \frac{1}{25}" />);
  expect(container.querySelector(".katex")).toBeTruthy();
  expect(container.textContent).not.toContain("((4)");
  rerender(<ExpectedAnswer value="lambda" latex="" />);
  expect(screen.getByText("lambda")).toBeTruthy();
  rerender(<ExpectedAnswer value="" latex="" />);
  expect(container.textContent).toBe("");
});

it("prend une copie et l'ouvre aussitôt dans Relectures", async () => {
  apiPost.mockResolvedValue({ ok: true, data: { id: 42 } });
  render(<VolunteerButton solutionId={9} label="La corriger moi-même" />);
  fireEvent.click(screen.getByRole("button", { name: "La corriger moi-même" }));
  await waitFor(() => expect(push).toHaveBeenCalledWith("/relectures?copie=42"));
  expect(apiPost).toHaveBeenCalledWith("/solutions/9/volunteer");
});

it("dit pourquoi une copie ne peut pas être prise, et rend le bouton", async () => {
  apiPost.mockResolvedValue({ ok: false, error: "Cette solution n'est pas en relecture." });
  render(<VolunteerButton solutionId={9} />);
  const button = screen.getByRole<HTMLButtonElement>("button", { name: "Je relis" });
  fireEvent.click(button);
  await screen.findByText("Cette solution n'est pas en relecture.");
  expect(button.disabled).toBe(false);
  expect(push).not.toHaveBeenCalled();
});
