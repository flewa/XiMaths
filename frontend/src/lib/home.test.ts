import { describe, expect, it } from "vitest";

import type { CourseNoteSummary, DailyChallenge, ExerciseSummary, Skill } from "./api";
import { dayLabel, firstExercise, homeHref, homeView, litPart, nextSkill, suggestedNotes, todayChallenge } from "./home";

const skill = (topic: string, solved: number, mastery: number, next = true): Skill => ({
  topic,
  slug: topic,
  mastery,
  solved,
  target: 1,
  next: next ? { id: 1, title: `Exercice de ${topic}`, difficulty: 2 } : null,
});

describe("litPart", () => {
  it("n'allume rien tant que rien n'est résolu, et tout à la maîtrise complète", () => {
    expect(litPart({ mastery: 0, solved: 0 })).toBe(0);
    expect(litPart({ mastery: 5, solved: 9 })).toBe(100);
  });

  it("montre déjà quelque chose au premier exercice résolu", () => {
    expect(litPart({ mastery: 0.2, solved: 1 })).toBeGreaterThan(14);
  });
});

describe("nextSkill", () => {
  it("continues where the member solved the most, then where they master best", () => {
    expect(nextSkill([skill("algebre", 1, 0.4), skill("analyse", 3, 1.2), skill("topologie", 3, 2)])?.topic).toBe(
      "topologie",
    );
  });

  it("skips chapters with nothing to suggest", () => {
    expect(nextSkill([skill("analyse", 5, 3, false), skill("algebre", 0, 0)])?.topic).toBe("algebre");
    expect(nextSkill([skill("analyse", 5, 3, false)])).toBeNull();
  });
});

describe("firstExercise", () => {
  const exercise = (id: number, difficulty: number, submitted_solutions: number, primary_level = "MPSI") =>
    ({ id, difficulty, submitted_solutions, primary_level }) as ExerciseSummary;

  it("prend le plus facile, puis celui que personne n'a résolu, puis celui de ce niveau", () => {
    const list = [exercise(1, 2, 0), exercise(2, 1, 3), exercise(3, 1, 0, "L1"), exercise(4, 1, 0)];
    expect(firstExercise(list, "MPSI", 0)?.id).toBe(4);
    expect(firstExercise(list.slice(0, 3), "MPSI", 0)?.id).toBe(3);
    expect(firstExercise(list.slice(0, 2), "MPSI", 0)?.id).toBe(2);
    expect(firstExercise([], "MPSI", 0)).toBeNull();
  });

  it("répartit les membres, sans changer d'un jour à l'autre", () => {
    const list = [exercise(8, 1, 0), exercise(5, 1, 0)];
    expect(firstExercise(list, null, 10)?.id).toBe(5);
    expect(firstExercise(list, null, 11)?.id).toBe(8);
    expect(firstExercise([...list].reverse(), null, 11)?.id).toBe(8);
  });
});

describe("todayChallenge", () => {
  const FIRST_YEAR = ["L1", "MPSI", "MP2I", "PCSI", "PTSI"];
  const SECOND_YEAR = ["L2", "MP", "PC", "PSI", "PT"];
  const challenge = (level: string, group_levels: string[], status: string | null = null) =>
    ({ level, group_levels, attempt: status ? { session_id: 1, status } : null }) as DailyChallenge;

  it("returns the challenge of the declared level's group, with where the member stands", () => {
    const today = [challenge("L2", SECOND_YEAR), challenge("L1", FIRST_YEAR)];
    expect(todayChallenge(today, "L1")).toMatchObject({ challenge: { level: "L1" }, state: "a-faire" });
    // Le défi de 1re année vaut pour tous ses niveaux, quel que soit celui de l'exercice tiré.
    expect(todayChallenge(today, "MPSI")?.challenge.level).toBe("L1");
    expect(todayChallenge(today, "M1")).toBeNull();
    expect(todayChallenge([challenge("L1", FIRST_YEAR, "en_pause")], "L1")?.state).toBe("en-cours");
    expect(todayChallenge([challenge("L1", FIRST_YEAR, "rendue")], "L1")?.state).toBe("fait");
  });

  it("falls back to the first open challenge when no level is declared", () => {
    expect(todayChallenge([challenge("L2", SECOND_YEAR), challenge("L1", FIRST_YEAR)], null)?.challenge.level).toBe("L2");
    expect(todayChallenge([], null)).toBeNull();
  });
});

describe("vues de l'accueil", () => {
  it("garde le niveau d'un onglet à l'autre et omet les valeurs par défaut", () => {
    expect(homeHref("pour-toi", undefined)).toBe("/");
    expect(homeHref("tendance", undefined)).toBe("/?vue=tendance");
    expect(homeHref("sans-solution", "MP")).toBe("/?niveau=MP&vue=sans-solution");
    expect(homeHref("pour-toi", "tous")).toBe("/?niveau=tous");
  });

  it("revient au fil pour une vue inconnue", () => {
    expect(homeView("nouveaux").sort).toBe("recent");
    expect(homeView("nimporte").value).toBe("pour-toi");
    expect(homeView(undefined).sort).toBeNull();
  });
});

describe("suggestedNotes", () => {
  const note = (slug: string, cycle: "sup" | "spe", topic: string, published = true) =>
    ({ slug, cycle, topic_name: topic, published }) as CourseNoteSummary;
  const notes = [
    note("complexes", "sup", "Nombres complexes"),
    note("polynomes", "sup", "Polynômes"),
    note("series", "spe", "Séries entières"),
    note("reduction", "spe", "Réduction des endomorphismes"),
    note("brouillon", "spe", "Séries numériques", false),
  ];

  it("propose d'abord les notions du fil, puis le cycle du niveau, jamais un brouillon", () => {
    const slugs = (year: number | null, topics: string[]) =>
      suggestedNotes(notes, { year, topics }).map((item) => item.slug);
    expect(slugs(2, ["Polynômes", "Séries numériques"])).toEqual(["polynomes", "series", "reduction"]);
    expect(slugs(1, [])).toEqual(["complexes", "polynomes", "series"]);
    expect(slugs(null, ["Réduction des endomorphismes"])).toEqual(["reduction", "complexes", "polynomes"]);
  });
});

describe("dayLabel", () => {
  it("écrit le jour à l'heure de Paris, avec une majuscule", () => {
    expect(dayLabel(new Date("2026-11-08T12:00:00Z"))).toBe("Dimanche 8 novembre");
    // 23 h 30 à Paris le 7, déjà le 8 en temps universel ? Non : 22 h 30 UTC le 7 est 23 h 30 à Paris.
    expect(dayLabel(new Date("2026-11-07T22:30:00Z"))).toBe("Samedi 7 novembre");
    expect(dayLabel(new Date("2026-11-07T23:30:00Z"))).toBe("Dimanche 8 novembre");
  });
});

describe("vues de l'accueil", () => {
  it("garde le niveau d'un onglet à l'autre et omet les valeurs par défaut", () => {
    expect(homeHref("pour-toi", undefined)).toBe("/");
    expect(homeHref("tendance", undefined)).toBe("/?vue=tendance");
    expect(homeHref("sans-solution", "MP")).toBe("/?niveau=MP&vue=sans-solution");
    expect(homeHref("pour-toi", "tous")).toBe("/?niveau=tous");
  });

  it("revient au fil pour une vue inconnue", () => {
    expect(homeView("nouveaux").sort).toBe("recent");
    expect(homeView("nimporte").value).toBe("pour-toi");
    expect(homeView(undefined).sort).toBeNull();
  });
});

describe("suggestedNotes", () => {
  const note = (slug: string, cycle: "sup" | "spe", topic: string, published = true) =>
    ({ slug, cycle, topic_name: topic, published }) as CourseNoteSummary;
  const notes = [
    note("complexes", "sup", "Nombres complexes"),
    note("polynomes", "sup", "Polynômes"),
    note("series", "spe", "Séries entières"),
    note("reduction", "spe", "Réduction des endomorphismes"),
    note("brouillon", "spe", "Séries numériques", false),
  ];

  it("propose d'abord les notions du fil, puis le cycle du niveau, jamais un brouillon", () => {
    const slugs = (year: number | null, topics: string[]) =>
      suggestedNotes(notes, { year, topics }).map((item) => item.slug);
    expect(slugs(2, ["Polynômes", "Séries numériques"])).toEqual(["polynomes", "series", "reduction"]);
    expect(slugs(1, [])).toEqual(["complexes", "polynomes", "series"]);
    expect(slugs(null, ["Réduction des endomorphismes"])).toEqual(["reduction", "complexes", "polynomes"]);
  });
});

describe("dayLabel", () => {
  it("écrit le jour à l'heure de Paris, avec une majuscule", () => {
    expect(dayLabel(new Date("2026-11-08T12:00:00Z"))).toBe("Dimanche 8 novembre");
    // En novembre, Paris a une heure d'avance sur le temps universel.
    expect(dayLabel(new Date("2026-11-07T22:30:00Z"))).toBe("Samedi 7 novembre");
    expect(dayLabel(new Date("2026-11-07T23:30:00Z"))).toBe("Dimanche 8 novembre");
  });
});
