"use client";

import { useState } from "react";

import { Icon } from "./Icon";

/** `copie` : une copie à relire, avec son échéance ; sinon une liste (copies en attente, relectures
 * rendues), avec leur nombre. */
export type Vue = { id: string; copie: boolean; ligne: React.ReactNode; contenu: React.ReactNode };

/** Le poste de correction : la file à gauche (en haut sur téléphone), et ce qu'on y a choisi. Les
 * autres copies restent dans la page, cachées : un commentaire commencé n'est jamais perdu. */
export function Poste({ vues, vide }: { vues: Vue[]; vide: string | null }) {
  const [choisie, setChoisie] = useState<string | null>(null);
  // Une copie rendue quitte la file : on passe à la suivante.
  const vue = vues.find(({ id }) => id === choisie) ?? vues[0];
  const copies = vues.filter(({ copie }) => copie);
  const listes = vues.filter(({ copie }) => !copie);
  const ligne = ({ id, ligne }: Vue) => (
    <li key={id}>
      <button
        type="button"
        aria-current={id === vue.id ? "true" : undefined}
        aria-controls={`vue-${id}`}
        onClick={() => setChoisie(id)}
        className="poste-ligne"
      >
        {ligne}
      </button>
    </li>
  );
  return (
    <>
      {/* `data-seule` : rien à choisir, la rangée du téléphone ne ferait que répéter le titre. */}
      <nav aria-label="Copies à relire" className="poste-file" data-seule={vues.length === 1 || undefined}>
        {copies.length === 0 && vide && <p className="poste-vide">{vide}</p>}
        <div className="poste-rangee">
          {copies.length > 0 && <ul>{copies.map(ligne)}</ul>}
          {listes.length > 0 && <ul>{listes.map(ligne)}</ul>}
        </div>
      </nav>
      {vues.map(({ id, contenu }) => (
        <div key={id} id={`vue-${id}`} hidden={id !== vue.id} className="poste-vue">
          {contenu}
        </div>
      ))}
    </>
  );
}

const CRANS = [100, 140, 190, 250];

/** La copie sur sa table, sous une barre qui la nomme et l'agrandit. Au téléphone, on agrandit avec
 * deux doigts : pas de bouton. `enonce` : ce que la copie devait démontrer, lu avant elle. */
export function Loupe({
  titre,
  pages,
  enonce,
  children,
}: {
  titre: React.ReactNode;
  pages: number;
  enonce: React.ReactNode;
  children: React.ReactNode;
}) {
  const [cran, setCran] = useState(0);
  const bouton = "grid size-8 place-items-center rounded-lg text-body hover:bg-hover hover:text-ink-deep disabled:opacity-40 disabled:hover:bg-transparent";
  return (
    <>
      <div className="poste-outils">
        <div className="min-w-0 flex-1">{titre}</div>
        {pages > 1 && <span className="shrink-0 text-sm text-mute">{pages} pages</span>}
        <div role="group" aria-label="Taille de la copie" className="hidden shrink-0 items-center lg:flex">
          <button type="button" aria-label="Réduire la copie" disabled={cran === 0} onClick={() => setCran(cran - 1)} className={bouton}>
            <Icon name="minus" />
          </button>
          <span aria-live="polite" className="w-11 text-center text-sm tabular-nums text-body">
            {CRANS[cran]}&nbsp;%
          </span>
          <button
            type="button"
            aria-label="Agrandir la copie"
            disabled={cran === CRANS.length - 1}
            onClick={() => setCran(cran + 1)}
            className={bouton}
          >
            <Icon name="plus" />
          </button>
        </div>
      </div>
      <div className="poste-enonce">{enonce}</div>
      <div className="poste-table">
        <div style={{ "--zoom": CRANS[cran] / 100 } as React.CSSProperties}>{children}</div>
      </div>
    </>
  );
}
