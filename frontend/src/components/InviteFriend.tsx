"use client";

import { useState } from "react";

import { SITE_URL } from "@/lib/site";

import { smallSecondaryButtonClass } from "./Form";
import { Icon } from "./Icon";

// La même adresse pour tous : elle dit d'où vient la visite, jamais qui a invité.
const URL = `${SITE_URL}/?utm_source=invitation`;
const TEXT = "XiMaths : des exercices de maths du supérieur, et ta copie relue par d'autres étudiants. C'est gratuit.";

/** Inviter quelqu'un de sa classe : la feuille de partage du téléphone, ou le lien à coller. */
export function InviteFriend() {
  const [copied, setCopied] = useState(false);

  async function invite() {
    if (typeof navigator.share === "function" && window.matchMedia("(pointer: coarse)").matches) {
      await navigator.share({ title: "XiMaths", text: TEXT, url: URL }).catch(() => {});
      return;
    }
    try {
      await navigator.clipboard.writeText(`${TEXT} ${URL}`);
      setCopied(true);
      window.setTimeout(() => setCopied(false), 2500);
    } catch {
      window.prompt("Copie cette invitation :", `${TEXT} ${URL}`);
    }
  }

  return (
    <section aria-labelledby="inviter" className="flex flex-wrap items-center justify-between gap-x-8 gap-y-4 border-t border-hairline pt-7">
      <div className="max-w-[46ch]">
        <h2 id="inviter" className="!text-xl">
          Invite quelqu&apos;un de ta classe
        </h2>
        <p className="mt-1.5 text-body">Plus vous êtes nombreux de ton niveau, plus vite les copies sont relues.</p>
      </div>
      <button type="button" onClick={invite} data-umami-event="invitation" className={smallSecondaryButtonClass}>
        {copied && <Icon name="check" size={16} className="coche" />}
        {copied ? "Invitation copiée" : "Inviter"}
      </button>
      <span className="sr-only" aria-live="polite">
        {copied ? "Invitation copiée, colle-la dans un message." : ""}
      </span>
    </section>
  );
}
