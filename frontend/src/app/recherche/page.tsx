import type { Metadata } from "next";
import Link from "@/components/Link";

import { ExerciseList } from "@/components/ExerciseList";
import { secondaryButtonClass } from "@/components/Form";
import { NoResult } from "@/components/NoResult";
import { SearchBox } from "@/components/SearchBox";
import { TextList } from "@/components/Texts";
import { fetchExercises, fetchTopics, searchTexts, type CourseNoteSummary, type Topic } from "@/lib/api";
import { notePath, programList } from "@/lib/course-notes";
import { plural } from "@/lib/labels";
import { chapterPath } from "@/lib/seo-pages";
import { chapitreDe } from "@/lib/signes";
import { closest } from "@/lib/suggest";

type Search = { q?: string };

export async function generateMetadata({ searchParams }: { searchParams: Promise<Search> }): Promise<Metadata> {
  const { q } = await searchParams;
  return { title: q ? `« ${q} »` : "Recherche", robots: { index: false, follow: true } };
}

// Les premiers résultats de chaque sorte ; le reste est à un clic.
const SHOWN_EXERCISES = 10;
const SHOWN_TEXTS = 5;

const KINDS: { kind: CourseNoteSummary["kind"]; title: string }[] = [
  { kind: "fiche", title: "Cours" },
  { kind: "demonstration", title: "Démonstrations" },
  { kind: "article", title: "Articles" },
];

export default async function SearchPage({ searchParams }: { searchParams: Promise<Search> }) {
  const query = (await searchParams).q?.trim() ?? "";
  const [texts, exercises, topics] = await Promise.all([
    query ? searchTexts(query) : [],
    query ? fetchExercises(undefined, "popular", undefined, query) : [],
    fetchTopics(),
  ]);
  const groups = KINDS.map((item) => ({ ...item, texts: texts.filter((text) => text.kind === item.kind) })).filter(
    (item) => item.texts.length > 0,
  );

  const found = texts.length + exercises.length > 0;
  const chapters = found ? closest(query, topics.filter((topic) => topic.exercises > 0)) : [];

  return (
    <div className="page-wide">
      <h1>Recherche</h1>
      <SearchBox id="recherche-site" defaultValue={query} className="mt-7 h-12 max-w-[34rem]" />
      {query && !found && <NoResult query={query} topics={topics} />}
      {!query && <p className="mt-6 text-body">Tape un mot : un théorème, une notion, un exercice.</p>}

      {chapters.length > 0 && (
        <p className="mt-6 flex flex-wrap items-baseline gap-x-6">
          <span className="text-body">Chapitres&nbsp;:</span>
          {chapters.map((topic) => (
            <Link key={topic.slug} href={chapterPath(topic.slug)} className="lien inline-flex min-h-10 items-center">
              {topic.name}
            </Link>
          ))}
        </p>
      )}

      {groups.map(({ kind, title, texts: found }) => (
        <section key={kind} aria-labelledby={`resultats-${kind}`} className="mt-12">
          <h2 id={`resultats-${kind}`}>{title}</h2>
          <TextList rows={found.slice(0, SHOWN_TEXTS).map((text) => row(text, topics))} />
          {found.length > SHOWN_TEXTS && (
            <details className="mt-3">
              <summary className="py-1.5 font-semibold text-ink-deep">
                Voir les {found.length - SHOWN_TEXTS} autres
              </summary>
              <TextList rows={found.slice(SHOWN_TEXTS).map((text) => row(text, topics))} />
            </details>
          )}
        </section>
      ))}

      {exercises.length > 0 && (
        <section aria-labelledby="resultats-exercices" className="mt-12">
          <h2 id="resultats-exercices">Exercices</h2>
          <div className="mt-2">
            <ExerciseList exercises={exercises.slice(0, SHOWN_EXERCISES)} />
          </div>
          {exercises.length > SHOWN_EXERCISES && (
            <p className="mt-7">
              <Link href={`/exercices?q=${encodeURIComponent(query)}`} className={secondaryButtonClass}>
                Voir les {plural(exercises.length, "exercice")}
              </Link>
            </p>
          )}
        </section>
      )}
    </div>
  );
}

function row(text: CourseNoteSummary, topics: Topic[]) {
  return {
    key: text.slug,
    href: notePath(text),
    title: text.title,
    detail: text.topic_name,
    chapitre: chapitreDe(topics, text.topic),
    levels: programList(text),
  };
}
