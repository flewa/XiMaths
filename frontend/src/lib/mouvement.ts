import { MOUVEMENT_COOKIE } from "./site";

/** Un appareil peut demander aux sites de ne rien animer (Windows : « Effets d'animation »). Le site
 * obéit, sauf si le lecteur a choisi « Toujours jouer les animations » : un cookie du navigateur,
 * que la mise en page lit pour poser `data-mouvement` et le script ci-dessous. */
export const TOUJOURS = "toujours";

/** Joué avant l'affichage de la page : les règles que le CSS réserve aux appareils qui acceptent le
 * mouvement valent alors partout, et celles qui le coupent, nulle part. */
export const SCRIPT_MOUVEMENT = `(() => {
  const lever = (rules) => {
    for (const rule of rules) {
      if (rule.media) {
        const texte = rule.media.mediaText;
        const libre = texte
          .replace("(prefers-reduced-motion: no-preference)", "(min-width: 0px)")
          .replace("(prefers-reduced-motion: reduce)", "(max-width: 0px)");
        if (libre !== texte) rule.media.mediaText = libre;
      }
      if (rule.cssRules) lever(rule.cssRules);
    }
  };
  for (const sheet of document.styleSheets) lever(sheet.cssRules);
})()`;

export function choisirMouvement(toujours: boolean) {
  document.cookie = `${MOUVEMENT_COOKIE}=${toujours ? TOUJOURS : ""}; path=/; max-age=${toujours ? 31536000 : 0}; samesite=lax`;
  // La page repart du début : le choix se voit tout de suite.
  window.location.reload();
}
