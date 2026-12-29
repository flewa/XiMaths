import katex from "katex";
import remarkMath from "remark-math";
import remarkParse from "remark-parse";
import { unified } from "unified";
import { visit } from "unist-util-visit";
import { describe, expect, it } from "vitest";

import { MACROS } from "@/lib/katex-macros";
import { normalizeMath } from "@/lib/markdown";

import { BANQUES, banquesApres, repere } from "./banques";
import { bankOf, exercisesOf, guide, guidePath, guides, guidesFor, notesOf, parseGuide, toolPath, tools } from "./guides";

const HEADER = [
  "titre: Partiels",
  "titre_seo: Partiels de maths",
  "description: Tout revoir.",
  "ordre: 1",
  "niveaux: L1, MPSI",
  "notion: suites-numeriques",
  "relu: 2026-12-26",
];
const SOURCE = `---
${HEADER.join("\n")}
---

Introduction.

## Suites

Un texte.

@cours suites-numeriques, limites-continuite
@exercices
- Suite récurrente uₙ₊₁ = √(2 + uₙ)
- Méthode de Héron

- Une puce ordinaire

## La veille

Dormir.
`;

function formulas(markdown: string) {
  const found: string[] = [];
  visit(unified().use(remarkParse).use(remarkMath).parse(normalizeMath(markdown)), (node) => {
    if (node.type === "math" || node.type === "inlineMath") found.push((node as { value: string }).value);
  });
  return found;
}

describe("parseGuide", () => {
  const page = parseGuide("partiels", SOURCE);

  it("lit l'en-tête, l'introduction et les parties", () => {
    expect(page).toMatchObject({ slug: "partiels", title: "Partiels", position: 1, levels: ["L1", "MPSI"], updated: "2026-12-26" });
    expect(page.intro).toBe("Introduction.");
    expect(page.sections.map((section) => section.title)).toEqual(["Suites", "La veille"]);
  });

  it("sépare le texte, le cours et les exercices d'une partie", () => {
    const [suites, veille] = page.sections;
    expect(suites.notes).toEqual(["suites-numeriques", "limites-continuite"]);
    expect(suites.exercises).toEqual(["Suite récurrente uₙ₊₁ = √(2 + uₙ)", "Méthode de Héron"]);
    expect(suites.text).toBe("Un texte.\n\n- Une puce ordinaire");
    expect(veille).toEqual({ title: "La veille", text: "Dormir.", notes: [], exercises: [], bank: null });
  });

  it("refuse un en-tête incomplet ou une ligne inconnue", () => {
    for (const field of HEADER) expect(() => parseGuide("x", SOURCE.replace(`${field}\n`, ""))).toThrow(/il manque/);
    expect(() => parseGuide("x", SOURCE.replace("@exercices", "@exercice"))).toThrow(/ligne inconnue/);
    expect(() => parseGuide("x", "Sans en-tête")).toThrow(/en-tête/);
  });

  it("garde l'ordre de la page et omet ce que l'API ne connaît pas ou n'a pas publié", () => {
    const [suites] = page.sections;
    const notes = [
      { slug: "limites-continuite", published: true },
      { slug: "suites-numeriques", published: true },
    ];
    expect(notesOf(suites, notes).map((note) => note.slug)).toEqual(["suites-numeriques", "limites-continuite"]);
    expect(notesOf(suites, [{ slug: "suites-numeriques", published: false }])).toEqual([]);
    expect(exercisesOf(suites, [{ title_text: "Méthode de Héron" }, { title_text: "Autre" }])).toHaveLength(1);
  });
});

describe("banques publiques", () => {
  it("donne les exercices d'une partie, dans l'ordre de leurs numéros", () => {
    const [section] = parseGuide("banque", SOURCE.replace("Dormir.", "@banque ccinp 9-11")).sections.slice(1);
    expect(section).toMatchObject({ text: "", bank: { name: "ccinp", from: 9, to: 11 } });
    const exercises = [11, 12, 10, 2].map((bank_number) => ({ bank: "ccinp", bank_number }));
    expect(bankOf(section, [...exercises, { bank: "", bank_number: null }]).map((item) => item.bank_number)).toEqual([10, 11]);
    expect(bankOf(parseGuide("partiels", SOURCE).sections[0], exercises)).toEqual([]);
  });

  it("a une page par banque, qui en couvre tous les numéros une seule fois", () => {
    for (const [name, banque] of Object.entries(BANQUES)) {
      const page = guide(banque.page.replace("/reviser/", ""));
      const parts = page!.sections.flatMap(({ bank }) => bank ?? []);
      expect(parts.every((part) => part.name === name)).toBe(true);
      expect(parts.map(({ from }) => from)).toEqual([1, ...parts.slice(0, -1).map(({ to }) => to + 1)]);
      expect(parts.at(-1)?.to).toBe(112);
    }
  });

  it("nomme un exercice par son numéro", () => {
    expect(repere({ bank: "ccinp", bank_number: 41 })).toBe("CCINP 41");
    expect(repere({ bank: "", bank_number: null })).toBeNull();
  });

  it("passe après les autres dans une liste de tous niveaux", () => {
    const list = [1, 2].flatMap((n) => [{ bank: "ccinp", bank_number: n }, { bank: "", bank_number: null, id: n }]);
    expect(banquesApres(list)).toEqual([list[1], list[3], list[0], list[2]]);
  });
});

describe("pages de révision et outils du site", () => {
  const pages = [...guides(), ...tools()];

  it("se rangent dans l'ordre, chacune à son adresse", () => {
    expect(guides().map((page) => page.position)).toEqual(guides().map((_, index) => index + 1));
    expect(new Set(pages.map((page) => page.slug)).size).toBe(pages.length);
    expect(guide("partiels-l1")?.title).toContain("L1");
    expect(guide("inconnu")).toBeNull();
    expect([guidePath("partiels-l1"), toolPath("pgcd")]).toEqual(["/reviser/partiels-l1", "/outils/pgcd"]);
    expect(guidesFor("L1").map((page) => page.slug)).toEqual(["partiels-l1"]);
  });

  it("ont un titre et un résumé que Google affiche en entier", () => {
    for (const page of pages) {
      expect(page.seoTitle.length, page.slug).toBeLessThanOrEqual(60);
      expect(page.description.length, page.slug).toBeGreaterThanOrEqual(110);
      expect(page.description.length, page.slug).toBeLessThanOrEqual(160);
      expect(page.updated, page.slug).toMatch(/^\d{4}-\d{2}-\d{2}$/);
    }
  });

  it("n'ont que des formules que KaTeX rend en mode strict", () => {
    for (const page of pages) {
      for (const text of [page.intro, ...page.sections.map((section) => section.text)]) {
        for (const formula of formulas(text)) {
          expect(
            () => katex.renderToString(formula, { throwOnError: true, strict: "error", macros: { ...MACROS } }),
            `${page.slug} : ${formula}`,
          ).not.toThrow();
        }
      }
    }
  });

  it("n'ont pas deux parties du même nom : leurs ancres se confondraient", () => {
    for (const page of pages) {
      const titles = page.sections.map((section) => section.title);
      expect(new Set(titles).size, page.slug).toBe(titles.length);
    }
  });
});
