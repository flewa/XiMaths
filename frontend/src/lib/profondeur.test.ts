import { describe, expect, it } from "vitest";

import { sensDuPassage } from "./profondeur";

describe("sensDuPassage", () => {
  it("s'enfonce vers une page plus précise et remonte vers une page plus générale", () => {
    expect(sensDuPassage("/", "/exercices")).toBe("avance");
    expect(sensDuPassage("/exercices", "/exercices/129")).toBe("avance");
    expect(sensDuPassage("/exercices/129", "/exercices")).toBe("remonte");
    expect(sensDuPassage("/exercices", "/")).toBe("remonte");
  });

  it("à la même profondeur, avance, sauf quand on revient sur ses pas", () => {
    expect(sensDuPassage("/exercices", "/classements")).toBe("avance");
    expect(sensDuPassage("/classements", "/exercices", true)).toBe("remonte");
    expect(sensDuPassage("/exercices", "/exercices/129", true)).toBe("avance");
  });
});
