// Les outils de calcul (/outils/…) : tout est exact (entiers sans limite de taille, fractions), et
// chaque étape est écrite comme sur une copie. Calculés sur le serveur : la page marche sans
// JavaScript, et un calcul se partage par son adresse.

// ------------------------------------------------------------------ PGCD

/** Assez pour tout exercice : au-delà, la page n'aurait que des lignes interminables. */
export const MAX_DIGITS = 15;

const MINUS = /[\u2212\u2013]/g;
const SPACES = /[\s\u00a0\u202f]/g;

/** L'entier écrit par l'élève (« −1 260 » convient), ou null. */
export function parseInteger(text: string) {
  const clean = text.replace(SPACES, "").replace(MINUS, "-");
  return new RegExp(`^[+-]?\\d{1,${MAX_DIGITS}}$`).test(clean) ? BigInt(clean.replace("+", "")) : null;
}

const abs = (n: bigint) => (n < 0n ? -n : n);

export type Division = { a: bigint; b: bigint; q: bigint; r: bigint };

export type Euclid = {
  a: bigint;
  b: bigint;
  gcd: bigint;
  lcm: bigint;
  /** a·u + b·v = pgcd. */
  u: bigint;
  v: bigint;
  /** Les divisions euclidiennes successives de |a| par |b|. */
  divisions: Division[];
  /** La remontée : pgcd = m·x + n·y, x et y étant deux termes successifs des divisions. */
  climb: { m: bigint; x: bigint; n: bigint; y: bigint }[];
};

export function euclid(a: bigint, b: bigint): Euclid {
  const divisions: Division[] = [];
  for (let [x, y] = [abs(a), abs(b)]; y !== 0n; ) {
    const [q, r] = [x / y, x % y];
    divisions.push({ a: x, b: y, q, r });
    [x, y] = [y, r];
  }
  const gcd = divisions.at(-1)?.b ?? abs(a);
  // La dernière division (de reste nul) ne sert pas : on part de la précédente.
  const useful = divisions.slice(0, -1);
  const climb: Euclid["climb"] = [];
  let [m, n] = [1n, 0n];
  if (divisions.length === 1) [m, n] = [0n, 1n];
  for (const division of useful.reverse()) {
    [m, n] = climb.length === 0 ? [1n, -division.q] : [n, m - n * division.q];
    climb.push({ m, x: division.a, n, y: division.b });
  }
  return {
    a,
    b,
    gcd,
    lcm: gcd === 0n ? 0n : abs(a * b) / gcd,
    u: a < 0n ? -m : m,
    v: b < 0n ? -n : n,
    divisions,
    climb,
  };
}

/** Un entier en LaTeX, par tranches de trois chiffres. */
export function integerTex(n: bigint) {
  const digits = abs(n).toString();
  const grouped = digits.length > 4 ? digits.replace(/\B(?=(\d{3})+$)/g, "\\,") : digits;
  return n < 0n ? `-${grouped}` : grouped;
}

/** Le même, entre parenthèses s'il est négatif : un facteur dans un produit. */
export function factorTex(n: bigint) {
  return n < 0n ? `(${integerTex(n)})` : integerTex(n);
}

/** m·x + n·y, avec le signe entre les deux. */
export function combinationTex(m: bigint, x: bigint, n: bigint, y: bigint) {
  return `${factorTex(m)} \\times ${factorTex(x)} ${n < 0n ? "-" : "+"} ${integerTex(abs(n))} \\times ${factorTex(y)}`;
}

// ------------------------------------------------------------------ Déterminant

export const MIN_SIZE = 2;
export const MAX_SIZE = 5;
const MAX_ENTRY_DIGITS = 6;

/** Une fraction irréductible, de dénominateur strictement positif. */
export type Fraction = { n: bigint; d: bigint };

export function fraction(n: bigint, d = 1n): Fraction {
  if (d === 0n) throw new Error("Dénominateur nul.");
  let [x, y] = [abs(n), abs(d)];
  while (y !== 0n) [x, y] = [y, x % y];
  const sign = d < 0n ? -1n : 1n;
  return { n: (sign * n) / x, d: (sign * d) / x };
}

const times = (a: Fraction, b: Fraction) => fraction(a.n * b.n, a.d * b.d);
const over = (a: Fraction, b: Fraction) => fraction(a.n * b.d, a.d * b.n);
const minus = (a: Fraction, b: Fraction) => fraction(a.n * b.d - b.n * a.d, a.d * b.d);
const opposite = (a: Fraction): Fraction => ({ n: -a.n, d: a.d });

/** Un coefficient écrit par l'élève : « -3 », « 1/2 », « 0,25 ». Une case vide vaut 0. */
export function parseCoefficient(text: string): Fraction | null {
  const clean = text.replace(SPACES, "").replace(MINUS, "-").replace(",", ".").replace(/^\+/, "");
  if (clean === "") return fraction(0n);
  const parts = new RegExp(`^(-?)(\\d{1,${MAX_ENTRY_DIGITS}})(?:\\.(\\d{1,4})|/(\\d{1,${MAX_ENTRY_DIGITS}}))?$`).exec(clean);
  if (!parts) return null;
  const [, sign, whole, decimals, denominator] = parts;
  if (denominator && BigInt(denominator) === 0n) return null;
  const scale = 10n ** BigInt(decimals?.length ?? 0);
  const value = fraction(BigInt(whole + (decimals ?? "")), denominator ? BigInt(denominator) : scale);
  return sign ? opposite(value) : value;
}

export type Matrix = Fraction[][];

export type Elimination = {
  value: Fraction;
  /** Une étape par colonne : les opérations faites, la matrice obtenue, le signe devant elle. */
  steps: { operations: string[]; matrix: Matrix; sign: 1 | -1 }[];
  /** La colonne sans pivot, qui rend le déterminant nul (numérotée à partir de 1). */
  emptyColumn: number | null;
};

/** Le pivot d'une colonne : 1 ou −1 si possible, pour rester dans les entiers ; sinon le premier
 * coefficient non nul. */
function pivotRow(matrix: Matrix, column: number) {
  const rows = matrix.flatMap((row, index) => (index >= column && row[column].n !== 0n ? [index] : []));
  if (rows.length === 0) return null;
  const unit = (index: number) => abs(matrix[index][column].n) === 1n && matrix[index][column].d === 1n;
  return unit(rows[0]) ? rows[0] : (rows.find(unit) ?? rows[0]);
}

const line = (index: number) => `L_{${index + 1}}`;

/** Le déterminant par le pivot de Gauss, étape par étape. */
export function eliminate(source: Matrix): Elimination {
  let matrix = source.map((row) => [...row]);
  let sign: 1 | -1 = 1;
  const steps: Elimination["steps"] = [];
  for (let column = 0; column < matrix.length; column++) {
    const pivot = pivotRow(matrix, column);
    if (pivot === null) return { value: fraction(0n), steps, emptyColumn: column + 1 };
    const operations: string[] = [];
    if (pivot !== column) {
      matrix = matrix.map((row, index) => (index === column ? matrix[pivot] : index === pivot ? matrix[column] : row));
      sign = sign === 1 ? -1 : 1;
      operations.push(`${line(column)} \\leftrightarrow ${line(pivot)}`);
    }
    const [top, before] = [matrix[column], operations.length];
    matrix = matrix.map((row, index) => {
      if (index <= column || row[column].n === 0n) return row;
      const factor = over(row[column], top[column]);
      operations.push(`${line(index)} \\leftarrow ${line(index)} ${factor.n < 0n ? "+" : "-"} ${scaleTex(factor)}${line(column)}`);
      return row.map((value, at) => minus(value, times(factor, top[at])));
    });
    if (operations.length > 0 && (before > 0 || operations.length > before)) steps.push({ operations, matrix, sign });
  }
  const product = matrix.reduce((result, row, index) => times(result, row[index]), fraction(1n));
  return { value: sign === 1 ? product : opposite(product), steps, emptyColumn: null };
}

/** Une fraction en LaTeX. */
export function fractionTex({ n, d }: Fraction) {
  if (d === 1n) return integerTex(n);
  return `${n < 0n ? "-" : ""}\\frac{${integerTex(abs(n))}}{${integerTex(d)}}`;
}

/** Le coefficient d'une opération sur les lignes, sans son signe : rien devant L₁ s'il vaut 1. */
function scaleTex(factor: Fraction) {
  const size = { n: abs(factor.n), d: factor.d };
  return size.n === 1n && size.d === 1n ? "" : `${fractionTex(size)} `;
}

export function determinantTex(matrix: Matrix, sign: 1 | -1 = 1) {
  const tall = matrix.some((row) => row.some((value) => value.d !== 1n));
  const rows = matrix.map((row) => row.map(fractionTex).join(" & ")).join(tall ? " \\\\[0.4em] " : " \\\\ ");
  return `${sign === -1 ? "-" : ""}\\begin{vmatrix} ${rows} \\end{vmatrix}`;
}

/** Le produit des coefficients diagonaux, facteurs négatifs entre parenthèses. */
export function diagonalTex(matrix: Matrix, sign: 1 | -1) {
  const factors = matrix.map((row, index) => (row[index].n < 0n ? `\\left(${fractionTex(row[index])}\\right)` : fractionTex(row[index])));
  return `${sign === -1 ? "-" : ""}${factors.join(" \\times ")}`;
}

/** Le calcul direct pour la taille 2 : ad − bc. */
export function crossTex([[a, b], [c, d]]: Matrix) {
  const factor = (value: Fraction) => (value.n < 0n ? `\\left(${fractionTex(value)}\\right)` : fractionTex(value));
  return `${factor(a)} \\times ${factor(d)} - ${factor(b)} \\times ${factor(c)}`;
}
