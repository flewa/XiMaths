import type { Metadata } from "next";

import { ApiUnavailable, logApiError } from "@/components/ExerciseMeta";
import { PAGE_STEP, PagedExerciseList, shownCount } from "@/components/ExerciseList";
import { FilterChip, Tabs } from "@/components/FilterChip";
import { LevelColumn, LevelPicker } from "@/components/LevelPicker";
import { SideColumn } from "@/components/SideColumn";
import { SearchBox } from "@/components/SearchBox";
import { fetchExercises, fetchLevels, type ExerciseSort } from "@/lib/api";
import { plural } from "@/lib/labels";
import { levelPath } from "@/lib/seo-pages";

export async function generateMetadata({
  searchParams,
}: {
  searchParams: Promise<{ niveau?: string; q?: string }>;
}): Promise<Metadata> {
  const { niveau, q } = await searchParams;
  return {
    title: "Parcourir les exercices",
    description:
      "Tous les exercices de maths du supérieur publiés sur XiMaths, de la L1 au M2 et en prépa : récents, populaires, ou sans solution envoyée.",
    // Les variantes filtrées ou triées renvoient à une seule adresse : la page du niveau, ou le catalogue.
    alternates: { canonical: niveau ? levelPath(niveau) : "/exercices" },
    // Une page de résultats de recherche n'a rien à faire dans un moteur de recherche.
    ...(q ? { robots: { index: false, follow: true } } : {}),
  };
}

// Valeurs de ?tri= dans l'adresse, et tri correspondant de l'API.
// Chaque tri dit ce qu'il montre : l'explication suit l'onglet choisi.
const SORTS: { value: string; sort: ExerciseSort; label: string; intro: string }[] = [
  { value: "recents", sort: "recent", label: "Récents", intro: "Récents : les derniers exercices publiés d'abord." },
  {
    value: "populaires",
    sort: "popular",
    label: "Populaires",
    intro:
      "Populaires : classés par nombre de solutions et de votes, de façon logarithmique, pour que les exercices déjà très vus n'écrasent pas les autres.",
  },
  {
    value: "sans-solution",
    sort: "unsolved",
    label: "Sans solution",
    intro: "Sans solution : personne n'a encore envoyé de copie. La première validée rapporte le badge Pionnier.",
  },
];

function browseHref(niveau: string | undefined, tri: string, q?: string, voir?: number) {
  const query = new URLSearchParams();
  if (q) query.set("q", q);
  if (niveau) query.set("niveau", niveau);
  if (tri !== SORTS[0].value) query.set("tri", tri);
  if (voir && voir > PAGE_STEP) query.set("voir", String(voir));
  const search = query.toString();
  return search ? `/exercices?${search}` : "/exercices";
}

export default async function BrowsePage({
  searchParams,
}: {
  searchParams: Promise<{ niveau?: string; tri?: string; q?: string; voir?: string }>;
}) {
  const { niveau, tri, voir } = await searchParams;
  const shown = shownCount(voir);
  const q = (await searchParams).q?.trim() || undefined;
  const current = SORTS.find((sort) => sort.value === tri) ?? SORTS[0];
  let data;
  try {
    data = await Promise.all([fetchLevels(), fetchExercises(niveau, current.sort, undefined, q)]);
  } catch (error) {
    logApiError(error);
    return <ApiUnavailable />;
  }
  const [levels, exercises] = data;

  return (
    <div className="page-wide">
      <h1>Parcourir les exercices</h1>
      <SearchBox id="recherche-catalogue" defaultValue={q ?? ""} className="mt-7 max-w-[34rem]" />
      {q && (
        <p className="mt-4 text-body">
          {plural(exercises.length, "exercice")} pour « {q} ».{" "}
          <a href={browseHref(niveau, current.value)} className="lien">
            Effacer la recherche
          </a>
        </p>
      )}

      {/* Vingt niveaux ne tiennent pas sur une ligne d'onglets : dans la marge, rangés par filière,
          et derrière un menu sur les écrans plus étroits. */}
      <SideColumn label="Niveaux" className="max-xl:hidden">
        <LevelColumn levels={levels} current={niveau} hrefFor={(code) => browseHref(code, current.value, q)} />
      </SideColumn>
      <div className="mt-10 flex items-center justify-between gap-3 xl:hidden">
        <p className="text-body">{plural(exercises.length, "exercice")}</p>
        <LevelPicker levels={levels} current={niveau} hrefFor={(code) => browseHref(code, current.value, q)} />
      </div>
      <div className="mt-2 flex items-end justify-between gap-8 border-b border-hairline-strong xl:mt-12">
        <Tabs label="Trier" className="border-b-0">
          {SORTS.map((sort) => (
            <FilterChip
              key={sort.value}
              href={browseHref(niveau, sort.value, q)}
              label={sort.label}
              active={sort.value === current.value}
            />
          ))}
        </Tabs>
        <p className="shrink-0 py-2 text-body max-xl:hidden">
          {plural(exercises.length, "exercice")}
          {niveau && ` en ${niveau}`}
        </p>
      </div>
      <p className="mb-8 mt-4 max-w-[62ch] text-body">{current.intro}</p>

      {exercises.length === 0 ? (
        <p className="py-6 text-body">Aucun exercice ici pour l&apos;instant.</p>
      ) : (
        <PagedExerciseList
          exercises={exercises}
          shown={shown}
          moreHref={(count) => browseHref(niveau, current.value, q, count)}
        />
      )}
    </div>
  );
}
