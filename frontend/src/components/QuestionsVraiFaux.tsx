"use client";

import { useRef, useState } from "react";

import { plural } from "@/lib/labels";

import { choiceClass, smallSecondaryButtonClass } from "./Form";
import { Icon } from "./Icon";

type Question = { vrai: boolean; enonce: React.ReactNode; raison: React.ReactNode };

/** Une affirmation par ligne, et deux réponses. La première compte ; la raison s'affiche aussitôt. */
export function QuestionsVraiFaux({ slug, questions }: { slug: string; questions: Question[] }) {
  const [reponses, setReponses] = useState<Record<number, boolean>>({});
  const liste = useRef<HTMLUListElement>(null);
  const justes = questions.filter(({ vrai }, index) => reponses[index] === vrai).length;
  const fini = Object.keys(reponses).length === questions.length;

  return (
    <>
      <ul ref={liste} className="divide-y divide-hairline border-y border-hairline">
        {questions.map(({ vrai, enonce, raison }, index) => {
          const reponse = reponses[index];
          const repondu = reponse !== undefined;
          return (
            <li key={index} className="vrai-faux">
              <p id={`affirmation-${index}`} className="text-ink">
                {enonce}
              </p>
              <div role="group" aria-labelledby={`affirmation-${index}`} className="flex gap-2">
                {[true, false].map((choix) => (
                  <button
                    key={String(choix)}
                    type="button"
                    aria-pressed={reponse === choix}
                    aria-disabled={repondu}
                    data-juste={reponse === choix ? choix === vrai : undefined}
                    onClick={() => !repondu && setReponses({ ...reponses, [index]: choix })}
                    className={choiceClass}
                    data-umami-event={repondu ? undefined : "vrai-faux"}
                    data-umami-event-fiche={slug}
                  >
                    {choix ? "Vrai" : "Faux"}
                  </button>
                ))}
              </div>
              <div role="status" className="vrai-faux-raison">
                {repondu && (
                  <p>
                    <span className="verdict" data-verdict={reponse === vrai ? "correcte" : "incorrecte"}>
                      <Icon name={reponse === vrai ? "check" : "close"} size={17} />
                      {reponse === vrai ? "Oui" : "Non"}, c&apos;est {vrai ? "vrai" : "faux"}.
                    </span>{" "}
                    {raison}
                  </p>
                )}
              </div>
            </li>
          );
        })}
      </ul>
      {fini && (
        <div className="mt-4 flex flex-wrap items-center gap-x-5 gap-y-2">
          <p role="status">
            {plural(justes, "réponse juste", "réponses justes")} sur {questions.length}
          </p>
          <button
            type="button"
            onClick={() => {
              setReponses({});
              // Ce bouton disparaît : on revient à la première affirmation.
              liste.current?.querySelector("button")?.focus();
            }}
            className={smallSecondaryButtonClass}
          >
            Recommencer
          </button>
        </div>
      )}
    </>
  );
}
