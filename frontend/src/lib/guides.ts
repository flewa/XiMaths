import { readFileSync, readdirSync } from "node:fs";
import { join } from "node:path";

import type { CourseNoteSummary, ExerciseSummary } from "./api";

// Pages de révision (/reviser/…) : pour une échéance (partiels, écrits, oraux, rentrée, colles), les
// chapitres à reprendre, ce qu'il faut savoir refaire et les exercices qui vont avec. Des fichiers
// Markdown + LaTeX dans content/reviser/, lus sur le serveur.
//
// Sous le texte d'une partie, ces lignes appellent le contenu du site :
//
//     @cours suites-numeriques, limites-continuite     fiches, démonstrations ou articles (slugs)
//     @exercices                                       puis un titre d'exercice par ligne « - »
//     @banque ccinp 1-58                               les exercices d'une banque publique, numérotés
//
// Les outils de calcul (/outils/…) ont le même format, dans content/outils/ : le texte vient sous le
// calcul.
//
// Un texte retiré ou encore en brouillon, un exercice renommé : la page l'omet. Un test du backend
// (courses/tests.py) vérifie que tout ce que ces fichiers citent existe.

export type GuideSection = {
  title: string;
  /** Markdown et LaTeX. */
  text: string;
  /** Slugs de fiches, de démonstrations ou d'articles. */
  notes: string[];
  /** Titres d'exercices, formules en clair (`title_text`). */
  exercises: string[];
  /** Une partie d'une banque publique (lib/banques.ts), du premier au dernier numéro. */
  bank: { name: string; from: number; to: number } | null;
};

export type Guide = {
  slug: string;
  title: string;
  /** Titre et résumé pour les moteurs de recherche. */
  seoTitle: string;
  description: string;
  position: number;
  /** Codes des niveaux dont la page mène à celle-ci. */
  levels: string[];
  /** Notion ou chapitre qui donne son dessin à la page. */
  topic: string;
  /** Dernière relecture (AAAA-MM-JJ). */
  updated: string;
  intro: string;
  sections: GuideSection[];
};

const FIELDS = ["titre", "titre_seo", "description", "ordre", "niveaux", "notion", "relu"] as const;

const words = (value: string) =>
  value
    .split(",")
    .map((word) => word.trim())
    .filter(Boolean);

function parseSection(slug: string, source: string): GuideSection {
  const [title, ...lines] = source.split("\n");
  const section: GuideSection = { title: title.trim(), text: "", notes: [], exercises: [], bank: null };
  const text: string[] = [];
  let list = false;
  for (const line of lines) {
    const bank = /^@banque (\w+) (\d+)-(\d+)$/.exec(line);
    if (line.startsWith("@cours ")) {
      section.notes.push(...words(line.slice(7)));
    } else if (line.trim() === "@exercices") {
      list = true;
    } else if (bank) {
      section.bank = { name: bank[1], from: Number(bank[2]), to: Number(bank[3]) };
    } else if (line.startsWith("@")) {
      throw new Error(`${slug} : ligne inconnue « ${line} ».`);
    } else if (list && line.startsWith("- ")) {
      section.exercises.push(line.slice(2).trim());
    } else if (list && line.trim() === "") {
      list = section.exercises.length === 0;
    } else {
      text.push(line);
    }
  }
  section.text = text.join("\n").trim();
  return section;
}

/** Une page de révision lue depuis son fichier ; Error si l'en-tête est incomplet. */
export function parseGuide(slug: string, source: string): Guide {
  const header = /^---\n([\s\S]*?)\n---\n/.exec(source);
  if (!header) throw new Error(`${slug} : l'en-tête manque ou n'est pas fermé.`);
  const fields: Record<string, string> = {};
  for (const line of header[1].split("\n")) {
    const colon = line.indexOf(":");
    if (colon > 0) fields[line.slice(0, colon).trim()] = line.slice(colon + 1).trim();
  }
  for (const field of FIELDS) {
    if (!fields[field]) throw new Error(`${slug} : il manque « ${field} » dans l'en-tête.`);
  }
  const [intro, ...sections] = source.slice(header[0].length).split(/^## /m);
  return {
    slug,
    title: fields.titre,
    seoTitle: fields.titre_seo,
    description: fields.description,
    position: Number(fields.ordre),
    levels: words(fields.niveaux),
    topic: fields.notion,
    updated: fields.relu,
    intro: intro.trim(),
    sections: sections.map((section) => parseSection(slug, section)),
  };
}

/** Les pages d'un dossier, dans leur ordre. En production, les fichiers ne changent pas entre deux
 * mises en ligne : lus une seule fois. */
function shelf(directory: string) {
  let known: Guide[] | undefined;
  return () => {
    if (known && process.env.NODE_ENV === "production") return known;
    known = readdirSync(directory)
      .filter((name) => name.endsWith(".md"))
      .map((name) => parseGuide(name.slice(0, -3), readFileSync(join(directory, name), "utf8")))
      .sort((a, b) => a.position - b.position);
    return known;
  };
}

/** Toutes les pages de révision, dans leur ordre. */
export const guides = shelf(join(process.cwd(), "content/reviser"));

/** Les outils de calcul. Leur adresse suit le nom du fichier : il faut une page du même nom dans
 * src/app/outils/. */
export const tools = shelf(join(process.cwd(), "content/outils"));

export function guide(slug: string) {
  return guides().find((item) => item.slug === slug) ?? null;
}

export function toolPath(slug: string) {
  return `/outils/${slug}`;
}

export function guidePath(slug: string) {
  return `/reviser/${slug}`;
}

/** Les pages de révision proposées sur la page d'un niveau. */
export function guidesFor(code: string) {
  return guides().filter((item) => item.levels.includes(code));
}

/** Les textes publiés d'une partie, dans l'ordre où elle les cite. */
export function notesOf<T extends Pick<CourseNoteSummary, "slug" | "published">>(section: GuideSection, notes: T[]) {
  return section.notes.flatMap((slug) => notes.find((note) => note.slug === slug && note.published) ?? []);
}

/** Les exercices d'une partie, dans l'ordre où elle les cite. */
export function exercisesOf<T extends Pick<ExerciseSummary, "title_text">>(section: GuideSection, exercises: T[]) {
  return section.exercises.flatMap((title) => exercises.find((exercise) => exercise.title_text === title) ?? []);
}

/** La partie d'une banque publique que cite une section, dans l'ordre des numéros. */
export function bankOf<T extends Pick<ExerciseSummary, "bank" | "bank_number">>({ bank }: GuideSection, exercises: T[]) {
  if (!bank) return [];
  return exercises
    .filter((item) => item.bank === bank.name && item.bank_number !== null && item.bank_number >= bank.from && item.bank_number <= bank.to)
    .sort((a, b) => a.bank_number! - b.bank_number!);
}
