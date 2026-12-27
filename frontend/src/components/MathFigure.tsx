import Image from "next/image";

import { type Figure, bannerFocus, figureCrop, figureFocus, figureLarge, figureOf } from "@/lib/figures";
import { type Chapitre, chapitreDuDessin } from "@/lib/signes";
import { TRACES } from "@/lib/traces";

import { Corail } from "./Corail";

// La surface de l'accueil : ses 27 droites partent une à une, une fois la surface à moitié gravée.
const DEPART = 620;
const ECART = 34;
const DROITE = 520;

/** Le corail d'une figure, posé trait pour trait sur sa version à la craie, et qui se trace
 * (Corail.tsx). `position` : le cadrage de l'image, en %, s'il la recadre. */
export function Trace({ name, figure, position }: { name: string; figure: Figure; position?: string }) {
  const { largeur, traits = [], points = [] } = TRACES[name] ?? {};
  const [x, y] = (position ?? "50% 50%").split(" ").map((value) => parseFloat(value) / 100);
  return (
    <Corail
      aria-hidden="true"
      viewBox={`0 0 ${figure.width} ${figure.height}`}
      className="trace"
      style={{ "--r": figure.width / figure.height, "--x": x, "--y": y } as React.CSSProperties}
    >
      {traits.map(({ d, rang, de = 0, a = 1 }, index) => (
        <path
          key={index}
          d={d}
          strokeWidth={largeur}
          style={
            rang === undefined
              ? undefined
              : ({
                  "--debut": `${Math.round(DEPART + rang * ECART + de * DROITE)}ms`,
                  "--duree": `${Math.max(16, Math.round((a - de) * DROITE))}ms`,
                } as React.CSSProperties)
          }
        />
      ))}
      {points.map(([cx, cy, r], index) => (
        <circle key={index} cx={cx} cy={cy} r={r} style={{ "--debut": `${index * 70}ms` } as React.CSSProperties} />
      ))}
    </Corail>
  );
}

/** Le dessin d'un chapitre, à sa craie ; celui de l'accueil, tel quel. `trait` : l'image contient
 * déjà son trait de corail. */
function Teinte({ chapitre, trait = false, children }: { chapitre: Chapitre | null; trait?: boolean; children: React.ReactNode }) {
  return chapitre ? <span className={`teinte ${trait ? "teinte-trait" : ""}`}>{children}</span> : children;
}

/** La figure d'un chapitre à côté du titre d'une page (voir .figure-page). Elle accompagne le
 * titre sans rien apprendre de plus : les lecteurs d'écran l'ignorent. Son corail se trace à
 * l'arrivée. `large` : pour l'accueil, plus grande. `whole` : entière, à droite d'un formulaire. */
export function PageFigure({
  name,
  large = false,
  whole = false,
}: {
  name: string | null;
  large?: boolean;
  whole?: boolean;
}) {
  const figure = name ? figureOf(name) : null;
  if (!name || !figure) return null;
  const chapitre = chapitreDuDessin(name);
  return (
    <div
      aria-hidden="true"
      data-craie={chapitre ?? undefined}
      className={`figure-maths figure-page print-hidden bg-canvas ${large ? "figure-page-grande" : ""} ${whole ? "figure-page-entiere" : ""}`}
    >
      <Teinte chapitre={chapitre}>
        <Image
          src={figure.craie}
          width={figure.width}
          height={figure.height}
          alt=""
          sizes={large || whole ? "(min-width: 768px) 60vw, 130vw" : "(min-width: 768px) 40vw, 100vw"}
          loading="eager"
          style={{ objectPosition: figureLarge(name) }}
        />
      </Teinte>
      <Trace name={name} figure={figure} position={figureLarge(name)} />
    </div>
  );
}

/** La bannière d'un profil : un dessin du site sur toute la largeur, dont le corail se trace à
 * l'arrivée. Décorative. */
export function Banniere({ name, className = "" }: { name: string; className?: string }) {
  const figure = figureOf(name);
  if (!figure) return null;
  const chapitre = chapitreDuDessin(name);
  return (
    <div
      aria-hidden="true"
      data-craie={chapitre ?? undefined}
      className={`figure-maths figure-tracee print-hidden bg-planche ${className}`}
    >
      <Teinte chapitre={chapitre}>
        <Image
          src={figure.craie}
          width={figure.width}
          height={figure.height}
          alt=""
          sizes="(min-width: 40rem) 48rem, 100vw"
          loading="eager"
          className="size-full object-cover"
          style={{ objectPosition: bannerFocus(name) }}
        />
      </Teinte>
      <Trace name={name} figure={figure} position={bannerFocus(name)} />
    </div>
  );
}

/** Un morceau de la figure d'un chapitre, qui remplit son parent. `crop` : le numéro du
 * morceau ; `whole` : sans agrandir ; `gris` : sans la craie du chapitre. */
export function FigureCrop({
  name,
  crop = 0,
  whole = false,
  gris = false,
  sizes,
  className = "",
}: {
  name: string;
  crop?: number;
  whole?: boolean;
  gris?: boolean;
  sizes: string;
  className?: string;
}) {
  const figure = figureOf(name);
  if (!figure) return null;
  const chapitre = gris ? null : chapitreDuDessin(name);
  return (
    <span
      aria-hidden="true"
      data-craie={chapitre ?? undefined}
      className={`figure-maths absolute inset-0 block overflow-hidden ${className}`}
    >
      <Teinte chapitre={chapitre} trait>
        <Image
          src={figure.src}
          width={figure.width}
          height={figure.height}
          alt=""
          sizes={sizes}
          className="size-full object-cover"
          style={whole ? { objectPosition: figureFocus(name) } : figureCrop(name, crop)}
        />
      </Teinte>
    </span>
  );
}
