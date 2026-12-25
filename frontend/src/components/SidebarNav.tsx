"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useId, useRef, useState } from "react";

import type { Avatar as AvatarData, Level, Topic } from "@/lib/api";
import { LEVEL_TRACKS } from "@/lib/labels";
import { chapterPath, levelPath } from "@/lib/seo-pages";
import { languageOf } from "@/lib/site";

import { LogoutButton } from "./AccountControls";
import { Avatar } from "./Avatar";
import { Icon, type IconName } from "./Icon";
import { PopMenu } from "./PopMenu";
import { SearchBox } from "./SearchBox";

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
  icon: IconName;
  label: string;
  match: (path: string) => boolean;
  count?: number;
  hot?: boolean;
};

function itemsFor(account: NavAccount | null, articles: boolean): Item[] {
  const items: Item[] = [
    {
      href: "/",
      icon: "home",
      label: "Accueil",
      match: (path) => path === "/",
    },
    {
      href: "/exercices",
      icon: "browse",
      label: "Exercices",
      match: (path) =>
        path.startsWith("/exercices") && path !== "/exercices/nouveau",
    },
    {
      href: "/defi",
      icon: "timer",
      label: "Défi du jour",
      match: (path) => path.startsWith("/defi"),
    },
    // Les fiches publiées ; l'équipe y voit aussi celles en relecture.
    {
      href: "/rappels",
      icon: "book",
      label: "Cours",
      match: (path) => path.startsWith("/rappels"),
    },
    {
      href: "/demonstrations",
      icon: "proof",
      label: "Démonstrations",
      match: (path) => path.startsWith("/demonstrations"),
    },
    // Seulement quand il y en a : sinon, l'entrée mènerait à une page vide.
    ...(articles
      ? [
          {
            href: "/articles",
            icon: "article" as IconName,
            label: "Articles",
            match: (path: string) => path.startsWith("/articles"),
          },
        ]
      : []),
  ];
  if (account) {
    items.push(
      ...(account.reviewer || account.pendingReviews > 0
        ? [
            {
              href: "/relectures",
              icon: "review" as IconName,
              label: "Relectures",
              match: (path: string) => path.startsWith("/relectures") || path.startsWith("/evaluations"),
              count: account.pendingReviews,
              hot: true,
            },
          ]
        : []),
      // Un seul espace pour l'équipe : l'administrateur y trouve aussi la modération.
      ...(account.team
        ? [
            {
              href: account.staff ? "/administration" : "/moderation",
              icon: (account.staff ? "grid" : "shield") as IconName,
              label: account.staff ? "Gestion du site" : "Modération",
              match: (path: string) => path.startsWith("/moderation") || path.startsWith("/administration"),
              count: account.moderationPending,
              hot: true,
            },
          ]
        : []),
      {
        href: "/notifications",
        icon: "bell",
        label: "Notifications",
        match: (path) => path.startsWith("/notifications"),
        count: account.unreadNotifications,
      },
    );
  }
  items.push({
    href: "/classements",
    icon: "trophy",
    label: "Classements",
    match: (path) => path.startsWith("/classements"),
  });
  if (account) {
    items.push({
      href: "/progression",
      icon: "chart",
      label: "Progression",
      match: (path) => path.startsWith("/progression"),
    });
  }
  return items;
}

const row = "flex min-h-9 bas:min-h-8 items-center gap-3 rounded-md px-2.5";

/** Nom court d'un niveau dans le menu : « Licence 1 », « MPSI », « BCPST », « ECG ». L'année
 * est donnée par l'intertitre de la filière, l'étiquette de code ferait doublon. */
function shortName(level: Level) {
  return level.name.replace(/^Prépa /, "").replace(/ (\d(?:re|e) année)$/, "");
}

const idle = "text-body hover:bg-hover hover:text-ink-deep";
const selected = "bg-selected text-ink-deep";

const YEAR_LABELS: Record<number, string> = { 1: "1re année", 2: "2e année" };
const MENU_KEY = "ximaths.menu";

/** Groupes du menu ouverts à la main : gardés dans ce navigateur. */
function storedGroups(): Record<string, boolean> {
  try {
    const value = JSON.parse(window.localStorage.getItem(MENU_KEY) ?? "{}");
    return value && typeof value === "object" ? value : {};
  } catch {
    return {};
  }
}

function storeGroup(key: string, open: boolean) {
  try {
    window.localStorage.setItem(MENU_KEY, JSON.stringify({ ...storedGroups(), [key]: open }));
  } catch {
    // Stockage refusé (navigation privée) : le menu oublie, sans gêne.
  }
}

/** Groupe repliable du menu. Fermé par défaut, sauf s'il contient la page affichée ; ensuite,
 * ce que le membre a ouvert ou fermé, retenu d'une visite à l'autre. */
function MenuGroup({ id, label, current, children }: { id: string; label: string; current: boolean; children: React.ReactNode }) {
  const [open, setOpen] = useState(current);
  useEffect(() => {
    const stored = storedGroups()[id];
    // eslint-disable-next-line react-hooks/set-state-in-effect
    if (!current && stored !== undefined) setOpen(stored);
  }, [id, current]);
  return (
    <details
      open={open || current}
      onToggle={(event) => {
        const next = event.currentTarget.open;
        if (next !== (open || current)) {
          setOpen(next);
          storeGroup(id, next);
        }
      }}
      className="plain group"
    >
      <summary className={`${row} ${idle}`}>
        {/* Le chevron suit son propre groupe : avec « group-open », un groupe imbriqué fermé
            prenait l'état ouvert de son parent. */}
        <Icon name="chevron" size={18} className="p-0.5 -rotate-90 text-mute transition-transform [details[open]>summary>&]:rotate-0" />
        {label}
      </summary>
      {children}
    </details>
  );
}

function MenuLink({ href, label, active }: { href: string; label: string; active: boolean }) {
  return (
    <li>
      <Link
        href={href}
        aria-current={active ? "page" : undefined}
        className={`${row} pl-8 ${active ? selected : idle}`}
      >
        <span className="truncate">{label}</span>
      </Link>
    </li>
  );
}

/** Les niveaux d'une filière. En prépa, rangés sous « 1re année » et « 2e année ». */
function LevelGroup({ track, label, levels, pathname }: { track: string; label: string; levels: Level[]; pathname: string }) {
  if (levels.length === 0) return null;
  const current = levels.some((level) => pathname === levelPath(level.code));
  const years = track === "universite" ? [null] : [...new Set(levels.map((level) => level.year))];
  return (
    <MenuGroup id={track} label={label} current={current}>
      {years.map((year) => (
        <div key={year ?? "tous"}>
          {year !== null && years.length > 1 && (
            <p className="pb-0.5 pl-8 pt-2 text-xs text-mute">
              {YEAR_LABELS[year] ?? `${year}e année`}
            </p>
          )}
          <ul>
            {levels
              .filter((level) => year === null || level.year === year)
              .map((level) => (
                <MenuLink key={level.code} href={levelPath(level.code)} label={shortName(level)} active={pathname === levelPath(level.code)} />
              ))}
          </ul>
        </div>
      ))}
    </MenuGroup>
  );
}

/** Compte, en bas de la barre : un menu qui s'ouvre vers le haut. Un point corail signale
 * une question de compréhension en attente : elle a un délai. */
function AccountFooter({ account }: { account: NavAccount }) {
  const pathname = usePathname();
  const link = "flex min-h-9 items-center rounded-md px-3 text-body hover:bg-hover hover:text-ink-deep";
  const waiting = account.pendingQuestions;
  return (
    <PopMenu key={pathname} className="plain relative">
      <summary className={`${row} min-h-11 text-ink-deep hover:bg-hover`}>
        <span className="relative">
          <Avatar avatar={account.avatar} size={30} />
          {waiting > 0 && (
            <span className="absolute -right-1 -top-1 size-2.5 rounded-full bg-accent ring-2 ring-sidebar">
              <span className="sr-only">{waiting > 1 ? `, ${waiting} questions t'attendent` : ", une question t'attend"}</span>
            </span>
          )}
        </span>
        <span className="truncate">{account.username}</span>
        <Icon name="gear" size={18} className="ml-auto text-mute" />
      </summary>
      <div className="absolute inset-x-0 bottom-full z-10 mb-2 rounded-xl border border-hairline-strong bg-surface-card p-1.5">
        <Link href="/progression" className="block rounded-md px-3 py-2 hover:bg-hover">
          <span className="block tabular-nums text-ink-deep">{account.points} points</span>
          <span className="block text-sm text-mute">Niveau {account.level}, ma progression</span>
        </Link>
        <div className="mt-1 border-t border-hairline pt-1">
          <Link href={`/membres/${encodeURIComponent(account.username)}`} className={link}>
            Mon profil
          </Link>
          <Link href="/reglages" className={link}>
            Réglages
          </Link>
        </div>
        <div className="mt-1 border-t border-hairline pt-1">
          <p className="px-3 pb-0.5 pt-1.5 text-sm text-mute">Modération</p>
          <Link href="/signalements" className={link}>
            Mes signalements
          </Link>
          <Link href="/questions" className={link}>
            Mes questions
            {waiting > 0 && (
              <span className="ml-auto rounded-full bg-accent px-1.5 text-xs font-semibold leading-5 text-accent-ink">
                {waiting}
              </span>
            )}
          </Link>
          <Link href="/decisions" className={link}>
            Mes décisions
          </Link>
        </div>
        <div className="mt-1 border-t border-hairline pt-1">
          <LogoutButton className={`${link} w-full text-left`} />
        </div>
      </div>
    </PopMenu>
  );
}

// Le geste de la main qui écrit ξ : une boucle en haut, une au milieu, la queue.
const XI =
  "M30 2C29 7 28.5 12 30 16.5L45 16.5L31 16.5C20 19 14 28 14.5 35C15 40 18 43 22 44L39 44L22 44C12 50 5 58 5.5 65C6 71 11 73.5 16 75L32 81C37 84 36 92 28 93.5C24 94 19 92 14 90";

export function Brand({ className = "" }: { className?: string }) {
  const id = useId();
  return (
    <Link href="/" className={`marque font-titre inline-flex items-baseline gap-2 text-2xl leading-none ${className}`}>
      <span aria-hidden="true" className="font-math relative text-[1.12em] italic leading-none text-accent">
        <span className="xi">ξ</span>
        {/* Au survol, la lettre s'écrit : ce geste découvre une seconde lettre, posée sur la première. */}
        <svg viewBox="0 0 100 100" className="xi-trace">
          <mask id={id} maskUnits="userSpaceOnUse" x="-10" y="-10" width="120" height="120">
            <path d={XI} pathLength={1} fill="none" stroke="#fff" strokeWidth={13} />
          </mask>
          <text x="0" y="75" fontSize="100" mask={`url(#${id})`}>
            ξ
          </text>
        </svg>
      </span>
      XiMaths
    </Link>
  );
}

// Pages dont le visiteur a déjà le geste principal sous les yeux : envoyer sa copie, relever le
// défi, entrer son mot de passe.
const HAS_OWN_ACTION = /^\/(exercices\/\d+|defi|connexion|inscription|mot-de-passe)/;

/** Le menu des pages anglaises : les textes traduits, puis la porte vers le site en français. */
function EnglishContent() {
  return (
    <div className="thin-scroll flex h-full flex-col overflow-y-auto px-3 pt-6 text-sm bas:pt-4">
      <Brand className="self-start px-2.5" />
      <nav aria-label="Main navigation" className="mt-6">
        <ul>
          {(
            [
              ["/en#sheets", "book", "Formula sheets"],
              ["/en#proofs", "proof", "Proofs"],
              ["/en#articles", "article", "Articles"],
            ] as const
          ).map(([href, icon, label]) => (
            <li key={href}>
              <Link href={href} className={`${row} ${idle}`}>
                <Icon name={icon} size={18} className="text-mute" />
                {label}
              </Link>
            </li>
          ))}
        </ul>
        <div className="mt-4 border-t border-hairline pt-3">
          <p className="px-2.5 pb-1 text-sm text-mute">In French</p>
          <ul>
            {(
              [
                ["/", "home", "Accueil"],
                ["/exercices", "browse", "Exercices"],
              ] as const
            ).map(([href, icon, label]) => (
              <li key={href}>
                <Link href={href} lang="fr" hrefLang="fr" className={`${row} ${idle}`}>
                  <Icon name={icon} size={18} className="text-mute" />
                  {label}
                </Link>
              </li>
            ))}
          </ul>
        </div>
      </nav>
    </div>
  );
}

/** Contenu de la barre latérale, sur ordinateur comme dans le tiroir du téléphone. */
export function SidebarContent({
  account,
  levels,
  topics,
  articles = false,
}: {
  account: NavAccount | null;
  levels: Level[];
  topics: Topic[];
  /** Des articles sont visibles : le menu les propose. */
  articles?: boolean;
}) {
  const pathname = usePathname();
  const searchId = useId();
  // La page où l'on est, plus bas que le bord du menu : on la fait venir.
  const menu = useRef<HTMLDivElement>(null);
  useEffect(() => {
    const box = menu.current;
    const current = box?.querySelector<HTMLElement>("[aria-current='page']");
    if (!box || !current) return;
    const below = current.getBoundingClientRect().bottom - box.getBoundingClientRect().bottom;
    if (below > 0) box.scrollTop += below + 48;
  }, [pathname]);
  if (languageOf(pathname) === "en") return <EnglishContent />;
  return (
    <div className="flex h-full flex-col text-sm">
      <div ref={menu} className="thin-scroll flex min-h-0 flex-1 flex-col overflow-y-auto px-3 pb-3 pt-6 bas:pt-4">
        <Brand className="self-start px-2.5" />
        <SearchBox id={searchId} placeholder="Chercher" className="mt-5 h-10 shrink-0 bas:mt-3.5 bas:h-9 [&_input]:!text-sm" />
        {/* Un seul bouton plein à l'écran, le geste principal de la page : ici seulement pour un
          visiteur, là où la page n'a pas déjà le sien. */}
        <Link
          href={account ? "/exercices/nouveau" : "/inscription"}
          className={`mb-5 mt-3 flex min-h-11 items-center justify-center bas:mb-3 bas:mt-2 bas:min-h-9 gap-2 rounded-lg font-semibold ${
            account || HAS_OWN_ACTION.test(pathname)
              ? "border border-hairline-strong text-ink-deep hover:bg-hover"
              : "bg-action text-action-ink hover:bg-action-hover"
          }`}
        >
          {account ? "Publier un exercice" : "Créer un compte"}
        </Link>

        <nav aria-label="Navigation principale">
          <ul>
            {itemsFor(account, articles).map((item) => {
              const active = item.match(pathname);
              return (
                <li key={item.href}>
                  <Link
                    href={item.href}
                    aria-current={active ? "page" : undefined}
                    className={`${row} ${active ? selected : idle}`}
                  >
                    <Icon name={item.icon} size={18} className={active ? "text-ink-deep" : "text-mute"} />
                    {item.label}
                    {item.count ? (
                      <span
                        className={`ml-auto text-sm font-semibold tabular-nums ${item.hot ? "text-accent-text" : "text-mute"}`}
                      >
                        {item.count}
                      </span>
                    ) : null}
                  </Link>
                </li>
              );
            })}
          </ul>

          {/* Niveaux et chapitres repliés sous une seule entrée : « Exercices » mène déjà au
              catalogue, et cinq lignes de plus allongeaient le menu de chaque page. */}
          <div className="mt-4 border-t border-hairline pt-3 bas:mt-2 bas:pt-2">
            <MenuGroup
              id="niveaux"
              label="Niveaux et chapitres"
              current={pathname.startsWith("/niveaux") || pathname.startsWith("/chapitres")}
            >
              <div className="pl-3">
                {LEVEL_TRACKS.map(({ track, label }) => (
                  <LevelGroup key={track} track={track} label={label} levels={levels.filter((level) => level.track === track)} pathname={pathname} />
                ))}
                {topics.length > 0 && (
                  <MenuGroup id="chapitres" label="Chapitres" current={pathname.startsWith("/chapitres")}>
                    <ul>
                      <MenuLink href="/chapitres" label="Tous les chapitres" active={pathname === "/chapitres"} />
                      {topics.map((topic) => (
                        <MenuLink key={topic.slug} href={chapterPath(topic.slug)} label={topic.name} active={pathname === chapterPath(topic.slug)} />
                      ))}
                    </ul>
                  </MenuGroup>
                )}
              </div>
            </MenuGroup>
          </div>
        </nav>
      </div>

      {/* Le compte reste visible en bas, sous le menu qui défile. */}
      <div className="mx-3 border-t border-hairline py-3 bas:py-1.5">
        {account ? (
          <AccountFooter account={account} />
        ) : (
          <Link
            href="/connexion"
            className={`${row} ${idle}`}
          >
            <Icon name="user" size={18} className="text-mute" />
            Se connecter
          </Link>
        )}
      </div>
    </div>
  );
}

/** La barre latérale, à partir de 1024 px. L'accueil du visiteur n'en a pas : il occupe tout
 * l'écran, sous son propre en-tête (SiteHeader). */
export function Sidebar(props: React.ComponentProps<typeof SidebarContent>) {
  const pathname = usePathname();
  if (!props.account && pathname === "/") return null;
  return (
    <aside
      aria-label={languageOf(pathname) === "en" ? "Sidebar" : "Barre latérale"}
      className="barre print-hidden sticky top-0 z-10 h-dvh bg-sidebar max-lg:hidden"
    >
      <SidebarContent {...props} />
    </aside>
  );
}
