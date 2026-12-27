"use client";

import { useEffect } from "react";

/** Déplie la section visée par l'adresse (« /fiches-revision#demonstrations ») : sans cela, le lien
 * mènerait à une section fermée. */
export function OpenAtAnchor() {
  useEffect(() => {
    const open = () => {
      const target = document.getElementById(decodeURIComponent(location.hash.slice(1)));
      if (!(target instanceof HTMLDetailsElement) || target.open) return;
      target.open = true;
      target.scrollIntoView();
    };
    open();
    window.addEventListener("hashchange", open);
    return () => window.removeEventListener("hashchange", open);
  }, []);
  return null;
}
