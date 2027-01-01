"use client";

import Link from "@/components/Link";

import type { Progress } from "@/lib/api";
import { profilePath } from "@/lib/labels";

import { LogoutButton } from "./AccountControls";
import { Avatar } from "./Avatar";
import { BadgeMedal } from "./BadgeMedal";
import { Bilan } from "./Bilan";
import { Icon, type IconName } from "./Icon";
import { Banniere } from "./MathFigure";
import { PastilleRole } from "./PastilleRole";
import type { NavAccount } from "./SidebarNav";

const tile =
  "relative flex min-h-14 petit:min-h-12 w-full flex-col items-center justify-center gap-1 rounded-champ bg-hover text-2xs text-body hover:bg-selected hover:text-ink-deep";

function Tile({ href, icon, count = 0, children }: { href: string; icon: IconName; count?: number; children: string }) {
  return (
    <li>
      <Link href={href} className={tile}>
        <Icon name={icon} size={18} className="text-ink-deep" />
        {children}
        {count > 0 && (
          <span className="absolute left-1/2 top-1.5 ml-2 min-w-4 rounded-full bg-accent px-1 text-center text-2xs font-semibold leading-4 text-accent-ink">
            {count}
          </span>
        )}
      </Link>
    </li>
  );
}

/** Le compte en une carte, au-dessus du pseudo : le profil tel que les autres le voient, puis où
 * l'on en est, puis ses pages. `progress` : pas encore arrivé (undefined) ou indisponible (null). */
export function CarteCompte({ account, progress }: { account: NavAccount; progress: Progress | null | undefined }) {
  const profile = profilePath(account.username);
  return (
    <>
      <div className="relative">
        {/* Sur téléphone, c'est elle qui cède la place qui manque : la carte tient sans défiler. */}
        <Banniere name={account.banner} className="h-24 max-lg:h-[clamp(3.25rem,100dvh-37rem,6rem)]" />
        <Link
          href="/reglages#profil"
          aria-label="Personnaliser mon profil"
          title="Personnaliser mon profil"
          className="absolute right-2.5 top-2.5 grid size-9 place-items-center rounded-full bg-surface-soft/90 text-ink-deep hover:bg-surface-dark-elevated"
        >
          <Icon name="pencil" size={18} />
        </Link>
      </div>

      <div className="relative -mt-9 flex items-start gap-3 px-3.5">
        <Avatar avatar={account.avatar} size={72} className="ring-5 ring-surface-soft" />
        {account.bio ? (
          <p className="pensee mt-11 !px-3 !py-1.5 !text-sm">
            <span className="line-clamp-2">{account.bio}</span>
          </p>
        ) : (
          <Link href="/reglages#profil" className="pensee mt-11 !px-3 !py-1.5 !text-sm !text-mute hover:!text-ink-deep">
            Ajouter une phrase
          </Link>
        )}
      </div>

      <div className="mt-2.5 flex flex-wrap items-center justify-between gap-x-3 gap-y-2 px-3.5">
        <div className="min-w-0">
          <p className="font-titre break-words text-2xl leading-tight text-ink-deep">{account.username}</p>
          {(account.levelName || account.team) && (
            <p className="flex flex-wrap items-center gap-x-2.5 gap-y-1 text-sm text-mute">
              {account.levelName}
              {account.team && <PastilleRole role={account.staff ? "administrateur" : "moderateur"} className="text-sm" />}
            </p>
          )}
        </div>
        {account.badges.length > 0 && (
          <Link
            href={`${profile}?onglet=badges`}
            className="flex items-center gap-1 rounded-champ bg-hover px-1.5 py-1 hover:bg-selected"
          >
            <span className="sr-only">Mes badges</span>
            {account.badges.map((slug) => (
              <span key={slug} aria-hidden="true">
                <BadgeMedal slug={slug} size={30} />
              </span>
            ))}
          </Link>
        )}
      </div>

      <div className="space-y-2 p-2.5">
        <Bilan
          level={account.level}
          points={account.points}
          progress={progress}
          href={profile}
          className="bg-hover"
          daysClassName="bas:hidden petit:hidden"
        />

        <ul className="grid grid-cols-3 gap-2 max-lg:gap-1.5 max-[22.5rem]:grid-cols-2">
          <Tile href={profile} icon="user">
            Mon profil
          </Tile>
          <Tile href="/reglages" icon="gear">
            Réglages
          </Tile>
          <Tile href="/questions" icon="question" count={account.pendingQuestions}>
            Questions
          </Tile>
          <Tile href="/decisions" icon="shield">
            Décisions
          </Tile>
          <Tile href="/signalements" icon="flag">
            Signalements
          </Tile>
          <li>
            <LogoutButton className={tile}>
              <Icon name="logout" size={18} className="text-ink-deep" />
              Déconnexion
            </LogoutButton>
          </li>
        </ul>
      </div>
    </>
  );
}
