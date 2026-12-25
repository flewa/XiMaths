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
  return null;
}
