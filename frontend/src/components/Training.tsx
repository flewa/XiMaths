"use client";

import Link from "@/components/Link";
import { useRouter } from "next/navigation";
import { useCallback, useEffect, useRef, useState } from "react";

import type { AiUsage, TrainingOptions, TrainingSession } from "@/lib/api";
import { apiPost } from "@/lib/client-api";
import { SOLUTION_STATUS_LABELS } from "@/lib/labels";

import { AiUsageChoice } from "./ContributionForms";
import { Confirmation, type Question } from "./Confirmation";
import { CopyPhotoPicker } from "./CopyPhotoPicker";
import { FormMessage, PendingLabel, SubmitButton, primaryButtonClass, secondaryButtonClass } from "./Form";
import { MathMarkdown } from "./MathMarkdown";
import { MathText } from "./MathText";

// Signe de vie au chrono du serveur.
const SAVE_EVERY_MS = 10_000;
// Rappels annoncés au lecteur d'écran, et seuls visibles quand le chrono est masqué.
const REMINDERS_S = [600, 300, 60];
const WARNING_S = 300;

/** 754 s → « 12:34 » ; 3725 s → « 1:02:05 ». */
export function clock(seconds: number) {
  const total = Math.max(0, Math.round(seconds));
  const h = Math.floor(total / 3600);
  const m = Math.floor((total % 3600) / 60);
  const s = total % 60;
  const pad = (n: number) => String(n).padStart(2, "0");
  return h > 0 ? `${h}:${pad(m)}:${pad(s)}` : `${pad(m)}:${pad(s)}`;
}

/** Écran des règles : la durée, puis « Commencer ». */
export function TrainingStart({ exerciseId, options }: { exerciseId: number; options: TrainingOptions }) {
  const router = useRouter();
  const [minutes, setMinutes] = useState(options.recommended);
  const [error, setError] = useState<string | null>(null);
  const [pending, setPending] = useState(false);

  async function onSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setPending(true);
    setError(null);
    const started = await apiPost<TrainingSession>("/training/sessions", {
      exercise_id: exerciseId,
      minutes,
    });
    if (!started.ok) {
      setPending(false);
      return setError(started.error);
    }
    router.push(`/entrainement/${started.data.id}`);
  }

  return (
    <form onSubmit={onSubmit} className="space-y-6">
      <fieldset className="space-y-2">
        <legend className="font-semibold text-ink-deep">Durée</legend>
        {options.durations.map((value) => (
          <label key={value} className="flex gap-2">
            <input
              type="radio"
              name="minutes"
              value={value}
              checked={minutes === value}
              onChange={() => setMinutes(value)}
              className="shrink-0"
            />
            <span>
              {value} min{value === options.recommended && <span className="text-mute"> (temps conseillé)</span>}
            </span>
          </label>
        ))}
      </fieldset>
      <FormMessage error={error} />
      <SubmitButton pending={pending}>Commencer</SubmitButton>
    </form>
  );
}

/** « Commencer » un défi : le chrono part au clic, et la tentative est unique. */
/** `secondary` : pour les défis des autres années, sous celui du membre. */
export function ChallengeStart({ challengeId, secondary = false }: { challengeId: number; secondary?: boolean }) {
  const router = useRouter();
  const [error, setError] = useState<string | null>(null);
  const [pending, setPending] = useState(false);

  async function start() {
    setPending(true);
    setError(null);
    const started = await apiPost<TrainingSession>(`/challenges/${challengeId}/start`);
    if (!started.ok) {
      setPending(false);
      return setError(started.error);
    }
    router.push(`/entrainement/${started.data.id}`);
  }

  return (
    <div className="space-y-3">
      <button type="button" disabled={pending} onClick={start} className={secondary ? secondaryButtonClass : primaryButtonClass}>
        {pending ? "Un instant…" : "Commencer le défi"}
      </button>
      <FormMessage error={error} />
    </div>
  );
}

type Panel = "enonce" | "copie";
const PANELS: { value: Panel; label: string }[] = [
  { value: "enonce", label: "Énoncé" },
  { value: "copie", label: "Ma copie" },
];

// Après la fin du chrono, une minute pour que les dernières photos arrivent.
const GRACE_S = 60;

/** La session : chrono fixé en haut, énoncé, copie photographiée depuis le téléphone, rendu. */
export function TrainingRoom({ initial }: { initial: TrainingSession }) {
  const [session, setSession] = useState(initial);
  const [photoCount, setPhotoCount] = useState(initial.photo_count);
  const [aiUsage, setAiUsage] = useState<AiUsage>("aucune");
  const [remaining, setRemaining] = useState(initial.remaining_s);
  const [hidden, setHidden] = useState(false);
  const [panel, setPanel] = useState<Panel>("enonce");
  const [announce, setAnnounce] = useState("");
  const [question, setQuestion] = useState<Question | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [pending, setPending] = useState(false);
  // Sorties d'onglet, envoyées au prochain signe de vie.
  const unsentFocusLosses = useRef(0);
  const latestAiUsage = useRef(aiUsage);
  const autoSubmitted = useRef(false);
  const running = session.status === "en_cours";
  // Défi du jour : classé, sans pause, sans IA.
  const ranked = session.kind === "defi";

  useEffect(() => {
    latestAiUsage.current = aiUsage;
  }, [aiUsage]);
  const open = running || session.status === "en_pause";

  const call = useCallback(
    async (path: string, body?: unknown) => {
      const result = await apiPost<TrainingSession>(`/training/sessions/${session.id}${path}`, body);
      if (!result.ok) {
        setError(result.error);
        return null;
      }
      setError(null);
      setSession(result.data);
      setRemaining(result.data.remaining_s);
      return result.data;
    },
    [session.id],
  );

  const submit = useCallback(async () => {
    setPending(true);
    await call("/submit", { ai_usage: latestAiUsage.current });
    setPending(false);
  }, [call]);

  // Seconde par seconde, en local ; le signe de vie recale sur le serveur. Le décompte
  // continue sous zéro pendant la minute de grâce.
  useEffect(() => {
    if (!running) return;
    const timer = setInterval(() => {
      setRemaining((value) => {
        const next = value - 1;
        const crossed = REMINDERS_S.find((threshold) => value > threshold && next <= threshold);
        if (crossed) setAnnounce(`Il reste ${crossed / 60} minute${crossed > 60 ? "s" : ""}.`);
        if (value > 0 && next <= 0) setAnnounce("Temps écoulé : une minute pour envoyer tes dernières photos.");
        return next;
      });
    }, 1000);
    return () => clearInterval(timer);
  }, [running]);

  // Fin de la minute de grâce : rendu automatique de ce qui est arrivé, une seule fois.
  // Si l'appel échoue, le signe de vie suivant arrivera trop tard et le serveur rendra seul.
  useEffect(() => {
    if (running && remaining <= -GRACE_S && !autoSubmitted.current) {
      autoSubmitted.current = true;
      void submit();
    }
  }, [running, remaining, submit]);

  useEffect(() => {
    if (!running) return;
    const timer = setInterval(() => {
      const focusLosses = unsentFocusLosses.current;
      unsentFocusLosses.current = 0;
      void call("/save", { focus_losses: focusLosses });
    }, SAVE_EVERY_MS);
    return () => clearInterval(timer);
  }, [running, call]);

  // Sorties d'onglet : comptées et affichées, jamais pénalisées.
  useEffect(() => {
    function onVisibility() {
      if (document.hidden && running) unsentFocusLosses.current += 1;
    }
    document.addEventListener("visibilitychange", onVisibility);
    return () => document.removeEventListener("visibilitychange", onVisibility);
  }, [running]);

  if (!open) return <TrainingResult session={session} />;

  const panelClass = (value: Panel) => (panel === value ? "block" : "hidden md:block");
  const warning = remaining <= WARNING_S;
  const overtime = remaining <= 0;

  return (
    <div>
      <div className="sticky top-14 z-10 -mx-5 flex flex-wrap items-center justify-between gap-x-6 gap-y-2 bg-surface-dark px-5 py-3 text-on-dark sm:mx-0 sm:rounded-xl lg:top-2">
        <p className="font-medium">
          <span className="text-on-dark-mute">chrono </span>
          {overtime ? (
            <span className="text-warning">
              temps écoulé, encore {Math.max(0, GRACE_S + Math.round(remaining))} s pour tes dernières photos
            </span>
          ) : hidden ? (
            <span className="text-on-dark-mute">masqué, avec un rappel à 10, 5 et 1 min</span>
          ) : (
            <span className={`tabular-nums ${warning ? "text-warning" : ""}`}>{clock(remaining)}</span>
          )}
          {session.status === "en_pause" && <span className="text-on-dark-mute"> (en pause)</span>}
        </p>
        <p className="flex flex-wrap items-center gap-x-5 gap-y-1 text-sm">
          <button type="button" onClick={() => setHidden(!hidden)} className="text-on-dark-mute hover:text-on-dark">
            {hidden ? "Afficher" : "Masquer"}
          </button>
          {ranked ? (
            <span className="text-on-dark-mute">une seule tentative</span>
          ) : running ? (
            <button
              type="button"
              disabled={session.pauses_left === 0}
              onClick={() => call("/pause")}
              className="text-on-dark-mute hover:text-on-dark disabled:opacity-50"
            >
              Pause ({session.pauses_left} restante{session.pauses_left > 1 ? "s" : ""})
            </button>
          ) : (
            <button type="button" onClick={() => call("/resume")} className="text-on-dark underline">
              Reprendre
            </button>
          )}
        </p>
      </div>
      <p aria-live="polite" className="sr-only">
        {announce}
      </p>

      <h1 className="mt-8">
        <MathText>{session.exercise_title}</MathText>
      </h1>
      <p className="mt-4 text-sm text-mute">
        {ranked
          ? "Ton cours est autorisé, l'IA est interdite. Le chrono continue même si tu fermes l'onglet."
          : "Entraînement non classé, documents autorisés."}{" "}
        Sorties d&apos;onglet : {session.focus_losses}.
      </p>

      <div role="tablist" aria-label="Sections" className="mt-6 flex border-b border-hairline-strong md:hidden">
        {PANELS.map((item) => (
          <button
            key={item.value}
            type="button"
            role="tab"
            aria-selected={panel === item.value}
            onClick={() => setPanel(item.value)}
            className={`-mb-px border-b-2 px-4 py-1 font-medium leading-8 ${
              panel === item.value ? "border-ink-deep text-ink-deep" : "border-transparent text-mute"
            }`}
          >
            {item.label}
          </button>
        ))}
      </div>

      {session.status === "en_pause" ? (
        <p className="mt-8 text-lg text-body">L&apos;énoncé est masqué pendant la pause.</p>
      ) : (
        <section aria-label="Énoncé" className={`mt-6 ${panelClass("enonce")}`}>
          <h2>Énoncé</h2>
          <MathMarkdown>{session.statement}</MathMarkdown>
          {ranked
            ? session.hints.map((hint, index) => (
                <div key={index} className="border-b border-hairline py-3">
                  <p className="font-medium">Indication {index + 1}</p>
                  <MathMarkdown>{hint}</MathMarkdown>
                </div>
              ))
            : session.hints.map((hint, index) => (
                <details key={index} className="border-b border-hairline py-3">
                  <summary className="font-medium py-1.5">Indication {index + 1}</summary>
                  <MathMarkdown>{hint}</MathMarkdown>
                </details>
              ))}
          {ranked && session.hints_opened < session.hint_count && (
            <button type="button" onClick={() => call("/hint")} className="mt-3 underline underline-offset-4">
              Ouvrir l&apos;indication {session.hints_opened + 1} (10&nbsp;% de bonus de rapidité en moins)
            </button>
          )}
        </section>
      )}

      {/* La copie reste accessible en pause : les photos déjà prises s'y voient. */}
      <section aria-label="Ma copie" className={`mt-10 space-y-4 ${panelClass("copie")}`}>
        <h2>Ma copie</h2>
        <p className="text-body">
          Rédige sur papier. Quand tu as fini, photographie tes pages avec ton téléphone : elles doivent arriver avant
          la fin du temps, avec une minute de grâce.
        </p>
        <CopyPhotoPicker source={{ sessionId: session.id }} onChange={(picked) => setPhotoCount(picked.count)} />
        {ranked ? (
          <p className="text-sm text-mute">IA interdite pendant le défi : ta copie est relue par trois membres.</p>
        ) : (
          <AiUsageChoice name="training-ai" value={aiUsage} onChange={setAiUsage} />
        )}
      </section>

      <div className="mt-10 flex flex-wrap items-center gap-4 border-t border-hairline pt-6">
        <button
          type="button"
          disabled={pending}
          onClick={() => {
            if (photoCount > 0) return void submit();
            setQuestion({
              title: "Rendre sans photo ?",
              consequence: "Aucune photo de ta copie n'est arrivée : rien ne partira en relecture.",
              action: "Rendre sans photo",
              onConfirm: () => void submit(),
            });
          }}
          className={primaryButtonClass}
        >
          <PendingLabel pending={pending}>
            Rendre ma copie{photoCount > 0 && ` (${photoCount} page${photoCount > 1 ? "s" : ""})`}
          </PendingLabel>
        </button>
        <button
          type="button"
          onClick={() =>
            setQuestion({
              title: ranked ? "Abandonner le défi ?" : "Abandonner cette session ?",
              consequence: ranked
                ? "Ta tentative sera consommée, sans autre pénalité."
                : "Tes photos ne seront pas envoyées.",
              action: "Abandonner",
              onConfirm: () => void call("/abandon"),
            })
          }
          className={secondaryButtonClass}
        >
          Abandonner
        </button>
      </div>
      <div className="mt-4">
        <FormMessage error={error} />
      </div>
      <Confirmation question={question} onClose={() => setQuestion(null)} />
    </div>
  );
}

function TrainingResult({ session }: { session: TrainingSession }) {
  const [rated, setRated] = useState(session.self_rating);
  const [error, setError] = useState<string | null>(null);

  const ranked = session.kind === "defi";

  if (session.status === "abandonnee") {
    return (
      <div>
        <h1>
          <MathText>{session.exercise_title}</MathText>
        </h1>
        <p className="mt-5 text-lg text-body">
          {ranked
            ? "Défi abandonné. Ta tentative est consommée, sans autre pénalité."
            : "Session abandonnée. Rien n'a été envoyé."}
        </p>
        <p className="mt-6">
          <Link href={ranked ? "/defi" : `/exercices/${session.exercise_id}`} className="underline underline-offset-4">
            {ranked ? "Revenir aux défis" : "Revenir à l'exercice"}
          </Link>
        </p>
      </div>
    );
  }

  const median = session.median_elapsed_s;
  const pages = session.photo_count;

  return (
    <div>
      <p className="text-sm text-mute">{ranked ? "Défi du jour rendu" : "Entraînement rendu"}</p>
      <h1>
        <MathText>{session.exercise_title}</MathText>
      </h1>

      <dl className="mt-10 flex flex-wrap gap-x-12 gap-y-5">
        <div className="flex flex-col-reverse">
          <dt className="text-body">temps utilisé, sur {clock(session.limit_s)}</dt>
          <dd className="font-titre text-3xl leading-none text-ink-deep tabular-nums">{clock(session.elapsed_s)}</dd>
        </div>
        {median !== null && (
          <div className="flex flex-col-reverse">
            <dt className="text-body">temps médian des autres</dt>
            <dd className="font-titre text-3xl leading-none text-ink-deep tabular-nums">{clock(median)}</dd>
          </div>
        )}
      </dl>

      <ul className="mt-6 space-y-2">
        <li>
          {session.solution_status
            ? `Ta copie (${pages} page${pages > 1 ? "s" : ""}) est envoyée : ${SOLUTION_STATUS_LABELS[session.solution_status].toLowerCase()}. Trois membres la liront.`
            : "Aucune photo de ta copie n'est arrivée à temps : rien n'est parti en relecture."}
        </li>
        {ranked && <ChallengePoints session={session} />}
        <li className="text-mute">
          Sorties d&apos;onglet : {session.focus_losses}. Elles ne sont jamais pénalisées.
        </li>
      </ul>

      <section aria-labelledby="auto-evaluation" className="mt-12">
        <h2 id="auto-evaluation">
          Quelle difficulté, pour toi ?
        </h2>
        {rated ? (
          <p className="mt-3">Merci : tu as noté {rated} sur 5. Cela affine la difficulté de l&apos;exercice.</p>
        ) : (
          <div className="mt-3 flex flex-wrap gap-2">
            {[1, 2, 3, 4, 5].map((value) => (
              <button
                key={value}
                type="button"
                onClick={async () => {
                  const result = await apiPost<TrainingSession>(`/training/sessions/${session.id}/rating`, {
                    rating: value,
                  });
                  if (result.ok) setRated(value);
                  else setError(result.error);
                }}
                className={secondaryButtonClass}
              >
                {value}
              </button>
            ))}
          </div>
        )}
        <div className="mt-3">
          <FormMessage error={error} />
        </div>
      </section>

      <p className="mt-12 flex flex-wrap gap-x-6 gap-y-2">
        <Link href={`/exercices/${session.exercise_id}#ta-solution`} className="underline underline-offset-4">
          Suivre la correction de ma copie
        </Link>
        <Link href={ranked ? "/defi" : "/"} className="underline underline-offset-4">
          {ranked ? "Les autres défis" : "Un autre exercice"}
        </Link>
      </p>
    </div>
  );
}

const bonusFormat = new Intl.NumberFormat("fr-FR", { maximumFractionDigits: 2 });

/** Barème du défi : tous les points quand la copie est validée par les pairs. */
function ChallengePoints({ session }: { session: TrainingSession }) {
  const bonus = session.bonus === null ? "" : `, bonus de rapidité ×${bonusFormat.format(session.bonus)} compris`;
  return (
    <>
      {session.solution_status && (
        <li>
          +{session.justification_points} points si tes trois relecteurs la jugent juste{bonus}.
        </li>
      )}

    </>
  );
}
