"use client";

import Link from "@/components/Link";
import { usePathname } from "next/navigation";

import { profilePath } from "@/lib/labels";
import { languageOf } from "@/lib/site";

import { Icon, type IconName } from "./Icon";

/** `short` : le mot affiché sous l'icône ; `label` : le nom complet, pour les lecteurs d'écran. */
type Item = { href: string; icon: IconName; label: string; short: string; match: (path: string) => boolean };

const FEED: Item = { href: "/", icon: "home", label: "Accueil", short: "Accueil", match: (path) => path === "/" };
const BROWSE: Item = {
  href: "/exercices",
  icon: "browse",
  label: "Exercices",
  short: "Exercices",
  match: (path) => path.startsWith("/exercices") && path !== "/exercices/nouveau",
};
const CHALLENGE: Item = { href: "/defi", icon: "timer", label: "Défi du jour", short: "Défi", match: (path) => path.startsWith("/defi") };
const RANKINGS: Item = {
  href: "/classements",
  icon: "trophy",
  label: "Classements",
  short: "Classements",
  match: (path) => path.startsWith("/classements"),
};

// Au centre, ce qu'on vient faire : résoudre. Publier reste dans le menu et sur « Exercices ».
const signedIn = (username: string): Item[] => {
  const profile = profilePath(username);
  return [
    FEED,
    BROWSE,
    CHALLENGE,
    RANKINGS,
    {
      href: profile,
      icon: "user",
      label: "Mon profil",
      short: "Profil",
      match: (path) => path === profile || ["/reglages", "/notifications"].some((prefix) => path.startsWith(prefix)),
    },
  ];
};

// La connexion et l'inscription restent dans la barre du haut et l'accueil.
const VISITOR: Item[] = [FEED, BROWSE, CHALLENGE, RANKINGS];

// Pendant une session chronométrée, la barre ne doit pas inviter à quitter la page.
const HIDDEN_ON = [/\/chrono$/, /^\/entrainement\//];

/** Barre d'onglets en bas d'écran, sous 1024 px : à portée du pouce. */
export function BottomNav({ username }: { username: string | null }) {
  const pathname = usePathname();
  if (HIDDEN_ON.some((pattern) => pattern.test(pathname))) return null;
  // L'accueil du visiteur tient en une action : pas d'onglets.
  if (!username && pathname === "/") return null;
  // Les pages anglaises ont leur menu, en anglais.
  if (languageOf(pathname) === "en") return null;
  const items = username ? signedIn(username) : VISITOR;
  return (
    <nav
      aria-label="Navigation du bas"
      className="onglets-bas print-hidden fixed inset-x-0 bottom-0 z-20 border-t border-hairline bg-canvas pb-[env(safe-area-inset-bottom)] lg:hidden"
    >
      <ul className="flex justify-between px-1.5">
        {items.map((item) => {
          const active = item.match(pathname);
          return (
            <li key={item.href} className="flex-1 basis-auto">
              <Link
                href={item.href}
                aria-label={item.label === item.short ? undefined : item.label}
                aria-current={active ? "page" : undefined}
                className={`flex min-h-15 flex-col items-center justify-center gap-1 px-1 text-2xs leading-none ${
                  active ? "font-semibold text-ink-deep" : "font-medium text-body"
                }`}
              >
                <Icon name={item.icon} size={22} />
                <span aria-hidden={item.label === item.short ? undefined : true}>{item.short}</span>
              </Link>
            </li>
          );
        })}
      </ul>
    </nav>
  );
}
