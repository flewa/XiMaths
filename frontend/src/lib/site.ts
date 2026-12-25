// Réglages du site partagés par le serveur et le navigateur.

/** Adresse publique du site, pour les liens absolus (SEO, partage). */
export const SITE_URL = process.env.NEXT_PUBLIC_SITE_URL ?? "http://localhost:3000";

export const SITE_DESCRIPTION =
  "Exercices de mathématiques du supérieur, de la licence au master et en prépa. Envoie ta copie en photo : des étudiants la corrigent.";

export type Theme = "system" | "light" | "dark";
export const THEME_COOKIE = "theme";
/** « toujours » : jouer les animations même si l'appareil demande de les couper (lib/mouvement.ts). */
export const MOUVEMENT_COOKIE = "mouvement";
/** Pages dont l'explication a été lue (PageIntro) : identifiants séparés par des points. */
export const SEEN_COOKIE = "vu";
/** Image de partage (app/opengraph-image.png), à redonner aux pages qui définissent leur
 * propre openGraph : celui-ci remplace celui de la mise en page, image comprise. */
export const SHARE_IMAGE = {
  url: "/opengraph-image.png",
  width: 1200,
  height: 630,
  alt: "XiMaths : des exercices de maths du supérieur, et ta copie corrigée par des étudiants.",
};

/** Comptes officiels de XiMaths : déclarés aux moteurs (sameAs) et liés en pied de page.
 * Ils aident Google à rattacher le nom « XiMaths » au site. */
export const SOCIAL_PROFILES = [{ label: "YouTube", url: "https://www.youtube.com/@Ximathsfr" }];

/** Sans choix dans les réglages, le site est sombre. */
export const DEFAULT_THEME: Theme = "dark";

// En-têtes que proxy.ts ajoute à la demande, pour la mise en page.
export const NONCE_HEADER = "x-nonce";
export const LANGUAGE_HEADER = "x-langue";

export type Language = "fr" | "en";

/** Les pages anglaises sont toutes sous /en. */
export function languageOf(pathname: string): Language {
  return pathname === "/en" || pathname.startsWith("/en/") ? "en" : "fr";
}

/** Les textes et les premiers exercices sont signés du site : une organisation, pas quelqu'un. */
export const EDITORS = { "@type": "Organization", name: "Rédaction XiMaths", url: SITE_URL };

/** Un auteur, pour les données lues par les moteurs de recherche. */
export function authorData(username: string) {
  return username.toLowerCase() === "ximaths" ? EDITORS : { "@type": "Person", name: username };
}
