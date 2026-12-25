import { createElement } from "react";
import { renderToStaticMarkup } from "react-dom/server";
import { describe, expect, it } from "vitest";

import { MathText } from "./MathText";

const render = (text: string) => renderToStaticMarkup(createElement(MathText, null, text));

describe("MathText", () => {
  it("rend les formules $…$ d'un titre et garde le texte autour", () => {
    const html = render("Reste de $3^{100}$ modulo 7");
    expect(html.startsWith("Reste de <span class=\"math-text formule-courte\">")).toBe(true);
    expect(html).toContain("katex");
    expect(html.endsWith("</span> modulo 7")).toBe(true);
  });

  it("ne protège de la coupure que les formules assez courtes pour tenir", () => {
    expect(render("Intégrale de $\\ln x / x^2$")).toContain("formule-courte");
    expect(render("Sur $\\{(x, y) : x^2 + y^2 \\leq 1\\}$")).toContain("formule-moyenne");
    expect(render("$\\sum_{n=1}^{+\\infty} \\frac{1}{n(n+1)(n+2)} = \\frac14$")).toContain('class="math-text"');
  });

  it("connaît les macros du site et laisse un titre sans formule intact", () => {
    expect(render("Générateurs du groupe $\\Z/12\\Z$")).toContain("mathbb");
    expect(render("Longueur de l'astroïde")).toBe("Longueur de l&#x27;astroïde");
  });

  it("garde la ponctuation avec la formule, et avec son mot", () => {
    expect(render("Intégrale sur $[0, 1]$ : calcul")).toContain("<span>\u00a0:</span></span></span></span></span> calcul");
    expect(render("Rolle : énoncé")).toBe("Rolle\u00a0: énoncé");
    expect(render("Suite $u_n$ et somme")).toContain("</span> et somme");
  });

  it("n'exécute rien : le texte d'une formule est échappé", () => {
    expect(render("$\\text{<script>}$")).not.toContain("<script>");
  });
});
