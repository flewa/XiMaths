import type { MetadataRoute } from "next";

import { SITE_URL } from "@/lib/site";

// Pages personnelles ou de travail : rien à indexer.
const PRIVATE = [
  "/api/",
  "/evaluations",
  "/decisions",
  "/desabonnement",
  "/entrainement",
  "/exercices/nouveau",
  "/mot-de-passe",
  "/notifications",
  "/photos/",
  "/progression",
  "/questions",
  "/recherche",
  "/reglages",
  "/relectures",
  "/signalements",
  "/verifier-email",
];

// Variantes sans valeur pour un moteur : chaque niveau × chaque semaine des classements, les
// résultats de recherche et les filtres croisés du catalogue. Google en explorait des centaines
// sans les indexer, au lieu des exercices. La page /classements elle-même reste explorée.
const VARIANTS = [
  "/classements?",
  ...["q", "chapitre", "difficulte"].flatMap((name) => [`/exercices?${name}=`, `/exercices?*&${name}=`]),
];

export default function robots(): MetadataRoute.Robots {
  return {
    rules: { userAgent: "*", allow: "/", disallow: [...PRIVATE, ...VARIANTS] },
    sitemap: `${SITE_URL}/sitemap.xml`,
  };
}
