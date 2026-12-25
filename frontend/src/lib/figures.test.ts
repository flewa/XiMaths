import { readFileSync } from "node:fs";

import { describe, expect, it } from "vitest";

import type { Topic } from "./api";
import { FIGURE_NAMES, bannerOf, figureOf } from "./figures";

const topics = [
  { slug: "analyse", name: "Analyse", parent: null },
  { slug: "calcul-integral", name: "Calcul intégral", parent: "analyse" },
  { slug: "topologie", name: "Topologie", parent: null },
] as Topic[];

describe("la bannière d'un profil", () => {
  it("est celle que le membre a choisie", () => {
    expect(bannerOf("topologie", topics, ["calcul-integral"], "lea")).toBe("topologie");
  });

  it("sinon le dessin d'un chapitre favori, puis un dessin qui ne change pas", () => {
    expect(bannerOf("", topics, ["calcul-integral"], "lea")).toBe("integrales");
    const drawn = bannerOf("", topics, [], "lea");
    expect(drawn).toBe(bannerOf("", topics, [], "Lea"));
    expect(figureOf(drawn)).not.toBeNull();
    // Un dessin retiré du site ne laisse pas un trou.
    expect(bannerOf("disparu", topics, [], "lea")).toBe(drawn);
  });

  it("se choisit parmi les dessins que le serveur accepte", () => {
    const source = readFileSync(new URL("../../../backend/accounts/profile.py", import.meta.url), "utf8");
    const banners = [.../BANNERS = \[([^\]]*)\]/.exec(source)![1].matchAll(/"([^"]+)"/g)].map(([, name]) => name);
    expect(banners.sort()).toEqual(Object.keys(FIGURE_NAMES).sort());
    for (const name of banners) expect(figureOf(name), name).not.toBeNull();
  });
});
