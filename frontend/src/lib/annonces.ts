// Mesure des annonces de XiMaths dans ChatGPT : le pixel d'OpenAI, chargé seulement avec l'accord
// du visiteur. Documentation : https://developers.openai.com/ads/measurement-pixel

/** La réponse du visiteur ; sans réponse, rien n'est chargé et la question reste affichée. */
export type Accord = "oui" | "non";
export const ACCORD_COOKIE = "annonces";
// Six mois, puis on redemande : la durée que recommande la CNIL.
const SIX_MOIS = 15_552_000;

const SDK = "https://bzrcdn.openai.com/sdk/oaiq.min.js";
/** Ce que la CSP doit laisser passer (voir proxy.ts) : l'envoi, les réglages du pixel, l'image de secours. */
export const SOURCES_PIXEL = {
  connect: "https://bzr.openai.com https://bzrcdn.openai.com",
  img: "https://bzr.openai.com",
};

type Oaiq = ((...args: unknown[]) => void) & { q?: unknown[] };
declare global {
  interface Window {
    oaiq?: Oaiq;
  }
}

export function lireAccord(valeur: string | undefined): Accord | null {
  return valeur === "oui" || valeur === "non" ? valeur : null;
}

/** Le pixel envoie le chemin de la page : jamais celui d'une page d'envoi de photos, qui porte un jeton. */
export function pageMesurable(pathname: string) {
  return !pathname.startsWith("/photos/");
}

/** Le numéro du clic sur l'annonce, dans l'adresse d'arrivée. Le SDK ne le lit que sur la page où il se
 * charge : sans cette copie, il serait perdu pour qui change de page avant de répondre. En mémoire
 * seulement : rien n'est déposé sur l'appareil avant l'accord. */
const clic = typeof window === "undefined" ? null : new URLSearchParams(window.location.search).get("oppref");

/** Le code donné par OpenAI Ads, précédé de l'accord : le SDK retient un refus passé, et resterait muet. */
export function chargerPixel(pixelId: string) {
  if (window.oaiq) {
    window.oaiq("consent", true);
    return;
  }
  const file: unknown[] = [];
  const oaiq: Oaiq = (...args) => {
    file.push(args);
  };
  oaiq.q = file;
  window.oaiq = oaiq;
  const script = document.createElement("script");
  script.async = true;
  script.src = SDK;
  document.head.append(script);
  oaiq("consent", true);
  oaiq("init", { pixelId, debug: true, ...(clic && { oppref: clic }) });
}

/** Un compte vient d'être créé. Sans accord, le pixel n'est pas chargé : rien ne part. */
export function noterInscription() {
  window.oaiq?.("measure", "registration_completed", { type: "customer_action" });
}

export function noterAccord(accord: Accord, pixelId: string) {
  document.cookie = `${ACCORD_COOKIE}=${accord}; path=/; max-age=${SIX_MOIS}; samesite=lax`;
  if (accord === "oui") chargerPixel(pixelId);
  // Le SDK cesse d'envoyer et efface ses cookies.
  else window.oaiq?.("consent", false);
}
