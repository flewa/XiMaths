// @vitest-environment jsdom
import { cleanup, fireEvent, render, screen } from "@testing-library/react";
import { afterEach, expect, it } from "vitest";

import { Loupe, Poste, type Vue } from "./Poste";

afterEach(cleanup);

const vue = (id: string, copie = true): Vue => ({
  id,
  craie: null,
  copie: copie ? { heures: 20, temps: "20 h" } : undefined,
  ligne: `Ligne ${id}`,
  contenu: <textarea aria-label={`Commentaire ${id}`} />,
});
const champ = (id: string) => screen.queryByRole<HTMLTextAreaElement>("textbox", { name: `Commentaire ${id}` });

it("ouvre la première copie, et garde le commentaire commencé quand on en regarde une autre", () => {
  render(<Poste tete={null} pied={null} vues={[vue("a"), vue("b"), vue("rendues", false)]} vide={null} />);
  expect(champ("b")).toBeNull();
  fireEvent.change(champ("a")!, { target: { value: "La ligne 3 est fausse." } });
  fireEvent.click(screen.getByRole("button", { name: "Ligne b" }));
  expect(champ("a")).toBeNull();
  expect(champ("b")).toBeTruthy();
  fireEvent.click(screen.getByRole("button", { name: "Ligne a" }));
  expect(champ("a")!.value).toBe("La ligne 3 est fausse.");
});

it("passe à la copie suivante quand la copie rendue quitte la file", () => {
  const { rerender } = render(<Poste tete={null} pied={null} vues={[vue("a"), vue("b")]} vide={null} />);
  fireEvent.click(screen.getByRole("button", { name: "Ligne a" }));
  rerender(<Poste tete={null} pied={null} vues={[vue("b")]} vide={null} />);
  expect(champ("b")).toBeTruthy();
});

it("dit qu'il n'y a rien à relire quand la file est vide", () => {
  render(<Poste tete={null} pied={null} vues={[vue("rendues", false)]} vide="Rien à relire." />);
  expect(screen.getByText("Rien à relire.")).toBeTruthy();
  expect(champ("rendues")).toBeTruthy();
});

it("agrandit la copie cran par cran, sans dépasser", () => {
  render(
    <Loupe>copie</Loupe>,
  );
  const plus = screen.getByRole<HTMLButtonElement>("button", { name: "Agrandir la copie" });
  const moins = screen.getByRole<HTMLButtonElement>("button", { name: "Réduire la copie" });
  expect(moins.disabled).toBe(true);
  for (let cran = 0; cran < 3; cran++) fireEvent.click(plus);
  expect(plus.disabled).toBe(true);
  expect(screen.getByText("copie").style.getPropertyValue("--zoom")).toBe("2.5");
});
