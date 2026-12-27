import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";

import { Avatar } from "@/components/Avatar";
import { BadgeMedal } from "@/components/BadgeMedal";
import { Difficulty } from "@/components/ExerciseMeta";
import { ExerciseList } from "@/components/ExerciseList";
import { FilterChip, Tabs } from "@/components/FilterChip";
import { primaryButtonClass } from "@/components/Form";
import { Icon } from "@/components/Icon";
import { Banniere, FigureCrop } from "@/components/MathFigure";
import { MathText } from "@/components/MathText";
import { PastilleRole } from "@/components/PastilleRole";
import { Progres } from "@/components/Progres";
import { Progression } from "@/components/Progression";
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
import { monthYear, profilePath } from "@/lib/labels";
import { chapterPath } from "@/lib/seo-pages";

type Props = { params: Promise<{ pseudo: string }>; searchParams: Promise<{ onglet?: string; vue?: string }> };

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { pseudo } = await params;
  // Un profil est public, mais n'a rien à faire dans les résultats de recherche.
  return { title: decodeURIComponent(pseudo), robots: { index: false } };
}

const card = "rounded-xl bg-surface-soft p-4 sm:p-5";
const cardTitle = "text-sm text-mute";
// Sur téléphone, les deux gestes de son propre profil sont des ronds posés sur la bannière.
const round =
  "max-sm:min-h-10 max-sm:min-w-10 max-sm:size-10 max-sm:rounded-full max-sm:border-0 max-sm:bg-surface-soft/90 max-sm:p-0 max-sm:text-ink-deep max-sm:hover:bg-surface-dark-elevated";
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
  const [{ pseudo }, { onglet, vue }] = await Promise.all([params, searchParams]);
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
  const path = profilePath(member.username);
  // Chez soi, l'aperçu montre son profil tel que les autres le voient.
  const preview = member.is_me && vue === "public";
  const mine = member.is_me && !preview ? me : null;
  const tabPath = (key: string) => `${path}?${preview ? "vue=public&" : ""}onglet=${key}`;
  // Chez soi, la progression d'abord : elle est privée. Chez les autres, un onglet vide n'apprend
  // rien ; chez soi, il dit comment le remplir.
  const tabs = [
    mine
      ? { key: "progression", label: "Progression", href: path }
      : { key: "apercu", label: "Aperçu", href: preview ? `${path}?vue=public` : path },
    (last || mine) && { key: "exercices", label: "Exercices", href: tabPath("exercices") },
    (badges.length > 0 || mine) && { key: "badges", label: "Badges", href: tabPath("badges") },
  ].filter((tab): tab is { key: string; label: string; href: string } => Boolean(tab));
  const tab = tabs.find(({ key }) => key === onglet)?.key ?? tabs[0].key;
  const empty = !last && figures.length === 0 && favorites.length === 0;
  const medals = badges.slice(0, MEDALS);
  const others = badges.length - medals.length;

  return (
    <>
      <header className="relative">
        <Banniere name={banner} className={`-mx-(--bord) -mt-8 sm:mx-0 ${mine ? "h-32" : "h-44"} sm:mt-0 sm:h-52 sm:rounded-xl`} />
        <div className="relative -mt-11 flex items-start gap-4 sm:-mt-14 sm:gap-5 sm:px-6">
          <Avatar avatar={member.avatar} size={112} className="ring-6 ring-canvas max-sm:[--avatar:88px]" />
          {member.bio && <p className="pensee mt-15 sm:mt-18">{member.bio}</p>}
        </div>
        <div className={`${mine ? "mt-3 sm:mt-5" : "mt-5"} flex flex-wrap items-end justify-between gap-x-6 gap-y-5 sm:px-6`}>
          <div className="min-w-0">
            <div className="flex flex-wrap items-center gap-x-3 gap-y-1.5">
              <h1 className="min-w-0 break-words">{member.username}</h1>
              {member.moderator && (
                // Un pseudo a rarement des jambages : le milieu de ses lettres est sous celui de la ligne.
                <span className="mt-1 inline-flex sm:mt-2">
                  <PastilleRole />
                </span>
              )}
            </div>
            <p className="mt-1.5 text-body">
              {member.declared_level_name ? `${member.declared_level_name}, membre` : "Membre"} depuis {monthYear(member.joined)}
            </p>
            {badges.length > 0 && (
              <Link
                href={tabPath("badges")}
                scroll={false}
                className={`relative mt-4 inline-flex items-center gap-1.5 rounded-bouton border border-hairline px-2.5 py-1.5 max-[22.5rem]:gap-1 hover:border-hairline-strong hover:bg-hover ${mine ? "max-sm:hidden" : ""}`}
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
          {mine && (
            <div className="flex gap-2.5 max-sm:absolute max-sm:right-0 max-sm:top-2.5 max-sm:flex-row-reverse max-sm:gap-2">
              <Link href="/reglages#profil" title="Personnaliser mon profil" className={`${primaryButtonClass} ${round}`}>
                <Icon name="pencil" size={18} className="sm:hidden" />
                <span className="max-sm:sr-only">Personnaliser</span>
              </Link>
              <ShareProfile username={member.username} className={round} />
            </div>
          )}
        </div>
        {preview && (
          <p className="mt-4 text-body sm:px-6">
            Voici ce que les autres voient.{" "}
            <Link href={path} className="lien">
              Revenir à mon profil
            </Link>
          </p>
        )}
        {isTeam(me) && !preview && (
          <p className="mt-4 sm:px-6">
            <Link href={`/moderation/membres/${encodeURIComponent(member.username)}`} className="lien">
              Fiche de modération
            </Link>
          </p>
        )}
      </header>

      {tabs.length > 1 && (
        <Tabs label={`Profil de ${member.username}`} className={`${mine ? "garde-cote mt-5 max-sm:gap-5 max-[23.5rem]:gap-3.5 sm:mt-8" : "mt-8"} sm:px-6`}>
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

      <div className={`${mine ? "mt-4" : "mt-6"} sm:mt-6 sm:px-6`}>
        {tab === "progression" && mine && <Progression me={mine} topics={topics} />}
        {tab === "apercu" && (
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
                        <span className="tuile-texte font-titre text-lg leading-tight hyphens-auto break-words text-ink-deep max-sm:text-base group-hover:text-accent-text">
                          {topic.name}
                        </span>
                      </Link>
                    </li>
                  ))}
                </ul>
              </section>
            )}
            {empty && <p className="text-body">Pas encore d&apos;exercice publié ni de copie validée.</p>}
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
                {mine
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
