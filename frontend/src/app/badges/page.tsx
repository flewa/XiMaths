import type { Metadata } from "next";
import Link from "next/link";

import { BadgeMedal } from "@/components/BadgeMedal";
import { ApiUnavailable, logApiError } from "@/components/ExerciseMeta";
import { Tag } from "@/components/Tag";
import { fetchBadges, fetchMe } from "@/lib/api";
import { dateFormat, plural } from "@/lib/labels";
import { BADGE_ART } from "@/lib/profile-art";

export const metadata: Metadata = { title: "Badges" };

export default async function BadgesPage() {
  let data;
  try {
    data = await Promise.all([fetchBadges(), fetchMe()]);
  } catch (error) {
    logApiError(error);
    return <ApiUnavailable />;
  }
  const [badges, me] = data;
  const earned = badges.filter((badge) => badge.awarded_at);
  const others = badges.filter((badge) => !badge.awarded_at);

  return (
    <>
      <h1>Badges</h1>
      <p className="mt-5 max-w-[58ch] text-lg text-body">
        Chaque badge porte un symbole mathématique. Aucun n&apos;est secret, et un badge obtenu reste acquis.
      </p>

      {earned.length > 0 && (
        <section aria-labelledby="obtenus" className="mt-14">
          <h2 id="obtenus">
            Tes badges, {earned.length} sur {badges.length}
          </h2>
          <ul className="mt-6 grid gap-x-10 gap-y-8 sm:grid-cols-2">
            {earned.map((badge) => (
              <li key={badge.slug} className="flex items-center gap-5">
                <BadgeMedal slug={badge.slug} size={80} />
                <div className="min-w-0">
                  <h3 className="!text-[1.4rem]">{badge.name}</h3>
                  <p className="mt-0.5 text-body">{badge.criterion}</p>
                  <p className="mt-0.5 text-sm text-mute">Obtenu le {dateFormat.format(new Date(badge.awarded_at!))}</p>
                </div>
              </li>
            ))}
          </ul>
          <p className="mt-6">
            <Link href="/reglages#profil" className="lien">
              Choisir ceux que ton profil met en avant
            </Link>
          </p>
        </section>
      )}

      {others.length > 0 && (
        <section aria-labelledby="a-obtenir" className="mt-14">
          <h2 id="a-obtenir">{me ? "À obtenir" : "Tous les badges"}</h2>
          <ul className="mt-4 divide-y divide-hairline border-y border-hairline">
            {others.map((badge) => {
              const meaning = BADGE_ART[badge.slug]?.meaning;
              return (
                <li key={badge.slug} className="grid grid-cols-[auto_minmax(0,1fr)] items-center gap-x-5 py-4 md:grid-cols-[auto_minmax(0,1fr)_13rem]">
                  {/* Un visiteur voit les médailles telles qu'elles sont ; un membre, ce qui lui manque. */}
                  <BadgeMedal slug={badge.slug} size={56} locked={Boolean(me)} />
                  <div className="min-w-0">
                    <h3 className="!text-[1.25rem]">
                      {badge.name} {!badge.available && <Tag>bientôt</Tag>}
                    </h3>
                    <p className="text-body">{badge.criterion}</p>
                  </div>
                  <p className="col-start-2 text-sm text-mute md:col-start-3">
                    {meaning && `Le symbole : ${meaning}.`}
                    {badge.holders > 0 && ` ${plural(badge.holders, "membre l'a", "membres l'ont")}.`}
                  </p>
                </li>
              );
            })}
          </ul>
        </section>
      )}
    </>
  );
}
