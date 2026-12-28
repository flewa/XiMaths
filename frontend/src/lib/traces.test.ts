import { existsSync } from "node:fs";
import { resolve } from "node:path";

import { describe, expect, it } from "vitest";

import type { Topic } from "./api";
import droites from "./droites.json";
import { DESSINS_DES_NOTIONS } from "./figures-notions";
import { figureFor, figureOf } from "./figures";
import { TRACES } from "./traces";

const NAMES = [
  "accueil", "algebre", "algebre-lineaire", "analyse", "arithmetique", "geometrie", "probabilites", "topologie",
  "suites", "fonctions", "series", "integrales", ...Object.keys(DESSINS_DES_NOTIONS),
];

describe("les tracés des figures", () => {
  it.each(NAMES)("%s a ses deux images et son corail en tracés", (name) => {
    const figure = figureOf(name)!;
    for (const src of [figure.src, figure.craie]) expect(existsSync(resolve(__dirname, `../../public${src}`)), src).toBe(true);
    const { traits = [], points = [] } = TRACES[name];
    expect(traits.length + points.length).toBeGreaterThan(0);
    const numbers = [...traits.flatMap(({ d }) => d.match(/\d+/g)!.map(Number)), ...points.flat()];
    // Dans le repère de l'image, dont une trajectoire peut sortir un peu.
    expect(Math.max(...numbers)).toBeLessThan(1.1 * Math.max(figure.width, figure.height));
  });

  it("une notion passe avant son chapitre", () => {
    const topic = (slug: string, parent: string | null) => ({ slug, name: slug, parent }) as Topic;
    const topics = [topic("analyse", null), topic("calcul-integral", "analyse"), topic("equations-differentielles", "analyse"), topic("autre", null)];
    expect(figureFor(topics, ["analyse", "calcul-integral"])).toBe("integrales");
    expect(figureFor(topics, ["equations-differentielles"])).toBe("analyse");
    expect(figureFor([...topics, topic("derivation", "analyse")], ["analyse", "derivation"])).toBe("derivation");
    expect(figureFor(topics, ["autre", "inconnu"])).toBeNull();
  });

  it("l'accueil a ses 27 droites, dans l'image comme dans l'espace", () => {
    expect(new Set(TRACES.accueil.traits!.map(({ rang }) => rang)).size).toBe(27);
    expect(droites).toHaveLength(27);
  });
});
