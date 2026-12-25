"use client";

import { useEffect, useRef } from "react";

import { tracer } from "@/lib/corail";
import { guette, sansMouvement } from "@/lib/en-vue";

/** Le corail d'une figure, tel qu'il vient du serveur, et qui se trace quand on y arrive (voir
 * « Les dessins » dans globals.css : il est caché jusque-là si, et seulement si, il y a un script). */
export function Corail({ children, ...rest }: React.SVGProps<SVGSVGElement>) {
  const ref = useRef<SVGSVGElement>(null);

  useEffect(() => {
    const svg = ref.current!;
    // Déjà montré : pas d'animations, pas de script annoncé, ou un script arrivé trop tard.
    if (sansMouvement() || getComputedStyle(svg).visibility === "visible") return;
    let attente = 0;
    const fini = () => {
      if (svg.dataset.etat === "fini") return;
      svg.dataset.etat = "fini";
      svg.dispatchEvent(new Event("fini"));
    };
    let arreter = fini;
    // Celui qui attrape la surface n'attend pas la fin du tracé (SurfaceTournante).
    const finir = () => {
      window.clearTimeout(attente);
      window.cancelIdleCallback?.(attente);
      arreter();
    };
    svg.addEventListener("finir", finir);
    const lacher = guette([svg], {
      aussi: true,
      joue: () => {
        const jouer = () => {
          // Sur l'accueil, la surface a commencé à se graver sans nous : on prend le train en marche.
          const gravure = svg.parentElement!.getAnimations({ subtree: true })[0];
          const avance = svg.parentElement!.matches(".figure-accueil") ? Math.min(500, Number(gravure?.currentTime ?? 500)) : 0;
          arreter = tracer(svg, { avance, fini });
        };
        // Quand la page a fini de se préparer : c'est là que les images manqueraient.
        attente = window.requestIdleCallback ? window.requestIdleCallback(jouer, { timeout: 900 }) : window.setTimeout(jouer, 150);
      },
    });
    return () => {
      svg.removeEventListener("finir", finir);
      lacher();
      finir();
    };
  }, []);

  return (
    <svg ref={ref} {...rest}>
      {children}
    </svg>
  );
}
