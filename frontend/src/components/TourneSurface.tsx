"use client";

const TURNS: Record<string, { a: number; h: number }> = {
  ArrowLeft: { a: 15, h: 0 },
  ArrowRight: { a: -15, h: 0 },
  ArrowUp: { a: 0, h: -10 },
  ArrowDown: { a: 0, h: 10 },
};

/** Le même geste qu'à la souris, au clavier : les flèches font tourner la surface de l'accueil
 * (SurfaceTournante.tsx) ; un clic sur le mot aussi. */
export function TourneSurface({ children }: { children: string }) {
  const turn = (target: Element, detail: { a: number; h: number }) =>
    target.dispatchEvent(new CustomEvent("tourne", { bubbles: true, detail }));
  return (
    <button
      type="button"
      onClick={(event) => turn(event.currentTarget, { a: -40, h: 0 })}
      onKeyDown={(event) => {
        const detail = TURNS[event.key];
        if (!detail) return;
        event.preventDefault();
        turn(event.currentTarget, detail);
      }}
      className="lien inline-flex min-h-6 items-center"
    >
      {children}
      <span className="sr-only">, avec les flèches du clavier</span>
    </button>
  );
}
