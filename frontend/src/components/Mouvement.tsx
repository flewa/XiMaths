"use client";

import { choisirMouvement } from "@/lib/mouvement";

import { Checkbox } from "./Form";

/** Dans les réglages. */
export function ChoixMouvement({ toujours }: { toujours: boolean }) {
  return (
    <Checkbox checked={toujours} onChange={choisirMouvement}>
      Toujours jouer les animations
      <span className="block text-sm text-mute">Même si ton appareil demande aux sites de les couper.</span>
    </Checkbox>
  );
}

/** Au pied de chaque page, seulement si l'appareil coupe les animations, ou si on les a déjà forcées. */
export function BoutonMouvement({ toujours, english = false, className }: { toujours: boolean; english?: boolean; className: string }) {
  const [jouer, laisser] = english
    ? ["Play animations", "Stop forcing animations"]
    : ["Jouer les animations", "Ne plus forcer les animations"];
  return (
    <button type="button" onClick={() => choisirMouvement(!toujours)} className={`${className} ${toujours ? "" : "motion-safe:hidden"}`}>
      {toujours ? laisser : jouer}
    </button>
  );
}
