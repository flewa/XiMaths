import Link from "next/link";

import type { Level, Topic } from "@/lib/api";
import { LEVEL_TRACKS } from "@/lib/labels";
import { CONTACT_EMAIL } from "@/lib/legal";
import { chapterPath, levelPath } from "@/lib/seo-pages";
import { SOCIAL_PROFILES } from "@/lib/site";

const link = "inline-flex min-h-8 items-center hover:text-accent-text";

/** Le pied de page est l'index du site, comme à la fin d'un livre : tous les niveaux, tous les
 * chapitres, puis les pages du site. Il est le même partout ; les moteurs y trouvent un lien
 * vers chaque niveau et chaque chapitre depuis n'importe quelle page. */
export function SiteFooter({ levels, topics, articles }: { levels: Level[]; topics: Topic[]; articles: boolean }) {
  return (
    <footer className="mt-24 pb-12 text-base text-body sm:mt-32">
      <nav aria-label="Pied de page" className="grid gap-x-10 gap-y-10 border-t border-hairline pt-12 sm:grid-cols-2 lg:grid-cols-[1.25fr_1fr_1fr]">
        <div>
          <p className="font-titre text-2xl">Niveaux</p>
          <dl className="mt-3 space-y-3">
            {LEVEL_TRACKS.map(({ track, label }) => {
              const ofTrack = levels.filter((level) => level.track === track);
              if (ofTrack.length === 0) return null;
              return (
                <div key={track}>
                  <dt className="text-sm text-mute">{label}</dt>
                  <dd className="flex flex-wrap gap-x-4">
                    {ofTrack.map((level) => (
                      <Link key={level.code} href={levelPath(level.code)} title={`Exercices de maths en ${level.name}`} className={link}>
                        {level.code}
                      </Link>
                    ))}
                  </dd>
                </div>
              );
            })}
          </dl>
        </div>
        <div>
          <p className="font-titre text-2xl">
            <Link href="/chapitres" className="hover:text-accent-text">
              Chapitres
            </Link>
          </p>
          <ul className="mt-3">
            {topics.map((topic) => (
              <li key={topic.slug}>
                <Link href={chapterPath(topic.slug)} className={link}>
                  {topic.name}
                </Link>
              </li>
            ))}
          </ul>
        </div>
        <div>
          <p className="font-titre text-2xl">Réviser</p>
          <ul className="mt-3">
            {[
              ["/rappels", "Rappels de cours"],
              ["/fiches-revision", "Fiches à imprimer"],
              ["/demonstrations", "Démonstrations"],
              ...(articles ? [["/articles", "Articles"]] : []),
              ["/defi", "Défi du jour"],
              ["/classements", "Classements"],
              ["/badges", "Badges"],
            ].map(([href, label]) => (
              <li key={href}>
                <Link href={href} className={link}>
                  {label}
                </Link>
              </li>
            ))}
            <li>
              <Link href="/en" hrefLang="en" lang="en" className={link}>
                English
              </Link>
            </li>
          </ul>
        </div>
      </nav>
      <p className="mt-10 flex flex-wrap gap-x-5 text-sm">
        <Link href="/cgu" className={link}>
          Conditions
        </Link>
        <Link href="/confidentialite" className={link}>
          Confidentialité
        </Link>
        <Link href="/mentions-legales" className={link}>
          Mentions légales
        </Link>
        <a href={`mailto:${CONTACT_EMAIL}`} className={link}>
          Contact
        </a>
        {SOCIAL_PROFILES.map((profile) => (
          <a key={profile.url} href={profile.url} rel="me noopener" className={link}>
            {profile.label}
          </a>
        ))}
        <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.fr" rel="license" className={link}>
          Contenus sous licence CC BY-SA 4.0
        </a>
      </p>
    </footer>
  );
}
