import { describe, expect, it } from "vitest";

import type { ExerciseSummary, Topic } from "./api";
import { facetCounts, filterExercises, readDifficulty } from "./catalog";

const topics: Topic[] = [
  { name: "Analyse", slug: "analyse", parent: null, exercises: 2 },
  { name: "Suites", slug: "suites", parent: "analyse", exercises: 1 },
  { name: "Algèbre", slug: "algebre", parent: null, exercises: 1 },
];

function exercise(id: number, fields: Partial<ExerciseSummary>): ExerciseSummary {
  return {
    id,
    title: `Exercice ${id}`,
    title_text: `Exercice ${id}`,
    difficulty: 1,
    primary_level: "L1",
    levels: ["L1"],
    topics: ["Analyse"],
    notions: [],
    validated_solutions: 0,
    submitted_solutions: 0,
    votes: 0,
    published_at: "2026-11-06T19:18:42Z",
    has_correction: false,
    is_new: false,
    author_profile: null,
    bank: "",
    bank_number: null,
    from_contest: false,
    ...fields,
  };
}

const exercises = [
  exercise(1, { levels: ["L1", "MPSI"], notions: ["Suites"] }),
  exercise(2, { difficulty: 3 }),
  exercise(3, { topics: ["Algèbre"], levels: ["MPSI"], primary_level: "MPSI" }),
];
const ids = (list: ExerciseSummary[]) => list.map((item) => item.id);

describe("filterExercises", () => {
  it("croise niveau, chapitre et difficulté", () => {
    expect(ids(filterExercises(exercises, {}, topics))).toEqual([1, 2, 3]);
    expect(ids(filterExercises(exercises, { level: "MPSI" }, topics))).toEqual([1, 3]);
    expect(ids(filterExercises(exercises, { level: "MPSI", topic: "analyse" }, topics))).toEqual([1]);
    expect(ids(filterExercises(exercises, { difficulty: 3 }, topics))).toEqual([2]);
  });

  it("accepte une notion, et ne garde rien pour un chapitre inconnu", () => {
    expect(ids(filterExercises(exercises, { topic: "suites" }, topics))).toEqual([1]);
    expect(filterExercises(exercises, { topic: "cuisine" }, topics)).toEqual([]);
  });
});

describe("facetCounts", () => {
  it("compte chaque choix sans son propre filtre, avec ceux des autres", () => {
    const counts = facetCounts(exercises, { level: "MPSI", topic: "analyse" }, topics);
    // Les chapitres ouverts à la MPSI, comme si aucun n'était choisi.
    expect(counts.topics.get("Analyse")).toBe(1);
    expect(counts.topics.get("Algèbre")).toBe(1);
    // Les niveaux des exercices d'analyse, comme si aucun n'était choisi.
    expect(counts.levels.get("L1")).toBe(2);
    expect(counts.levels.get("MPSI")).toBe(1);
    expect(counts.difficulties.get("1")).toBe(1);
    expect(counts.difficulties.get("3")).toBeUndefined();
  });
});

describe("readDifficulty", () => {
  it("n'accepte que 1 à 5", () => {
    expect(readDifficulty("3")).toBe(3);
    for (const value of [undefined, "", "0", "6", "2.5", "abc"]) expect(readDifficulty(value)).toBeUndefined();
  });
});
