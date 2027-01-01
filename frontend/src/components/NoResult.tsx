import Link from "@/components/Link";

import type { Topic } from "@/lib/api";
import { chapterPath, chaptersOf } from "@/lib/seo-pages";
import { closest } from "@/lib/suggest";

/** Une recherche sans résultat : les chapitres dont le nom ressemble au mot tapé, sinon tous. */
export function NoResult({ query, topics }: { query: string; topics: Topic[] }) {
  const near = closest(query, topics.filter((topic) => topic.exercises > 0));
  const shown = near.length > 0 ? near : chaptersOf(topics);
  return (
    <div className="mt-6 border-t border-hairline pt-6 text-body">
      <p>Rien ne correspond à « {query} ». Essaie un seul mot, ou un mot plus courant.</p>
      <p className="mt-5 font-semibold text-ink-deep">
        {near.length > 0 ? "Tu cherches peut-être :" : "Ou choisis un chapitre :"}
      </p>
      <ul className="mt-1 flex flex-wrap gap-x-6">
        {shown.map((topic) => (
          <li key={topic.slug}>
            <Link href={chapterPath(topic.slug)} className="lien inline-flex min-h-10 items-center">
              {topic.name}
            </Link>
          </li>
        ))}
      </ul>
    </div>
  );
}
