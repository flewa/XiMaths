import Image from "next/image";

import { figureOf } from "@/lib/figures";

/** La figure d'un chapitre derrière le titre d'une page (voir .figure-page). Elle accompagne le
 * titre sans rien apprendre de plus : les lecteurs d'écran l'ignorent. */
export function PageFigure({ name }: { name: string | null }) {
  const figure = name ? figureOf(name) : null;
  if (!figure) return null;
  return (
    <div aria-hidden="true" className="figure-maths figure-page print-hidden bg-canvas">
      <Image src={figure.src} width={figure.width} height={figure.height} alt="" sizes="(min-width: 768px) 58vw, 100vw" loading="eager" />
    </div>
  );
}
