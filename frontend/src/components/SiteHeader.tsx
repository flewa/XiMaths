"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useRef, useState } from "react";

import type { Avatar as AvatarData, Level } from "@/lib/api";
import { LEVEL_TRACKS } from "@/lib/labels";
import { levelPath } from "@/lib/seo-pages";

import { LogoutButton } from "./AccountControls";
import { Avatar } from "./Avatar";
import { primaryButtonClass, secondaryButtonClass, smallSecondaryButtonClass } from "./Form";
import { Icon } from "./Icon";

/** Ce que la navigation montre du membre connecté. */
export type NavAccount = {
  username: string;
  avatar: AvatarData;
  points: number;
  /** Niveau de contributeur. */
  level: number;
  /** Questions de compréhension à ouvrir ou à finir. */
  pendingQuestions: number;
  pendingReviews: number;
  unreadNotifications: number;
  declaredLevel: string | null;
  /** Équipe de modération, et ce qui attend dans ses files. */
  team: boolean;
  /** Tiré au sort pour relire : sinon, l'entrée Relectures ne mènerait qu'à une page d'attente. */
  reviewer: boolean;
  moderationPending: number;
  /** Administrateur du site : il a le panneau d'administration. */
  staff: boolean;
};

type Item = {
  href: string;
  label: string;
  match: (path: string) => boolean;
  count?: number;
};

const under = (prefix: string) => (path: string) => path.startsWith(prefix);

/** Les rubriques, dans l'ordre où l'on s'en sert : chercher, se faire relire, apprendre, suivre. */
function itemsFor(account: NavAccount | null, articles: boolean): Item[] {
  return [
    {
      href: "/exercices",
      label: "Exercices",
      match: (path) =>
        (path.startsWith("/exercices") && path !== "/exercices/nouveau") ||
        path.startsWith("/niveaux") ||
        path.startsWith("/chapitres"),
    },
    { href: "/defi", label: "Défi du jour", match: under("/defi") },
    ...(account && (account.reviewer || account.pendingReviews > 0)
      ? [
          {
            href: "/relectures",
            label: "Relectures",
            match: (path: string) => path.startsWith("/relectures") || path.startsWith("/evaluations"),
            count: account.pendingReviews,
          },
        ]
      : []),
    // Les fiches publiées ; l'équipe y voit aussi celles en relecture.
    { href: "/rappels", label: "Cours", match: (path) => path.startsWith("/rappels") || path.startsWith("/fiches-revision") },
    { href: "/demonstrations", label: "Démonstrations", match: under("/demonstrations") },
    // Seulement quand il y en a : sinon, l'entrée mènerait à une page vide.
    ...(articles ? [{ href: "/articles", label: "Articles", match: under("/articles") }] : []),
    ...(account ? [{ href: "/progression", label: "Progression", match: under("/progression") }] : []),
    { href: "/classements", label: "Classements", match: under("/classements") },
  ];
}

/** L'espace de l'équipe : l'administrateur y trouve aussi la modération. */
function teamItem(account: NavAccount): Item | null {
  if (!account.team) return null;
  return {
    href: account.staff ? "/administration" : "/moderation",
    label: account.staff ? "Gestion du site" : "Modération",
    match: (path) => path.startsWith("/moderation") || path.startsWith("/administration"),
    count: account.moderationPending,
  };
}

/** Un nombre qui attend quelque chose de toi : en corail, à côté du mot. */
function Count({ value }: { value: number }) {
  if (value === 0) return null;
  return <span className="ml-1.5 font-semibold tabular-nums text-accent-text">{value}</span>;
}

function Brand() {
  return (
    <Link href="/" className="font-titre inline-flex items-baseline gap-2 text-[1.75rem] leading-none">
      <span aria-hidden="true" className="font-math text-[1.12em] italic leading-none text-accent">
        ξ
      </span>
      XiMaths
    </Link>
  );
}

/** Le compte : points, profil, réglages, suivi des signalements. Un point rouge signale une
 * question de compréhension en attente, qui a un délai. */
function AccountMenu({ account }: { account: NavAccount }) {
  const pathname = usePathname();
  const waiting = account.pendingQuestions;
  const team = teamItem(account);
  const link = "flex min-h-9 items-center px-4 text-ink hover:bg-hover hover:text-accent-text";
  return (
    <details key={pathname} className="plain relative">
      <summary className="flex items-center gap-2 rounded-md py-1 pl-1 pr-2 font-medium text-ink hover:text-accent-text">
        <span className="relative">
          <Avatar avatar={account.avatar} size={32} />
          {waiting > 0 && (
            <span className="absolute -right-1 -top-1 size-3 rounded-full bg-accent ring-2 ring-canvas">
              <span className="sr-only">{waiting > 1 ? `${waiting} questions t'attendent` : "Une question t'attend"}</span>
            </span>
          )}
        </span>
        <span className="max-w-32 truncate max-2xl:sr-only">{account.username}</span>
        <Icon name="chevron" size={16} />
      </summary>
      <div className="absolute right-0 top-full z-20 mt-2 w-64 rounded-xl border border-hairline-strong bg-surface-soft py-2 text-base">
        <Link href={`/membres/${encodeURIComponent(account.username)}`} className="block px-4 pb-3 pt-1 hover:bg-hover">
          <span className="font-titre block text-xl">{account.username}</span>
          <span className="block text-sm text-body">
            {account.points} points, niveau {account.level}
          </span>
        </Link>
        <div className="border-t border-hairline py-1.5">
          <Link href="/exercices/nouveau" className={link}>
            Publier un exercice
          </Link>
          <Link href="/reglages" className={link}>
            Réglages
          </Link>
          {team && (
            <Link href={team.href} className={link}>
              {team.label}
              <Count value={team.count ?? 0} />
            </Link>
          )}
        </div>
        <div className="border-t border-hairline py-1.5">
          <Link href="/questions" className={link}>
            Mes questions
            <Count value={waiting} />
          </Link>
          <Link href="/signalements" className={link}>
            Mes signalements
          </Link>
          <Link href="/decisions" className={link}>
            Mes décisions
          </Link>
        </div>
        <div className="border-t border-hairline pt-1.5">
          <LogoutButton className={`${link} w-full text-left`} />
        </div>
      </div>
    </details>
  );
}

function Bell({ unread }: { unread: number }) {
  return (
    <Link
      href="/notifications"
      aria-label={unread > 0 ? `Notifications, ${unread} non lues` : "Notifications"}
      className="relative inline-flex min-h-10 min-w-10 items-center justify-center text-ink hover:text-accent-text"
    >
      <Icon name="bell" size={22} />
      {unread > 0 && (
        <span
          aria-hidden="true"
          className="absolute right-0 top-0.5 grid min-w-[1.15rem] place-items-center rounded-full bg-accent px-1 text-[0.72rem] font-bold leading-[1.15rem] text-canvas"
        >
          {unread > 99 ? "99+" : unread}
        </span>
      )}
    </Link>
  );
}

/** L'en-tête de toutes les pages, posé sur la figure quand la page en a une. En dessous de
 * 1280 px, les rubriques passent dans un menu qui couvre l'écran. */
export function SiteHeader({
  account,
  levels,
  articles = false,
}: {
  account: NavAccount | null;
  levels: Level[];
  /** Des articles sont visibles : le menu les propose. */
  articles?: boolean;
}) {
  const pathname = usePathname();
  // Le menu reste ouvert sur la page où on l'a ouvert : changer de page le referme.
  const [openedOn, setOpenedOn] = useState<string | null>(null);
  const open = openedOn === pathname;
  const closeButton = useRef<HTMLButtonElement>(null);
  const openButton = useRef<HTMLButtonElement>(null);
  const close = () => {
    setOpenedOn(null);
    openButton.current?.focus();
  };

  useEffect(() => {
    if (!open) return;
    closeButton.current?.focus();
    const onKey = (event: KeyboardEvent) => {
      if (event.key !== "Escape") return;
      setOpenedOn(null);
      openButton.current?.focus();
    };
    document.addEventListener("keydown", onKey);
    document.body.style.overflow = "hidden";
    return () => {
      document.removeEventListener("keydown", onKey);
      document.body.style.overflow = "";
    };
  }, [open]);

  const items = itemsFor(account, articles);
  const team = account && teamItem(account);

  return (
    <header className="site print-hidden relative z-20 max-xl:sticky max-xl:top-0">
      <div className="cadre flex h-16 items-center gap-4 max-xl:-mx-(--bord) max-xl:bg-canvas/85 max-xl:px-(--bord) max-xl:backdrop-blur-md xl:h-24 xl:gap-11">
        <Brand />
        <nav aria-label="Navigation principale" className="max-xl:hidden">
          <ul className="flex flex-wrap items-center gap-x-6 2xl:gap-x-7">
            {items.map((item) => {
              const active = item.match(pathname);
              return (
                <li key={item.href}>
                  <Link
                    href={item.href}
                    aria-current={active ? "page" : undefined}
                    className={`inline-flex min-h-10 items-center whitespace-nowrap hover:text-ink-deep ${
                      active ? "text-accent-text" : "text-ink"
                    }`}
                  >
                    {item.label}
                    <Count value={item.count ?? 0} />
                  </Link>
                </li>
              );
            })}
          </ul>
        </nav>
        <div className="ml-auto flex items-center gap-2 sm:gap-3">
          {account ? (
            <>
              <Bell unread={account.unreadNotifications} />
              <div className="max-xl:hidden">
                <AccountMenu account={account} />
              </div>
            </>
          ) : (
            <>
              <Link
                href="/connexion"
                className="inline-flex min-h-10 items-center whitespace-nowrap text-ink hover:text-ink-deep"
              >
                Se connecter
              </Link>
              <Link href="/inscription" className={`${smallSecondaryButtonClass} whitespace-nowrap max-xl:hidden`}>
                Créer un compte
              </Link>
            </>
          )}
          <button
            ref={openButton}
            type="button"
            aria-expanded={open}
            onClick={() => setOpenedOn(pathname)}
            className="inline-flex min-h-10 items-center gap-2 font-semibold text-ink xl:hidden"
          >
            <Icon name="menu" size={22} />
            Menu
          </button>
        </div>
      </div>

      {open && (
        <div role="dialog" aria-modal="true" aria-label="Menu" className="fixed inset-0 z-40 overflow-y-auto bg-canvas xl:hidden">
          <div className="cadre px-5 pb-28 sm:px-10">
            <div className="flex h-16 items-center justify-between">
              <Brand />
              <button
                ref={closeButton}
                type="button"
                onClick={close}
                className="inline-flex min-h-10 items-center gap-2 font-semibold text-ink"
              >
                <Icon name="close" size={22} />
                Fermer
              </button>
            </div>
            <nav aria-label="Navigation principale" className="mt-4">
              <ul>
                {[{ href: "/", label: "Accueil", match: (path: string) => path === "/" }, ...items, ...(team ? [team] : [])].map(
                  (item: Item) => (
                    <li key={item.href}>
                      <Link
                        href={item.href}
                        aria-current={item.match(pathname) ? "page" : undefined}
                        className={`font-titre block py-1.5 text-[1.9rem] leading-tight ${item.match(pathname) ? "!text-accent-text" : ""}`}
                      >
                        {item.label}
                        <Count value={item.count ?? 0} />
                      </Link>
                    </li>
                  ),
                )}
              </ul>
            </nav>
            {account ? (
              <div className="mt-8">
                <p className="flex flex-wrap items-center gap-3">
                  <Link href="/exercices/nouveau" className={primaryButtonClass}>
                    Publier un exercice
                  </Link>
                </p>
                <ul className="mt-6 grid grid-cols-2 gap-x-6">
                  {[
                    [`/membres/${encodeURIComponent(account.username)}`, "Mon profil"],
                    ["/reglages", "Réglages"],
                    ["/questions", "Mes questions"],
                    ["/signalements", "Mes signalements"],
                    ["/decisions", "Mes décisions"],
                  ].map(([href, label]) => (
                    <li key={href}>
                      <Link href={href} className="inline-flex min-h-11 items-center text-ink">
                        {label}
                        {href === "/questions" && <Count value={account.pendingQuestions} />}
                      </Link>
                    </li>
                  ))}
                  <li>
                    <LogoutButton className="inline-flex min-h-11 items-center text-ink" />
                  </li>
                </ul>
              </div>
            ) : (
              <p className="mt-8 flex flex-wrap gap-3">
                <Link href="/inscription" className={primaryButtonClass}>
                  Créer un compte
                </Link>
                <Link href="/connexion" className={secondaryButtonClass}>
                  Se connecter
                </Link>
              </p>
            )}
            <LevelIndex levels={levels} className="mt-10" />
          </div>
        </div>
      )}
    </header>
  );
}

/** Tous les niveaux, par filière : dans le menu du téléphone. */
function LevelIndex({ levels, className = "" }: { levels: Level[]; className?: string }) {
  return (
    <dl className={`space-y-4 ${className}`}>
      {LEVEL_TRACKS.map(({ track, label }) => {
        const ofTrack = levels.filter((level) => level.track === track);
        if (ofTrack.length === 0) return null;
        return (
          <div key={track}>
            <dt className="font-semibold text-ink-deep">{label}</dt>
            <dd className="flex flex-wrap gap-x-5">
              {ofTrack.map((level) => (
                <Link key={level.code} href={levelPath(level.code)} title={level.name} className="lien inline-flex min-h-11 items-center">
                  {level.code}
                </Link>
              ))}
            </dd>
          </div>
        );
      })}
    </dl>
  );
}
