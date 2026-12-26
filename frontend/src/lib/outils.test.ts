import { describe, expect, it } from "vitest";

import {
  type Matrix,
  combinationTex,
  crossTex,
  determinantTex,
  eliminate,
  euclid,
  fraction,
  fractionTex,
  integerTex,
  parseCoefficient,
  parseInteger,
} from "./outils";

const matrix = (rows: number[][]): Matrix => rows.map((row) => row.map((value) => fraction(BigInt(value))));

/** Le déterminant par la définition (développement selon la première ligne), pour comparer. */
function expand(rows: number[][]): number {
  if (rows.length === 1) return rows[0][0];
  return rows[0].reduce(
    (total, value, at) => total + (-1) ** at * value * expand(rows.slice(1).map((row) => row.filter((_, column) => column !== at))),
    0,
  );
}

describe("parseInteger", () => {
  it("accepte les espaces et le vrai signe moins", () => {
    expect(parseInteger("1 260")).toBe(1260n);
    expect(parseInteger("−84")).toBe(-84n);
    expect(parseInteger("+7")).toBe(7n);
  });
  it("refuse le reste", () => {
    for (const text of ["", "abc", "1,5", "12/3", "1e5", "1".repeat(16)]) expect(parseInteger(text)).toBeNull();
  });
});

describe("euclid", () => {
  it("écrit les divisions puis la remontée de 120 et 84", () => {
    const result = euclid(120n, 84n);
    expect(result.gcd).toBe(12n);
    expect(result.lcm).toBe(840n);
    expect(result.divisions.map(({ q, r }) => [q, r])).toEqual([[1n, 36n], [2n, 12n], [3n, 0n]]);
    expect(result.climb).toEqual([
      { m: 1n, x: 84n, n: -2n, y: 36n },
      { m: -2n, x: 120n, n: 3n, y: 84n },
    ]);
    expect([result.u, result.v]).toEqual([-2n, 3n]);
  });
  it("vérifie Bézout, la remontée et le ppcm sur tous les petits couples, signes compris", () => {
    for (let a = -30n; a <= 30n; a++) {
      for (let b = -30n; b <= 30n; b++) {
        const { gcd, lcm, u, v, divisions, climb } = euclid(a, b);
        expect(a * u + b * v).toBe(gcd);
        if (gcd !== 0n) expect([a % gcd, b % gcd].map((r) => r === 0n)).toEqual([true, true]);
        expect(gcd * lcm).toBe(a * b < 0n ? -a * b : a * b);
        for (const { a: x, b: y, q, r } of divisions) expect([x === q * y + r, r >= 0n && r < y]).toEqual([true, true]);
        for (const { m, x, n, y } of climb) expect(m * x + n * y).toBe(gcd);
      }
    }
  });
  it("traite les entiers nuls", () => {
    expect(euclid(0n, 0n)).toMatchObject({ gcd: 0n, lcm: 0n, divisions: [] });
    expect(euclid(-5n, 0n)).toMatchObject({ gcd: 5n, u: -1n });
    expect(euclid(0n, 7n)).toMatchObject({ gcd: 7n, u: 0n, v: 1n });
  });
});

describe("parseCoefficient", () => {
  it("lit entiers, décimaux et fractions ; une case vide vaut 0", () => {
    expect(parseCoefficient("-3")).toEqual({ n: -3n, d: 1n });
    expect(parseCoefficient("2/4")).toEqual({ n: 1n, d: 2n });
    expect(parseCoefficient("−0,25")).toEqual({ n: -1n, d: 4n });
    expect(parseCoefficient(" ")).toEqual({ n: 0n, d: 1n });
  });
  it("refuse le reste", () => {
    for (const text of ["x", "1/0", "1/2/3", "--2", "1.2.3", "1234567"]) expect(parseCoefficient(text)).toBeNull();
  });
});

describe("eliminate", () => {
  it("donne le même résultat que le développement, pour 400 matrices", () => {
    // Suite pseudo-aléatoire fixe : le test rejoue toujours les mêmes matrices.
    let seed = 7;
    const next = () => (seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648;
    for (let round = 0; round < 400; round++) {
      const size = 2 + (round % 4);
      const rows = Array.from({ length: size }, () => Array.from({ length: size }, () => Math.floor(next() * 9) - 4 || 0));
      expect(eliminate(matrix(rows)).value, JSON.stringify(rows)).toEqual(fraction(BigInt(expand(rows))));
    }
  });
  it("échange deux lignes et change de signe quand le pivot est nul", () => {
    const { steps, value } = eliminate(matrix([[0, 2], [3, 5]]));
    expect(steps).toHaveLength(1);
    expect(steps[0]).toMatchObject({ operations: ["L_{1} \\leftrightarrow L_{2}"], sign: -1 });
    expect(value).toEqual(fraction(-6n));
  });
  it("s'arrête sur une colonne sans pivot", () => {
    expect(eliminate(matrix([[1, 2, 3], [2, 4, 6], [1, 0, 1]])).value).toEqual(fraction(0n));
    expect(eliminate(matrix([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))).toMatchObject({ emptyColumn: 3 });
  });
  it("écrit les opérations comme sur une copie", () => {
    const { steps } = eliminate(matrix([[1, 2, 0], [1, 5, 1], [-3, 0, 2]]));
    expect(steps[0].operations).toEqual(["L_{2} \\leftarrow L_{2} - L_{1}", "L_{3} \\leftarrow L_{3} + 3 L_{1}"]);
  });
  it("ne note aucune étape pour une matrice triangulaire", () => {
    expect(eliminate(matrix([[2, 1], [0, 3]]))).toMatchObject({ steps: [], value: { n: 6n } });
  });
});

describe("écriture en LaTeX", () => {
  it("groupe les chiffres, met les négatifs entre parenthèses", () => {
    expect(integerTex(1234567n)).toBe("1\\,234\\,567");
    expect(integerTex(-1260n)).toBe("-1260");
    expect(combinationTex(-2n, 120n, 3n, 84n)).toBe("(-2) \\times 120 + 3 \\times 84");
    expect(combinationTex(2n, -120n, -3n, 84n)).toBe("2 \\times (-120) - 3 \\times 84");
  });
  it("écrit une matrice, une fraction et le produit en croix", () => {
    expect(fractionTex(fraction(-1n, 2n))).toBe("-\\frac{1}{2}");
    expect(determinantTex(matrix([[1, 2], [3, 4]]), -1)).toBe("-\\begin{vmatrix} 1 & 2 \\\\ 3 & 4 \\end{vmatrix}");
    expect(crossTex(matrix([[1, -2], [3, 4]]))).toBe("1 \\times 4 - \\left(-2\\right) \\times 3");
  });
});
