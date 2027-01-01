"use client";

import Link from "@/components/Link";
import { usePathname, useRouter } from "next/navigation";
import { useEffect, useState } from "react";

import { type Accord, chargerPixel, noterAccord, noterInscription, pageMesurable } from "@/lib/annonces";
import { languageOf } from "@/lib/site";

import { smallSecondaryButtonClass } from "./Form";

const TEXTES = {
  fr: {
    titre: "Mesure de nos annonces",
    question:
      "Acceptes-tu qu'un partenaire publicitaire utilise des cookies pour mesurer l'efficacité de nos annonces ? Le site marche pareil si tu refuses.",
    details: "En savoir plus",
    non: "Refuser",
    oui: "Accepter",
  },
  en: {
    titre: "Measuring our ads",
    question:
      "May an advertising partner use cookies to measure how well our ads work? The site works the same if you decline.",
    details: "Learn more (in French)",
    non: "Decline",
    oui: "Accept",
  },
};

/** Le pixel d'OpenAI, et la question qui le précède. `accord` vient du cookie, lu par le serveur :
 * la page arrive sans bandeau chez qui a déjà répondu. */
export function Annonces({ pixelId, accord }: { pixelId: string; accord: Accord | null }) {
  const pathname = usePathname();
  const router = useRouter();
  const [repondu, setRepondu] = useState(false);
  const mesurable = pageMesurable(pathname);

  useEffect(() => {
    if (accord !== "oui" || !mesurable) return;
    chargerPixel(pixelId);
    // Au retour de Google, le serveur dit dans l'adresse que le compte vient d'être créé. Compté une
    // fois : l'adresse perd ensuite cette mention.
    const adresse = new URL(window.location.href);
    if (pathname !== "/bienvenue" || !adresse.searchParams.has("nouveau")) return;
    noterInscription();
    adresse.searchParams.delete("nouveau");
    window.history.replaceState(window.history.state, "", adresse);
  }, [accord, mesurable, pathname, pixelId]);

  if (accord || repondu || !mesurable) return null;

  const langue = languageOf(pathname);
  const textes = TEXTES[langue];
  function repondre(reponse: Accord) {
    noterAccord(reponse, pixelId);
    setRepondu(true);
    router.refresh();
  }
  return (
    <section
      aria-label={textes.titre}
      className={`print-hidden fixed inset-x-4 z-10 mx-auto max-w-xl rounded-xl border border-hairline-strong bg-surface-card p-4 text-sm text-body shadow-2xl lg:bottom-5 ${
        // Au-dessus des onglets du bas, là où il y en a.
        langue === "en" ? "bottom-4" : "bottom-[calc(4.5rem+env(safe-area-inset-bottom))] in-[body:has(.landing)]:bottom-4"
      }`}
    >
      <p>
        {textes.question}{" "}
        <Link href="/confidentialite#annonces" className="underline underline-offset-4">
          {textes.details}
        </Link>
      </p>
      {/* Refuser doit être aussi simple qu'accepter : deux boutons pareils, côte à côte. */}
      <div className="mt-3 grid grid-cols-2 gap-3">
        <button type="button" onClick={() => repondre("non")} className={smallSecondaryButtonClass}>
          {textes.non}
        </button>
        <button type="button" onClick={() => repondre("oui")} className={smallSecondaryButtonClass}>
          {textes.oui}
        </button>
      </div>
    </section>
  );
}

/** Revenir sur sa réponse, sur la page Confidentialité. */
export function ChoixAnnonces({ pixelId, accord }: { pixelId: string; accord: Accord | null }) {
  const router = useRouter();
  const mesure = accord === "oui";
  return (
    <p className="flex flex-wrap items-center gap-x-3 gap-y-1">
      <span role="status">
        {mesure ? "Tu as accepté cette mesure sur cet appareil." : "Cette mesure est coupée sur cet appareil."}
      </span>
      <button
        type="button"
        onClick={() => {
          noterAccord(mesure ? "non" : "oui", pixelId);
          router.refresh();
        }}
        className="underline underline-offset-4"
      >
        {mesure ? "La couper" : "L'accepter"}
      </button>
    </p>
  );
}
