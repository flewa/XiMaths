import type { Metadata } from "next";
import Image from "next/image";
import Link from "next/link";

import { chipLinkClass } from "@/components/ChipRow";
import { ApiUnavailable, logApiError } from "@/components/ExerciseMeta";
import { JsonLd, breadcrumb } from "@/components/JsonLd";
import { fetchTopics } from "@/lib/api";
import { figureOf } from "@/lib/figures";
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
        <div className="mt-14 space-y-16 lg:space-y-20">
          {chapters.map((chapter) => {
            const notions = notionsOf(topics, chapter.slug);
            const figure = figureOf(chapter.slug);
            return (
              <section key={chapter.slug} className="grid gap-x-12 gap-y-5 lg:grid-cols-[minmax(0,24rem)_minmax(0,1fr)] lg:items-center">
                {figure && (
                  <Link href={chapterPath(chapter.slug)} tabIndex={-1} aria-hidden="true" className="group block">
                    <span className="figure-maths block h-52 overflow-hidden rounded-2xl bg-canvas sm:h-64">
                      <Image
                        src={figure.src}
                        width={figure.width}
                        height={figure.height}
                        alt=""
                        sizes="(min-width: 1024px) 24rem, 100vw"
                        className="size-full object-cover transition-transform duration-700 ease-out group-hover:scale-[1.04] motion-reduce:transform-none"
                      />
                    </span>
                  </Link>
                )}
                <div className="lg:col-start-2">
                  <h2 className="flex flex-wrap items-baseline justify-between gap-x-6">
                    <Link href={chapterPath(chapter.slug)} className="hover:text-accent-text">
                      {chapter.name}
                    </Link>
                    <span className="font-sans text-base tracking-normal text-mute">{plural(chapter.exercises, "exercice")}</span>
                  </h2>
                  {topicIntro(chapter.slug) && <p className="mt-2 max-w-[60ch] text-body">{topicIntro(chapter.slug)}</p>}
                  {notions.length > 0 && (
                    <ul className="mt-4 gap-x-8 sm:columns-2">
                      {notions.map((notion) => (
                        <li key={notion.slug} className="break-inside-avoid">
                          <Link href={chapterPath(notion.slug)} className={chipLinkClass}>
                            {notion.name}&nbsp;&nbsp;<span className="text-mute tabular-nums">{notion.exercises}</span>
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
