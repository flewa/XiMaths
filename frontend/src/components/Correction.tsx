"use client";

import { useRouter } from "next/navigation";
import { useEffect, useRef, useState, useTransition } from "react";

import type { Correction, SolutionStatus } from "@/lib/api";
import { apiPost } from "@/lib/client-api";

import { FormMessage, primaryButtonClass, secondaryButtonClass } from "./Form";

/** Ce que le membre perd en ouvrant le corrigé, selon la copie qu'il a déjà envoyée. */
function consequence(copy: SolutionStatus | null) {
  if (copy === "validated") return "Ta copie validée garde ses points. Tu ne pourras plus en envoyer d'autre sur cet exercice.";
  if (copy === "needs_work") return "Ta copie est à reprendre : une fois le corrigé ouvert, tu ne pourras plus la renvoyer, ni gagner de points sur cet exercice.";
  return "Une fois le corrigé ouvert, tu ne pourras plus envoyer de copie sur cet exercice, ni y gagner de points.";
}

/** Le corrigé encore fermé, pour un membre. Il s'ouvre en deux temps, parce que c'est définitif :
 * le serveur le retient et ferme l'envoi (backend/content/correction.py), puis la page se
 * recharge avec le texte. */
export function OpenCorrection({ exerciseId, copy }: { exerciseId: number; copy: SolutionStatus | null }) {
  const router = useRouter();
  const [asking, setAsking] = useState(false);
  const [sending, setSending] = useState(false);
  const [refreshing, startRefresh] = useTransition();
  const [error, setError] = useState<string | null>(null);
  const question = useRef<HTMLDivElement>(null);
  const pending = sending || refreshing;

  useEffect(() => {
    if (asking) question.current?.focus();
  }, [asking]);

  async function open() {
    setSending(true);
    setError(null);
    const result = await apiPost<Correction>(`/exercises/${exerciseId}/correction/open`);
    setSending(false);
    if (result.ok) startRefresh(() => router.refresh());
    else setError(result.error);
  }

  if (!asking) {
    return (
      <div className="space-y-4">
        <p className="max-w-[62ch] text-body">Cherche d&apos;abord : tu apprendras plus de tes essais que de sa lecture.</p>
        <button type="button" onClick={() => setAsking(true)} className={secondaryButtonClass}>
          Lire le corrigé
        </button>
      </div>
    );
  }
  return (
    <div ref={question} tabIndex={-1} role="group" aria-label="Ouvrir le corrigé ?" className="panneau space-y-5 outline-none">
      <p className="max-w-[56ch] text-ink">
        <strong className="font-semibold text-ink-deep">C&apos;est définitif.</strong> {consequence(copy)}
      </p>
      <div className="flex flex-wrap gap-3">
        <button type="button" onClick={open} disabled={pending} className={primaryButtonClass}>
          {pending ? "Ouverture…" : "Ouvrir le corrigé"}
        </button>
        <button type="button" onClick={() => setAsking(false)} disabled={pending} className={secondaryButtonClass}>
          Continuer à chercher
        </button>
      </div>
      <FormMessage error={error} />
    </div>
  );
}
