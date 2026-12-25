import { livresOf } from "@/lib/livres";

/** Sous un texte : les livres où le même sujet est traité à fond. */
export function Livres({ topic, chapter }: { topic: string | null; chapter: string | null }) {
  const livres = livresOf(topic, chapter);
  if (livres.length === 0) return null;
  return (
    <section aria-labelledby="livres" className="mt-16">
      <h2 id="livres">Pour aller plus loin</h2>
      <ul className="mt-3 text-body">
        {livres.map((livre) => (
          <li key={livre.title} className="py-1">
            {livre.authors}, <cite className="not-italic text-ink-deep">{livre.title}</cite>, {livre.publisher}.
          </li>
        ))}
      </ul>
    </section>
  );
}
