import { expect, it } from "vitest";

import { RAYONS, perles } from "./relectures";

it("pose chaque copie à son heure, l'échéance en haut", () => {
  expect(perles([18, 36, 54])).toEqual([
    { angle: 90, rayon: RAYONS[0] },
    { angle: 180, rayon: RAYONS[0] },
    { angle: 270, rayon: RAYONS[0] },
  ]);
  expect(perles([-4, 90]).map(({ angle }) => angle)).toEqual([0, 360]);
});

it("range vers l'intérieur les copies reçues en même temps", () => {
  expect(perles([71, 71.5, 72]).map(({ rayon }) => rayon)).toEqual(RAYONS);
});
