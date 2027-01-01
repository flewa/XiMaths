import type { Metadata } from "next";
import Link from "@/components/Link";
import { notFound } from "next/navigation";

import { ChipRow, chipLinkClass } from "@/components/ChipRow";
import { PagedExerciseList, shownCount } from "@/components/ExerciseList";
import { JsonLd, breadcrumb } from "@/components/JsonLd";
import { PageFigure } from "@/components/MathFigure";
import { SideColumn } from "@/components/SideColumn";
import { Signe } from "@/components/Signe";
import { Trail } from "@/components/Texts";
import {
  type ExerciseSummary,
  type Level,
  type Topic,
  fetchArticles,
  fetchCourseNotes,
  fetchDemonstrations,
  fetchExercises,
  fetchLevels,
  fetchTopics,
} from "@/lib/api";
import { concoursApres } from "@/lib/banques";
import { articlePath, courseNotePath, demonstrationPath, newestFirst } from "@/lib/course-notes";
import { figureFor } from "@/lib/figures";
import { toolPath, tools } from "@/lib/guides";
import { plural } from "@/lib/labels";
import { pageDescription, pageTitle } from "@/lib/seo";
import { chapterPath, levelPath, notionsOf, ofChapter, stock, topicIntro } from "@/lib/seo-pages";
import { chapitreDe } from "@/lib/signes";
import { insecables } from "@/lib/typography";

type Props = { params: Promise<{ slug: string }>; searchParams?: Promise<{ voir?: string }> };

// Au-delà, le titre passerait la longueur qu'un moteur affiche.
const TITLE_LEVELS = 4;

async function load(slug: string) {
  const topics = await fetchTopics();
  const topic = topics.find((item) => item.slug === slug);
  if (!topic) return null;
  const parent = topic.parent ? (topics.find((item) => item.slug === topic.parent) ?? null) : null;
  return { topic, parent, topics };
}

/** Niveaux des exercices présents, dans l'ordre du site (L1… puis la prépa). */
function levelsOf(exercises: ExerciseSummary[], levels: Level[]) {
  const present = new Set(exercises.flatMap((exercise) => exercise.levels));
  return levels.filter((level) => present.has(level.code));
}

/** Chapitre : « Exercices d'analyse, de la L1 au M2 et en prépa ». Notion : « Exercices de
 * séries entières (L2, MP, PC, PSI…) », les niveaux qu'on y trouve vraiment. */
function title(topic: Topic, reached: Level[]) {
  const heading = `Exercices ${ofChapter(topic.name)}`;
  if (topic.parent === null) return `${heading}, de la L1 au M2 et en prépa`;
  if (reached.length === 0) return heading;
  const codes = reached.slice(0, TITLE_LEVELS).map((level) => level.code);
  return `${heading} (${codes.join(", ")}${reached.length > TITLE_LEVELS ? "…" : ""})`;
}

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { slug } = await params;
  const found = await load(slug).catch(() => null);
  if (!found) return { title: "Chapitre" };
  const { topic } = found;
  const [exercises, levels] = await Promise.all([
    fetchExercises(undefined, "recent", topic.slug).catch(() => []),
    fetchLevels().catch(() => []),
  ]);
  const heading = title(topic, levelsOf(exercises, levels));
  const description = pageDescription(`${stock(exercises)} ${topicIntro(topic.slug)}`.trim());
  return {
    title: pageTitle(heading, `Exercices ${ofChapter(topic.name)}`),
    description,
    alternates: { canonical: chapterPath(topic.slug) },
    openGraph: { title: heading, description, url: chapterPath(topic.slug) },
    // Une notion encore vide n'a rien à proposer à un moteur.
    ...(exercises.length === 0 ? { robots: { index: false, follow: true } } : {}),
  };
}

function TopicChips({ label, topics, className }: { label: string; topics: Topic[]; className?: string }) {
  return (
    <ChipRow label={label} count={topics.length} className={className}>
      {topics.map((topic) => (
        <Link key={topic.slug} href={chapterPath(topic.slug)} className={chipLinkClass}>
          {topic.name}&nbsp;&nbsp;<span className="text-mute tabular-nums">{topic.exercises}</span>
        </Link>
      ))}
    </ChipRow>
  );
}

export default async function ChapterPage({ params, searchParams }: Props) {
  const { slug } = await params;
  const shown = shownCount((await searchParams)?.voir);
  const found = await load(slug);
  if (!found) notFound();
  const { topic, parent, topics } = found;
  const [exercises, levels, courseNotes, proofs, articles] = await Promise.all([
    fetchExercises(undefined, "recent", topic.slug).then(concoursApres),
    fetchLevels(),
    fetchCourseNotes(topic.slug),
    fetchDemonstrations(topic.slug),
    fetchArticles(topic.slug).then(newestFirst),
  ]);
  const reached = levelsOf(exercises, levels);
  const chapitre = chapitreDe(topics, topic.slug);
  // L'outil de calcul d'une notion se propose aussi sur la page de son chapitre.
  const calculators = tools().filter(
    (tool) => tool.topic === topic.slug || topics.some((item) => item.slug === tool.topic && item.parent === topic.slug),
  );
  const trail: [string, string][] = [
    ["Accueil", "/"],
    ["Exercices", "/exercices"],
    ...(parent ? [[parent.name, chapterPath(parent.slug)] as [string, string]] : []),
    [topic.name, chapterPath(topic.slug)],
  ];

  return (
    <div className="page-wide">
      <PageFigure name={figureFor(topics, [topic.slug])} />
      <JsonLd data={breadcrumb(trail)} />
      <Trail
        items={[
          { href: "/exercices", label: "Exercices" },
          ...(parent ? [{ href: chapterPath(parent.slug), label: parent.name }] : []),
        ]}
      />
      <h1 data-craie={chapitre ?? undefined} className="flex items-center gap-x-4 sm:gap-x-5">
        {chapitre && <Signe chapitre={chapitre} className="size-[1.25em]" />}
        <span>Exercices {ofChapter(topic.name)}</span>
      </h1>
      <p className="mt-5 max-w-[58ch] text-lg text-body">{insecables(topicIntro(topic.slug))}</p>

      {/* Un chapitre s'ouvre sur ses notions, comme un sommaire ; une notion garde ses
          voisines pour après la liste, qui est ce qu'on vient chercher. */}
      {!parent && <TopicChips label="Par notion" className="mt-6" topics={notionsOf(topics, topic.slug)} />}

      {reached.length > 0 && (
        <SideColumn label="Par niveau" className="max-xl:mt-5">
          <ChipRow label="Par niveau" count={Math.min(reached.length, 6)} className="xl:text-sm">
            {reached.map((level) => (
              <Link key={level.code} href={levelPath(level.code)} title={level.name} className={chipLinkClass}>
                {level.code}
              </Link>
            ))}
          </ChipRow>
        </SideColumn>
      )}

      <section aria-labelledby="liste" className="mt-12">
        <h2 id="liste" className="mb-4">
          {plural(exercises.length, "exercice")}
        </h2>
        {exercises.length === 0 ? (
          <p className="text-mute">
            Aucun exercice {parent ? "sur cette notion" : "dans ce chapitre"} pour l&apos;instant.
          </p>
        ) : (
          <PagedExerciseList
            exercises={exercises}
            shown={shown}
            moreHref={(count) => `${chapterPath(topic.slug)}?voir=${count}`}
            within={parent?.name ?? topic.name}
          />
        )}
      </section>

      {courseNotes.length + proofs.length + articles.length + calculators.length > 0 && (
        <section aria-labelledby="reviser" className="mt-16">
          <h2 id="reviser">Revoir le cours</h2>
          <ChipRow label="Cours" count={courseNotes.length}>
            {courseNotes.map((note) => (
              <Link key={note.slug} href={courseNotePath(note.slug)} className={chipLinkClass}>
                {insecables(note.title)}{" "}
                <span className="ml-1 text-mute">{note.published ? note.programs : "brouillon"}</span>
              </Link>
            ))}
          </ChipRow>
          <ChipRow label="Démonstrations" count={proofs.length}>
            {proofs.map((proof) => (
              <Link key={proof.slug} href={demonstrationPath(proof.slug)} className={chipLinkClass}>
                {insecables(proof.title)}
                {!proof.published && <span className="ml-1 text-mute">brouillon</span>}
              </Link>
            ))}
          </ChipRow>
          <ChipRow label="Articles" count={articles.length}>
            {articles.map((article) => (
              <Link key={article.slug} href={articlePath(article.slug)} className={chipLinkClass}>
                {insecables(article.title)}
                {!article.published && <span className="ml-1 text-mute">brouillon</span>}
              </Link>
            ))}
          </ChipRow>
          <ChipRow label="Calculer" count={calculators.length}>
            {calculators.map((tool) => (
              <Link key={tool.slug} href={toolPath(tool.slug)} className={chipLinkClass}>
                {insecables(tool.title)}
              </Link>
            ))}
          </ChipRow>
        </section>
      )}

      {parent && (
        <TopicChips
          label={`Autres notions ${ofChapter(parent.name)}`}
          className="mt-16"
          topics={notionsOf(topics, parent.slug).filter((notion) => notion.slug !== topic.slug)}
        />
      )}
    </div>
  );
}
