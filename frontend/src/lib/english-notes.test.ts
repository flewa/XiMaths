import { existsSync } from "node:fs";
import { join } from "node:path";

import katex from "katex";
import remarkMath from "remark-math";
import remarkParse from "remark-parse";
import { unified } from "unified";
import { visit } from "unist-util-visit";
import { describe, expect, it } from "vitest";

import { normalizeMath } from "@/components/MathMarkdown";

import { englishNotes, englishVersionOf, frenchPathOf, languages, parseEnglishNote } from "./english-notes";
import { MACROS } from "./katex-macros";

// Les fiches et démonstrations françaises, écrites côté serveur (backend/courses/notes/).
const NOTES = join(__dirname, "../../../backend/courses/notes");

function formulas(markdown: string) {
  const tree = unified().use(remarkParse).use(remarkMath).parse(normalizeMath(markdown));
  const found: string[] = [];
  visit(tree, (node) => {
    if (node.type === "math" || node.type === "inlineMath") found.push((node as { value: string }).value);
  });
  return found;
}

describe("version anglaise des fiches", () => {
  const notes = englishNotes();

  it("a ses dix premiers textes", () => {
    expect(notes.length).toBeGreaterThanOrEqual(10);
    expect(new Set(notes.map((note) => note.slug)).size).toBe(notes.length);
  });

  it("traduit chacune une fiche ou une démonstration française qui existe, une seule fois", () => {
    for (const note of notes) {
      const folders = { proof: ["demonstrations"], article: ["articles"], sheet: ["sup", "spe", "licence"] }[note.kind];
      expect(folders.some((folder) => existsSync(join(NOTES, folder, `${note.french}.md`))), note.slug).toBe(true);
    }
    expect(new Set(notes.map((note) => note.french)).size).toBe(notes.length);
  });

  it("relie les deux langues dans les deux sens", () => {
    for (const note of notes) {
      expect(englishVersionOf(note.french)).toBe(`/en/${note.slug}`);
      expect(languages(note)).toEqual({ fr: frenchPathOf(note), en: `/en/${note.slug}` });
    }
    expect(englishVersionOf("une-fiche-sans-traduction")).toBeNull();
  });

  it("ne renvoie qu'à des pages anglaises qui existent", () => {
    const slugs = new Set(notes.map((note) => note.slug));
    for (const note of notes) {
      for (const [, target] of note.body.matchAll(/\]\(\/en\/([^)#\s]+)\)/g)) {
        expect(slugs.has(target), `${note.slug} → /en/${target}`).toBe(true);
      }
    }
  });

  it("n'a que des formules que KaTeX rend en mode strict", () => {
    for (const note of notes) {
      for (const formula of formulas(note.body)) {
        expect(
          () => katex.renderToString(formula, { throwOnError: true, strict: "error", macros: { ...MACROS } }),
          `${note.slug} : ${formula}`,
        ).not.toThrow();
      }
    }
  });

  it("refuse un en-tête incomplet ou une nature inconnue", () => {
    expect(() => parseEnglishNote("x", "---\ntitle: X\n---\nBody")).toThrow(/kind/);
    expect(() =>
      parseEnglishNote("x", "---\ntitle: X\nkind: essay\nfrench: y\nlevels: L1\ndescription: D\n---\nBody"),
    ).toThrow(/sheet, proof ou article/);
  });

  it("relie un article anglais à l'article français", () => {
    const note = parseEnglishNote(
      "pivot-method",
      "---\ntitle: Pivot method\nkind: article\nfrench: methode-du-pivot\nlevels: L1\ndescription: D\n---\nBody",
    );
    expect(frenchPathOf(note)).toBe("/articles/methode-du-pivot");
  });

  it("garde un titre qui contient un deux-points", () => {
    const note = parseEnglishNote(
      "x",
      "---\ntitle: Rolle's theorem: proof\nkind: proof\nfrench: y\nlevels: L1\ndescription: D\n---\nBody",
    );
    expect(note.title).toBe("Rolle's theorem: proof");
  });
});
