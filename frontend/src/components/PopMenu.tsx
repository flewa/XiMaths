"use client";

import { useEffect, useRef } from "react";

/** Un <details> qui sert de menu : il se referme avec Échap ou d'un clic ailleurs. Sans script,
 * il reste un <details> ordinaire. */
export function PopMenu(props: React.DetailsHTMLAttributes<HTMLDetailsElement>) {
  const menu = useRef<HTMLDetailsElement>(null);

  useEffect(() => {
    function close(event: PointerEvent | KeyboardEvent) {
      const details = menu.current;
      if (!details?.open) return;
      if (event instanceof KeyboardEvent) {
        if (event.key !== "Escape") return;
        details.open = false;
        details.querySelector("summary")?.focus();
      } else if (!details.contains(event.target as Node)) {
        details.open = false;
      }
    }
    document.addEventListener("pointerdown", close);
    document.addEventListener("keydown", close);
    return () => {
      document.removeEventListener("pointerdown", close);
      document.removeEventListener("keydown", close);
    };
  }, []);

  return <details ref={menu} {...props} />;
}
