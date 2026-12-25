"use client";

import { useState, type ReactNode, type ToggleEvent } from "react";

import { apiPost } from "@/lib/client-api";

import { secondaryButtonClass } from "./Form";

/** Le corrigé d'un exercice, fermé tant qu'on ne le demande pas. Un membre sait avant d'ouvrir ce
 * que cela change pour ses points ; l'ouverture est notée une seule fois. `member` à faux : un
 * visiteur, qui le lit sans conséquence. */
export function Correction({
  exerciseId,
  member,
  opened,
  children,
}: {
  exerciseId: number;
  member: boolean;
  opened: boolean;
  children: ReactNode;
}) {
  const [known, setKnown] = useState(opened);

  function onToggle(event: ToggleEvent<HTMLDetailsElement>) {
    if (!event.currentTarget.open || known || !member) return;
    setKnown(true);
    void apiPost(`/exercises/${exerciseId}/correction/open`);
  }

  return (
    <>
      <p className="max-w-[62ch] text-body">
        {!member
          ? "Cherche d'abord : tu apprendras plus de tes essais que de sa lecture."
          : known
            ? "Tu l'as ouvert : une nouvelle copie sur cet exercice peut être validée, sans rapporter de points."
            : "Envoie d'abord ta copie. Une fois le corrigé ouvert, une nouvelle copie sur cet exercice ne rapporte plus de points."}
      </p>
      <details className="plain group mt-4" onToggle={onToggle}>
        <summary className={`${secondaryButtonClass} w-fit cursor-pointer`}>
          <span className="group-open:hidden">Lire le corrigé</span>
          <span className="hidden group-open:inline">Refermer le corrigé</span>
        </summary>
        <div className="mt-6 leading-[1.7]">{children}</div>
      </details>
    </>
  );
}
