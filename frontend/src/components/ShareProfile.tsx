"use client";

import { useState } from "react";

import { Icon } from "./Icon";

/** Partager son profil (groupe de classe, messagerie) : le menu de partage du téléphone,
 * sinon l'adresse copiée. Un carré avec son icône, à côté du bouton principal. */
export function ShareProfile({ username }: { username: string }) {
  const [copied, setCopied] = useState(false);

  async function share() {
    const url = new URL(`/membres/${encodeURIComponent(username)}`, window.location.origin).toString();
    try {
      if (navigator.share && window.matchMedia("(pointer: coarse)").matches) {
        await navigator.share({ title: `${username} sur XiMaths`, url });
        return;
      }
      await navigator.clipboard.writeText(url);
      setCopied(true);
      window.setTimeout(() => setCopied(false), 2500);
    } catch {
      // Partage annulé, ou presse-papiers refusé : rien à signaler.
    }
  }

  return (
    <>
      <button
        type="button"
        onClick={share}
        aria-label={copied ? "Lien copié" : "Partager mon profil"}
        title="Partager mon profil"
        className="inline-flex min-h-11 min-w-11 shrink-0 items-center justify-center gap-2 rounded-lg border border-hairline-strong px-3 text-sm font-semibold text-ink-deep hover:bg-hover"
      >
        {copied ? <Icon name="check" size={18} className="coche" /> : <Icon name="share" size={18} />}
        {copied && "Lien copié"}
      </button>
      <span className="sr-only" aria-live="polite">
        {copied ? "Lien de ton profil copié." : ""}
      </span>
    </>
  );
}
