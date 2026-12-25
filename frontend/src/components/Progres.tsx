"use client";

import { useEffect } from "react";

import { guette } from "@/lib/en-vue";
import { type Gagne, type Vu, nouveautes, retenir } from "@/lib/progres";

function lire(key: string): Partial<Vu> {
  try {
    return JSON.parse(window.localStorage.getItem(key) ?? "{}") ?? {};
  } catch {
    return {};
  }
}

/** Montre une fois ce que le membre vient de gagner, sur les éléments `data-chapitre` et
 * `data-badge` de sa page : le dessin du chapitre s'allume, le sceau du badge se grave. */
export function Progres({ username, chapitres = {}, badges = [] }: { username: string } & Partial<Gagne>) {
  useEffect(() => {
    const key = `ximaths.vu.${username}`;
    const vu = lire(key);
    const gagne = { chapitres, badges };
    const { avant, badges: nouveaux } = nouveautes(vu, gagne, Date.now());
    const trouve = (attribute: string, slug: string) =>
      [...document.querySelectorAll<HTMLElement>(`[${attribute}="${CSS.escape(slug)}"]`)];
    const elements = [
      ...Object.entries(avant).flatMap(([slug, part]) =>
        trouve("data-chapitre", slug).map((element) => {
          element.style.setProperty("--avant", `${part}%`);
          return element;
        }),
      ),
      ...nouveaux.flatMap((slug) => trouve("data-badge", slug)),
    ];
    // Retenu au moment où c'est montré : une page quittée trop tôt le montrera la fois d'après.
    const montre = new Set<string>();
    const garde = (gagne: Gagne) => {
      try {
        window.localStorage.setItem(key, JSON.stringify(retenir(lire(key), gagne)));
      } catch {
        // Stockage refusé (navigation privée) : l'animation se rejouera, sans gêne.
      }
    };
    garde({
      chapitres: Object.fromEntries(Object.entries(chapitres).filter(([slug]) => !(slug in avant))),
      badges: badges.filter(({ slug }) => !nouveaux.includes(slug)),
    });
    return guette(elements, {
      aussi: true,
      joue: ({ dataset: { chapitre, badge } }) => {
        const slug = chapitre ?? badge!;
        if (montre.has(slug)) return;
        montre.add(slug);
        if (chapitre) garde({ chapitres: { [slug]: chapitres[slug] }, badges: [] });
        else garde({ chapitres: {}, badges: badges.filter((item) => item.slug === slug) });
      },
    });
    // La page arrive entière du serveur : une seule lecture suffit.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [username]);
  return null;
}
