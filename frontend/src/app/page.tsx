import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";

import { ApiUnavailable, logApiError } from "@/components/ExerciseMeta";
import { FilterChip, Tabs } from "@/components/FilterChip";
import { secondaryButtonClass } from "@/components/Form";
import { JsonLd } from "@/components/JsonLd";
import { Landing, type LandingData } from "@/components/Landing";
import { LevelPicker } from "@/components/LevelPicker";
import {
  ChapterLights,
  CourseReview,
  ExerciseMosaic,
  FirstCopy,
  LeadChallenge,
  LeadNext,
  Leaders,
  Opening,
  Today,
} from "@/components/MemberHome";
import {
  type ExerciseSummary,
  type FeedItem,
  type Level,
  type Topic,
  fetchCourseNotes,
  fetchDailyChallenges,
  fetchDemonstrations,
  fetchExercises,
  fetchFeed,
  fetchLeaderboard,
  fetchLevels,
  fetchMe,
  fetchProgress,
  fetchTopics,
  fetchExercise,
} from "@/lib/api";
import { figureChapter } from "@/lib/figures";
import {
  ALL_LEVELS,
  HOME_VIEWS,
  dayLabel,
  homeHref,
  homeView,
  nextSkill,
  suggestedNotes,
  todayChallenge,
  firstExercise,
} from "@/lib/home";
import { SITE_DESCRIPTION, SITE_URL, SOCIAL_PROFILES } from "@/lib/site";
import { starterExercise } from "@/lib/starter";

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

// Les exercices montrés à un visiteur.
const SHOWN_EXERCISES = 5;

// De quoi remplir la mosaïque (voir .mosaique) : l'accueil oriente, le catalogue fait le reste.
const MOSAIC_SIZE = 7;

type View = (typeof HOME_VIEWS)[number];

/** Les exercices de l'accueil : vues en onglets (le fil, sans solution, tendance, nouveaux),
 * choix du niveau, puis le lien vers tout le catalogue. */
function ExerciseFeed({
  levels,
  level,
  niveau,
  view,
  exercises,
  topics,
}: {
  levels: Level[];
  level: string | undefined;
  /** ?niveau= tel que reçu, gardé d'un onglet à l'autre. */
  niveau: string | undefined;
  view: View;
  exercises: (ExerciseSummary | FeedItem)[];
  topics: Topic[];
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
      <p className="mb-6 mt-4 max-w-[62ch] text-body">{view.intro}</p>
      {exercises.length === 0 ? (
        <p className="text-body">
          Aucun exercice ici pour l&apos;instant.{" "}
          <Link href="/exercices/nouveau" className="lien">
            Publier un exercice
          </Link>
        </p>
      ) : (
        <ExerciseMosaic exercises={exercises} topics={topics} />
      )}
      <p className="mt-7">
        <Link href={level ? `/exercices?niveau=${level}` : "/exercices"} className={secondaryButtonClass}>
          Tous les exercices{level ? ` de ${level}` : ""}
        </Link>
      </p>
    </section>
  );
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
  // Le plus facile de ceux que la page ne montre pas déjà, pour finir sur un énoncé à chercher.
  const easy = firstExercise(popular.slice(SHOWN_EXERCISES), null, 0);
  const first = easy && (await fetchExercise(String(easy.id)).catch(() => null));
  return {
    levels,
    topics,
    first,
    exercises: popular.slice(0, SHOWN_EXERCISES),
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
      const [exercises, progress, challenges, notes, leaders, topics] = await Promise.all([
        view.sort ? fetchExercises(level, view.sort) : fetchFeed(level),
        fetchProgress(),
        fetchDailyChallenges(),
        fetchCourseNotes().catch(() => []),
        weekLeaders(),
        fetchTopics().catch(() => []),
      ]);
      const first = await starterExercise(me, progress);
      data = { levels, me, level, exercises, progress, challenges, notes, leaders, topics, first };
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
  const { levels, me, level, exercises, progress, challenges, notes, leaders, topics, first } = data!;
  // Un niveau inconnu dans l'adresse : le fil n'existe pas.
  if (!exercises) notFound();

  const declared = levels.find((item) => item.code === me.declared_level) ?? null;
  const daily = todayChallenge(challenges, me.declared_level);
  const skill = progress && nextSkill(progress.skills);

  // Une seule chose en grand, à côté du dessin de son chapitre : la première copie d'un nouveau, le
  // défi du jour, ou l'exercice qui fait progresser quand le défi est rendu.
  let lead: { title: string; figure: string | null; content: React.ReactNode } | null = null;
  if (first) {
    lead = {
      title: first.title,
      figure: figureChapter(topics, [...first.topics, ...first.notions]),
      content: <FirstCopy exercise={first} />,
    };
  } else if (daily && daily.state !== "fait") {
    lead = {
      title: daily.challenge.exercise_title,
      figure: figureChapter(topics, daily.challenge.topics),
      content: <LeadChallenge challenge={daily.challenge} state={daily.state} />,
    };
  } else if (skill?.next) {
    lead = {
      title: skill.next.title,
      figure: skill.slug,
      content: <LeadNext skill={{ ...skill, next: skill.next }} challengeDone={daily !== null} />,
    };
  }

  // Ce qui est déjà plus haut ne revient pas dans la mosaïque.
  const above = [lead?.title, daily?.challenge.exercise_title];
  const shown = exercises.filter((exercise) => !above.includes(exercise.title)).slice(0, MOSAIC_SIZE);
  const courseNotes = suggestedNotes(notes, {
    year: declared?.year ?? null,
    topics: shown.flatMap((exercise) => [...exercise.topics, ...exercise.notions]),
  });

  return (
    <div className="page-wide">
      <JsonLd data={SITE_DATA} />
      <Opening levelName={declared?.name ?? null} today={dayLabel(new Date())} figure={lead?.figure ?? null}>
        {lead?.content}
      </Opening>
      <div className="mt-20 lg:mt-[clamp(3rem,9vh,5rem)]">
        <Today me={me} progress={progress} challenge={first && daily?.state === "a-faire" ? daily.challenge : null} />
      </div>
      <div className="mt-24">
        <ExerciseFeed levels={levels} level={level} niveau={niveau} view={view} exercises={shown} topics={topics} />
      </div>
      {progress && progress.skills.length > 0 && (
        <div className="mt-28">
          <ChapterLights username={me.username} skills={progress.skills} />
        </div>
      )}
      <div className="mt-28 grid gap-x-16 gap-y-20 xl:grid-cols-[minmax(0,1.5fr)_minmax(0,1fr)]">
        {courseNotes.length > 0 && <CourseReview notes={courseNotes} />}
        {leaders && <Leaders board={leaders.board} lastWeek={leaders.lastWeek} />}
      </div>
    </div>
  );
}
