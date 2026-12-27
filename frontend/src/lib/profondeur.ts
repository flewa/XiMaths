/** Le sens d'un passage de page : on s'enfonce vers une page plus précise, on remonte vers une page
 * plus générale. À la même profondeur, on avance, sauf en revenant sur ses pas. */
export type Sens = "avance" | "remonte";

const profondeur = (chemin: string) => chemin.split("/").filter(Boolean).length;

export function sensDuPassage(depuis: string, vers: string, retour = false): Sens {
  const ecart = profondeur(vers) - profondeur(depuis);
  return ecart < 0 || (ecart === 0 && retour) ? "remonte" : "avance";
}

/** Une des courbes de globals.css, pour ce qu'un script anime. */
export const courbe = (nom: string) => getComputedStyle(document.documentElement).getPropertyValue(nom).trim();

/** Le menu du téléphone est ouvert : la page est tournée, et reviendra d'elle-même de face. */
export const menuOuvert = () => document.querySelector(".plateau[data-menu]") !== null;

/** L'état du menu se note sur les seuls éléments qu'il déplace : noté sur <html>, il ferait
 * recalculer le style de toute la page. */
function note(etat?: "ouvert" | "ferme") {
  for (const element of document.querySelectorAll<HTMLElement>(".plateau, .onglets-bas, .voile, .tiroir")) {
    if (etat) element.dataset.menu = etat;
    else delete element.dataset.menu;
  }
}

const PERSPECTIVE = 1100;
const FACE = { cote: 0, fond: 0, angle: 0 };
const TOURNEE = { fond: -170, angle: -24 };
// Entre le menu et le bord de la page.
const ECART = 16;

/** De combien pousser la page pour que son bord gauche se voie à `bord` : reculée, elle paraît
 * plus petite et se rapproche du milieu de l'écran. */
export function pousse(bord: number, largeur: number) {
  const milieu = largeur / 2;
  return milieu + ((bord - milieu) * (PERSPECTIVE - TOURNEE.fond)) / PERSPECTIVE;
}

/** Pose la page, les onglets du bas et le voile qui les couvre dans un même plan, tourné autour du
 * bord gauche de l'écran. */
function place(voile: HTMLElement, { cote, fond, angle }: typeof FACE) {
  const [largeur, ecran] = [voile.offsetWidth, voile.offsetHeight];
  const plateau = document.querySelector<HTMLElement>(".plateau")!;
  const onglets = document.querySelector<HTMLElement>(".onglets-bas");
  const haut = Math.max(0, window.scrollY);
  const bas = plateau.offsetHeight - haut - ecran;
  const depart = onglets?.offsetTop ?? 0;
  const transform = `perspective(${PERSPECTIVE}px) translateX(${cote - largeur / 2}px) translateZ(${fond}px) rotateY(${angle}deg) translateX(${largeur / 2}px)`;
  const pose = (element: HTMLElement, milieu: number, clipPath = "") =>
    Object.assign(element.style, { transform, transformOrigin: `${largeur / 2}px ${milieu}px`, clipPath });
  // La page est bien plus haute que l'écran : on n'en montre que la partie visible.
  pose(plateau, haut + ecran / 2, `inset(${haut}px 0 ${bas}px round var(--coin))`);
  if (onglets) pose(onglets, ecran / 2 - depart, "inset(0 round 0 0 var(--coin) var(--coin))");
  pose(voile, ecran / 2);
}

/** Le menu du téléphone s'ouvre : la page pivote sur son bord gauche et le laisse voir derrière
 * elle. Renvoie de quoi tout remettre en place. */
export function seTourne(voile: HTMLElement, tiroir: HTMLElement) {
  const ouvre = () => place(voile, { ...TOURNEE, cote: pousse(tiroir.offsetWidth + ECART, voile.offsetWidth) });
  note("ferme");
  place(voile, FACE);
  // Le point de départ est calculé avant l'arrivée : le navigateur va de l'un à l'autre.
  voile.getBoundingClientRect();
  note("ouvert");
  ouvre();
  window.addEventListener("resize", ouvre);
  return () => {
    window.removeEventListener("resize", ouvre);
    note();
    for (const element of document.querySelectorAll<HTMLElement>(".plateau, .onglets-bas"))
      for (const nom of ["transform", "transform-origin", "clip-path"]) element.style.removeProperty(nom);
  };
}

/** La page revient de face ; tenu une fois qu'elle y est. */
export async function sePose(voile: HTMLElement) {
  note("ferme");
  place(voile, FACE);
  await Promise.allSettled(voile.getAnimations().map((animation) => animation.finished));
}
