import type { Metadata } from "next";
import Link from "next/link";

import { chipLinkClass } from "@/components/ChipRow";
import { ApiUnavailable, logApiError } from "@/components/ExerciseMeta";
import { JsonLd, breadcrumb } from "@/components/JsonLd";
import { fetchTopics } from "@/lib/api";
import { plural } from "@/lib/labels";
import { chapterPath, notionsOf, topicIntro } from "@/lib/seo-pages";
import { SHARE_IMAGE } from "@/lib/site";

const description =
  "Tous les chapitres de maths du supérieur, de l'analyse aux probabilités, et leurs notions : choisis-en un pour voir ses exercices, de la L1 au M2 et en prépa.";

export const metadata: Metadata = {
  title: "Exercices par chapitre",
  description,
  alternates: { canonical: "/chapitres" },
  openGraph: { title: "Exercices par chapitre", description, url: "/chapitres", images: [SHARE_IMAGE] },
};

/** Sommaire des chapitres : la page qu'on attend en tapant l'adresse, et une entrée de plus
 * pour les moteurs. */
export default async function ChaptersPage() {
  let topics;
  try {
    topics = await fetchTopics();
  } catch (error) {
    logApiError(error);
    return <ApiUnavailable />;
  }
  const chapters = topics.filter((topic) => topic.parent === null);

  return (
    <div className="page-wide">
      <JsonLd
        data={breadcrumb([
          ["Accueil", "/"],
          ["Chapitres", "/chapitres"],
        ])}
      />
      <h1>Exercices par chapitre</h1>
      <p className="mt-5 max-w-[58ch] text-lg text-body">
        Choisis un chapitre, ou directement une notion, pour voir ses exercices.
      </p>
      {chapters.length === 0 ? (
        <p className="mt-10 text-body">Aucun chapitre pour l&apos;instant.</p>
      ) : (
        <div className="mt-12 divide-y divide-hairline-strong border-t border-hairline-strong">
          {chapters.map((chapter) => {
            const notions = notionsOf(topics, chapter.slug);
            return (
              <section key={chapter.slug} className="grid gap-x-10 gap-y-3 py-8 lg:grid-cols-[minmax(0,20rem)_minmax(0,1fr)]">
                <div>
                  <h2>
                    <Link
                      href={chapterPath(chapter.slug)}
                      className="decoration-2 underline-offset-4 hover:text-accent-text hover:underline"
                    >
                      {chapter.name}
                    </Link>
                  </h2>
                  <p className="mt-1 text-body">{plural(chapter.exercises, "exercice")}</p>
                </div>
                <div>
                  {topicIntro(chapter.slug) && <p className="max-w-[60ch] text-body">{topicIntro(chapter.slug)}</p>}
                  {notions.length > 0 && (
                    <ul className="mt-3 gap-x-8 sm:columns-2 2xl:columns-3">
                      {notions.map((notion) => (
                        <li key={notion.slug} className="break-inside-avoid">
                          <Link href={chapterPath(notion.slug)} className={chipLinkClass}>
                            {notion.name} <span className="text-mute">{notion.exercises}</span>
                          </Link>
                        </li>
                      ))}
                    </ul>
                  )}
                </div>
              </section>
            );
          })}
        </div>
      )}
    </div>
  );
}
