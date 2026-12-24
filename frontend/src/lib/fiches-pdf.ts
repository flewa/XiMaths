import manifest from "./fiches-pdf.json";

/** Fiches de révision en PDF, composées en LaTeX par scripts/fiches-pdf.mjs dans public/fiches-pdf/. */
const PDFS: Record<string, { hash: string; path: string }> = manifest;

/** L'adresse du PDF d'une fiche ou d'une démonstration, ou null s'il n'existe pas. */
export function pdfPath(slug: string) {
  return slug in PDFS ? `/fiches-pdf/${slug}.pdf` : null;
}

/** Le haut de la première page d'une fiche de cours, en image (même script), ou null. */
export function sheetPreview(slug: string) {
  return PDFS[slug]?.path.startsWith("/rappels/") ? { src: `/apercus/${slug}.webp`, width: 440, height: 520 } : null;
}
