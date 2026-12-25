import traces from "./traces.json";

/** Le corail de chaque figure, en tracés plutôt qu'en pixels, pour le dessiner sous les yeux du
 * lecteur. Écrit par scripts/figures.py, dans le repère de l'image (ses pixels). */
export type Trace = {
  /** Épaisseur du trait. */
  largeur?: number;
  /** `rang`, `de`, `a` : la surface de l'accueil tire ses droites l'une après l'autre, et chacune
   * passe par endroits derrière elle ; ce morceau en va de la part `de` à la part `a`. */
  traits?: { d: string; rang?: number; de?: number; a?: number }[];
  /** Des points au lieu d'un trait : x, y, rayon. */
  points?: [x: number, y: number, r: number][];
};

export const TRACES = traces as unknown as Record<string, Trace>;
