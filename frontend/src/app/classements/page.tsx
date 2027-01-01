import type { Metadata } from "next";
import Link from "@/components/Link";
import { notFound } from "next/navigation";

import { LeaderboardVisibility } from "@/components/AccountControls";
import { Avatar } from "@/components/Avatar";
import { BadgeMedal } from "@/components/BadgeMedal";
import { FilterChip, Tabs } from "@/components/FilterChip";
import { secondaryButtonClass } from "@/components/Form";
import { Icon } from "@/components/Icon";
import { LevelPicker } from "@/components/LevelPicker";
import {
  fetchLeaderboard,
  fetchLevels,
  fetchMe,
  type Leaderboard,
  type LeaderboardEntry,
  type Me,
} from "@/lib/api";
import { MIN_RANKED, ordinal, plural, weekRange } from "@/lib/labels";

type Search = { classement?: string; semaine?: string; pairs?: string };

/** Une seule page de classements pour les moteurs. Chaque niveau croisé avec chaque semaine
 * passée donnait une adresse différente : des centaines de pages presque vides, que Google
 * explorait sans les indexer, au détriment des exercices. */
export async function generateMetadata({ searchParams }: { searchParams: Promise<Search> }): Promise<Metadata> {
  const { classement, semaine, pairs } = await searchParams;
  const variant = Boolean(classement || semaine || pairs);
  return {
    title: "Classements",
    description:
      "Qui a résolu, relu et publié le plus cette semaine sur XiMaths, par niveau d'études, et le panthéon des membres depuis l'ouverture du site.",
    alternates: { canonical: "/classements" },
    ...(variant ? { robots: { index: false, follow: true } } : {}),
  };
}

function rankingsHref({
  board,
  week,
  peers,
}: {
  board: string;
  week?: string | null;
  peers?: boolean;
}) {
  const query = new URLSearchParams();
  if (board !== "global") query.set("classement", board);
  if (week && board !== "pantheon") query.set("semaine", week);
  if (peers) query.set("pairs", "1");
  const search = query.toString();
  return search ? `/classements?${search}` : "/classements";
}

export default async function RankingsPage({ searchParams }: { searchParams: Promise<Search> }) {
  const { classement = "global", semaine, pairs } = await searchParams;
  const peers = pairs === "1";
  const [levels, me, board] = await Promise.all([
    fetchLevels(),
    fetchMe(),
    fetchLeaderboard({ board: classement, week: semaine, peers }),
  ]);
  if (!board) notFound();
  const pantheon = board.board === "pantheon";
  const neighbours = board.me?.neighbours ?? [];
  // Seule la semaine en cours n'a pas de semaine suivante.
  const pastWeek = board.next_week !== null;
  // À deux ou trois, un classement n'en est pas un : on dit où il en est, sans podium.
  const starting = !pantheon && !pastWeek && board.total > 0 && board.total < MIN_RANKED;
  const [podium, rest] = [board.top.slice(0, 3), board.top.slice(3)];
  const step = "grid size-10 place-items-center rounded-bouton text-body hover:bg-hover hover:text-ink-deep";

  return (
    <>
      <h1>Classements</h1>
      <p className="mt-5 max-w-[58ch] text-lg text-body">
        {pantheon
          ? "Tous les points depuis l'inscription."
          : "Les points de la semaine, comptés au niveau de l'exercice résolu. Un exercice de M2 fait marquer en M2."}
      </p>

      <Tabs label="Période" className="mt-8">
        <FilterChip
          href={rankingsHref({ board: pantheon ? "global" : board.board, peers })}
          label="Cette semaine"
          active={!pantheon}
        />
        <FilterChip href={rankingsHref({ board: "pantheon", peers })} label="Depuis toujours" active={pantheon} />
      </Tabs>

      <div className="mt-3 flex flex-wrap items-center gap-x-6 gap-y-1">
        {!pantheon && (
          <LevelPicker
            levels={levels}
            current={board.board === "global" ? undefined : board.board}
            hrefFor={(code) => rankingsHref({ board: code ?? "global", week: semaine, peers })}
          />
        )}
        {me?.declared_level && (
          <Link
            href={rankingsHref({ board: board.board, week: semaine, peers: !board.peers_level })}
            aria-current={Boolean(board.peers_level) ? "true" : undefined}
            className={`inline-flex min-h-10 items-center gap-2 ${
              board.peers_level ? "font-semibold text-accent-text" : "text-body hover:text-accent-text"
            }`}
          >
            <span
              aria-hidden="true"
              className={`grid size-5 place-items-center rounded-[5px] border ${
                board.peers_level ? "border-ink-deep bg-ink-deep text-canvas" : "border-stone"
              }`}
            >
              {board.peers_level && <Icon name="check" size={16} />}
            </span>
            Seulement les {me.declared_level}
          </Link>
        )}
        {!pantheon && board.week_start && board.week_end && (
          <nav aria-label="Changer de semaine" className="flex items-center max-sm:-ml-3 sm:ml-auto">
            {board.previous_week && (
              <Link
                href={rankingsHref({ board: board.board, week: board.previous_week, peers })}
                aria-label="Semaine précédente"
                className={step}
              >
                <Icon name="chevron" size={18} className="rotate-90" />
              </Link>
            )}
            <span className="px-1 text-body">Semaine {weekRange(board.week_start, board.week_end)}</span>
            {board.next_week && (
              <Link
                href={rankingsHref({ board: board.board, week: board.next_week, peers })}
                aria-label="Semaine suivante"
                className={step}
              >
                <Icon name="chevron" size={18} className="-rotate-90" />
              </Link>
            )}
          </nav>
        )}
      </div>

      {/* Le titre ne se montre que s'il apprend quelque chose de plus que l'onglet. */}
      <h2 className={board.board === "global" || pantheon ? "sr-only" : "mt-12"}>
        {pantheon ? "Depuis toujours" : board.board === "global" ? "Tous niveaux" : board.board_label}
        {board.peers_level && `, parmi les ${board.peers_level}`}
      </h2>
      {!starting && <MyPosition board={board} me={me} />}

      {starting ? (
        <section className="panneau mt-8">
          <p className="font-titre text-2xl leading-tight text-ink-deep">
            {plural(board.total, "membre")} {board.total > 1 ? "ont" : "a"} déjà marqué des points cette semaine.
          </p>
          <p className="mt-2 max-w-[56ch] text-body">
            Le classement s&apos;affiche à partir de {MIN_RANKED} participants.
            {board.me?.points ? ` Tu en es à ${plural(board.me.points, "point")}.` : " Une copie validée suffit pour y entrer."}
          </p>
          <p className="mt-6">
            <Link href="/exercices" className={secondaryButtonClass}>
              Choisir un exercice
            </Link>
          </p>
        </section>
      ) : board.total === 0 ? (
        <section className="panneau mt-8">
          <p className="font-titre text-2xl leading-tight text-ink-deep">
            {pastWeek ? "Personne n'a marqué de points ici cette semaine-là." : "La première place est libre."}
          </p>
          {!pastWeek && (
            <p className="mt-2 max-w-[56ch] text-body">
              Personne n&apos;a encore marqué de points ici{pantheon ? "" : " cette semaine"}. Une copie validée suffit
              pour passer en tête.
            </p>
          )}
          <p className="mt-6">
            <Link href="/exercices" className={secondaryButtonClass}>
              Choisir un exercice
            </Link>
          </p>
        </section>
      ) : (
        <>
          <ol className="mt-6 divide-y divide-hairline border-y border-hairline" aria-label="Les trois premiers">
            {podium.map((entry) => (
              <Leader key={entry.username} entry={entry} />
            ))}
          </ol>
          {rest.length > 0 && (
            <ol className="divide-y divide-hairline" start={4} aria-label="Suite du classement">
              {rest.map((entry) => (
                <Row key={entry.username} entry={entry} />
              ))}
            </ol>
          )}
          {neighbours.length > 0 && (
            <>
              <h3 className="mt-10">Autour de toi</h3>
              <ol className="mt-2 divide-y divide-hairline border-y border-hairline">
                {neighbours.map((entry) => (
                  <Row key={entry.username} entry={entry} />
                ))}
              </ol>
            </>
          )}
        </>
      )}

      <div className="mt-14 max-w-[62ch] space-y-3 text-sm text-mute">
        {!pantheon && (
          <p>
            Le classement repart de zéro chaque lundi. {board.final ? "Celui-ci est définitif." : "Celui-ci reste provisoire jusqu'au lundi soir, le temps d'annuler d'éventuels points frauduleux."}
          </p>
        )}
        {me && <LeaderboardVisibility visible={me.leaderboard_visible} />}
      </div>
    </>
  );
}

/** « 1re », « 2e » : au féminin, comme la place. */
function place(rank: number) {
  return rank === 1 ? "1re" : ordinal(rank);
}

/** Ta place, et l'écart avec celle du dessus. */
function MyPosition({ board, me }: { board: Leaderboard; me: Me | null }) {
  if (!board.me || !me) {
    return (
      <p className="mt-8 text-lg text-body">
        <Link href="/connexion?suivant=/classements" className="lien">
          Connecte-toi
        </Link>{" "}
        pour voir ta place.
      </p>
    );
  }
  const { rank, points, message } = board.me;
  if (rank === null || points === null) {
    // Classement vide : « La première place est libre » dit déjà la même chose.
    return board.total === 0 ? null : <p className="mt-8 text-lg text-body">{message}</p>;
  }
  const shown = [...board.top, ...(board.me.neighbours ?? [])];
  const above = shown.filter((entry) => entry.rank < rank).sort((a, b) => b.rank - a.rank)[0];
  const second = shown.find((entry) => entry.rank === 2);
  const gap = above
    ? `, à ${plural(above.points - points, "point")} de la ${place(above.rank)} place`
    : second && points > second.points
      ? `, avec ${plural(points - second.points, "point")} d'avance`
      : "";
  return (
    <p className="mt-8 text-lg text-body">
      Ta place :{" "}
      <strong className="font-semibold text-ink-deep">
        {place(rank)} sur {board.total}
      </strong>
      {gap}.
    </p>
  );
}

function Showcase({ badges, size }: { badges: LeaderboardEntry["featured_badges"]; size: number }) {
  if (badges.length === 0) return null;
  return (
    <span className="inline-flex gap-1.5">
      {badges.map((badge) => (
        <span key={badge.slug} title={badge.name}>
          <BadgeMedal slug={badge.slug} size={size} />
          <span className="sr-only">{badge.name}</span>
        </span>
      ))}
    </span>
  );
}

function Name({ entry, className }: { entry: LeaderboardEntry; className: string }) {
  return (
    <Link
      href={`/membres/${encodeURIComponent(entry.username)}`}
      className={`truncate text-ink-deep after:absolute after:inset-0 group-hover:text-accent-text ${className}`}
    >
      {entry.username}
      {entry.is_me && <span className="text-mute"> (toi)</span>}
    </Link>
  );
}

/** Les trois premières places, en grand. */
function Leader({ entry }: { entry: LeaderboardEntry }) {
  return (
    <li className="group relative grid grid-cols-[2.5rem_auto_minmax(0,1fr)_auto] items-center gap-x-4 py-5 sm:grid-cols-[4rem_auto_minmax(0,1fr)_auto] sm:gap-x-6">
      <span className="font-titre text-3xl leading-none text-ink-deep">{entry.rank}</span>
      <Avatar avatar={entry.avatar} size={60} className="max-sm:[--avatar:46px]" />
      <span className="min-w-0">
        <Name entry={entry} className="font-titre block text-xl leading-tight" />
        <span className="mt-1 flex flex-wrap items-center gap-x-3 gap-y-1 text-body">
          {entry.declared_level}
          <Showcase badges={entry.featured_badges} size={24} />
        </span>
      </span>
      <Points value={entry.points} />
    </li>
  );
}

function Row({ entry }: { entry: LeaderboardEntry }) {
  return (
    <li className="group relative grid grid-cols-[2.5rem_auto_minmax(0,1fr)_auto] items-center gap-x-4 py-3 sm:grid-cols-[4rem_auto_minmax(0,1fr)_auto] sm:gap-x-6">
      <span className={`font-titre text-xl tabular-nums ${entry.is_me ? "text-accent-text" : "text-mute"}`}>{entry.rank}</span>
      <Avatar avatar={entry.avatar} size={36} />
      <span className="flex min-w-0 flex-wrap items-center gap-x-3 gap-y-1">
        <Name entry={entry} className={entry.is_me ? "font-semibold" : ""} />
        <span className="text-sm text-mute">{entry.declared_level}</span>
        <Showcase badges={entry.featured_badges} size={20} />
      </span>
      <Points value={entry.points} />
    </li>
  );
}

function Points({ value }: { value: number }) {
  return (
    <span className="text-right text-body">
      <span className="font-titre text-2xl leading-none text-ink-deep tabular-nums">{value}</span>{" "}
      {value > 1 ? "points" : "point"}
    </span>
  );
}
