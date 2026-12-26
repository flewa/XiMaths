import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";

import { Avatar } from "@/components/Avatar";
import { BadgeMedal } from "@/components/BadgeMedal";
import { Difficulty } from "@/components/ExerciseMeta";
import { ExerciseList } from "@/components/ExerciseList";
import { FilterChip, Tabs } from "@/components/FilterChip";
import { primaryButtonClass } from "@/components/Form";
import { Banniere, FigureCrop } from "@/components/MathFigure";
import { MathText } from "@/components/MathText";
import { Progres } from "@/components/Progres";
import { ShareProfile } from "@/components/ShareProfile";
import {
  type EarnedBadge,
  type ExerciseSummary,
  type Member,
  type Topic,
  fetchBadges,
  fetchMe,
  fetchMember,
  fetchTopics,
  isTeam,
  nullOnError,
} from "@/lib/api";
import { bannerOf, figureFor } from "@/lib/figures";
import { monthYear } from "@/lib/labels";
import { chapterPath } from "@/lib/seo-pages";

type Props = { params: Promise<{ pseudo: string }>; searchParams: Promise<{ onglet?: string }> };

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { pseudo } = await params;
  // Un profil est public, mais n'a rien à faire dans les résultats de recherche.
  return { title: decodeURIComponent(pseudo), robots: { index: false } };
}

const card = "rounded-xl bg-surface-soft p-4 sm:p-5";
const cardTitle = "text-sm text-mute";
// Combien de sceaux tiennent sous le pseudo, sur un petit téléphone.
const MEDALS = 5;

/** Ce que le membre a fait ; un zéro n'apprend rien, il n'est pas affiché. */
function stats(member: Member) {
  return [
    // Points et niveau absents : le membre a masqué sa présence dans les classements.
    member.points !== null && {
      label: `${member.points > 1 ? "points" : "point"}, niveau ${member.contributor_level}`,
      value: member.points,
    },
    { label: member.exercises_published > 1 ? "exercices publiés" : "exercice publié", value: member.exercises_published },
    { label: member.solutions_validated > 1 ? "copies validées" : "copie validée", value: member.solutions_validated },
    { label: member.reviews_done > 1 ? "relectures rendues" : "relecture rendue", value: member.reviews_done },
    { label: member.streak_weeks > 1 ? "semaines de série" : "semaine de série", value: member.streak_weeks },
  ].filter((stat): stat is { label: string; value: number } => Boolean(stat && stat.value > 0));
}

/** Le dernier exercice publié, avec le dessin de son chapitre. Toute la carte y mène. */
function LastExercise({ exercise, topics }: { exercise: ExerciseSummary; topics: Topic[] }) {
  return (
    <section aria-labelledby="dernier" className={`${card} group relative`}>
      <p id="dernier" className={cardTitle}>
        Dernier exercice publié
      </p>
      <div className="mt-3 flex items-center gap-4">
        <span className="relative block size-20 shrink-0 overflow-hidden rounded-lg bg-planche">
          <FigureCrop name={figureFor(topics, exercise.topics) ?? "accueil"} sizes="14rem" />
        </span>
        <div className="min-w-0">
          <Link
            href={`/exercices/${exercise.id}`}
            className="titre-formule font-titre block text-pretty text-xl leading-snug text-ink-deep after:absolute after:inset-0 group-hover:text-accent-text"
          >
            <MathText>{exercise.title}</MathText>
          </Link>
          <p className="mt-1.5 flex flex-wrap items-center gap-x-4 gap-y-1 text-sm text-body">
            {exercise.topics[0] ?? exercise.primary_level}
            <Difficulty value={exercise.difficulty} />
          </p>
        </div>
      </div>
    </section>
  );
}

function BadgeGrid({ badges, featured }: { badges: EarnedBadge[]; featured: Set<string> }) {
  return (
    <ul className="grid gap-x-8 gap-y-7 sm:grid-cols-2">
      {badges.map((badge) => (
        <li key={badge.slug} data-badge={badge.slug} className="flex items-center gap-4">
          <BadgeMedal slug={badge.slug} size={featured.has(badge.slug) ? 72 : 56} />
          <span className="min-w-0">
            <span className="font-titre block text-lg leading-tight text-ink-deep">{badge.name}</span>
            <span className="mt-0.5 block text-sm text-mute">{badge.criterion}</span>
          </span>
        </li>
      ))}
    </ul>
  );
}

export default async function MemberPage({ params, searchParams }: Props) {
  const [{ pseudo }, { onglet }] = await Promise.all([params, searchParams]);
  const [member, catalog, topics, me] = await Promise.all([
    fetchMember(decodeURIComponent(pseudo)),
    fetchBadges(),
    fetchTopics(),
    fetchMe().catch(nullOnError),
  ]);
  if (!member) notFound();

  const figures = stats(member);
  const [last] = member.recent_exercises;
  const favorites = member.favorite_topics;
  const banner = bannerOf(member.banner, topics, favorites.map((topic) => topic.slug), member.username);
  // Les badges mis en avant d'abord, puis les autres.
  const featured = new Set(member.featured_badges.map((badge) => badge.slug));
  const badges = [...member.badges].sort((a, b) => Number(featured.has(b.slug)) - Number(featured.has(a.slug)));
  const path = `/membres/${encodeURIComponent(member.username)}`;
  // Chez les autres, un onglet vide n'apprend rien ; chez soi, il dit comment le remplir.
  const tabs = [
    { key: "profil", label: "Profil", href: path },
    (last || member.is_me) && { key: "exercices", label: "Exercices", href: `${path}?onglet=exercices` },
    (badges.length > 0 || member.is_me) && { key: "badges", label: "Badges", href: `${path}?onglet=badges` },
  ].filter((tab): tab is { key: string; label: string; href: string } => Boolean(tab));
  const tab = tabs.find(({ key }) => key === onglet)?.key ?? "profil";
  const empty = !last && figures.length === 0 && favorites.length === 0;
  const medals = badges.slice(0, MEDALS);
  const others = badges.length - medals.length;

  return (
    <>
      <header>
        <Banniere name={banner} className="-mx-(--bord) -mt-8 h-44 sm:mx-0 sm:mt-0 sm:h-52 sm:rounded-xl" />
        <div className="relative -mt-11 flex items-start gap-4 sm:-mt-14 sm:gap-5 sm:px-6">
          <Avatar avatar={member.avatar} size={112} className="ring-6 ring-canvas max-sm:[--avatar:88px]" />
          {member.bio && <p className="pensee mt-15 sm:mt-18">{member.bio}</p>}
        </div>
        <div className="mt-5 flex flex-wrap items-end justify-between gap-x-6 gap-y-5 sm:px-6">
          <div className="min-w-0">
            <h1 className="break-words">{member.username}</h1>
            <p className="mt-1.5 text-body">
              {member.declared_level_name ? `${member.declared_level_name}, membre` : "Membre"} depuis {monthYear(member.joined)}
            </p>
            {badges.length > 0 && (
              <Link
                href={`${path}?onglet=badges`}
                scroll={false}
                className="relative mt-4 inline-flex items-center gap-1.5 rounded-xl border border-hairline px-2.5 py-1.5 hover:border-hairline-strong hover:bg-hover"
              >
                <span className="sr-only">
                  {badges.length > 1 ? `${badges.length} badges` : "1 badge"} : {medals.map((badge) => badge.name).join(", ")}
                </span>
                {medals.map((badge) => (
                  <span key={badge.slug} aria-hidden data-badge={badge.slug} title={badge.name}>
                    <BadgeMedal slug={badge.slug} size={40} />
                  </span>
                ))}
                {others > 0 && <span className="px-1 text-sm text-mute">+{others}</span>}
              </Link>
            )}
          </div>
          {member.is_me && (
            <div className="flex gap-2.5 max-sm:w-full">
              <Link href="/reglages#profil" className={`${primaryButtonClass} max-sm:flex-1`}>
                Personnaliser
              </Link>
              <ShareProfile username={member.username} />
            </div>
          )}
        </div>
        {isTeam(me) && (
          <p className="mt-4 sm:px-6">
            <Link href={`/moderation/membres/${encodeURIComponent(member.username)}`} className="lien">
              Fiche de modération
            </Link>
          </p>
        )}
      </header>

      {tabs.length > 1 && (
        <Tabs label={`Profil de ${member.username}`} className="mt-8 sm:px-6">
          {tabs.map(({ key, label, href }) => (
            <FilterChip key={key} href={href} label={label} active={key === tab} />
          ))}
        </Tabs>
      )}
      {member.is_me && (
        <Progres
          key={tab}
          username={member.username}
          badges={badges.map(({ slug, awarded_at }) => ({ slug, awardedAt: awarded_at }))}
        />
      )}

      <div className="mt-6 sm:px-6">
        {tab === "profil" && (
          <div className="space-y-4">
            {(last || figures.length > 0) && (
              <div className={`grid gap-4 ${last && figures.length > 0 ? "sm:grid-cols-[1.25fr_1fr]" : ""}`}>
                {last && <LastExercise exercise={last} topics={topics} />}
                {figures.length > 0 && (
                  <dl className={`${card} grid grid-cols-2 gap-x-4 gap-y-3 ${last ? "" : "sm:grid-cols-4"}`}>
                    {figures.map(({ label, value }) => (
                      <div key={label} className="flex flex-col-reverse justify-end">
                        <dt className="text-sm text-mute">{label}</dt>
                        <dd className="font-titre text-2xl leading-tight text-ink-deep tabular-nums">{value}</dd>
                      </div>
                    ))}
                  </dl>
                )}
              </div>
            )}
            {favorites.length > 0 && (
              <section aria-labelledby="favoris" className="pt-2">
                <p id="favoris" className={cardTitle}>
                  {favorites.length > 1 ? "Chapitres favoris" : "Chapitre favori"}
                </p>
                <ul className="mt-3 grid grid-cols-2 gap-4 max-sm:*:last:odd:col-span-2 sm:auto-cols-fr sm:grid-flow-col sm:grid-cols-none">
                  {favorites.map((topic, index) => (
                    <li key={topic.slug}>
                      <Link href={chapterPath(topic.slug)} className="tuile group">
                        <span className="tuile-dessin">
                          <FigureCrop
                            name={figureFor(topics, [topic.slug]) ?? "accueil"}
                            crop={index}
                            sizes="(min-width: 40rem) 30rem, 90vw"
                          />
                        </span>
                        <span className="tuile-texte font-titre text-lg leading-tight text-ink-deep group-hover:text-accent-text">
                          {topic.name}
                        </span>
                      </Link>
                    </li>
                  ))}
                </ul>
              </section>
            )}
            {/* Un profil tout neuf : la suite, plutôt qu'une page vide. */}
            {member.is_me && badges.length === 0 && figures.length === 0 && (
              <section aria-labelledby="debut" className={card}>
                <h2 id="debut">Ton profil se remplira avec tes copies</h2>
                <p className="mt-2 max-w-[56ch] text-body">
                  Envoie une première copie. Tes points, tes badges et les exercices que tu publies s&apos;afficheront
                  ici.
                </p>
                <p className="mt-5">
                  <Link href="/progression" className="lien inline-flex min-h-9 items-center">
                    Voir par où commencer
                  </Link>
                </p>
              </section>
            )}
            {empty && !member.is_me && <p className="text-body">Pas encore d&apos;exercice publié ni de copie validée.</p>}
            <p className="pt-2 text-sm text-mute">
              Les copies restent privées : seul leur nombre apparaît ici.
              {member.points === null && " Ce membre ne montre pas ses points dans les classements."}
            </p>
          </div>
        )}

        {tab === "exercices" && (
          <section aria-label="Exercices publiés">
            {last ? (
              <>
                <ExerciseList exercises={member.recent_exercises} showAuthor={false} />
                {member.exercises_published > member.recent_exercises.length && (
                  <p className="mt-5 text-sm text-mute">
                    Les {member.recent_exercises.length} plus récents, sur {member.exercises_published}.
                  </p>
                )}
              </>
            ) : (
              <p className="text-body">
                Tu n&apos;as pas encore publié d&apos;exercice.{" "}
                <Link href="/exercices/nouveau" className="lien">
                  Publier un exercice
                </Link>
              </p>
            )}
          </section>
        )}

        {tab === "badges" && (
          <section aria-label="Badges obtenus">
            {badges.length > 0 ? (
              <BadgeGrid badges={badges} featured={featured} />
            ) : (
              <p className="text-body">Ta première copie envoyée te donne ton premier badge.</p>
            )}
            <p className="mt-7">
              <Link href="/badges" className="lien">
                {member.is_me
                  ? `Les ${catalog.length} badges et leurs critères`
                  : `${badges.length} sur ${catalog.length}, voir les critères`}
              </Link>
            </p>
          </section>
        )}
      </div>
    </>
  );
}
