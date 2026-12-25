import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";

import { ChipRow, chipLinkClass } from "@/components/ChipRow";
import { PagedExerciseList, shownCount } from "@/components/ExerciseList";
import { JsonLd, breadcrumb } from "@/components/JsonLd";
import { PageFigure } from "@/components/MathFigure";
import { SideColumn } from "@/components/SideColumn";
import { Trail } from "@/components/Texts";
import { fetchCourseNotes, fetchDemonstrations, fetchExercises, fetchLevels, fetchTopics, type Level } from "@/lib/api";
import { courseNotePath, demonstrationPath, forLevel } from "@/lib/course-notes";
import { figureChapter } from "@/lib/figures";
import { plural } from "@/lib/labels";
import { pageDescription, pageTitle } from "@/lib/seo";
import { LEVEL_INTROS, chapterPath, levelPath, stock } from "@/lib/seo-pages";
import { insecables } from "@/lib/typography";

type Props = { params: Promise<{ code: string }>; searchParams?: Promise<{ voir?: string }> };

async function findLevel(slug: string) {
  const levels = await fetchLevels();
  return levels.find((level) => level.code.toLowerCase() === slug.toLowerCase()) ?? null;
}

/** « Exercices de maths en MPSI », « Exercices de maths en L1 (Licence 1) ». */
function heading(level: Level) {
  if (level.track === "universite") return `Exercices de maths en ${level.code} (${level.name})`;
  // « Prépa BCPST 1re année » → « Exercices de maths en BCPST 1re année ».
  return `Exercices de maths en ${level.name.replace(/^Prépa /, "")}`;
}

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { code } = await params;
  const level = await findLevel(code).catch(() => null);
  if (!level) return { title: "Niveau" };
  const exercises = await fetchExercises(level.code).catch(() => []);
  const description = pageDescription(`${stock(exercises)} ${LEVEL_INTROS[level.code] ?? ""}`.trim());
  return {
    title: pageTitle(heading(level), `Exercices de maths en ${level.code}`),
    description,
    alternates: { canonical: levelPath(level.code) },
    openGraph: { title: heading(level), description, url: levelPath(level.code) },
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
  // Le cours et les démonstrations au programme de ce niveau, pour réviser après la liste.
  const lessons = forLevel(notes, level.code);
  const theorems = forLevel(proofs, level.code);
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
  const figure = figureChapter(topics, main);
  const browse = `/exercices?niveau=${level.code}`;

  return (
    <div className="page-wide">
      <PageFigure name={figure} />
      <JsonLd data={breadcrumb([["Accueil", "/"], ["Exercices", "/exercices"], [level.name, levelPath(level.code)]])} />
      <Trail items={[{ href: "/exercices", label: "Exercices" }]} />
      <h1>{heading(level)}</h1>
      <p className="mt-5 max-w-[58ch] text-lg text-body">{LEVEL_INTROS[level.code]}</p>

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
      <ChipRow label="Par notion" count={notions.length}>
        {notions.map((topic) => (
          <Link key={topic.slug} href={chapterPath(topic.slug)} className={chipLinkClass}>
            {topic.name}&nbsp;&nbsp;<span className="text-mute tabular-nums">{notionCount.get(topic.name)}</span>
          </Link>
        ))}
      </ChipRow>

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

      {lessons.length + theorems.length > 0 && (
        <section aria-labelledby="reviser" className="mt-16">
          <h2 id="reviser">Réviser le cours de {level.code}</h2>
          <ChipRow label="Résumés de cours" count={lessons.length}>
            {lessons.map((note) => (
              <Link key={note.slug} href={courseNotePath(note.slug)} className={chipLinkClass}>
                {insecables(note.title)}
              </Link>
            ))}
          </ChipRow>
          <ChipRow label="Démonstrations" count={theorems.length}>
            {theorems.map((proof) => (
              <Link key={proof.slug} href={demonstrationPath(proof.slug)} className={chipLinkClass}>
                {insecables(proof.title)}
              </Link>
            ))}
          </ChipRow>
        </section>
      )}
    </div>
  );
}
