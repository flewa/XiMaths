"use client";

import Link from "@/components/Link";
import { usePathname } from "next/navigation";

import type { Level, Topic } from "@/lib/api";
import { LEVEL_TRACKS } from "@/lib/labels";
import { CONTACT_EMAIL } from "@/lib/legal";
import { chapterPath, levelPath } from "@/lib/seo-pages";
import { SOCIAL_PROFILES, languageOf } from "@/lib/site";

import { BoutonMouvement } from "./Mouvement";

// Au moins 24 px de large, même pour « L1 » : un doigt ne tombe pas sur le voisin.
const link = "inline-flex min-h-8 min-w-6 items-center hover:text-accent-text";
const heading = "font-semibold text-ink-deep";

/** Le pied de page est l'index du site, comme à la fin d'un livre : tous les niveaux, tous les
 * chapitres, puis les pages du site. Il est le même partout ; les moteurs y trouvent un lien
 * vers chaque niveau et chaque chapitre depuis n'importe quelle page. */
export function SiteFooter({ levels, topics, articles, toujours }: { levels: Level[]; topics: Topic[]; articles: boolean; toujours: boolean }) {
  const pathname = usePathname();
  if (languageOf(pathname) === "en") return <EnglishFooter toujours={toujours} />;
  return (
    <footer className="mt-20 pb-12 text-sm text-body sm:mt-28">
      <nav aria-label="Pied de page" className="grid grid-cols-2 gap-x-8 gap-y-9 border-t border-hairline-strong pt-8 lg:grid-cols-[1.6fr_1fr_1fr]">
        <div className="max-lg:col-span-2">
          <p className={heading}>Niveaux</p>
          <dl className="mt-2 space-y-1.5">
            {LEVEL_TRACKS.map(({ track, label }) => {
              const ofTrack = levels.filter((level) => level.track === track);
              if (ofTrack.length === 0) return null;
              return (
                <div key={track} className="sm:grid sm:grid-cols-[10.5rem_minmax(0,1fr)] sm:items-baseline">
                  <dt className="text-mute">{label}</dt>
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
          <p className={heading}>
            <Link href="/chapitres" className="hover:text-accent-text">
              Chapitres
            </Link>
          </p>
          <ul className="mt-2">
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
          <p className={heading}>
            <Link href="/reviser" className="hover:text-accent-text">
              Réviser
            </Link>
          </p>
          <ul className="mt-2">
            {[
              ["/rappels", "Cours"],
              ["/fiches-revision", "Fiches à imprimer"],
              ["/demonstrations", "Démonstrations"],
              ...(articles ? [["/articles", "Articles"]] : []),
              ["/defi", "Défi du jour"],
              ["/exercice-de-la-semaine", "Exercice de la semaine par email"],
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
      <p className="mt-9 flex flex-wrap gap-x-5 text-mute">
        <Link href="/professeurs" className={link}>
          Professeurs
        </Link>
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
          Contenus sous licence CC BY-SA 4.0, sauf mention contraire
        </a>
        <BoutonMouvement toujours={toujours} className={link} />
      </p>
    </footer>
  );
}

function EnglishFooter({ toujours }: { toujours: boolean }) {
  return (
    <footer className="mt-20 pb-12 text-sm text-body sm:mt-28">
      <nav aria-label="Footer" className="flex flex-wrap gap-x-5 border-t border-hairline-strong pt-6 text-mute">
        <Link href="/en" className={link}>
          Formula sheets and proofs
        </Link>
        <Link href="/" lang="fr" hrefLang="fr" className={link}>
          XiMaths en français
        </Link>
        <Link href="/confidentialite" hrefLang="fr" className={link}>
          Privacy (in French)
        </Link>
        <Link href="/mentions-legales" hrefLang="fr" className={link}>
          Legal notice (in French)
        </Link>
        <a href={`mailto:${CONTACT_EMAIL}`} className={link}>
          Contact
        </a>
        <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.en" rel="license" className={link}>
          Content under CC BY-SA 4.0
        </a>
        <BoutonMouvement english toujours={toujours} className={link} />
      </nav>
    </footer>
  );
}
