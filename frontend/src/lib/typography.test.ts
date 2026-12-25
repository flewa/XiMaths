import { describe, expect, it } from "vitest";

import { insecables } from "./typography";

describe("insecables", () => {
  it("garde la ponctuation haute et les guillemets avec leur mot", () => {
    expect(insecables("Théorème de Baire : démonstration")).toBe("Théorème de Baire\u00a0: démonstration");
    expect(insecables("Où est « la » faute ?")).toBe("Où est «\u00a0la\u00a0» faute\u00a0?");
  });

  it("ne change rien d'autre", () => {
    expect(insecables("Abel's lemma: radius of convergence")).toBe("Abel's lemma: radius of convergence");
    expect(insecables("à 10:30, puis f(x)")).toBe("à 10:30, puis f(x)");
  });
});
