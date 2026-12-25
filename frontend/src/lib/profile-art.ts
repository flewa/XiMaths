// Couleurs des avatars, et symbole mathématique de chaque badge.

/** Craies des avatars, par nom (accounts/profile.py côté serveur) : la couleur de la lettre. */
export const AVATAR_TINTS: Record<string, string> = {
  corail: "#f28b82",
  ambre: "#f2c94c",
  jade: "#6fbf8e",
  ciel: "#7aa2f7",
  lavande: "#b39ddb",
  rose: "#f48fb1",
  menthe: "#80cbc4",
  sable: "#d7b98e",
};

export const AVATAR_COLOR_NAMES: Record<string, string> = {
  corail: "Corail",
  ambre: "Ambre",
  jade: "Jade",
  ciel: "Ciel",
  lavande: "Lavande",
  rose: "Rose",
  menthe: "Menthe",
  sable: "Sable",
};

export type BadgeArt = {
  glyph: string;
  /** Combien de pétales a la couronne du sceau (voir BadgeMedal). */
  petals: number;
  meaning: string;
  /** Palier d'une série de badges (bronze, argent, or) : autant de points sous le symbole, en petit. */
  tier?: number;
};

/** Un symbole par badge, choisi pour ce qu'il dit : ∃ pour le premier à résoudre (« il
 * existe »), ∀ pour qui touche à tout (« pour tout »), ∎ pour la solution validée (CQFD)…
 * La couronne de « Régulier » a un pétale par semaine tenue : 4, 12, puis 30. */
export const BADGE_ART: Record<string, BadgeArt> = {
  "premier-pas": { glyph: "ε", petals: 5, meaning: "un tout petit pas" },
  valide: { glyph: "∎", petals: 8, meaning: "CQFD" },
  pionnier: { glyph: "∃", petals: 7, meaning: "il existe, et c'était toi" },
  auteur: { glyph: "∑", petals: 9, meaning: "la somme de tes solveurs" },
  "relecteur-fiable": { glyph: "≡", petals: 6, meaning: "en accord avec le consensus" },
  "touche-a-tout": { glyph: "∀", petals: 16, meaning: "pour tout chapitre" },
  elegance: { glyph: "φ", petals: 13, meaning: "le nombre d'or" },
  "chasseur-de-doublons": { glyph: "≅", petals: 10, meaning: "isomorphes" },
  "sous-pression": { glyph: "Δt", petals: 24, meaning: "contre la montre" },
  "etudiant-verifie": { glyph: "∈", petals: 11, meaning: "appartient à un établissement" },
  "regulier-bronze": { glyph: "∫", petals: 4, meaning: "l'effort qui s'accumule", tier: 1 },
  "regulier-argent": { glyph: "∫", petals: 12, meaning: "l'effort qui s'accumule", tier: 2 },
  "regulier-or": { glyph: "∫", petals: 30, meaning: "l'effort qui s'accumule", tier: 3 },
};

export const FALLBACK_ART: BadgeArt = { glyph: "ξ", petals: 9, meaning: "" };
