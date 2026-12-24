import Image from "next/image";

import { figureCrop, figureFocus, figureOf } from "@/lib/figures";

/** La figure d'un chapitre derrière le titre d'une page (voir .figure-page). Elle accompagne le
 * titre sans rien apprendre de plus : les lecteurs d'écran l'ignorent. `large` : pour l'accueil,
 * presque toute la largeur. */
export function PageFigure({ name, large = false }: { name: string | null; large?: boolean }) {
  const figure = name ? figureOf(name) : null;
  if (!name || !figure) return null;
  return (
    <div aria-hidden="true" className={`figure-maths figure-page print-hidden bg-canvas ${large ? "figure-page-grande" : ""}`}>
      <Image
        src={figure.src}
        width={figure.width}
        height={figure.height}
        alt=""
        sizes={large ? "(min-width: 768px) 80vw, 130vw" : "(min-width: 768px) 48vw, 100vw"}
        loading="eager"
        style={large ? { objectPosition: figureFocus(name) } : undefined}
      />
    </div>
  );
}

/** Un morceau de la figure d'un chapitre, qui remplit son parent. `crop` : le numéro du
 * morceau ; `whole` : sans agrandir. */
export function FigureCrop({
  name,
  crop = 0,
  whole = false,
  sizes,
  className = "",
}: {
  name: string;
  crop?: number;
  whole?: boolean;
  sizes: string;
  className?: string;
}) {
  const figure = figureOf(name);
  if (!figure) return null;
  return (
    <span aria-hidden="true" className={`figure-maths absolute inset-0 block overflow-hidden ${className}`}>
      <Image
        src={figure.src}
        width={figure.width}
        height={figure.height}
        alt=""
        sizes={sizes}
        className="size-full object-cover"
        style={whole ? { objectPosition: figureFocus(name) } : figureCrop(name, crop)}
      />
    </span>
  );
}
