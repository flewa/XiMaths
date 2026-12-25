import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";

import { Avatar } from "@/components/Avatar";
import { BadgeMedal } from "@/components/BadgeMedal";
import { ApiUnavailable, logApiError } from "@/components/ExerciseMeta";
import { ExerciseList } from "@/components/ExerciseList";
import { Figures } from "@/components/Figures";
import { primaryButtonClass, secondaryButtonClass } from "@/components/Form";
import { Progres } from "@/components/Progres";
import { ShareProfile } from "@/components/ShareProfile";
import { type Member, fetchBadges, fetchMe, fetchMember, isTeam, nullOnError } from "@/lib/api";
import { dateFormat } from "@/lib/labels";
import { chapterPath } from "@/lib/seo-pages";

type Props = { params: Promise<{ pseudo: string }> };

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { pseudo } = await params;
  // Un profil est public, mais n'a rien à faire dans les résultats de recherche.
  return { title: decodeURIComponent(pseudo), robots: { index: false } };
}

/** Ce que le membre a fait ; un zéro n'apprend rien, il n'est pas affiché. */
function stats(member: Member) {
  return [
    // Points absents : le membre a masqué sa présence dans les classements.
    member.points !== null && { label: member.points > 1 ? "points" : "point", value: member.points },
    { label: member.exercises_published > 1 ? "exercices publiés" : "exercice publié", value: member.exercises_published },
    { label: member.solutions_validated > 1 ? "copies validées" : "copie validée", value: member.solutions_validated },
    { label: member.reviews_done > 1 ? "relectures rendues" : "relecture rendue", value: member.reviews_done },
    { label: member.streak_weeks > 1 ? "semaines de série" : "semaine de série", value: member.streak_weeks },
  ].filter((stat): stat is { label: string; value: number } => Boolean(stat && stat.value > 0));
}

export default async function MemberPage({ params }: Props) {
  const { pseudo } = await params;
  let data;
  try {
    const [member, catalog, me] = await Promise.all([
      fetchMember(decodeURIComponent(pseudo)),
      fetchBadges(),
      fetchMe().catch(nullOnError),
    ]);
    data = { member, catalog, me };
  } catch (error) {
    logApiError(error);
    return <ApiUnavailable />;
  }
  const { member, catalog, me } = data;
  if (!member) notFound();

  const figures = stats(member);
  // Les badges mis en avant d'abord, puis les autres.
  const featured = new Set(member.featured_badges.map((badge) => badge.slug));
  const badges = [...member.badges].sort((a, b) => Number(featured.has(b.slug)) - Number(featured.has(a.slug)));

  return (
    <>
      <header className="flex flex-wrap items-start gap-x-8 gap-y-5">
        <Avatar avatar={member.avatar} size={104} className="max-sm:[--avatar:76px]" />
        <div className="min-w-0 flex-1 basis-64">
          <h1 className="break-words">{member.username}</h1>
          <p className="mt-2 text-lg text-body">
            {[
              member.declared_level_name,
              member.contributor_level !== null && `niveau ${member.contributor_level} de contributeur`,
              `membre depuis le ${dateFormat.format(new Date(member.joined))}`,
            ]
              .filter(Boolean)
              .join(", ")}
          </p>
          {member.bio && <p className="mt-4 max-w-[60ch] text-ink">{member.bio}</p>}
          {member.favorite_topics.length > 0 && (
            <p className="mt-4 flex flex-wrap items-baseline gap-x-4 gap-y-1">
              <span className="text-mute">Aime</span>
              {member.favorite_topics.map((topic) => (
                <Link key={topic.slug} href={chapterPath(topic.slug)} className="lien">
                  {topic.name}
                </Link>
              ))}
            </p>
          )}
          {member.is_me && (
            <div className="mt-5 flex flex-wrap gap-3">
              <Link href="/reglages#profil" className={secondaryButtonClass}>
                Personnaliser mon profil
              </Link>
              <ShareProfile username={member.username} />
            </div>
          )}
          {isTeam(me) && (
            <p className="mt-4">
              <Link href={`/moderation/membres/${encodeURIComponent(member.username)}`} className="lien">
                Fiche de modération
              </Link>
            </p>
          )}
        </div>
      </header>

      <Figures items={figures} className="mt-12" />
      {member.points === null && (
        <p className="mt-4 text-mute">Ce membre ne montre pas ses points dans les classements.</p>
      )}

      {/* Un profil tout neuf : la suite, plutôt qu'une page de zéros. */}
      {member.is_me && member.badges.length === 0 && figures.length === 0 && (
        <section aria-labelledby="debut" className="panneau mt-12">
          <h2 id="debut">Ton profil se remplira avec tes copies</h2>
          <p className="mt-2 max-w-[56ch] text-body">
            Envoie une première copie. Tes points, tes badges et les exercices que tu publies s&apos;afficheront ici.
          </p>
          <p className="mt-6">
            <Link href="/progression" className={primaryButtonClass}>
              Voir par où commencer
            </Link>
          </p>
        </section>
      )}

      {badges.length > 0 && (
        <section aria-labelledby="badges" className="mt-16">
          <h2 id="badges">Badges</h2>
          {member.is_me && (
            <Progres
              username={member.username}
              badges={badges.map(({ slug, awarded_at }) => ({ slug, awardedAt: awarded_at }))}
            />
          )}
          <ul className="mt-6 grid gap-x-8 gap-y-7 sm:grid-cols-2 lg:grid-cols-3">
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
          <p className="mt-6">
            <Link href="/badges" className="lien">
              {member.is_me ? `Les ${catalog.length} badges et leurs critères` : `${badges.length} sur ${catalog.length}, voir les critères`}
            </Link>
          </p>
        </section>
      )}

      {(member.recent_exercises.length > 0 || member.is_me) && (
        <section aria-labelledby="exercices" className="mt-16">
          <h2 id="exercices">Exercices publiés</h2>
          {member.recent_exercises.length > 0 ? (
            <div className="mt-2">
              <ExerciseList exercises={member.recent_exercises} showAuthor={false} />
            </div>
          ) : (
            <p className="mt-2 text-body">
              Tu n&apos;as pas encore publié d&apos;exercice.{" "}
              <Link href="/exercices/nouveau" className="lien">
                Publier un exercice
              </Link>
            </p>
          )}
        </section>
      )}
      <p className="mt-10 text-sm text-mute">Les copies restent privées : seul leur nombre apparaît ici.</p>
    </>
  );
}
