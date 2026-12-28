// @vitest-environment jsdom
import { cleanup, render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, describe, expect, it } from "vitest";

import { QuestionsVraiFaux } from "./QuestionsVraiFaux";
import { VraiFaux } from "./VraiFaux";

afterEach(cleanup);

const QUESTIONS = [
  { vrai: true, enonce: "Une fonction continue sur un segment est bornée.", raison: "Bornes atteintes." },
  { vrai: false, enonce: "Toute suite croissante converge.", raison: "La suite des entiers." },
];
const groupe = (enonce: string) => within(screen.getByRole("group", { name: enonce }));

describe("vrai ou faux", () => {
  it("ne donne la raison qu'après la réponse, et ne compte que la première", async () => {
    const user = userEvent.setup();
    render(<QuestionsVraiFaux slug="limites-continuite" questions={QUESTIONS} />);
    expect(screen.queryByText(/Bornes atteintes/)).toBeNull();

    await user.click(groupe(QUESTIONS[0].enonce).getByRole("button", { name: "Faux" }));
    expect(screen.getByText(/Non, c'est vrai\./)).toBeTruthy();
    expect(screen.getByText(/Bornes atteintes/)).toBeTruthy();
    await user.click(groupe(QUESTIONS[0].enonce).getByRole("button", { name: "Vrai" }));
    expect(screen.getByText(/Non, c'est vrai\./)).toBeTruthy();

    expect(screen.queryByRole("button", { name: "Recommencer" })).toBeNull();
    await user.click(groupe(QUESTIONS[1].enonce).getByRole("button", { name: "Faux" }));
    expect(screen.getByText(/Oui, c'est faux\./)).toBeTruthy();
    expect(screen.getByText("1 réponse juste sur 2")).toBeTruthy();
  });

  it("recommence à la première affirmation", async () => {
    const user = userEvent.setup();
    render(<QuestionsVraiFaux slug="limites-continuite" questions={QUESTIONS} />);
    for (const { enonce } of QUESTIONS) await user.click(groupe(enonce).getByRole("button", { name: "Vrai" }));
    await user.click(screen.getByRole("button", { name: "Recommencer" }));
    expect(screen.queryByText(/c'est (vrai|faux)/)).toBeNull();
    expect(document.activeElement).toBe(groupe(QUESTIONS[0].enonce).getByRole("button", { name: "Vrai" }));
  });

  it("n'affiche rien sur une fiche sans affirmations", () => {
    expect(render(<VraiFaux slug="fonction-gamma" />).container.innerHTML).toBe("");
  });
});
