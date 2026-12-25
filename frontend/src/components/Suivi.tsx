"use client";

import { usePathname, useRouter, useSearchParams } from "next/navigation";
import { Suspense, useEffect, useState, useSyncExternalStore } from "react";

import { languageOf } from "@/lib/site";

/** Ce que le navigateur ne dit pas de lui-même pendant qu'on passe d'une page à l'autre : la page
 * demandée arrive, la connexion est coupée, la langue a changé. Une fois, dans la mise en page. */
export function Suivi() {
  const pathname = usePathname();
  const router = useRouter();
  const language = languageOf(pathname);

  // D'une page française à une page anglaise, la balise <html> reste : on y met la bonne langue.
  useEffect(() => {
    document.documentElement.lang = language;
  }, [language]);

  // Le retour en arrière montre la page telle qu'on l'a quittée ; on la remet à jour aussitôt.
  useEffect(() => {
    const onShow = (event: PageTransitionEvent) => {
      if (event.persisted) router.refresh();
    };
    window.addEventListener("pageshow", onShow);
    return () => window.removeEventListener("pageshow", onShow);
  }, [router]);

  return (
    <>
      <Suspense>
        <Attente english={language === "en"} />
      </Suspense>
      <HorsConnexion english={language === "en"} />
    </>
  );
}

// En dessous, la page arrive avant que l'attente ne se remarque.
const PATIENCE_MS = 120;
// Au-delà, la navigation a échoué ou le navigateur s'en charge : le trait ne reste pas affiché.
const GIVE_UP_MS = 15_000;

/** Un trait fin en haut de l'écran, entre le clic sur un lien et l'arrivée de la page. */
function Attente({ english }: { english: boolean }) {
  const pathname = usePathname();
  const search = useSearchParams().toString();
  const here = `${pathname}?${search}`;
  // La page d'où l'on part : dès que l'adresse change, on est arrivé.
  const [leaving, setLeaving] = useState<string | null>(null);

  useEffect(() => {
    let timer = 0;
    function onClick(event: MouseEvent) {
      if (event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      const link = (event.target as Element).closest?.("a");
      if (!link?.href || (link.target && link.target !== "_self") || link.hasAttribute("download")) return;
      const url = new URL(link.href);
      const samePage = url.pathname === location.pathname && url.search === location.search;
      // Un fichier (un PDF) s'ouvre à part : la page ne change pas.
      if (url.origin !== location.origin || samePage || /\.\w+$/.test(url.pathname)) return;
      window.clearTimeout(timer);
      timer = window.setTimeout(() => {
        setLeaving(here);
        timer = window.setTimeout(() => setLeaving(null), GIVE_UP_MS);
      }, PATIENCE_MS);
    }
    document.addEventListener("click", onClick);
    return () => {
      window.clearTimeout(timer);
      document.removeEventListener("click", onClick);
    };
  }, [here]);

  const waiting = leaving === here;
  return (
    <div role="status" className="print-hidden">
      {waiting && (
        <>
          <span className="sr-only">{english ? "Loading the page" : "Chargement de la page"}</span>
          <span aria-hidden="true" className="attente" />
        </>
      )}
    </div>
  );
}

function subscribe(listener: () => void) {
  window.addEventListener("online", listener);
  window.addEventListener("offline", listener);
  return () => {
    window.removeEventListener("online", listener);
    window.removeEventListener("offline", listener);
  };
}

function HorsConnexion({ english }: { english: boolean }) {
  const online = useSyncExternalStore(subscribe, () => navigator.onLine, () => true);
  return (
    <div role="status" className="print-hidden">
      {!online && (
        <p className="fixed inset-x-0 bottom-[calc(3.75rem+env(safe-area-inset-bottom))] z-30 mx-auto w-fit max-w-[calc(100vw-2rem)] rounded-lg border border-hairline-strong bg-surface-card px-4 py-2.5 text-ink-deep lg:bottom-5">
          {english
            ? "You are offline. This page still works; the others will open once you are back online."
            : "Tu es hors connexion. Cette page reste lisible ; les autres s'ouvriront quand le réseau reviendra."}
        </p>
      )}
    </div>
  );
}
