import { describe, expect, it } from "vitest";

import { excerpt, latexToText, pageDescription, pageTitle } from "./seo";

describe("excerpt", () => {
  it("drops Markdown markup and math delimiters", () => {
    const markdown = "## Énoncé\n\nÉtudier la **convergence** de $\\sum 1/n^2$, voir [le cours](https://example.com).";
    expect(excerpt(markdown)).toBe("Énoncé Étudier la convergence de ∑ 1/n², voir le cours.");
  });

  it("keeps short texts whole", () => {
    expect(excerpt("Montrer que $\\sqrt 2$ est irrationnel.")).toBe("Montrer que √2 est irrationnel.");
  });

  it("cuts long texts on a word, with an ellipsis", () => {
    const text = excerpt("mot ".repeat(100), 30);
    expect(text.length).toBeLessThanOrEqual(30);
    expect(text).toMatch(/^(mot )*mot…$/);
  });
});

describe("latexToText", () => {
  it("turns formulas into readable text", () => {
    expect(latexToText("\\displaystyle\\sum_{n \\geq 1} \\frac{1}{n^2}")).toBe("∑ (n ≥ 1) 1/n²");
    expect(latexToText("A \\in \\mathcal{M}_n(\\R)")).toBe("A ∈ Mₙ(ℝ)");
    expect(latexToText("\\frac{1}{n(n-1)} \\le \\sqrt{2}")).toBe("1/(n(n-1)) ≤ √2");
    expect(latexToText("\\lim_{x \\to 0} \\frac{\\sin x}{x} = 1")).toBe("lim (x → 0) (sin x)/x = 1");
  });

  it("writes a matrix row by row", () => {
    expect(latexToText("M = \\begin{pmatrix} 0 & 1 \\\\ 1 & 0 \\end{pmatrix}")).toBe("M = (0 1 ; 1 0)");
  });

  it("feeds the description of an exercise", () => {
    expect(excerpt("Montrer que la série $\\displaystyle\\sum_{n \\geq 1} \\frac{1}{n^2}$ converge.")).toBe(
      "Montrer que la série ∑ (n ≥ 1) 1/n² converge.",
    );
  });
});

describe("pageTitle", () => {
  it("garde la version la plus complète qui tient avec le nom du site", () => {
    expect(pageTitle("Intégrales de Wallis : exercice (MPSI)", "Wallis")).toBe("Intégrales de Wallis : exercice (MPSI)");
  });

  it("laisse tomber le nom du site, puis les précisions, avant de couper", () => {
    const long = "Une norme sur les matrices : exercice d'algèbre linéaire (MP)";
    expect(long.length).toBeLessThanOrEqual(65);
    expect(pageTitle(long)).toEqual({ absolute: long });
    expect(pageTitle(`${long} et davantage encore`, "Une norme")).toBe("Une norme");
    const cut = pageTitle("mot ".repeat(40));
    expect((cut as { absolute: string }).absolute.length).toBeLessThanOrEqual(65);
  });
});

describe("pageDescription", () => {
  it("garde des phrases entières quand elles suffisent", () => {
    const first = "Une première phrase assez longue pour dire l'essentiel de la page, sans rien ajouter de plus.";
    expect(pageDescription(`${first} ${"Une suite trop longue. ".repeat(6)}`).length).toBeLessThanOrEqual(160);
    expect(pageDescription(first)).toBe(first);
    expect(pageDescription("mot ".repeat(80))).toMatch(/…$/);
  });
});
