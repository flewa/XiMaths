import { describe, expect, it } from "vitest";

import type { Topic } from "./api";
import { FIGURE_NAMES } from "./figures";
import { SIGNES, chapitreDe, chapitreDuDessin, chapitreNomme, chapitreParmi } from "./signes";

const topic = (slug: string, parent: string | null) => ({ slug, parent, name: slug, exercises: 1 }) as Topic;

describe("signes des chapitres", () => {
  it("retrouve un chapitre par son nom, accents compris", () => {
    const names = ["Analyse", "Algèbre", "Algèbre linéaire", "Topologie", "Probabilités", "Arithmétique", "Géométrie"];
    expect(names.map(chapitreNomme)).toEqual(Object.keys(SIGNES));
    expect(chapitreNomme("Logique")).toBeNull();
    expect(chapitreNomme(undefined)).toBeNull();
  });

  it("donne à une notion le signe de son chapitre", () => {
    const topics = [topic("analyse", null), topic("derivation", "analyse")];
    expect(chapitreDe(topics, "derivation")).toBe("analyse");
    expect(chapitreDe(topics, "analyse")).toBe("analyse");
    expect(chapitreDe(topics, "inconnue")).toBeNull();
    expect(chapitreDe(topics, null)).toBeNull();
    expect(chapitreParmi(topics, ["logique", "derivation"])).toBe("analyse");
    expect(chapitreParmi(topics, [])).toBeNull();
  });

  it("teinte chaque dessin, sauf la surface de l'accueil", () => {
    expect(Object.keys(FIGURE_NAMES).filter((name) => !chapitreDuDessin(name))).toEqual(["accueil"]);
  });
});
