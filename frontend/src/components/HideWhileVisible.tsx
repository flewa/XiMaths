"use client";

import { useEffect, useState } from "react";

/** Un raccourci vers une partie de la page (`target`, son id) : il s'efface, sur grand écran,
 * quand cette partie est à l'écran et porte elle-même le bouton. */
export function HideWhileVisible({ target, children }: { target: string; children: React.ReactNode }) {
  const [visible, setVisible] = useState(false);

  useEffect(() => {
    const element = document.getElementById(target);
    if (!element) return;
    const observer = new IntersectionObserver(([entry]) => setVisible(entry.isIntersecting), { rootMargin: "0px 0px -25% 0px" });
    observer.observe(element);
    return () => observer.disconnect();
  }, [target]);

  return <div className={visible ? "xl:invisible" : undefined}>{children}</div>;
}
