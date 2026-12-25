import { describe, expect, it } from "vitest";

import { nouveautes, retenir } from "./progres";

const now = Date.parse("2026-12-25T12:00:00Z");
const badge = (slug: string, awardedAt: string) => ({ slug, awardedAt });

describe("nouveautes", () => {
  it("n'anime rien à la première visite d'un membre qui a déjà progressé", () => {
    const vu = nouveautes({}, { chapitres: { analyse: 31 }, badges: [badge("ancien", "2026-01-02T00:00:00Z")] }, now);
    expect(vu).toEqual({ avant: {}, badges: [] });
  });

  it("rend la part déjà vue d'un chapitre qui a avancé, et de lui seul", () => {
    const vu = { chapitres: { analyse: 0, algebre: 40 }, badges: [] };
    expect(nouveautes(vu, { chapitres: { analyse: 31, algebre: 40 }, badges: [] }, now).avant).toEqual({ analyse: 0 });
  });

  it("dévoile un badge récent une seule fois", () => {
    const gagne = { chapitres: {}, badges: [badge("premier-pas", "2026-12-24T13:00:00Z")] };
    expect(nouveautes({}, gagne, now).badges).toEqual(["premier-pas"]);
    expect(nouveautes(retenir({}, gagne), gagne, now).badges).toEqual([]);
  });
});

describe("retenir", () => {
  it("garde ce que l'autre page avait retenu", () => {
    const vu = retenir({ chapitres: { analyse: 31 }, badges: [] }, { chapitres: {}, badges: [badge("a", "2026-12-24T13:00:00Z")] });
    expect(vu).toEqual({ chapitres: { analyse: 31 }, badges: ["a"] });
  });
});
