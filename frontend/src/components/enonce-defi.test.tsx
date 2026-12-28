// @vitest-environment jsdom
import { cleanup, render, screen } from "@testing-library/react";
import { afterEach, describe, expect, it } from "vitest";

import { EnonceDefi } from "./EnonceDefi";

afterEach(cleanup);

describe("EnonceDefi", () => {
  it("montre l'énoncé reçu, et à qui il a été donné", () => {
    const { rerender } = render(<EnonceDefi statement="Calculer $x^4$." />);
    expect(screen.getByText("Défi du jour : l'énoncé reçu par l'auteur de cette copie")).toBeTruthy();
    expect(document.querySelector(".katex")).not.toBeNull();
    rerender(<EnonceDefi statement="Calculer $x^4$." mine />);
    expect(screen.getByText("Défi du jour : l'énoncé que tu as reçu")).toBeTruthy();
  });

  it("n'affiche rien pour une copie libre", () => {
    const { container } = render(<EnonceDefi statement="" />);
    expect(container.innerHTML).toBe("");
  });
});
