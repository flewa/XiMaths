import { createElement } from "react";
import { renderToStaticMarkup } from "react-dom/server";
import { describe, expect, it } from "vitest";

import { renderMarkdown, safeUrl, splitFormula } from "@/lib/markdown";

import { MathMarkdown } from "./MathMarkdown";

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

describe("formule centrée dans une question numérotée", () => {
  it("reste dans sa question, avec le texte qui la suit, et ne casse pas la numérotation", () => {
    const html = render("1. On pose\n   $$x = 1$$\n   puis on conclut.\n2. Fin.");
    expect(html.match(/<ol/g)).toHaveLength(1);
    expect(html.match(/<li/g)).toHaveLength(2);
    expect(html).toContain("katex-display");
    expect(html.indexOf("puis on conclut")).toBeLessThan(html.indexOf("</li>"));
  });

  it("n'est pas prise pour du code quand elle est très décalée", () => {
    expect(render("Texte\n\n     $$x = 1$$")).toContain("katex-display");
  });
});

describe("textes des membres", () => {
  it("n'exécute rien de ce qu'écrit un membre", () => {
    const html = render(
      "<script>alert(1)</script><img src=x onerror=alert(1)>\n\n[a](javascript:alert(1)) [b](JaVaScRiPt:alert(1)) [c](data:text/html,x) ![d](vbscript:x)\n\n$\\href{javascript:alert(1)}{x}$",
    );
    expect(html).not.toMatch(/<script|onerror|href="(?:java|data|vb)|src="vb/i);
    expect(html).toContain('<a href="">a</a>');
  });

  it("garde les liens ordinaires", () => {
    for (const url of ["/rappels/x", "#partie", "https://ximaths.fr/a:b", "mailto:a@b.fr", "?q=a:b"]) {
      expect(safeUrl(url)).toBe(url);
    }
    expect(safeUrl("javascript:alert(1)//")).toBe("");
  });

  it("pose les ancres du sommaire et range chaque partie dans sa section", () => {
    const html = renderMarkdown("Début\n\n## Un\n\ntexte\n\n## Deux", ["un", "deux"]);
    expect(html).toMatch(/<h2 id="un" class="scroll-mt-20">Un<\/h2>/);
    expect(html.match(/<section class="partie"/g)).toHaveLength(2);
  });
});

describe("splitFormula", () => {
  it("coupe aux \\qquad de premier niveau, ponctuation comprise", () => {
    expect(splitFormula("a = 1, \\qquad b \\leq 2.")).toEqual(["a = 1,", "b \\leq 2."]);
    expect(splitFormula("a \\leqslant 1, \\qquad b \\geqslant 2.")).toEqual(["a \\leqslant 1,", "b \\geqslant 2."]);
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

  it("garde une étiquette avec l'égalité voisine, et laisse un « donc » passer seul à la ligne", () => {
    expect(splitFormula("u + v = w. \\qquad (\\ast)")).toEqual(["u + v = w. \\qquad (\\ast)"]);
    expect(splitFormula("a \\to 0, \\qquad \\text{donc} \\qquad b \\to 0.")).toEqual([
      "a \\to 0,",
      "\\text{donc}",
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

describe("une formule à part, sous une question", () => {
  it("reste dans sa question, sans couper la liste", () => {
    const html = renderMarkdown("1. Calculer\n\n   $$x = 1.$$\n\n   Conclure.\n2. Montrer que $y = 2$.");
    expect(html.match(/<ol/g)).toHaveLength(1);
    expect(html.match(/<li/g)).toHaveLength(2);
    expect(html).toContain("katex-display");
    expect(html).not.toContain("<pre");
  });

  it("reste une formule hors d'une liste, même en retrait", () => {
    const html = renderMarkdown("Un texte.\n\n    $$x = 1$$");
    expect(html).toContain("katex-display");
    expect(html).not.toContain("<pre");
  });
});
