"use client";

import { useState } from "react";

import { PRESSE, RAYONS, TOUR, perles } from "@/lib/relectures";
import type { Chapitre } from "@/lib/signes";

import { Icon } from "./Icon";

/** `copie` : une copie à relire, et ce qu'il reste de ses 72 heures (null sans échéance) ; absent
 * pour une liste (copies en attente, relectures rendues). `dessin` : la figure de son chapitre. */
export type Vue = {
  id: string;
  craie: Chapitre | null;
  copie?: { heures: number | null; temps: string };
  ligne: React.ReactNode;
  dessin?: React.ReactNode;
  contenu: React.ReactNode;
};

/** Les 72 heures d'une relecture sur un tour de cadran, l'échéance en haut : chaque copie est une
 * perle, et le secteur donne le temps qui reste à celle qu'on a ouverte. La file dit la même chose
 * en toutes lettres, les lecteurs d'écran ignorent le dessin. */
function Cadran({ vues, ouverte, choisir }: { vues: Vue[]; ouverte: Vue; choisir: (id: string) => void }) {
  const copies = vues.flatMap(({ id, craie, copie }) =>
    copie && copie.heures !== null ? [{ id, craie, heures: copie.heures, temps: copie.temps }] : [],
  );
  if (copies.length === 0) return null;
  // Sur une liste, ou une copie sans échéance : la prochaine à rendre.
  const lue = copies.find(({ id }) => id === ouverte.id) ?? copies[0];
  const places = perles(copies.map(({ heures }) => heures));
  const reste = Math.min(TOUR, Math.max(0, lue.heures));
  return (
    <div aria-hidden="true" data-craie={lue.craie ?? undefined} data-presse={lue.heures < PRESSE || undefined} className="cadran-72">
      <svg viewBox="0 0 200 200">
        <circle className="tour" cx="100" cy="100" r={RAYONS[0]} />
        {[0, 1, 2, 3, 4, 5].map((demi) => (
          <line key={demi} x1="100" x2="100" y1={demi % 2 ? 8 : 5} y2="15" transform={`rotate(${demi * 60} 100 100)`} />
        ))}
        <circle className="part" cx="100" cy="100" r="37" pathLength={TOUR} style={{ strokeDasharray: `${reste} ${TOUR}` }} />
        <line className="aiguille" x1="100" x2="100" y1="26" y2="40" style={{ rotate: `${(reste / TOUR) * 360}deg` }} />
        {copies.map(({ id, craie, heures }, index) => (
          <circle
            key={id}
            cx="100"
            cy={100 - places[index].rayon}
            r={id === lue.id ? 9 : 6.5}
            transform={`rotate(${places[index].angle} 100 100)`}
            data-craie={craie ?? undefined}
            data-presse={heures < PRESSE || undefined}
            className={`perle ${id === lue.id ? "perle-lue" : ""}`}
            onClick={() => choisir(id)}
          />
        ))}
      </svg>
      <p>
        <strong>{lue.temps}</strong>
        <span>{lue.id === ouverte.id ? "pour la rendre" : "prochaine échéance"}</span>
      </p>
    </div>
  );
}

/** Le poste de correction : la file à gauche (en haut sur téléphone), et ce qu'on y a choisi. Les
 * autres copies restent dans la page, cachées : un commentaire commencé n'est jamais perdu.
 * `demandee` : la copie que l'on vient de prendre, dans l'adresse de la page. */
export function Poste({
  tete,
  vues,
  vide,
  pied,
  demandee = null,
}: {
  tete: React.ReactNode;
  vues: Vue[];
  vide: string | null;
  pied: React.ReactNode;
  demandee?: string | null;
}) {
  const [choisie, setChoisie] = useState(demandee);
  const [ouverte, setOuverte] = useState(demandee);
  if (demandee !== ouverte) {
    setOuverte(demandee);
    setChoisie(demandee);
  }
  // Une copie rendue quitte la file : on passe à la suivante.
  const vue = vues.find(({ id }) => id === choisie) ?? vues[0];
  const copies = vues.filter(({ copie }) => copie);
  const listes = vues.filter(({ copie }) => !copie);
  const ligne = ({ id, craie, ligne }: Vue) => (
    <li key={id}>
      <button
        type="button"
        data-craie={craie ?? undefined}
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
    <div className="poste page-wide">
      {/* Un dessin par copie ouverte : il se trace quand on la prend. */}
      {vue.dessin && (
        <div key={vue.id} className="contents">
          {vue.dessin}
        </div>
      )}
      <div className="poste-file">
        <header>{tete}</header>
        <Cadran vues={vues} ouverte={vue} choisir={setChoisie} />
        {/* `data-seule` : rien à choisir, la rangée du téléphone ne ferait que répéter le titre. */}
        <nav aria-label="Copies à relire" data-seule={vues.length === 1 || undefined}>
          {copies.length === 0 && vide && <p className="poste-vide">{vide}</p>}
          <div className="poste-rangee">
            {copies.length > 0 && <ul>{copies.map(ligne)}</ul>}
            {listes.length > 0 && <ul>{listes.map(ligne)}</ul>}
          </div>
        </nav>
        <div className="poste-pied">{pied}</div>
      </div>
      {vues.map(({ id, craie, contenu }) => (
        <div key={id} id={`vue-${id}`} data-craie={craie ?? undefined} hidden={id !== vue.id} className="poste-vue">
          {contenu}
        </div>
      ))}
    </div>
  );
}

const CRANS = [100, 140, 190, 250];

/** La copie, et de quoi l'agrandir. Au téléphone, on agrandit avec deux doigts : pas de bouton. */
export function Loupe({ children }: { children: React.ReactNode }) {
  const [cran, setCran] = useState(0);
  const bouton = "grid size-9 place-items-center rounded-[7px] text-ink-deep hover:bg-hover disabled:opacity-40 disabled:hover:bg-transparent";
  return (
    <div className="poste-copie">
      <div className="poste-table">
        <div style={{ "--zoom": CRANS[cran] / 100 } as React.CSSProperties}>{children}</div>
      </div>
      <div role="group" aria-label="Taille de la copie" className="poste-zoom">
        <button type="button" aria-label="Réduire la copie" disabled={cran === 0} onClick={() => setCran(cran - 1)} className={bouton}>
          <Icon name="minus" />
        </button>
        <span aria-live="polite" className="w-12 text-center text-sm tabular-nums text-ink-deep">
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
  );
}
