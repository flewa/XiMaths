import { createElement } from "react";
import { renderToStaticMarkup } from "react-dom/server";
import { describe, expect, it } from "vitest";

import { MathMarkdown, splitFormula } from "./MathMarkdown";

function render(markdown: string) {
  return renderToStaticMarkup(createElement(MathMarkdown, null, markdown));
}

describe("MathMarkdown", () => {
  it("colle à la formule la ponctuation précédée d'une espace insécable", () => {
    const html = render("Soit $x$\u00a0: alors $y$\u00a0; fin.");
    expect(html.match(/class="math-glue"/g)).toHaveLength(2);
    expect(html).toContain("\u00a0:</span> alors");
    expect(html).toContain("\u00a0;</span> fin.");
  });

  it("garde la virgule et le point avec une formule courte", () => {
    expect(render("Soit $x$, puis $y$.").match(/class="math-glue"/g)).toHaveLength(2);
  });

  it("met la ponctuation dans le dernier morceau d'une formule qui se coupe", () => {
    const html = render("On a $a + b = c$\u00a0: donc.");
    expect(html).not.toContain("math-glue");
    expect(html).toMatch(/<span class="math-ponctuation">\u00a0:<\/span><\/span><\/span><\/span> donc\./);
  });

  it("ne touche ni au texte ordinaire ni à une ponctuation séparée par une espace ordinaire", () => {
    const html = render("Soit $x$ : alors $y$ fin.");
    expect(html).not.toContain("math-glue");
    expect(html).toContain("katex");
  });
});

describe("splitFormula", () => {
  it("coupe aux \\qquad de premier niveau, ponctuation comprise", () => {
    expect(splitFormula("a = 1, \\qquad b \\leq 2.")).toEqual(["a = 1,", "b \\leq 2."]);
  });

  it("ne coupe ni dans un environnement, ni dans des accolades, ni entre \\left et \\right", () => {
    for (const tex of [
      "\\begin{cases} 1 & x = 0 \\qquad \\\\ 0 & x = 1 \\end{cases}",
      "\\text{a = b \\qquad c = d}",
      "\\left( x = 1 \\qquad y = 2 \\right)",
    ]) {
      expect(splitFormula(tex)).toEqual([tex]);
    }
  });

  it("garde une étiquette ou un « donc » avec l'égalité voisine", () => {
    expect(splitFormula("u + v = w. \\qquad (\\ast)")).toEqual(["u + v = w. \\qquad (\\ast)"]);
    expect(splitFormula("a \\to 0, \\qquad \\text{donc} \\qquad b \\to 0.")).toEqual([
      "a \\to 0, \\qquad \\text{donc}",
      "b \\to 0.",
    ]);
  });

  it("ne prend pas \\int ou \\left pour des relations", () => {
    expect(splitFormula("\\int f \\qquad \\left| g \\right|")).toHaveLength(1);
  });
});

describe("MathMarkdown, formules en rangée", () => {
  it("rend chaque égalité dans sa propre formule, dans une rangée", () => {
    const html = render("$$\na = 1, \\qquad b = 2.\n$$");
    expect(html).toContain('class="math-row"');
    expect(html.match(/class="katex-display"/g)).toHaveLength(2);
  });

  it("laisse une formule simple telle quelle", () => {
    const html = render("$$\na = 1\n$$");
    expect(html).not.toContain("math-row");
    expect(html.match(/class="katex-display"/g)).toHaveLength(1);
  });
});
