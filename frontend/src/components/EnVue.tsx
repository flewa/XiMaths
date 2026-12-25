"use client";

import { usePathname } from "next/navigation";
import { useEffect } from "react";

import { guette } from "@/lib/en-vue";

/** Ce qui se dessine quand on y arrive en lisant : les éléments marqués `data-vue`, et le cadre
 * des résultats dans un cours ou une copie. */
export function EnVue() {
  const pathname = usePathname();
  useEffect(() => {
    const marked = document.querySelectorAll<HTMLElement>("[data-vue]");
    const results = [...document.querySelectorAll<HTMLElement>(".course-note blockquote, .copie blockquote")];
    return guette([...marked, ...results.filter((result) => !result.closest("[data-vue]"))]);
  }, [pathname]);
  useEffect(rendAtteignables, [pathname]);
  return null;
}

/** Une formule trop large pour l'écran défile : le clavier doit pouvoir s'y arrêter. Vérifié à
 * l'approche de chacune, sans mettre en page toute la fiche d'un coup. */
function rendAtteignables() {
  const observer = new IntersectionObserver((entries) => {
    for (const { isIntersecting, target } of entries) {
      if (!isIntersecting) continue;
      const wide = target.scrollWidth > target.clientWidth + 1;
      if (wide) target.setAttribute("tabindex", "0");
      else target.removeAttribute("tabindex");
    }
  });
  for (const formula of document.querySelectorAll(".katex-display")) observer.observe(formula);
  return () => observer.disconnect();
}
