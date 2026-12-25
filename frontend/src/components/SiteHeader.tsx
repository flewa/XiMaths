"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useRef, useState } from "react";

import { languageOf } from "@/lib/site";

import { smallSecondaryButtonClass } from "./Form";
import { Icon } from "./Icon";
import { Brand, SidebarContent } from "./SidebarNav";

/** L'en-tête : sous 1024 px, le nom du site et la barre latérale dans un tiroir. Au-delà, la barre
 * latérale suffit, sauf sur l'accueil du visiteur, où les rubriques sont posées sur la figure. */
export function SiteHeader(props: React.ComponentProps<typeof SidebarContent>) {
  const { account, articles } = props;
  const pathname = usePathname();
  const landing = !account && pathname === "/";
  const english = languageOf(pathname) === "en";
  // Le tiroir reste ouvert sur la page où on l'a ouvert : changer de page le referme.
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
                    className="grid size-11 place-items-center rounded-md text-ink hover:text-ink-deep max-sm:hidden"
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
              onClick={() => setOpenedOn(pathname)}
              className={`inline-flex min-h-10 items-center gap-2 font-semibold text-ink ${landing ? "min-[75rem]:hidden" : ""}`}
            >
              <Icon name="menu" size={22} />
              Menu
            </button>
          </div>
        </div>
      </header>

      {open && (
        <>
          <div aria-hidden="true" className="fixed inset-0 z-30 bg-black/60" onClick={close} />
          <div
            role="dialog"
            aria-modal="true"
            aria-label="Menu"
            className="fixed inset-y-0 left-0 z-40 w-[84%] max-w-80 bg-sidebar"
          >
            <button
              ref={closeButton}
              type="button"
              aria-label={english ? "Close the menu" : "Fermer le menu"}
              onClick={close}
              className="absolute right-2 top-4 z-10 grid size-11 place-items-center rounded-md text-body hover:bg-hover hover:text-ink-deep"
            >
              <Icon name="close" size={22} />
            </button>
            <SidebarContent {...props} />
          </div>
        </>
      )}
    </>
  );
}
