import { useId } from "react";

import { BADGE_ART, FALLBACK_ART } from "@/lib/profile-art";

const glyphFont = "KaTeX_Main, 'Latin Modern Roman', Georgia, serif";

// La couronne : r(θ) = RADIUS + SWING cos(petals θ), dans un carré de 64.
const RADIUS = 24.6;
const SWING = 6.4;
// En dessous, les fils de la couronne se toucheraient : un simple cercle.
const SMALL = 40;

/** Un fil de la couronne, fermé, de `petals` pétales. */
function strand(petals: number) {
  const steps = petals * 12;
  const points = Array.from({ length: steps }, (_, index) => {
    const angle = (2 * Math.PI * index) / steps;
    const radius = RADIUS + SWING * Math.cos(petals * angle);
    return `${(32 + radius * Math.cos(angle)).toFixed(1)} ${(32 + radius * Math.sin(angle)).toFixed(1)}`;
  });
  return `M${points.join("L")}Z`;
}

/** Le sceau d'un badge, gravé comme ceux des diplômes : une couronne de fils entrelacés (une même
 * courbe polaire, tournée plusieurs fois) autour de son symbole. Chaque badge a son nombre de
 * pétales. En tout petit, il ne reste que le symbole, et un point par palier (bronze, argent, or).
 * Pas encore obtenu (`locked`), il n'a qu'un fil, sans éclat. Décoratif si `label` manque. */
export function BadgeMedal({
  slug,
  size = 56,
  locked = false,
  label,
}: {
  slug: string;
  size?: number;
  locked?: boolean;
  label?: string;
}) {
  const id = `sceau${useId().replace(/[^\w-]/g, "")}`;
  const { glyph, petals, tier = 0 } = BADGE_ART[slug] ?? FALLBACK_ART;
  const small = size < SMALL;
  // Peu de pétales : plus de fils, pour que la couronne reste pleine sans se boucher.
  const strands = locked ? 1 : Math.max(2, Math.round(26 / petals));
  const dots = small ? tier : 0;
  const glyphY = dots ? 28 : 32;
  return (
    <svg
      viewBox="0 0 64 64"
      width={size}
      height={size}
      role={label ? "img" : undefined}
      aria-label={label}
      aria-hidden={label ? undefined : true}
      className={`shrink-0 ${locked ? "text-stone" : "text-ink-deep"}`}
    >
      {small ? (
        <circle cx="32" cy="32" r="29" fill="none" stroke="currentColor" strokeWidth={64 / size} />
      ) : (
        <g fill="none" stroke="currentColor" strokeWidth={0.85 * (56 / size)}>
          <path id={id} d={strand(petals)} pathLength={1} />
          {Array.from({ length: strands - 1 }, (_, index) => (
            <use key={index} href={`#${id}`} transform={`rotate(${((360 / petals) * (index + 1)) / strands} 32 32)`} />
          ))}
        </g>
      )}
      <text
        x="32"
        y={glyphY}
        textAnchor="middle"
        dominantBaseline="central"
        fontFamily={glyphFont}
        fontSize={(glyph.length > 1 ? 17 : 25) * (small ? 1.5 : 1)}
        fill="currentColor"
      >
        {glyph}
      </text>
      {Array.from({ length: dots }, (_, index) => (
        <circle
          key={index}
          cx={32 + (index - (dots - 1) / 2) * 9}
          cy={49}
          r={3}
          fill="currentColor"
        />
      ))}
    </svg>
  );
}
