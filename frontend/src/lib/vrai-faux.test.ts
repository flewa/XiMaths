import { existsSync, readFileSync, readdirSync } from "node:fs";
import { fileURLToPath } from "node:url";

import katex from "katex";
import { describe, expect, it } from "vitest";

import { MACROS } from "./katex-macros";
import { VRAI_FAUX } from "./vrai-faux";

const NOTES = fileURLToPath(new URL("../../../backend/courses/notes/", import.meta.url));
const FICHES = ["sup", "spe"].flatMap((cycle) =>
  readdirSync(`${NOTES}${cycle}`)
    .filter((name) => name.endsWith(".md"))
    .map((name) => ({ slug: name.replace(/\.md$/, ""), text: readFileSync(`${NOTES}${cycle}/${name}`, "utf8") })),
);

describe("vrai ou faux des fiches", () => {
  it("chaque fiche qui a des pièges fréquents a ses affirmations, et chaque série a sa fiche", () => {
    const attendues = FICHES.filter(({ text }) => text.includes("\n## Pièges fréquents\n")).map(({ slug }) => slug);
    expect(Object.keys(VRAI_FAUX).sort()).toEqual(attendues.sort());
  });

  it.each(Object.entries(VRAI_FAUX))("%s : trois à cinq affirmations, des vraies et des fausses", (slug, questions) => {
    expect(questions.length).toBeGreaterThanOrEqual(3);
    expect(questions.length).toBeLessThanOrEqual(5);
    expect(new Set(questions.map(({ vrai }) => vrai)).size).toBe(2);
    expect(new Set(questions.map(({ enonce }) => enonce)).size).toBe(questions.length);
    expect(["sup", "spe"].some((cycle) => existsSync(`${NOTES}${cycle}/${slug}.md`))).toBe(true);
  });

  it("se compose sans erreur, sans dollar oublié", () => {
    for (const { enonce, raison } of Object.values(VRAI_FAUX).flat()) {
      for (const text of [enonce, raison]) {
        expect(text.endsWith(".") || text.endsWith("$"), text).toBe(true);
        expect((text.match(/\$/g) ?? []).length % 2, text).toBe(0);
        for (const [, tex] of text.matchAll(/\$([^$]+)\$/g)) {
          expect(() => katex.renderToString(tex, { macros: { ...MACROS }, strict: "ignore" }), tex).not.toThrow();
        }
        // « ]-1, 1[ » se compose comme une soustraction : on écrit « ]{-}1, 1[ ».
        expect(text).not.toMatch(/\]-/);
      }
      // La réponse est déjà dite par la page : la raison ne la répète pas.
      expect(raison).not.toMatch(/^(Vrai|Faux)\b/);
    }
  });
});
