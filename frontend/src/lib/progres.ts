/** Ce que le membre a gagné depuis sa dernière visite, pour le montrer une fois : la part allumée
 * de ses chapitres et ses badges, retenus dans ce navigateur. */
export type Vu = { chapitres: Record<string, number>; badges: string[] };

// Un badge plus ancien que cela n'est plus une nouvelle, même si ce navigateur ne l'a jamais montré.
const RECENT_MS = 14 * 24 * 3600 * 1000;

export type Gagne = { chapitres: Record<string, number>; badges: { slug: string; awardedAt: string }[] };

/** `avant` : la part déjà vue de chaque chapitre qui a avancé ; `badges` : ceux à dévoiler. */
export function nouveautes(vu: Partial<Vu>, gagne: Gagne, now: number) {
  const avant = Object.entries(gagne.chapitres).flatMap(([slug, part]) => {
    const before = vu.chapitres?.[slug];
    return before !== undefined && before < part ? [[slug, before] as const] : [];
  });
  const badges = gagne.badges
    .filter(({ slug, awardedAt }) => !vu.badges?.includes(slug) && now - Date.parse(awardedAt) < RECENT_MS)
    .map(({ slug }) => slug);
  return { avant: Object.fromEntries(avant) as Record<string, number>, badges };
}

/** L'état à retenir : ce qui vient d'être montré s'ajoute à ce qui l'était. */
export function retenir(vu: Partial<Vu>, gagne: Gagne): Vu {
  return {
    chapitres: { ...vu.chapitres, ...gagne.chapitres },
    badges: [...new Set([...(vu.badges ?? []), ...gagne.badges.map(({ slug }) => slug)])],
  };
}
