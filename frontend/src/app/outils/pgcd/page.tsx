import { Field, inputClass, primaryButtonClass } from "@/components/Form";
import { MathMarkdown } from "@/components/MathMarkdown";
import { MathText } from "@/components/MathText";
import { Outil, toolMetadata } from "@/components/Outil";
import { frenchSpacing } from "@/lib/course-notes";
import { toolPath } from "@/lib/guides";
import { MAX_DIGITS, type Euclid, combinationTex, euclid, factorTex, integerTex, parseInteger } from "@/lib/outils";

export const metadata = toolMetadata("pgcd");

type Props = { searchParams: Promise<{ a?: string | string[]; b?: string | string[] }> };

const EXAMPLE = { a: "120", b: "84" };
const ERROR = `Écris un entier, ${MAX_DIGITS} chiffres au plus.`;

/** Les calculs en Markdown : divisions, remontée, conclusion. */
function solution({ a, b, gcd, lcm, u, v, divisions, climb }: Euclid) {
  const [x, y] = [integerTex(a), integerTex(b)];
  if (a === 0n && b === 0n) {
    return "Tout entier divise $0$ : par convention, $\\operatorname{pgcd}(0, 0) = 0$.";
  }
  if (a === 0n || b === 0n) {
    const other = integerTex(a === 0n ? b : a);
    return `Tout entier divise $0$ : les diviseurs communs de $${x}$ et $${y}$ sont ceux de $${other}$, et le plus grand est $${integerTex(gcd)}$.`;
  }
  const parts: string[] = [];
  if (a < 0n || b < 0n) parts.push("Le signe ne change pas les diviseurs : on travaille avec les valeurs absolues.");
  parts.push(
    `### Les divisions\n\n$$\n\\begin{aligned} ${divisions
      .map((step) => `${integerTex(step.a)} &= ${integerTex(step.b)} \\times ${integerTex(step.q)} + ${integerTex(step.r)}`)
      .join(" \\\\ ")} \\end{aligned}\n$$`,
    climb.length === 0
      ? `Le premier reste est déjà nul : $${integerTex(gcd)}$ divise les deux nombres.`
      : `Le dernier reste non nul est $${integerTex(gcd)}$.`,
  );
  if (climb.length > 0) {
    parts.push(
      `### La remontée\n\n$$\n\\begin{aligned} ${integerTex(gcd)} ${climb
        .map((step) => `&= ${combinationTex(step.m, step.x, step.n, step.y)}`)
        .join(" \\\\ ")} \\end{aligned}\n$$`,
    );
  }
  parts.push(
    `### Résultat\n\n$$\n${x} \\times ${factorTex(u)} + ${factorTex(b)} \\times ${factorTex(v)} = ${integerTex(gcd)}\n$$`,
    `${gcd === 1n ? "Les deux entiers sont premiers entre eux. " : ""}Leur PPCM est $\\dfrac{\\lvert ab \\rvert}{\\operatorname{pgcd}(a, b)} = ${integerTex(lcm)}$.`,
  );
  return parts.join("\n\n");
}

export default async function PgcdPage({ searchParams }: Props) {
  const query = await searchParams;
  const first = (value?: string | string[]) => (Array.isArray(value) ? value[0] : value);
  const asked = query.a !== undefined || query.b !== undefined;
  const fields = asked ? { a: first(query.a) ?? "", b: first(query.b) ?? "" } : EXAMPLE;
  const [a, b] = [parseInteger(fields.a), parseInteger(fields.b)];
  return (
    <Outil slug="pgcd">
      {/* L'ancre amène au résultat : sur un téléphone, il est sous le formulaire. */}
      <form action={`${toolPath("pgcd")}#resultat`} method="get" className="panneau mt-8 grid max-w-2xl gap-4 sm:grid-cols-[1fr_1fr_auto] sm:items-start">
        <Field label="Premier entier" htmlFor="a" error={a === null ? ERROR : undefined}>
          <input id="a" name="a" defaultValue={fields.a} required autoComplete="off" maxLength={30} className={inputClass} />
        </Field>
        <Field label="Deuxième entier" htmlFor="b" error={b === null ? ERROR : undefined}>
          <input id="b" name="b" defaultValue={fields.b} required autoComplete="off" maxLength={30} className={inputClass} />
        </Field>
        <button className={`${primaryButtonClass} sm:mt-8`}>Calculer</button>
      </form>
      {a !== null && b !== null && (
        <section id="resultat" aria-labelledby="resultat-titre" className="mt-10 scroll-mt-20">
          <h2 id="resultat-titre">
            <MathText>{`${asked ? "" : "Exemple : "}$\\operatorname{pgcd}(${integerTex(a)}, ${integerTex(b)}) = ${integerTex(euclid(a, b).gcd)}$`}</MathText>
          </h2>
          <div className="mt-3">
            <MathMarkdown>{frenchSpacing(solution(euclid(a, b)))}</MathMarkdown>
          </div>
        </section>
      )}
    </Outil>
  );
}
