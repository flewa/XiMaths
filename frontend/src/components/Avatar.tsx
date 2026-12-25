import type { Avatar as AvatarData } from "@/lib/api";
import { AVATAR_TINTS } from "@/lib/profile-art";

/** Une couleur de craie, assez foncée pour se lire sur le thème clair (voir --encre-craie). */
export function chalk(tint: string) {
  return {
    background: `color-mix(in oklab, ${tint} 11%, var(--surface-card))`,
    color: `color-mix(in oklab, ${tint}, black var(--encre-craie))`,
  };
}

/** Avatar d'un membre : son symbole ou son initiale, à la craie de sa couleur sur une ardoise.
 * Décoratif par défaut (le pseudo est écrit à côté) ; `label` le fait lire.
 * La taille vaut `size` pixels, sauf si `className` fixe `--avatar` (par exemple `max-sm:[--avatar:48px]`). */
export function Avatar({
  avatar,
  size = 32,
  label,
  className = "",
}: {
  avatar: AvatarData;
  size?: number;
  label?: string;
  className?: string;
}) {
  const tint = AVATAR_TINTS[avatar.color] ?? AVATAR_TINTS.sable;
  const side = `var(--avatar, ${size}px)`;
  return (
    <span
      role={label ? "img" : undefined}
      aria-label={label}
      aria-hidden={label ? undefined : true}
      className={`inline-grid shrink-0 select-none place-items-center font-math leading-none ${className}`}
      style={{
        width: side,
        height: side,
        borderRadius: `max(3px, calc(${side} * 0.06))`,
        ...chalk(tint),
        fontSize: `calc(${side} * ${avatar.custom_symbol ? 0.58 : 0.5})`,
      }}
    >
      {avatar.symbol}
    </span>
  );
}
