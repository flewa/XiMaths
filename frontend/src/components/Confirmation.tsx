"use client";

import { useEffect, useRef } from "react";

import { dangerButtonClass, secondaryButtonClass } from "./Form";

export type Question = {
  title: string;
  /** Ce qui sera perdu, ou ce qui ne se rattrape pas. */
  consequence: string;
  /** Le bouton dit ce qu'il fait : « Abandonner », pas « OK ». */
  action: string;
  onConfirm: () => void;
};

/** Une question avant un geste qui ne se rattrape pas. La fenêtre du navigateur garde le clavier à
 * l'intérieur, se ferme avec Échap et rend la main au bouton d'où l'on vient. */
export function Confirmation({ question, onClose }: { question: Question | null; onClose: () => void }) {
  const ref = useRef<HTMLDialogElement>(null);
  useEffect(() => {
    if (question) ref.current?.showModal();
  }, [question]);
  if (!question) return null;
  return (
    <dialog
      ref={ref}
      aria-labelledby="confirmation-titre"
      aria-describedby="confirmation-texte"
      onClose={onClose}
      onClick={(event) => event.target === ref.current && ref.current?.close()}
      className="confirmation m-auto w-[min(30rem,calc(100vw-2.5rem))] rounded-xl border border-hairline-strong bg-surface-soft p-0 text-ink"
    >
      <div className="p-6 sm:p-7">
        <h2 id="confirmation-titre" className="!text-2xl">
          {question.title}
        </h2>
        <p id="confirmation-texte" className="mt-3 text-body">
          {question.consequence}
        </p>
        <div className="mt-7 flex flex-wrap gap-3">
          {/* Le premier bouton reçoit le clavier : celui qui ne fait rien perdre. */}
          <button type="button" onClick={() => ref.current?.close()} className={secondaryButtonClass}>
            Annuler
          </button>
          <button
            type="button"
            onClick={() => {
              ref.current?.close();
              question.onConfirm();
            }}
            className={dangerButtonClass}
          >
            {question.action}
          </button>
        </div>
      </div>
    </dialog>
  );
}
