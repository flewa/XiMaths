import { readFileSync, readdirSync } from "node:fs";
import { join } from "node:path";

// Version anglaise des fiches les plus recherchées : des fichiers Markdown + LaTeX dans
// content/en/, lus sur le serveur. Chaque texte nomme la fiche ou la démonstration française
// qu'il traduit (`french`), pour que les deux pages se déclarent l'une l'autre à Google (hreflang).

export type EnglishNote = {
  slug: string;
  title: string;
  /** « sheet » : formulaire ou résumé de cours ; « proof » : démonstration ; « article » : article. */
  kind: "sheet" | "proof" | "article";
  /** Slug de la fiche (/rappels/…), de la démonstration (/demonstrations/…) ou de l'article
   * (/articles/…) français. */
  french: string;
  levels: string;
  description: string;
  /** Dernière mise à jour (AAAA-MM-JJ), écrite par scripts/dates-anglais.mjs. */
  updated: string | null;
  body: string;
};

const DIRECTORY = join(process.cwd(), "content/en");
const FIELDS = ["title", "kind", "french", "levels", "description"] as const;
// Dans cet ordre sur la page /en.
const KINDS: EnglishNote["kind"][] = ["sheet", "proof", "article"];

/** Un texte lu depuis son fichier ; Error si l'en-tête est incomplet. */
export function parseEnglishNote(slug: string, text: string): EnglishNote {
  if (!text.startsWith("---\n")) throw new Error(`${slug} : l'en-tête manque.`);
  const end = text.indexOf("\n---\n", 4);
  if (end < 0) throw new Error(`${slug} : l'en-tête n'est pas fermé.`);
  const fields: Record<string, string> = {};
  for (const line of text.slice(4, end).split("\n")) {
    // Au premier deux-points seulement : un titre peut en contenir.
    const colon = line.indexOf(":");
    if (colon > 0) fields[line.slice(0, colon).trim()] = line.slice(colon + 1).trim();
  }
  for (const field of FIELDS) {
    if (!fields[field]) throw new Error(`${slug} : il manque « ${field} » dans l'en-tête.`);
  }
  if (!KINDS.includes(fields.kind as EnglishNote["kind"])) throw new Error(`${slug} : « kind » vaut sheet, proof ou article.`);
  return {
    slug,
    title: fields.title,
    kind: fields.kind as EnglishNote["kind"],
    french: fields.french,
    levels: fields.levels,
    description: fields.description,
    updated: fields.updated ?? null,
    body: text.slice(end + 5).trim() + "\n",
  };
}

/** Tous les textes anglais : les formulaires, les démonstrations, puis les articles, par titre. */
export function englishNotes(): EnglishNote[] {
  if (process.env.NODE_ENV !== "production") return readNotes();
  return (known ??= readNotes());
}

// Les fichiers ne changent pas entre deux mises en ligne : lus une seule fois.
let known: EnglishNote[] | undefined;

function readNotes(): EnglishNote[] {
  return readdirSync(DIRECTORY)
    .filter((name) => name.endsWith(".md"))
    .map((name) => parseEnglishNote(name.slice(0, -3), readFileSync(join(DIRECTORY, name), "utf8")))
    .sort((a, b) => KINDS.indexOf(a.kind) - KINDS.indexOf(b.kind) || a.title.localeCompare(b.title, "en"));
}

export function englishNote(slug: string) {
  return englishNotes().find((note) => note.slug === slug) ?? null;
}

export function englishPath(slug: string) {
  return `/en/${slug}`;
}

/** L'adresse de la page française que le texte traduit. */
export function frenchPathOf(note: Pick<EnglishNote, "kind" | "french">) {
  const folder = { sheet: "rappels", proof: "demonstrations", article: "articles" }[note.kind];
  return `/${folder}/${note.french}`;
}

/** L'adresse de la version anglaise d'une fiche ou démonstration française, s'il y en a une. */
export function englishVersionOf(frenchSlug: string) {
  const note = englishNotes().find((item) => item.french === frenchSlug);
  return note ? englishPath(note.slug) : null;
}

/** Les deux langues d'une même page, pour les balises hreflang. */
export function languages(note: Pick<EnglishNote, "slug" | "kind" | "french">) {
  return { fr: frenchPathOf(note), en: englishPath(note.slug) };
}
