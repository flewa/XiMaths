/** Les mouvements joués une seule fois, quand l'élément arrive sous les yeux du lecteur. L'état est
 * porté par `data-etat`, lu dans globals.css : « attente », puis « joue ». Sans script, ou si l'on
 * a demandé moins d'animations, rien n'est jamais mis en attente : tout est déjà à sa place. */
export function sansMouvement() {
  return window.matchMedia("(prefers-reduced-motion: reduce)").matches;
}

/** `aussi` : jouer aussi ce qui est déjà à l'écran. Renvoie de quoi arrêter. */
export function guette(elements: Iterable<HTMLElement>, { aussi = false, joue }: { aussi?: boolean; joue?: (element: HTMLElement) => void } = {}) {
  if (sansMouvement()) return () => {};
  // Un peu après l'entrée dans l'écran : le mouvement se voit du début.
  const observer = new IntersectionObserver(
    (entries) => {
      for (const { isIntersecting, target } of entries) {
        if (!isIntersecting) continue;
        observer.unobserve(target);
        (target as HTMLElement).dataset.etat = "joue";
        joue?.(target as HTMLElement);
      }
    },
    { rootMargin: "0px 0px -14% 0px" },
  );
  const waiting: HTMLElement[] = [];
  for (const element of elements) {
    if (element.dataset.etat || (!aussi && element.getBoundingClientRect().top < window.innerHeight)) continue;
    element.dataset.etat = "attente";
    observer.observe(element);
    waiting.push(element);
  }
  return () => {
    observer.disconnect();
    // Plus personne ne les surveille : ils reprennent leur place.
    for (const element of waiting) if (element.dataset.etat === "attente") delete element.dataset.etat;
  };
}
