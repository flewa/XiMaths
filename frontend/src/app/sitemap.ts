import type { MetadataRoute } from "next";

import { fetchSitemap } from "@/lib/api";
import { englishNotes, englishPath, englishVersionOf, frenchPathOf } from "@/lib/english-notes";
import { pdfPath } from "@/lib/fiches-pdf";
import { guidePath, guides, toolPath, tools } from "@/lib/guides";
import { chapterPath, levelPath } from "@/lib/seo-pages";
import { SITE_URL } from "@/lib/site";

// Construit à chaque lecture, pas une fois pour toutes au moment du build : l'API n'est pas
// joignable pendant le build, et le plan resterait réduit aux pages fixes pendant une heure
// après chaque mise à jour. Les robots le lisent quelques fois par jour : trois requêtes légères.
export const dynamic = "force-dynamic";

const PAGES = ["", "/exercices", "/chapitres", "/reviser", "/defi", "/classements", "/badges", "/exercice-de-la-semaine", "/professeurs", "/cgu", "/confidentialite", "/mentions-legales"];

export default async function sitemap(): Promise<MetadataRoute.Sitemap> {
  // Les pages anglaises sont des fichiers du site : elles n'attendent pas l'API. Chacune déclare
  // la page française qu'elle traduit, et inversement plus bas.
  const english: MetadataRoute.Sitemap = [
    { url: `${SITE_URL}/en`, alternates: { languages: { fr: `${SITE_URL}/rappels`, en: `${SITE_URL}/en` } } },
    ...englishNotes().map((note) => ({
      url: `${SITE_URL}${englishPath(note.slug)}`,
      alternates: { languages: { fr: `${SITE_URL}${frenchPathOf(note)}`, en: `${SITE_URL}${englishPath(note.slug)}` } },
    })),
  ];
  const pages: MetadataRoute.Sitemap = [
    ...PAGES.map((path) => ({ url: `${SITE_URL}${path}` })),
    // Pages de révision et outils : des fichiers du site, eux aussi, avec leur date de relecture.
    ...guides().map((guide) => ({ url: `${SITE_URL}${guidePath(guide.slug)}`, lastModified: guide.updated })),
    ...tools().map((tool) => ({ url: `${SITE_URL}${toolPath(tool.slug)}`, lastModified: tool.updated })),
    ...english,
  ];
  const translated = (path: string, slug: string) => {
    const en = englishVersionOf(slug);
    return en ? { alternates: { languages: { fr: `${SITE_URL}${path}`, en: `${SITE_URL}${en}` } } } : {};
  };
  try {
    const { exercises, levels, topics, courseNotes, demonstrations, articles } = await fetchSitemap();
    return [
      ...pages,
      // Les pages d'entrée : ce que cherchent les élèves (« exercices MPSI », « exercices de probabilités »).
      ...levels.map((level) => ({ url: `${SITE_URL}${levelPath(level.code)}` })),
      // Chapitres et notions ; une notion encore vide n'a rien à montrer.
      ...topics
        .filter((topic) => topic.exercises > 0)
        .map((topic) => ({ url: `${SITE_URL}${chapterPath(topic.slug)}` })),
      // Rappels de cours publiés par l'équipe ; aucun tant qu'ils sont en relecture.
      ...(courseNotes.length > 0 ? [{ url: `${SITE_URL}/rappels` }, { url: `${SITE_URL}/fiches-revision` }] : []),
      // Les fiches en PDF aussi : on les cherche telles quelles (« formulaire trigonométrie pdf »).
      ...[...courseNotes, ...demonstrations]
        .filter((note) => pdfPath(note.slug))
        .map((note) => ({ url: `${SITE_URL}${pdfPath(note.slug)}`, lastModified: note.updated_at })),
      ...courseNotes.map((note) => ({
        url: `${SITE_URL}/rappels/${note.slug}`,
        lastModified: note.updated_at,
        ...translated(`/rappels/${note.slug}`, note.slug),
      })),
      ...(demonstrations.length > 0 ? [{ url: `${SITE_URL}/demonstrations` }] : []),
      ...demonstrations.map((note) => ({
        url: `${SITE_URL}/demonstrations/${note.slug}`,
        lastModified: note.updated_at,
        ...translated(`/demonstrations/${note.slug}`, note.slug),
      })),
      ...(articles.length > 0 ? [{ url: `${SITE_URL}/articles` }] : []),
      ...articles.map((note) => ({
        url: `${SITE_URL}/articles/${note.slug}`,
        lastModified: note.updated_at,
        ...translated(`/articles/${note.slug}`, note.slug),
      })),
      ...exercises.map((exercise) => ({
        url: `${SITE_URL}/exercices/${exercise.id}`,
        lastModified: exercise.updated_at,
      })),
    ];
  } catch (error) {
    // API injoignable : les pages fixes seules, le plan complet à la lecture suivante.
    console.error(error);
    return pages;
  }
}
