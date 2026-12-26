import { readFileSync, readdirSync } from "node:fs";
import { join } from "node:path";

import katex from "katex";
import remarkMath from "remark-math";
import remarkParse from "remark-parse";
import { unified } from "unified";
import { visit } from "unist-util-visit";
import { describe, expect, it } from "vitest";

import { normalizeMath } from "@/lib/markdown";
import { MACROS } from "@/lib/katex-macros";

import type { CourseNoteSummary } from "./api";
import {
  CONVENTIONS,
  aboutTopics,
  forLevel,
  frenchSpacing,
  isFormulaSheet,
  neighbours,
  newestFirst,
  notePath,
  outline,
  programList,
  proofSections,
} from "./course-notes";

// Les fiches et les démonstrations de la rédaction, écrites côté serveur (backend/courses/notes/).
const NOTES = join(__dirname, "../../../backend/courses/notes");

function notes() {
  return ["sup", "spe", "licence", "demonstrations"].flatMap((cycle) =>
    readdirSync(join(NOTES, cycle))
      .filter((name) => name.endsWith(".md"))
      .map((name) => ({ name: `${cycle}/${name}`, text: readFileSync(join(NOTES, cycle, name), "utf8") })),
  );
}

/** Formules d'un texte telles que le site les lit, et texte resté hors formule. */
function parse(markdown: string) {
  const tree = unified().use(remarkParse).use(remarkMath).parse(normalizeMath(markdown));
  const formulas: string[] = [];
  const text: string[] = [];
  visit(tree, (node) => {
    if (node.type === "math" || node.type === "inlineMath") formulas.push((node as { value: string }).value);
    else if (node.type === "text") text.push((node as { value: string }).value);
  });
  return { formulas, text };
}

function render(formula: string) {
  katex.renderToString(formula, { throwOnError: true, strict: "error", macros: { ...MACROS } });
}

describe("fiches de rappels de cours", () => {
  const all = notes();

  it("existent", () => {
    expect(all.length).toBeGreaterThan(0);
  });

  it.each(all)("$name : chaque formule passe dans KaTeX, et aucun $ ne reste hors formule", ({ text }) => {
    const body = text.slice(text.indexOf("\n---\n") + 5);
    // Le texte tel que la page le rend, espaces insécables comprises.
    const parsed = parse(frenchSpacing(body));
    expect(parsed.formulas.length).toBeGreaterThan(0);
    for (const formula of parsed.formulas) expect(() => render(formula), formula).not.toThrow();
    expect(parsed.text.filter((value) => value.includes("$"))).toEqual([]);
  });

  it("les conventions du sommaire passent aussi dans KaTeX", () => {
    for (const formula of parse(CONVENTIONS).formulas) expect(() => render(formula), formula).not.toThrow();
  });
});

describe("frenchSpacing", () => {
  it("met une espace insécable devant la ponctuation haute, jamais dans une formule", () => {
    expect(frenchSpacing("Soit $x \\in \\{ y : y > 0 \\}$ : alors ; vrai ? oui !")).toBe(
      "Soit $x \\in \\{ y : y > 0 \\}$\u00a0: alors\u00a0; vrai\u00a0? oui\u00a0!",
    );
    expect(frenchSpacing("> $$\n> a : b\n> $$\nFin :")).toBe("> $$\n> a : b\n> $$\nFin\u00a0:");
  });
});

describe("articles", () => {
  it("ont leur propre adresse", () => {
    expect(notePath({ slug: "methode-du-pivot", kind: "article" })).toBe("/articles/methode-du-pivot");
  });

  it("se lisent du plus récent au plus ancien, sans changer la liste reçue", () => {
    const list = [{ position: 1, slug: "a" }, { position: 3, slug: "c" }, { position: 2, slug: "b" }];
    expect(newestFirst(list).map((item) => item.slug)).toEqual(["c", "b", "a"]);
    expect(list.map((item) => item.slug)).toEqual(["a", "c", "b"]);
  });
});

describe("démonstrations", () => {
  const proof = (slug: string, status: CourseNoteSummary["status"]) =>
    ({ slug, kind: "demonstration", status }) as CourseNoteSummary;

  it("ont leur propre adresse", () => {
    expect(notePath(proof("lemme-des-noyaux", "au-programme"))).toBe("/demonstrations/lemme-des-noyaux");
    expect(notePath({ slug: "polynomes", kind: "fiche" })).toBe("/rappels/polynomes");
  });

  it("se rangent en théorèmes du cours, puis hors programme", () => {
    const list = [proof("a", "au-programme"), proof("b", "hors-programme"), proof("c", "preuve-hors-programme")];
    expect(proofSections(list).map((section) => [section.id, section.proofs.map((item) => item.slug)])).toEqual([
      ["cours", ["a", "c"]],
      ["hors-programme", ["b"]],
    ]);
    expect(proofSections([proof("b", "hors-programme")]).map((section) => section.id)).toEqual(["hors-programme"]);
  });
});

describe("neighbours", () => {
  const note = (slug: string, cycle: "sup" | "spe") => ({ slug, cycle }) as CourseNoteSummary;
  const list = [note("a", "sup"), note("b", "sup"), note("c", "spe"), note("d", "spe")];

  it("reste dans le cycle de la fiche", () => {
    expect(neighbours(list, "b")).toEqual({ previous: list[0], next: null });
    expect(neighbours(list, "c")).toEqual({ previous: null, next: list[3] });
    expect(neighbours(list, "z")).toEqual({ previous: null, next: null });
  });
});

describe("outline", () => {
  it("relève les titres de niveau 2, hors formules, avec des ancres uniques", () => {
    const text = [
      "Intro.",
      "## Conjugué et module",
      "$$",
      "## pas un titre",
      "$$",
      "### Sous-partie ignorée",
      "## Le cas $n = 2$",
      "## Conjugué et module",
    ].join("\n");
    expect(outline(text)).toEqual([
      { id: "conjugue-et-module", title: "Conjugué et module" },
      { id: "le-cas-n-2", title: "Le cas $n = 2$" },
      { id: "conjugue-et-module-2", title: "Conjugué et module" },
    ]);
  });

  it("couvre chaque titre des fiches réelles", () => {
    for (const { name, text } of notes()) {
      const headings = text.split("\n").filter((line) => line.startsWith("## ")).length;
      expect(outline(text).length, name).toBe(headings);
    }
  });
});

describe("programmes", () => {
  const notes = [
    { slug: "a", programs: "MPSI, MP2I, PCSI", topic: "derivation" },
    { slug: "b", programs: "MP, MPI, L2", topic: "reduction" },
    { slug: "c", programs: "MPSI", topic: "reduction" },
  ];

  it("lit la liste des filières et filtre par niveau", () => {
    expect(programList(notes[0])).toEqual(["MPSI", "MP2I", "PCSI"]);
    expect(forLevel(notes, "MPSI").map((note) => note.slug)).toEqual(["a", "c"]);
    expect(forLevel(notes, "L2").map((note) => note.slug)).toEqual(["b"]);
    expect(forLevel(notes, "MP")).toEqual([notes[1]]); // « MP » ne prend pas « MPSI »
  });

  it("donne à la MPI le cours de MP et à la PTSI celui de PCSI, dont elles partagent le programme", () => {
    const shared = ["PCSI", "PTSI, L1", "MP, L2", "MPSI"].map((programs, index) => ({ slug: "abcd"[index], programs }));
    expect(forLevel(shared, "PTSI").map((item) => item.slug)).toEqual(["a", "b"]);
    expect(forLevel(shared, "PCSI").map((item) => item.slug)).toEqual(["a"]);
    expect(forLevel(shared, "MPI").map((item) => item.slug)).toEqual(["c"]);
  });

  it("garde les textes des notions demandées, dans leur ordre", () => {
    expect(aboutTopics(notes, ["reduction", "derivation"]).map((note) => note.slug)).toEqual(["b", "c", "a"]);
  });
});

describe("formulaires", () => {
  it("se reconnaissent à leur nom de fichier, pas au mot « usuel » du titre", () => {
    expect(isFormulaSheet({ slug: "formulaire-trigonometrie" })).toBe(true);
    expect(isFormulaSheet({ slug: "derivees-primitives-usuelles" })).toBe(true);
    expect(isFormulaSheet({ slug: "fonctions-usuelles" })).toBe(false);
    expect(isFormulaSheet({ slug: "structures-algebriques" })).toBe(false);
  });
});
