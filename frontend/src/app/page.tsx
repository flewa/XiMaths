import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";

import { ApiUnavailable, logApiError } from "@/components/ExerciseMeta";
import { ExerciseList } from "@/components/ExerciseList";
import { FilterChip, Tabs } from "@/components/FilterChip";
import { secondaryButtonClass } from "@/components/Form";
import { JsonLd } from "@/components/JsonLd";
import { Landing, type LandingData } from "@/components/Landing";
import { LevelPicker } from "@/components/LevelPicker";
import { PageFigure } from "@/components/MathFigure";
import {
  ChallengeCard,
  CourseReview,
  FirstCopy,
  Leaders,
  MemberHeader,
  Todo,
  WeekSummary,
} from "@/components/MemberHome";
import { SideColumn } from "@/components/SideColumn";
import {
  type ExerciseSummary,
  type FeedItem,
  type Level,
  type Me,
  type Progress,
  fetchCourseNotes,
  fetchDailyChallenges,
  fetchDemonstrations,
  fetchExercise,
  fetchExercises,
  fetchFeed,
  fetchLeaderboard,
  fetchLevels,
  fetchMe,
  fetchProgress,
  fetchTopics,
  nullOnError,
} from "@/lib/api";
import { ALL_LEVELS, HOME_VIEWS, dayLabel, firstExercise, homeHref, homeView, suggestedNotes, todayChallenge } from "@/lib/home";
import { SITE_DESCRIPTION, SITE_URL, SOCIAL_PROFILES } from "@/lib/site";

// Moins de 60 caractères : au-delà, Google coupe le titre dans ses résultats.
const HOME_TITLE = "XiMaths · Exercices de maths du supérieur, L1 à M2 et prépa";

export const metadata: Metadata = {
  title: { absolute: HOME_TITLE },
  // Le fil filtré par niveau (?niveau=) ou par vue (?vue=) reste la même page pour un moteur de recherche.
  alternates: { canonical: "/" },
  // L'objet openGraph d'une page remplace celui du gabarit : on reprend ses champs, plus l'adresse.
  openGraph: { siteName: "XiMaths", locale: "fr_FR", type: "website", title: HOME_TITLE, description: SITE_DESCRIPTION, url: "/" },
};

// Nom du site et logo dans les résultats de recherche.
const SITE_DATA = [
  {
    "@context": "https://schema.org",
    "@type": "WebSite",
    name: "XiMaths",
    // Les autres façons de l'écrire : Google apprend que « ximaths » n'est pas une faute de frappe.
    alternateName: ["Xi Maths", "ximaths.fr"],
    url: `${SITE_URL}/`,
    inLanguage: "fr",
  },
  {
    "@context": "https://schema.org",
    "@type": "Organization",
    name: "XiMaths",
    url: `${SITE_URL}/`,
    logo: `${SITE_URL}/icons/icon-512.png`,
    sameAs: SOCIAL_PROFILES.map((profile) => profile.url),
  },
];

// Une poignée d'exercices : l'accueil oriente, le catalogue fait le reste. Au-delà, sur
// téléphone, le cours et le classement passaient à trois écrans de distance.
const VIEW_SIZE = 8;

type View = (typeof HOME_VIEWS)[number];

/** Les exercices de l'accueil : vues en onglets (le fil, sans solution, tendance, nouveaux),
 * choix du niveau, puis le lien vers tout le catalogue. */
function ExerciseFeed({
  levels,
  level,
  niveau,
  view,
  exercises,
}: {
  levels: Level[];
  level: string | undefined;
  /** ?niveau= tel que reçu, gardé d'un onglet à l'autre. */
  niveau: string | undefined;
  view: View;
  exercises: (ExerciseSummary | FeedItem)[];
}) {
  return (
    <section id="exercices" aria-labelledby="fil" className="scroll-mt-20">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <h2 id="fil">Exercices</h2>
        <LevelPicker levels={levels} current={level} hrefFor={(code) => homeHref(view.value, code ?? ALL_LEVELS)} />
      </div>
      <Tabs label="Vue des exercices" className="mt-3">
        {HOME_VIEWS.map((item) => (
          <FilterChip
            key={item.value}
            href={homeHref(item.value, niveau)}
            label={item.label}
            active={item.value === view.value}
          />
        ))}
      </Tabs>
      <p className="mb-1 mt-4 max-w-[62ch] text-body">{view.intro}</p>
      {exercises.length === 0 ? (
        <p className="py-6 text-body">
          Aucun exercice ici pour l&apos;instant.{" "}
          <Link href="/exercices/nouveau" className="lien">
            Publier un exercice
          </Link>
        </p>
      ) : (
        <ExerciseList exercises={exercises} />
      )}
      <p className="mt-7">
        <Link href={level ? `/exercices?niveau=${level}` : "/exercices"} className={secondaryButtonClass}>
          Tous les exercices{level ? ` de ${level}` : ""}
        </Link>
      </p>
    </section>
  );
}

/** L'exercice proposé à qui n'a encore envoyé aucune copie, avec son énoncé ; null sinon.
 * Secondaire : sans lui, l'accueil montre le défi du jour. */
async function starter(me: Me, progress: Progress | null) {
  if (!progress || progress.summary.copies_sent > 0) return null;
  const level = me.declared_level;
  const candidates = await fetchExercises(level ?? undefined).catch(() => []);
  const choice = firstExercise(candidates, level, me.id);
  return choice && fetchExercise(String(choice.id)).catch(nullOnError);
}

/** Classement de la semaine pour l'accueil ; tant que personne n'a marqué (en début de
 * semaine), celui de la semaine passée. Secondaire : sans lui, l'accueil s'affiche quand même. */
async function weekLeaders() {
  try {
    const current = await fetchLeaderboard({ board: "global" });
    if (current && current.total === 0 && current.previous_week) {
      const previous = await fetchLeaderboard({ board: "global", week: current.previous_week });
      if (previous && previous.total > 0) return { board: previous, lastWeek: true };
    }
    return current && { board: current, lastWeek: false };
  } catch {
    return null;
  }
}

/** Ce que l'accueil du visiteur montre. Chaque partie est secondaire : si l'une ne répond pas,
 * la page s'affiche sans elle. */
async function visitorHome(levels: Level[]): Promise<LandingData> {
  const [popular, topics, challenges, notes, proofs] = await Promise.all([
    fetchExercises(undefined, "popular").catch(() => []),
    fetchTopics().catch(() => []),
    fetchDailyChallenges().catch(() => []),
    fetchCourseNotes().catch(() => []),
    fetchDemonstrations().catch(() => []),
  ]);
  return {
    levels,
    topics,
    exercises: popular.slice(0, 5),
    exerciseCount: popular.length,
    challenges,
    notes: notes.filter((note) => note.published),
    proofs: proofs.filter((proof) => proof.published),
  };
}

export default async function Home({
  searchParams,
}: {
  searchParams: Promise<{ niveau?: string; vue?: string }>;
}) {
  const { niveau, vue } = await searchParams;
  const view = homeView(vue);
  let data;
  let visitor: LandingData | null = null;
  try {
    const [levels, me] = await Promise.all([fetchLevels(), fetchMe()]);
    // Le visiteur a son propre accueil : ni fil d'exercices ni suivi à charger.
    if (!me) {
      data = null;
      visitor = await visitorHome(levels);
    } else {
      // Par défaut, les exercices du niveau déclaré.
      const level = niveau === ALL_LEVELS ? undefined : (niveau ?? me.declared_level ?? undefined);
      const [exercises, progress, challenges, notes, leaders] = await Promise.all([
        (view.sort ? fetchExercises(level, view.sort) : fetchFeed(level)).then((list) => list && list.slice(0, VIEW_SIZE)),
        fetchProgress(),
        fetchDailyChallenges(),
        fetchCourseNotes().catch(() => []),
        weekLeaders(),
      ]);
      const first = await starter(me, progress);
      data = { levels, me, level, exercises, progress, challenges, notes, leaders, first };
    }
  } catch (error) {
    logApiError(error);
    return <ApiUnavailable />;
  }
  if (visitor) {
    return (
      <>
        <JsonLd data={SITE_DATA} />
        <Landing {...visitor} />
      </>
    );
  }
  const { levels, me, level, exercises, progress, challenges, notes, leaders, first } = data!;
  // Un niveau inconnu dans l'adresse : le fil n'existe pas.
  if (!exercises) notFound();

  const declared = levels.find((item) => item.code === me.declared_level) ?? null;
  const challenge = todayChallenge(challenges, me.declared_level);
  const topics = exercises.flatMap((exercise) => [...exercise.topics, ...exercise.notions]);
  const courseNotes = suggestedNotes(notes, { year: declared?.year ?? null, topics });

  // Une seule chose en grand : la première copie d'un nouveau, sinon le défi du jour. Ce qui
  // attend une réponse et la semaine sont à droite ; sur téléphone, juste après.
  return (
    <div className="page-wide">
      <JsonLd data={SITE_DATA} />
      <PageFigure name="accueil" />
      <MemberHeader me={me} levelName={declared?.name ?? null} today={dayLabel(new Date())} />
      <div className="mt-10 space-y-8">
        {first && <FirstCopy exercise={first} />}
        {challenge && (
          <ChallengeCard challenge={challenge.challenge} state={challenge.state} compact={Boolean(first)} />
        )}
      </div>
      <SideColumn label="Ton suivi" className="max-xl:mt-12">
        <div className="space-y-10">
          <Todo me={me} progress={progress} />
          {progress && <WeekSummary progress={progress} />}
        </div>
      </SideColumn>
      <div className="mt-16">
        <ExerciseFeed levels={levels} level={level} niveau={niveau} view={view} exercises={exercises} />
      </div>
      <div className="mt-20 grid gap-x-14 gap-y-14 md:grid-cols-2">
        {courseNotes.length > 0 && <CourseReview notes={courseNotes} />}
        {leaders && <Leaders board={leaders.board} lastWeek={leaders.lastWeek} />}
      </div>
    </div>
  );
}
