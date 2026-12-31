import type { Element, ElementContent, Root, RootContent } from "hast";
import rehypeKatex from "rehype-katex";
import rehypeStringify from "rehype-stringify";
import remarkMath from "remark-math";
import remarkParse from "remark-parse";
import remarkRehype from "remark-rehype";
import { unified } from "unified";

import { MACROS } from "./katex-macros";

/** Vrai si une ligne en retrait, juste après ce texte, continue une liste : la dernière ligne sans
 * retrait en ouvre un élément. */
function insideList(before: string) {
  const last = before.split("\n").findLast((line) => /^\S/.test(line));
  return last !== undefined && /^(?:\d+[.)]|[-*+])\s/.test(last);
}

/**
 * Ramène les écritures LaTeX usuelles à celles de remark-math, qui ne lit un bloc
 * que si les `$$` sont seuls sur leur ligne : `$$…$$` sur une ligne et `\[…\]`
 * deviennent des blocs, `\(…\)` des formules en ligne.
 */
export function normalizeMath(source: string) {
  return source
    .replace(/\\\[([\s\S]+?)\\\]/g, (_, body: string) => `\n$$\n${body.trim()}\n$$\n`)
    .replace(/^([ \t]*)\$\$(.+?)\$\$[ \t]*$/gm, (_, spaces: string, body: string, at: number, text: string) => {
      // Sous une question, la formule garde son retrait, sans quoi elle fermerait la liste. Hors
      // d'une liste, quatre espaces en feraient du code.
      const indent = spaces && insideList(text.slice(0, at)) ? spaces : "";
      return `${indent}$$\n${indent}${body.trim()}\n${indent}$$`;
    })
    .replace(/\\\((.+?)\\\)/g, (_, body: string) => `$${body}$`);
}

// Ce qui fait d'un morceau de formule une égalité ou une inégalité, et non une étiquette
// comme « (∗) ».
const RELATION =
  /=|<|>|\\(?:leq?(?:slant)?|geq?(?:slant)?|neq?|sim|simeq|approx|equiv|to|mapsto|longmapsto|iff|implies|in|notin|subset|subseteq|Rightarrow|Longrightarrow|Longleftrightarrow|longrightarrow|xrightarrow|perp)(?![A-Za-z])/;

// « donc », « soit », « pour tout x » : un mot de liaison, seul entre deux `\qquad`.
const LINK = /^\\text\{[^{}]*\}[.,;]?$/;

/**
 * Coupe une formule en bloc aux `\qquad` de premier niveau : hors des accolades, des
 * environnements (`\begin…\end`) et des `\left…\right`. Un mot de liaison fait un morceau à lui
 * seul : sur un téléphone, il passe à la ligne au lieu d'être coupé par le bord. Un autre morceau sans
 * relation (une étiquette) reste avec le précédent. Renvoie un seul morceau s'il n'y a rien à couper.
 */
export function splitFormula(tex: string): string[] {
  const pieces: string[] = [];
  let depth = 0;
  let start = 0;
  let index = 0;
  while (index < tex.length) {
    const char = tex[index];
    if (char === "\\") {
      const command = /^\\([A-Za-z]+|[\s\S])/.exec(tex.slice(index));
      const name = command?.[1] ?? "";
      const length = command?.[0].length ?? 1;
      if (name === "begin" || name === "left") depth++;
      else if (name === "end" || name === "right") depth--;
      else if (name === "qquad" && depth === 0) {
        pieces.push(tex.slice(start, index));
        start = index + length;
      }
      index += length;
      continue;
    }
    if (char === "{") depth++;
    else if (char === "}") depth--;
    index++;
  }
  pieces.push(tex.slice(start));

  const merged: string[] = [];
  for (const raw of pieces) {
    const piece = raw.trim();
    if (!piece) continue;
    if (merged.length > 0 && !RELATION.test(piece) && !LINK.test(piece)) merged[merged.length - 1] += ` \\qquad ${piece}`;
    else merged.push(piece);
  }
  if (merged.length > 1 && !RELATION.test(merged[0])) merged.splice(0, 2, `${merged[0]} \\qquad ${merged[1]}`);
  return merged.length > 0 ? merged : [tex];
}

type MarkdownNode = { type: string; value?: string; children?: MarkdownNode[]; data?: Record<string, unknown> };

/** Un bloc de formule tel que remark-math le produit, pour rehype-katex. */
function displayMath(value: string): MarkdownNode {
  const code = {
    type: "element",
    tagName: "code",
    properties: { className: ["language-math", "math-display"] },
    children: [{ type: "text", value }],
  };
  return { type: "math", value, data: { hName: "pre", hChildren: [code] } };
}

/** Une formule en bloc faite de plusieurs égalités séparées par `\qquad` devient une rangée
 * de formules : côte à côte sur un écran large, l'une sous l'autre sur un téléphone, au lieu
 * d'une seule ligne qu'il faudrait faire défiler. */
export function splitWideFormulas() {
  function visit(node: MarkdownNode) {
    const children = node.children;
    if (!children) return;
    children.forEach((child, index) => {
      if (child.type !== "math" || typeof child.value !== "string") return visit(child);
      const parts = splitFormula(child.value);
      if (parts.length < 2) return;
      children[index] = {
        type: "mathRow",
        data: { hName: "div", hProperties: { className: ["math-row"] } },
        children: parts.map(displayMath),
      };
    });
  }
  return (tree: unknown) => visit(tree as MarkdownNode);
}

// Ponctuation haute précédée d'une espace insécable (typographie française).
const GLUED_PUNCTUATION = /^\u00a0[:;!?]/;
// Virgule, point ou parenthèse collés à la formule.
const CLOSING_PUNCTUATION = /^[,.;)]/;

/** Les morceaux entre lesquels KaTeX laisse la ligne se couper. */
function breakableParts(node: Element): number {
  const className = node.properties?.className;
  if (Array.isArray(className) && className.includes("katex-base")) return 1;
  return node.children.reduce((sum, child) => sum + (child.type === "element" ? breakableParts(child) : 0), 0);
}

/** Le dernier de ces morceaux. */
function lastPart(node: Element): Element | null {
  const className = node.properties?.className;
  if (Array.isArray(className) && className.includes("katex-base")) return node;
  for (const child of node.children.toReversed()) {
    const found = child.type === "element" ? lastPart(child) : null;
    if (found) return found;
  }
  return null;
}

/** Combien de caractères du texte qui suit restent avec la formule. */
function gluedLength(text: string): number {
  if (GLUED_PUNCTUATION.test(text)) return 2;
  return CLOSING_PUNCTUATION.test(text) ? 1 : 0;
}

function isFormula(node: RootContent | ElementContent | undefined): node is Element {
  const className = node?.type === "element" ? node.properties?.className : undefined;
  return Array.isArray(className) && className.includes("katex");
}

/** Garde une formule et la ponctuation qui la suit sur une même ligne : le navigateur couperait
 * sinon entre les deux, et la ligne suivante commencerait par « : » ou par un point. Une formule
 * courte et sa ponctuation deviennent insécables ; une formule longue garde le droit de se couper,
 * et sa ponctuation rejoint son dernier morceau. */
export function keepPunctuationWithMath() {
  function glue(node: Root | Element) {
    const children: (RootContent | ElementContent)[] = node.children;
    for (let index = 0; index < children.length; index++) {
      const child = children[index];
      if (child.type === "element") glue(child);
      const next = children[index + 1];
      const glued = isFormula(child) && next?.type === "text" ? gluedLength(next.value) : 0;
      if (glued > 0 && isFormula(child) && next?.type === "text") {
        const mark = { type: "text" as const, value: next.value.slice(0, glued) };
        const span = (className: string, inside: ElementContent[]): Element => ({
          type: "element",
          tagName: "span",
          properties: { className: [className] },
          children: inside,
        });
        const last = breakableParts(child) > 1 ? lastPart(child) : null;
        last?.children.push(span("math-ponctuation", [mark]));
        const rest = next.value.slice(glued);
        children.splice(index, 2, last ? child : span("math-glue", [child, mark]), ...(rest ? [{ type: "text" as const, value: rest }] : []));
      }
    }
  }
  return (tree: Root) => glue(tree);
}

/** Pose les ancres données sur les titres de niveau 2, dans l'ordre : le sommaire d'une fiche
 * pointe vers ses parties. Chaque partie devient une <section>, que le navigateur ne met en page
 * qu'à son approche (`.partie` dans globals.css) : une longue fiche s'affiche sans attendre. */
function splitIntoParts(ids: string[]) {
  return () => (tree: Root) => {
    const parts: RootContent[] = [];
    let part: Element | null = null;
    let index = 0;
    // Seuls les titres du premier niveau du texte : ceux que `outline` a trouvés en début de ligne.
    for (const child of tree.children) {
      if (child.type === "element" && child.tagName === "h2") {
        if (index < ids.length) {
          child.properties = { ...child.properties, id: ids[index++], className: ["scroll-mt-20"] };
        }
        part = { type: "element", tagName: "section", properties: { className: ["partie"] }, children: [] };
        parts.push(part);
      }
      if (part) part.children.push(child as ElementContent);
      else parts.push(child);
    }
    for (const section of parts) {
      if (section.type === "element" && section.tagName === "section") {
        // La hauteur supposée d'une partie pas encore mise en page : la barre de défilement est juste.
        const blocks = section.children.filter((child) => child.type === "element").length;
        section.properties.style = `contain-intrinsic-size:auto ${blocks * 4}rem`;
      }
    }
    tree.children = parts;
  };
}

const SAFE_PROTOCOL = /^(https?|ircs?|mailto|xmpp)$/i;

/** Une adresse relative, ou d'un protocole sans danger ; vide sinon (« javascript: », « data: »). */
export function safeUrl(value: string) {
  const colon = value.indexOf(":");
  const [slash, question, hash] = ["/", "?", "#"].map((mark) => value.indexOf(mark));
  const relative =
    colon === -1 ||
    (slash !== -1 && colon > slash) ||
    (question !== -1 && colon > question) ||
    (hash !== -1 && colon > hash);
  return relative || SAFE_PROTOCOL.test(value.slice(0, colon)) ? value : "";
}

/** Les textes viennent des membres : aucune adresse ne doit exécuter de script. */
function safeLinks() {
  function clean(node: Root | Element) {
    for (const child of node.children) {
      if (child.type !== "element") continue;
      for (const name of ["href", "src"]) {
        const value = child.properties[name];
        if (value !== undefined) child.properties[name] = safeUrl(String(value));
      }
      clean(child);
    }
  }
  return (tree: Root) => clean(tree);
}

function toHtml(source: string, headingIds?: string[]) {
  const katexOptions = {
    trust: false,
    strict: "ignore" as const,
    throwOnError: false,
    maxExpand: 1000,
    maxSize: 20,
    // Copie fraîche : une macro définie dans un texte ne fuit pas dans le suivant.
    macros: { ...MACROS },
  };
  const pipeline = unified()
    .use(remarkParse)
    .use(remarkMath)
    .use(splitWideFormulas)
    // Le HTML écrit dans un texte est ignoré : `allowDangerousHtml` reste à non.
    .use(remarkRehype)
    .use(safeLinks)
    .use(rehypeKatex, katexOptions)
    .use(keepPunctuationWithMath);
  if (headingIds) pipeline.use(splitIntoParts(headingIds));
  return String(pipeline.use(rehypeStringify).processSync(normalizeMath(source)));
}

// Les derniers textes rendus, au plus 24 millions de caractères (environ 50 Mo) : composer les
// formules d'une longue fiche prend un dixième de seconde, à ne pas refaire à chaque visite.
const MAX_CACHED = 24_000_000;
const rendered = new Map<string, string>();
let cached = 0;

/** Un texte en Markdown et LaTeX, rendu en HTML sûr. */
export function renderMarkdown(source: string, headingIds?: string[]) {
  const key = headingIds ? `${headingIds.join(" ")}\n${source}` : source;
  const known = rendered.get(key);
  if (known !== undefined) {
    // Remis en fin de file : le plus ancien sort le premier.
    rendered.delete(key);
    rendered.set(key, known);
    return known;
  }
  const html = toHtml(source, headingIds);
  rendered.set(key, html);
  cached += key.length + html.length;
  for (const [oldest, value] of rendered) {
    if (cached <= MAX_CACHED) break;
    rendered.delete(oldest);
    cached -= oldest.length + value.length;
  }
  return html;
}
