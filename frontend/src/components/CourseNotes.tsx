"use client";

import { useRouter } from "next/navigation";
import { useState } from "react";

import { apiPost } from "@/lib/client-api";

import { FormMessage, primaryButtonClass, secondaryButtonClass } from "./Form";

// Une fiche, une démonstration (féminin), un article (masculin).
const WORDS = {
  fiche: { the: "la fiche", this: "cette fiche", published: "Publiée", it: "la" },
  démonstration: { the: "la démonstration", this: "cette démonstration", published: "Publiée", it: "la" },
  article: { the: "l'article", this: "cet article", published: "Publié", it: "le" },
};

/** Relecture d'une fiche (d'une démonstration, d'un article) par l'équipe : la publier une
 * fois relue, ou la retirer. */
export function CourseNoteReview({
  slug,
  published,
  noun = "fiche",
}: {
  slug: string;
  published: boolean;
  noun?: keyof typeof WORDS;
}) {
  const words = WORDS[noun];
  const router = useRouter();
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);

  async function toggle() {
    setBusy(true);
    setError(null);
    const result = await apiPost(`/course-notes/${encodeURIComponent(slug)}/${published ? "unpublish" : "publish"}`);
    setBusy(false);
    if (!result.ok) setError(result.error);
    else router.refresh();
  }

  return (
    <section
      aria-label={`Relecture de ${words.the}`}
      className="print-hidden mt-6 space-y-3 rounded-xl border border-hairline bg-surface-soft p-4 text-sm"
    >
      <p className="text-body">
        {published ? (
          <>
            <strong className="font-medium text-ink">{words.published}</strong> : visible de tous, et{" "}
            {words.published === "Publié" ? "proposé" : "proposée"} sur la page de sa notion.
          </>
        ) : (
          <>
            <strong className="font-medium text-ink">Brouillon</strong> : visible de l&apos;équipe seulement. Relis-
            {words.it} en entier, formules et hypothèses comprises, avant de {words.it} publier.
          </>
        )}
      </p>
      <button
        type="button"
        onClick={toggle}
        disabled={busy}
        className={published ? secondaryButtonClass : primaryButtonClass}
      >
        {published ? "Repasser en brouillon" : `Publier ${words.this}`}
      </button>
      <FormMessage error={error} />
    </section>
  );
}
