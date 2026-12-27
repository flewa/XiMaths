import { describe, expect, it } from "vitest";

import { pousse, sensDuPassage } from "./profondeur";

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

describe("pousse", () => {
  it("pousse la page un peu plus loin que le bord voulu, puisqu'elle recule vers le milieu", () => {
    // Un téléphone de 384 px, un menu de 323 : le bord de la page doit se voir à 339.
    const milieu = 192;
    expect(milieu + ((pousse(339, 384) - milieu) * 1100) / 1270).toBeCloseTo(339);
    expect(pousse(339, 384)).toBeGreaterThan(339);
  });
});
