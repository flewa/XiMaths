import { describe, expect, it } from "vitest";

import { closest } from "./suggest";

const TOPICS = ["Calcul intégral", "Séries entières", "Réduction", "Polynômes", "Groupes et anneaux"].map((name) => ({ name }));
const names = (query: string) => closest(query, TOPICS).map((topic) => topic.name);

describe("closest", () => {
  it("retrouve un chapitre malgré une faute de frappe ou un accent oublié", () => {
    expect(names("intégrle")).toEqual(["Calcul intégral"]);
    expect(names("polynome")).toEqual(["Polynômes"]);
    expect(names("serie entieres")).toEqual(["Séries entières"]);
  });

  it("ne propose rien quand rien ne ressemble", () => {
    expect(names("zzzz")).toEqual([]);
    expect(names("")).toEqual([]);
  });
});
