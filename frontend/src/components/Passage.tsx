"use client";

import { usePathname } from "next/navigation";
import { Component, createRef, useEffect, useState, ViewTransition } from "react";

import { sansMouvement } from "@/lib/en-vue";
import { courbe, menuOuvert, sensDuPassage } from "@/lib/profondeur";

/** D'une page à l'autre, on s'enfonce dans celle qu'on ouvre, et on remonte en revenant. Rien à la
 * première page, ni quand la même page se met à jour. */
export function Passage({ children }: { children: React.ReactNode }) {
  const chemin = usePathname();
  // La page affichée jusqu'ici : elle ne suit qu'une fois le passage terminé.
  const [affichee, setAffichee] = useState(chemin);
  // eslint-disable-next-line react-hooks/set-state-in-effect
  useEffect(() => setAffichee(chemin), [chemin]);
  const passe = affichee !== chemin && !menuOuvert() && !sansMouvement();
  return (
    <Feuille chemin={chemin} passe={passe}>
      {children}
    </Feuille>
  );
}

type Props = { chemin: string; passe: boolean; children: React.ReactNode };

// La page de devant est plus près de nous, celle du fond plus loin.
const DEVANT = 1.22;
const FOND = 0.8;
const PARAIT: KeyframeAnimationOptions = { duration: 130, delay: 55, fill: "both" };

/** Une valeur tenue pendant tout le mouvement. */
const fixe = (propriete: string, valeur: string) => ({ [propriete]: [valeur, valeur] });

/** Le navigateur garde une image de la page quittée et la montre avec la suivante, le temps du
 * passage (::view-transition). Une classe : elle seule peut mesurer la page juste avant son départ. */
class Feuille extends Component<Props> {
  feuille = createRef<HTMLDivElement>();
  retour = false;
  joue = (): (() => void) | void => {};

  // Un retour du navigateur n'a pas d'image de la page quittée : celle qui revient s'anime seule,
  // sauf si le téléphone a déjà montré le geste.
  revient = (event: PopStateEvent) => {
    this.retour = location.pathname !== this.props.chemin && !event.hasUAVisualTransition;
  };

  componentDidMount() {
    window.addEventListener("popstate", this.revient);
  }

  componentWillUnmount() {
    window.removeEventListener("popstate", this.revient);
  }

  getSnapshotBeforeUpdate(avant: Props) {
    return avant.chemin === this.props.chemin ? null : this.feuille.current!.getBoundingClientRect();
  }

  componentDidUpdate(avant: Props, _: unknown, quittee: DOMRect | null) {
    if (!quittee || !this.props.passe) return;
    const { retour } = this;
    this.retour = false;
    const feuille = this.feuille.current!;
    const page = feuille.getBoundingClientRect();
    const avance = sensDuPassage(avant.chemin, this.props.chemin, retour) === "avance";
    const ressort: KeyframeAnimationOptions = { duration: 500, easing: courbe("--ressort"), fill: "both" };
    // On grandit autour de l'endroit que l'on regarde, un peu au-dessus du milieu de l'écran.
    const autour = ({ top }: DOMRect) => fixe("transformOrigin", `50% ${window.innerHeight * 0.45 - top}px`);
    const vient = { scale: [avance ? FOND : DEVANT, 1], ...autour(page) };

    if (retour || !document.startViewTransition) {
      feuille.animate(vient, { ...ressort, fill: "none" });
      feuille.animate({ opacity: [0, 1] }, { ...PARAIT, fill: "backwards" });
      return;
    }
    // Seule la page bouge, dans le cadre que laissent l'en-tête, la barre latérale et les onglets.
    const bords = (selecteur: string) => document.querySelector(selecteur)?.getBoundingClientRect();
    const entete = document.querySelector("header.site")!;
    const cadre = [
      (getComputedStyle(entete).position === "sticky" ? entete.getBoundingClientRect().bottom : 0) - page.top,
      page.right - window.innerWidth,
      page.bottom - (bords(".onglets-bas")?.top || window.innerHeight),
      (bords(".barre")?.right ?? 0) - page.left,
    ];
    this.joue = () => {
      const jouees: Animation[] = [];
      const anime = (image: "group" | "old" | "new", mouvement: PropertyIndexedKeyframes, options = ressort) =>
        jouees.push(document.documentElement.animate(mouvement, { ...options, pseudoElement: `::view-transition-${image}(page)` }));
      anime("group", fixe("clipPath", `inset(${cadre.map((bord) => `${bord}px`).join(" ")})`));
      anime("old", {
        scale: [1, avance ? DEVANT : FOND],
        // Son image se pose là où commence la page suivante : on la remet où le lecteur l'a laissée.
        ...fixe("translate", `${quittee.left - page.left}px ${quittee.top - page.top}px`),
        ...autour(quittee),
      });
      anime("old", { opacity: [1, 0] }, { duration: 95, fill: "both" });
      anime("new", vient);
      anime("new", { opacity: [0, 1] }, PARAIT);
      return () => jouees.forEach((animation) => animation.cancel());
    };
  }

  render() {
    return (
      <ViewTransition name="page" default="none" update={this.props.passe ? "auto" : "none"} onUpdate={() => this.joue()}>
        <div ref={this.feuille} className="feuille">
          {this.props.children}
        </div>
      </ViewTransition>
    );
  }
}
