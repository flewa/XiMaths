/** « Équations » et « equation » se ressemblent : ni accents, ni casse, ni ponctuation. */
function fold(text: string) {
  return text
    .normalize("NFD")
    .replace(/\p{M}/gu, "")
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, " ")
    .trim();
}

function pairs(word: string) {
  const padded = ` ${word} `;
  return Array.from({ length: padded.length - 1 }, (_, index) => padded.slice(index, index + 2));
}

/** Part de paires de lettres communes à deux mots, de 0 à 1 : une faute de frappe la baisse à peine. */
export function likeness(a: string, b: string) {
  const [left, right] = [pairs(a), pairs(b)];
  const rest = [...right];
  let common = 0;
  for (const pair of left) {
    const index = rest.indexOf(pair);
    if (index < 0) continue;
    rest.splice(index, 1);
    common++;
  }
  return (2 * common) / (left.length + right.length);
}

// En dessous, deux mots ne se ressemblent que par hasard.
const CLOSE = 0.55;
const LIMIT = 3;

/** Les noms (chapitres, notions) dont un mot ressemble à un mot cherché, du plus proche au moins
 * proche : « intégrle » propose « Calcul intégral ». */
export function closest<T extends { name: string }>(query: string, items: T[]): T[] {
  const wanted = fold(query)
    .split(" ")
    .filter((word) => word.length > 2);
  return items
    .map((item) => {
      const words = fold(item.name).split(" ").filter((word) => word.length > 2);
      return { item, score: Math.max(0, ...wanted.flatMap((a) => words.map((b) => likeness(a, b)))) };
    })
    .filter(({ score }) => score >= CLOSE)
    .sort((a, b) => b.score - a.score)
    .slice(0, LIMIT)
    .map(({ item }) => item);
}
