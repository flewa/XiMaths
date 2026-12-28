/** Le temps donné pour rendre une relecture, en heures : un tour de cadran. */
export const TOUR = 72;
/** Moins de 12 heures avant l'échéance : elle passe au corail. */
export const PRESSE = 12;

// Deux copies tirées au sort en même temps tomberaient au même endroit du cadran : la suivante se
// range vers l'intérieur.
const ECART = 13;
export const RAYONS = [88, 72, 56];

/** Où poser chaque copie sur le tour, de la plus urgente à la plus récente : son angle en degrés, et
 * son rayon. */
export function perles(heures: number[]) {
  const derniere = RAYONS.map(() => -Infinity);
  return heures.map((heure) => {
    const angle = (Math.min(TOUR, Math.max(0, heure)) / TOUR) * 360;
    const libre = derniere.findIndex((precedente) => angle - precedente >= ECART);
    const rang = libre < 0 ? RAYONS.length - 1 : libre;
    derniere[rang] = angle;
    return { angle, rayon: RAYONS[rang] };
  });
}
