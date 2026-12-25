import { describe, expect, it } from "vitest";

import { points, suivre } from "./corail";
import { TRACES } from "./traces";

describe("le corail qui se trace", () => {
  it("lit les tracés de figures.py", () => {
    expect(points("M1 2L3 4")).toEqual([[1, 2], [3, 4]]);
    expect(points("M0 0L3 0L3 4Z")).toEqual([[0, 0], [3, 0], [3, 4], [0, 0]]);
    for (const { traits = [] } of Object.values(TRACES))
      for (const { d } of traits) expect(points(d).flat().every(Number.isFinite)).toBe(true);
  });

  it("ajoute à chaque appel le seul bout qui manque, sans trou", () => {
    const jusqua = suivre([[0, 0], [10, 0], [10, 10]]);
    expect(jusqua(0.25)).toEqual([[0, 0], [5, 0]]);
    expect(jusqua(0.75)).toEqual([[5, 0], [10, 0], [10, 5]]);
    expect(jusqua(1)).toEqual([[10, 5], [10, 10]]);
    expect(jusqua(1)).toEqual([[10, 10]]);
  });
});
