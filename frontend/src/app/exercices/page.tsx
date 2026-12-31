import type { Metadata } from "next";
import Link from "next/link";

import { Difficulty } from "@/components/ExerciseMeta";
import { PAGE_STEP, PagedExerciseList, shownCount } from "@/components/ExerciseList";
import { FilterChip, Tabs } from "@/components/FilterChip";
import { ActiveFilter, type Filter, FilterColumn, FilterMenus } from "@/components/Filters";
import { PageFigure } from "@/components/MathFigure";
import { SideColumn } from "@/components/SideColumn";
import { NoResult } from "@/components/NoResult";
import { SearchBox } from "@/components/SearchBox";
import { type ExerciseSort, fetchExercises, fetchLevels, fetchTopics } from "@/lib/api";
import { concoursApres } from "@/lib/banques";
import { facetCounts, filterExercises, readDifficulty } from "@/lib/catalog";
import { figureFor } from "@/lib/figures";
import { DIFFICULTIES, LEVEL_TRACKS, plural } from "@/lib/labels";
import { chaptersOf, levelPath, notionsOf } from "@/lib/seo-pages";
import { chapitreDe } from "@/lib/signes";

type Search = { niveau?: string; chapitre?: string; difficulte?: string; tri?: string; q?: string; voir?: string };

export async function generateMetadata({ searchParams }: { searchParams: Promise<Search> }): Promise<Metadata> {
  const { niveau, chapitre, difficulte, q } = await searchParams;
  return {
    title: "Exercices de maths du supérieur",
    description:
      "Tous les exercices de maths du supérieur publiés sur XiMaths, de la L1 au M2 et en prépa : récents, populaires, ou sans solution envoyée.",
    // Les variantes filtrées ou triées renvoient à une seule adresse : la page du niveau, ou le catalogue.
    alternates: { canonical: niveau ? levelPath(niveau) : "/exercices" },
    // Ni une page de résultats de recherche ni un croisement de filtres n'a sa place dans un moteur.
    ...(q || chapitre || difficulte ? { robots: { index: false, follow: true } } : {}),
  };
}

// Valeurs de ?tri= dans l'adresse, et tri correspondant de l'API.
const SORTS: { value: string; sort: ExerciseSort; corrected?: boolean; label: string; intro?: string }[] = [
  { value: "recents", sort: "recent", label: "Récents" },
  {
    value: "populaires",
    sort: "popular",
    label: "Populaires",
    intro: "Ceux qui ont reçu le plus de copies et de votes.",
  },
  {
    value: "corriges",
    sort: "popular",
    corrected: true,
    label: "Avec corrigé",
    intro: "Le corrigé est sur la page de l'exercice, pour les membres. L'ouvrir ferme l'envoi de copie sur cet exercice.",
  },
  {
    value: "sans-solution",
    sort: "unsolved",
    label: "Sans solution",
    intro: "Personne n'y a encore envoyé de copie. La première validée rapporte le badge Pionnier.",
  },
];

type State = { q?: string; niveau?: string; chapitre?: string; difficulte?: number; tri: string };

function browseHref({ q, niveau, chapitre, difficulte, tri }: State, voir?: number) {
  const query = new URLSearchParams();
  if (q) query.set("q", q);
  if (niveau) query.set("niveau", niveau);
  if (chapitre) query.set("chapitre", chapitre);
  if (difficulte) query.set("difficulte", String(difficulte));
  if (tri !== SORTS[0].value) query.set("tri", tri);
  if (voir && voir > PAGE_STEP) query.set("voir", String(voir));
  const search = query.toString();
  return search ? `/exercices?${search}` : "/exercices";
}

export default async function BrowsePage({ searchParams }: { searchParams: Promise<Search> }) {
  const params = await searchParams;
  const shown = shownCount(params.voir);
  const sort = SORTS.find((item) => item.value === params.tri) ?? SORTS[0];
  const state: State = {
    q: params.q?.trim() || undefined,
    niveau: params.niveau || undefined,
    chapitre: params.chapitre || undefined,
    difficulte: readDifficulty(params.difficulte),
    tri: sort.value,
  };
  const [levels, topics, listed] = await Promise.all([fetchLevels(), fetchTopics(), fetchExercises(undefined, sort.sort, undefined, state.q)]);
  const all = sort.corrected ? listed.filter((exercise) => exercise.has_correction) : listed;
  const filter = { level: state.niveau, topic: state.chapitre, difficulty: state.difficulte };
  const found = filterExercises(all, filter, topics);
  const exercises = filter.level || state.q || sort.sort === "popular" ? found : concoursApres(found);
  const counts = facetCounts(all, filter, topics);

  const level = levels.find((item) => item.code === state.niveau);
  const topic = topics.find((item) => item.slug === state.chapitre);
  // Le chapitre choisi, ou celui de la notion choisie, montre ses notions.
  const openChapter = topic ? (topic.parent ?? topic.slug) : undefined;
  const filters: Filter[] = [
    {
      id: "chapitre",
      label: "Chapitre",
      current: topic?.name,
      clearHref: browseHref({ ...state, chapitre: undefined }),
      sections: [
        {
          options: chaptersOf(topics).flatMap((chapter) => [
            {
              key: chapter.slug,
              label: chapter.name,
              chapitre: chapitreDe(topics, chapter.slug),
              count: counts.topics.get(chapter.name) ?? 0,
              active: state.chapitre === chapter.slug,
              // Un second clic retire le filtre.
              href: browseHref({ ...state, chapitre: state.chapitre === chapter.slug ? undefined : chapter.slug }),
            },
            ...(openChapter === chapter.slug
              ? notionsOf(topics, chapter.slug)
                  .filter((notion) => counts.topics.has(notion.name) || notion.slug === state.chapitre)
                  .map((notion) => ({
                    key: notion.slug,
                    label: notion.name,
                    count: counts.topics.get(notion.name) ?? 0,
                    active: state.chapitre === notion.slug,
                    nested: true,
                    href: browseHref({ ...state, chapitre: state.chapitre === notion.slug ? chapter.slug : notion.slug }),
                  }))
              : []),
          ]),
        },
      ],
    },
    {
      id: "difficulte",
      label: "Difficulté",
      current: state.difficulte ? `Difficulté ${state.difficulte}` : undefined,
      clearHref: browseHref({ ...state, difficulte: undefined }),
      sections: [
        {
          options: DIFFICULTIES.map(({ value, label }) => ({
            key: String(value),
            label: (
              <span className="flex items-center gap-2.5">
                <Difficulty value={value} />
                <span>{label}</span>
              </span>
            ),
            count: counts.difficulties.get(String(value)) ?? 0,
            active: state.difficulte === value,
            href: browseHref({ ...state, difficulte: state.difficulte === value ? undefined : value }),
          })),
        },
      ],
    },
    {
      id: "niveau",
      label: "Niveau",
      current: level?.name ?? state.niveau,
      clearHref: browseHref({ ...state, niveau: undefined }),
      sections: LEVEL_TRACKS.map(({ track, label }) => ({
        title: label,
        options: levels
          .filter((item) => item.track === track)
          .map((item) => ({
            key: item.code,
            label: item.name,
            count: counts.levels.get(item.code) ?? 0,
            active: state.niveau === item.code,
            href: browseHref({ ...state, niveau: state.niveau === item.code ? undefined : item.code }),
          })),
      })),
    },
  ];
  const filtered = Boolean(state.niveau || state.chapitre || state.difficulte || state.q);

  return (
    <div className="page-wide">
      <PageFigure name={(state.chapitre && figureFor(topics, [state.chapitre])) || "topologie"} />
      <h1>Exercices</h1>
      <SearchBox
        id="recherche-catalogue"
        label="Chercher un exercice"
        placeholder="Chercher un exercice"
        action="/exercices"
        defaultValue={state.q ?? ""}
        className="mt-7 h-12 max-w-[34rem]"
        keep={{
          niveau: state.niveau,
          chapitre: state.chapitre,
          difficulte: state.difficulte?.toString(),
          tri: sort === SORTS[0] ? undefined : sort.value,
        }}
      />

      <SideColumn label="Filtres" className="max-xl:hidden">
        <FilterColumn filters={filters} />
      </SideColumn>
      <FilterMenus filters={filters} className="mt-4 xl:hidden" />

      <Tabs label="Trier" className="mt-9">
        {SORTS.map((item) => (
          <FilterChip
            key={item.value}
            href={browseHref({ ...state, tri: item.value })}
            label={item.label}
            active={item.value === sort.value}
          />
        ))}
      </Tabs>
      <div className="mb-2 mt-5 flex min-h-9 flex-wrap items-center gap-x-3 gap-y-2">
        <p className="text-body">
          <strong className="font-semibold text-ink-deep">{plural(exercises.length, "exercice")}</strong>
          {state.q && <> pour « {state.q} »</>}
        </p>
        {/* Sur petit écran, les menus disent déjà ce qui est choisi. */}
        <span className="contents max-xl:hidden">
          {filters.map(
            (item) =>
              item.current && (
                <ActiveFilter key={item.id} href={item.clearHref}>
                  {item.current}
                </ActiveFilter>
              ),
          )}
        </span>
        {filtered && (
          <Link href={browseHref({ tri: sort.value })} className="lien inline-flex min-h-9 items-center text-sm">
            Tout effacer
          </Link>
        )}
      </div>
      {sort.intro && <p className="max-w-[62ch] text-body">{sort.intro}</p>}

      {exercises.length === 0 ? (
        state.q && all.length === 0 ? (
          <NoResult query={state.q} topics={topics} />
        ) : (
          <p className="mt-6 border-t border-hairline pt-6 text-body">
            Aucun exercice ne réunit tous ces choix. Retire un filtre, ou{" "}
            <Link href={browseHref({ tri: sort.value })} className="lien">
              reviens à tous les exercices
            </Link>
            .
          </p>
        )
      ) : (
        <PagedExerciseList
          exercises={exercises}
          shown={shown}
          moreHref={(count) => browseHref(state, count)}
          showNew={sort !== SORTS[0]}
        />
      )}
    </div>
  );
}
