import { NextResponse, type NextRequest } from "next/server";

import { LANGUAGE_HEADER, NONCE_HEADER, SITE_URL, languageOf } from "@/lib/site";

// Cookies de la mesure des annonces, retirée en janvier 2027 : effacés au premier passage de ceux qui
// l'avaient acceptée. À enlever en janvier 2028, quand le plus long aura expiré.
const ANCIENS_COOKIES = ["annonces", "__oppref", "__oppcref", "__obref", "__oaiq_consent"];
const DOMAINE = new URL(SITE_URL).hostname;

/** Ce que le navigateur a le droit de charger : le site lui-même, rien d'autre. Un script glissé
 * dans une page ne porte pas le numéro tiré à chaque visite, et ne s'exécute pas. Les styles
 * restent libres : KaTeX place chaque morceau de formule par un attribut `style`. */
function policy(nonce: string) {
  const dev = process.env.NODE_ENV === "development";
  return [
    "default-src 'self'",
    `script-src 'self' 'nonce-${nonce}' 'strict-dynamic'${dev ? " 'unsafe-eval'" : ""}`,
    "style-src 'self' 'unsafe-inline'",
    "img-src 'self' blob: data:",
    "font-src 'self' data:",
    `connect-src 'self'${dev ? " ws:" : ""}`,
    "object-src 'none'",
    "base-uri 'self'",
    "form-action 'self'",
    "frame-ancestors 'none'",
  ].join("; ");
}

export function proxy(request: NextRequest) {
  const nonce = btoa(crypto.randomUUID());
  const csp = policy(nonce);
  const headers = new Headers(request.headers);
  // Next.js lit le numéro dans cet en-tête et le pose sur ses propres scripts.
  headers.set("Content-Security-Policy", csp);
  headers.set(NONCE_HEADER, nonce);
  headers.set(LANGUAGE_HEADER, languageOf(request.nextUrl.pathname));
  const response = NextResponse.next({ request: { headers } });
  response.headers.set("Content-Security-Policy", csp);
  // Une page de visiteur ne contient rien de personnel : le navigateur peut la garder, et le retour
  // en arrière est immédiat. Celle d'un membre n'est jamais gardée.
  if (!request.cookies.has("sessionid")) {
    response.headers.set("Cache-Control", "private, no-cache, max-age=0, must-revalidate");
  }
  for (const nom of ANCIENS_COOKIES.filter((nom) => request.cookies.has(nom))) {
    // Posés sur l'adresse du site, ou sur tout le domaine : on efface les deux.
    response.headers.append("Set-Cookie", `${nom}=; Path=/; Max-Age=0`);
    response.headers.append("Set-Cookie", `${nom}=; Path=/; Max-Age=0; Domain=${DOMAINE}`);
  }
  return response;
}

export const config = {
  // Les pages seulement : ni l'API, ni les fichiers (scripts, images, PDF, plan du site).
  matcher: ["/((?!api/|_next/|mesure/|.*\\.(?:js|css|png|jpe?g|webp|avif|svg|ico|txt|xml|pdf|woff2|webmanifest)$).*)"],
};
