import Link from "@/components/Link";

import { choiceClass, inputClass, primaryButtonClass } from "@/components/Form";
import { MathMarkdown } from "@/components/MathMarkdown";
import { MathText } from "@/components/MathText";
import { Outil, toolMetadata } from "@/components/Outil";
import { frenchSpacing } from "@/lib/course-notes";
import { toolPath } from "@/lib/guides";
import {
  MAX_SIZE,
  MIN_SIZE,
  type Matrix,
  crossTex,
  determinantTex,
  diagonalTex,
  eliminate,
  fractionTex,
  parseCoefficient,
} from "@/lib/outils";

export const metadata = toolMetadata("determinant");

type Props = { searchParams: Promise<{ n?: string | string[]; m?: string | string[] }> };

const SIZES = Array.from({ length: MAX_SIZE - MIN_SIZE + 1 }, (_, index) => MIN_SIZE + index);
const DEFAULT_SIZE = 3;

// Une matrice d'exemple par taille : la page montre un calcul complet dès l'arrivée.
const EXAMPLES: Record<number, string[]> = {
  2: ["3", "5", "2", "4"],
  3: ["1", "2", "3", "2", "5", "3", "1", "0", "8"],
  4: ["1", "2", "0", "1", "2", "3", "1", "0", "0", "1", "2", "1", "1", "0", "1", "3"],
  5: ["1", "1", "0", "0", "0", "1", "3", "1", "0", "0", "0", "1", "2", "1", "0", "0", "0", "1", "3", "1", "0", "0", "0", "1", "2"],
};

/** « a, b et c ». */
const enumeration = (items: string[]) => items.join(", ").replace(/, ([^,]*)$/, " et $1");

/** Le calcul en Markdown : une opération par étape, puis le produit de la diagonale. */
function solution(matrix: Matrix) {
  if (matrix.length === 2) {
    return `$$\n${determinantTex(matrix)} = ${crossTex(matrix)} = ${fractionTex(eliminate(matrix).value)}\n$$`;
  }
  const { steps, value, emptyColumn } = eliminate(matrix);
  const last = steps.at(-1) ?? { matrix, sign: 1 as const };
  const parts = [`On part de\n\n$$\n\\det A = ${determinantTex(matrix)}.\n$$`];
  for (const step of steps) {
    const swap = step.operations[0].includes("leftrightarrow");
    parts.push(
      `${enumeration(step.operations.map((operation) => `$${operation}$`))}${swap ? " (l'échange change le signe)" : ""} :\n\n$$\n\\det A = ${determinantTex(step.matrix, step.sign)}\n$$`,
    );
  }
  parts.push(
    emptyColumn === null
      ? `La matrice est triangulaire : son déterminant est le produit des coefficients diagonaux.\n\n$$\n\\det A = ${diagonalTex(last.matrix, last.sign)} = ${fractionTex(value)}\n$$`
      : `Dans la colonne ${emptyColumn}, il ne reste que des zéros à partir de la diagonale : aucun pivot possible, donc $\\det A = 0$. La matrice $A$ n'est pas inversible.`,
  );
  return parts.join("\n\n");
}

export default async function DeterminantPage({ searchParams }: Props) {
  const query = await searchParams;
  const asked = Number(Array.isArray(query.n) ? query.n[0] : query.n);
  const size = SIZES.includes(asked) ? asked : DEFAULT_SIZE;
  const given = query.m === undefined ? null : [query.m].flat();
  const cells = Array.from({ length: size * size }, (_, index) => (given ? (given[index] ?? "") : EXAMPLES[size][index]));
  const values = cells.map(parseCoefficient);
  const invalid = values.some((value) => value === null);
  const matrix = Array.from({ length: size }, (_, row) => values.slice(row * size, (row + 1) * size)) as Matrix;
  const path = toolPath("determinant");
  return (
    <Outil slug="determinant">
      <div className="panneau mt-8 max-w-2xl">
        <nav aria-label="Taille de la matrice" className="flex flex-wrap items-center gap-2">
          {SIZES.map((option) => (
            <Link
              key={option}
              href={`${path}?n=${option}`}
              scroll={false}
              aria-current={option === size ? "true" : undefined}
              className={`${choiceClass} aria-[current=true]:border-ink aria-[current=true]:bg-selected aria-[current=true]:text-ink-deep`}
            >
              {option} × {option}
            </Link>
          ))}
        </nav>
        {/* Une taille, un formulaire : les cases reprennent l'exemple de la nouvelle taille. */}
        <form key={size} action={`${path}#resultat`} method="get" className="mt-5">
          <input type="hidden" name="n" value={size} />
          <div className="grid gap-1.5" style={{ gridTemplateColumns: `repeat(${size}, minmax(0, 5.5rem))` }}>
            {cells.map((cell, index) => (
              <input
                key={index}
                name="m"
                defaultValue={cell}
                aria-label={`Ligne ${Math.floor(index / size) + 1}, colonne ${(index % size) + 1}`}
                aria-invalid={values[index] === null || undefined}
                aria-describedby={values[index] === null ? "erreur" : undefined}
                autoComplete="off"
                maxLength={14}
                className={`${inputClass} px-1 text-center`}
              />
            ))}
          </div>
          {invalid && (
            <p id="erreur" role="alert" className="mt-3 text-danger-text">
              Les cases en rouge ne sont pas des nombres. Écris par exemple -3, 1/2 ou 0,25.
            </p>
          )}
          <button className={`${primaryButtonClass} mt-4`}>Calculer</button>
        </form>
      </div>
      {!invalid && (
        <section id="resultat" aria-labelledby="resultat-titre" className="mt-10 scroll-mt-20">
          <h2 id="resultat-titre">
            <MathText>{`${given ? "" : "Exemple : "}$\\det A = ${fractionTex(eliminate(matrix).value)}$`}</MathText>
          </h2>
          <div className="mt-3">
            <MathMarkdown>{frenchSpacing(solution(matrix))}</MathMarkdown>
          </div>
        </section>
      )}
    </Outil>
  );
}
