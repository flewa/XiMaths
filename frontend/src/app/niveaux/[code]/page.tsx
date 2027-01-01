import type { Metadata } from "next";
import Link from "@/components/Link";
import { notFound } from "next/navigation";

import { ChipRow, chipLinkClass } from "@/components/ChipRow";
import { PagedExerciseList, shownCount } from "@/components/ExerciseList";
import { JsonLd, breadcrumb } from "@/components/JsonLd";
import { PageFigure } from "@/components/MathFigure";
import { SideColumn } from "@/components/SideColumn";
import { Trail } from "@/components/Texts";
import { type CourseNoteSummary, fetchCourseNotes, fetchDemonstrations, fetchExercises, fetchLevels, fetchTopics } from "@/lib/api";
import { courseNotePath, demonstrationPath, forLevel, isFormulaSheet } from "@/lib/course-notes";
import { figureFor } from "@/lib/figures";
import { guidePath, guidesFor } from "@/lib/guides";
import { plural } from "@/lib/labels";
import { pageDescription, pageTitle } from "@/lib/seo";
import { LEVEL_INTROS, chapterPath, levelPath, levelTitles, stock } from "@/lib/seo-pages";
import { insecables } from "@/lib/typography";

type Props = { params: Promise<{ code: string }>; searchParams?: Promise<{ voir?: string }> };

async function findLevel(slug: string) {
  const levels = await fetchLevels();
  return levels.find((level) => level.code.toLowerCase() === slug.toLowerCase()) ?? null;
}

/** Le cours d'un niveau : résumés, formulaires et démonstrations à son programme. */
function courseOf(code: string, notes: CourseNoteSummary[], proofs: CourseNoteSummary[]) {
  const sheets = forLevel(notes, code);
  return {
    lessons: sheets.filter((note) => !isFormulaSheet(note)),
    formulas: sheets.filter(isFormulaSheet),
    theorems: forLevel(proofs, code),
  };
}

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { code } = await params;
  const level = await findLevel(code).catch(() => null);
  if (!level) return { title: "Niveau" };
  const [exercises, notes] = await Promise.all([
    fetchExercises(level.code).catch(() => []),
    fetchCourseNotes().catch(() => []),
  ]);
  const { lessons } = courseOf(level.code, notes, []);
  const { heading, versions } = levelTitles(level, lessons.length);
  const description = pageDescription(`${stock(exercises, lessons.length)} ${LEVEL_INTROS[level.code] ?? ""}`.trim());
  return {
    title: pageTitle(...versions),
    description,
    alternates: { canonical: levelPath(level.code) },
    openGraph: { title: heading, description, url: levelPath(level.code) },
  };
}

export default async function LevelPage({ params, searchParams }: Props) {
  const { code } = await params;
  const shown = shownCount((await searchParams)?.voir);
  const level = await findLevel(code);
  if (!level) notFound();
  const [exercises, topics, notes, proofs] = await Promise.all([
    fetchExercises(level.code),
    fetchTopics(),
    fetchCourseNotes().catch(() => []),
    fetchDemonstrations().catch(() => []),
  ]);
  const { lessons, formulas, theorems } = courseOf(level.code, notes, proofs);
  const { heading } = levelTitles(level, lessons.length);
  const guides = guidesFor(level.code);
  // Les chapitres présents à ce niveau, dans l'ordre du catalogue.
  const present = new Set(exercises.flatMap((exercise) => exercise.topics));
  const chapters = topics.filter((topic) => topic.parent === null && present.has(topic.name));
  const notionCount = new Map<string, number>();
  for (const name of exercises.flatMap((exercise) => exercise.notions)) {
    notionCount.set(name, (notionCount.get(name) ?? 0) + 1);
  }
  const notions = topics
    .filter((topic) => topic.parent !== null && notionCount.has(topic.name))
    .sort((a, b) => notionCount.get(b.name)! - notionCount.get(a.name)! || a.name.localeCompare(b.name, "fr"));
  // Le dessin de la page : celui du chapitre qui a le plus d'exercices à ce niveau.
  const chapterCount = (name: string) => exercises.filter((exercise) => exercise.topics.includes(name)).length;
  const main = [...chapters].sort((a, b) => chapterCount(b.name) - chapterCount(a.name)).map((topic) => topic.slug);
  const figure = figureFor(topics, main);
  const browse = `/exercices?niveau=${level.code}`;

  return (
    <div className="page-wide">
      <PageFigure name={figure} />
      <JsonLd data={breadcrumb([["Accueil", "/"], ["Exercices", "/exercices"], [level.name, levelPath(level.code)]])} />
      <Trail items={[{ href: "/exercices", label: "Exercices" }]} />
      <h1>{insecables(heading)}</h1>
      <p className="mt-5 max-w-[58ch] text-lg text-body">{LEVEL_INTROS[level.code]}</p>
      {guides.length > 0 && (
        <ul className="mt-4">
          {guides.map((guide) => (
            <li key={guide.slug}>
              <Link href={guidePath(guide.slug)} className="lien inline-flex min-h-8 items-center">
                {insecables(guide.title)}
              </Link>
            </li>
          ))}
        </ul>
      )}

      {chapters.length > 0 && (
        <SideColumn label="Par chapitre" className="max-xl:mt-5">
          <ChipRow label="Par chapitre" count={Math.min(chapters.length, 6)} className="xl:text-sm">
            {chapters.map((topic) => (
              <Link key={topic.slug} href={chapterPath(topic.slug)} className={chipLinkClass}>
                {topic.name}
              </Link>
            ))}
          </ChipRow>
        </SideColumn>
      )}

      {/* Le cours d'abord : on cherche « cours de maths MPSI » autant que des exercices. */}
      {lessons.length + formulas.length + theorems.length > 0 && (
        <section aria-labelledby="cours" className="mt-10">
          <h2 id="cours">Le cours de {level.code}</h2>
          <NoteLinks label="Résumés de cours" notes={lessons} path={courseNotePath} />
          <NoteLinks label="Formulaires" notes={formulas} path={courseNotePath} />
          <NoteLinks label="Démonstrations" notes={theorems} path={demonstrationPath} />
        </section>
      )}

      <section aria-labelledby="liste" className="mt-12">
        <div className="mb-4 flex flex-wrap items-baseline justify-between gap-x-4 gap-y-1">
          <h2 id="liste">{plural(exercises.length, "exercice")}</h2>
          <p className="flex flex-wrap items-center gap-x-5">
            <Link href={`${browse}&tri=populaires`} className="lien inline-flex min-h-8 items-center">
              Les plus populaires
            </Link>
            <Link href={`${browse}&tri=sans-solution`} className="lien inline-flex min-h-8 items-center">
              Sans solution
            </Link>
          </p>
        </div>
        <ChipRow label="Par notion" count={notions.length} className="mb-6" fold>
          {notions.map((topic) => (
            <Link key={topic.slug} href={chapterPath(topic.slug)} className={chipLinkClass}>
              {topic.name}&nbsp;&nbsp;<span className="text-mute tabular-nums">{notionCount.get(topic.name)}</span>
            </Link>
          ))}
        </ChipRow>
        {exercises.length === 0 ? (
          <p className="text-body">
            Aucun exercice à ce niveau pour l&apos;instant.{" "}
            <Link href="/exercices/nouveau" className="lien">
              Publier le premier
            </Link>
          </p>
        ) : (
          <PagedExerciseList
            exercises={exercises}
            shown={shown}
            moreHref={(count) => `${levelPath(level.code)}?voir=${count}`}
          />
        )}
      </section>

      <p className="mt-10 text-body">
        Un exercice de {level.code} chaque lundi dans ta boîte mail, sans compte&nbsp;:{" "}
        <Link href={`/exercice-de-la-semaine?niveau=${level.code}`} className="lien">
          recevoir l&apos;exercice de la semaine
        </Link>
      </p>
    </div>
  );
}

function NoteLinks({ label, notes, path }: { label: string; notes: CourseNoteSummary[]; path: (slug: string) => string }) {
  return (
    <ChipRow label={label} count={notes.length} fold>
      {notes.map((note) => (
        <Link key={note.slug} href={path(note.slug)} className={chipLinkClass}>
          {insecables(note.title)}
        </Link>
      ))}
    </ChipRow>
  );
}
