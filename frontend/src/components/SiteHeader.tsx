"use client";

import Link from "@/components/Link";
import { usePathname } from "next/navigation";
import { useCallback, useEffect, useLayoutEffect, useRef, useState } from "react";
import { createPortal } from "react-dom";

import { sansMouvement } from "@/lib/en-vue";
import { sePose, seTourne } from "@/lib/profondeur";
import { languageOf } from "@/lib/site";

import { smallSecondaryButtonClass } from "./Form";
import { Icon } from "./Icon";
import { Brand, SidebarContent } from "./SidebarNav";

const useAvantAffichage = typeof window === "undefined" ? useEffect : useLayoutEffect;

/** L'en-tête : sous 1024 px, le nom du site et la barre latérale dans un tiroir. Au-delà, la barre
 * latérale suffit, sauf sur l'accueil du visiteur, où les rubriques sont posées sur la figure. */
export function SiteHeader(props: React.ComponentProps<typeof SidebarContent>) {
  const { account, articles } = props;
  const pathname = usePathname();
  const landing = !account && pathname === "/";
  const english = languageOf(pathname) === "en";
  const [open, setOpen] = useState(false);
  const closeButton = useRef<HTMLButtonElement>(null);
  const openButton = useRef<HTMLButtonElement>(null);
  const drawer = useRef<HTMLDivElement>(null);
  const veil = useRef<HTMLDivElement>(null);

  // Le menu s'en va quand la page est revenue de face.
  const close = useCallback(async () => {
    if (veil.current && !sansMouvement()) await sePose(veil.current);
    setOpen(false);
  }, []);
  const giveUp = () => close().then(() => openButton.current?.focus());

  useAvantAffichage(() => {
    if (open && !sansMouvement()) return seTourne(veil.current!, drawer.current!);
  }, [open]);

  // Changer de page le referme : la page choisie revient de face.
  const shown = useRef(pathname);
  useAvantAffichage(() => {
    if (shown.current === pathname) return;
    shown.current = pathname;
    void close();
  }, [pathname, close]);

  useEffect(() => {
    if (!open) return;
    closeButton.current?.focus({ preventScroll: true });
    const onKey = (event: KeyboardEvent) => {
      if (event.key === "Escape") void close().then(() => openButton.current?.focus());
    };
    document.addEventListener("keydown", onKey);
    document.documentElement.style.overflow = "hidden";
    return () => {
      document.removeEventListener("keydown", onKey);
      document.documentElement.style.overflow = "";
    };
  }, [open, close]);

  return (
    <>
      <header
        className={`site print-hidden z-20 bg-canvas max-lg:sticky max-lg:top-0 ${
          landing ? "relative lg:bg-transparent" : "lg:hidden"
        }`}
      >
        <div className="cadre flex h-16 items-center gap-4 min-[75rem]:h-24 min-[75rem]:gap-11">
          <Brand />
          {landing && (
            <nav aria-label="Navigation principale" className="max-[75rem]:hidden">
              <ul className="flex items-center gap-x-6 2xl:gap-x-7">
                {[
                  ["/exercices", "Exercices"],
                  ["/defi", "Défi du jour"],
                  ["/rappels", "Cours"],
                  ["/demonstrations", "Démonstrations"],
                  // Seulement quand il y en a : sinon, l'entrée mènerait à une page vide.
                  ...(articles ? [["/articles", "Articles"]] : []),
                  ["/classements", "Classements"],
                ].map(([href, label]) => (
                  <li key={href}>
                    <Link href={href} className="inline-flex min-h-10 items-center whitespace-nowrap text-ink hover:text-ink-deep">
                      {label}
                    </Link>
                  </li>
                ))}
              </ul>
            </nav>
          )}
          <div className="ml-auto flex items-center gap-2 sm:gap-3">
            {account ? (
              <Link
                href="/notifications"
                aria-label={account.unreadNotifications > 0 ? `Notifications, ${account.unreadNotifications} non lues` : "Notifications"}
                className="relative inline-flex min-h-10 min-w-10 items-center justify-center text-ink hover:text-ink-deep"
              >
                <Icon name="bell" size={22} />
                {account.unreadNotifications > 0 && (
                  <span
                    aria-hidden="true"
                    className="absolute right-0 top-0.5 grid min-w-5 place-items-center rounded-full bg-accent px-1 text-2xs font-semibold leading-5 text-accent-ink"
                  >
                    {account.unreadNotifications > 99 ? "99+" : account.unreadNotifications}
                  </span>
                )}
              </Link>
            ) : (
              <>
                {landing && (
                  <Link
                    href="/recherche"
                    aria-label="Chercher sur le site"
                    className="grid size-11 place-items-center rounded-bouton text-ink hover:text-ink-deep max-sm:hidden"
                  >
                    <Icon name="search" size={20} />
                  </Link>
                )}
                {/* Sur le plus petit écran, « Se connecter » n'est que dans le menu. */}
                <Link
                  href="/connexion"
                  className="inline-flex min-h-10 items-center whitespace-nowrap text-ink hover:text-ink-deep max-[22.5rem]:hidden"
                >
                  {english ? "Sign in" : "Se connecter"}
                </Link>
                <Link href="/inscription" className={`${smallSecondaryButtonClass} whitespace-nowrap max-[75rem]:hidden`}>
                  Créer un compte
                </Link>
              </>
            )}
            <button
              ref={openButton}
              type="button"
              aria-expanded={open}
              onClick={() => {
                setOpen(true);
                // La carte du compte s'ouvre d'ici : prête avant qu'on la touche.
                if (account) void import("./CarteCompte");
              }}
              className={`inline-flex min-h-10 items-center gap-2 font-semibold text-ink ${landing ? "min-[75rem]:hidden" : ""}`}
            >
              <Icon name="menu" size={22} />
              Menu
            </button>
          </div>
        </div>
      </header>

      {/* Hors de la page : elle pivote, et lui reste derrière (voir .plateau dans globals.css). */}
      {open &&
        createPortal(
          <>
            <div
              ref={drawer}
              role="dialog"
              aria-modal="true"
              aria-label="Menu"
              className="tiroir fixed inset-y-0 left-0 z-40 w-[84%] max-w-80 bg-sidebar"
              // Un lien vers la page où l'on est déjà ne change pas de page : il referme aussi.
              onClick={(event) => {
                const link = (event.target as Element).closest("a");
                if (link?.pathname === pathname && !event.metaKey && !event.ctrlKey) void close();
              }}
            >
              <button
                ref={closeButton}
                type="button"
                aria-label={english ? "Close the menu" : "Fermer le menu"}
                onClick={giveUp}
                className="absolute right-2 top-4 z-10 grid size-11 place-items-center rounded-bouton text-body hover:bg-hover hover:text-ink-deep"
              >
                <Icon name="close" size={22} />
              </button>
              <SidebarContent {...props} />
            </div>
            <div ref={veil} aria-hidden="true" className="voile fixed inset-0 z-30 bg-black/60" onClick={giveUp} />
          </>,
          document.body,
        )}
    </>
  );
}
