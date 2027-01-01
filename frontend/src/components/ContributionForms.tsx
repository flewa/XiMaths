"use client";

import { useRouter } from "next/navigation";
import { useEffect, useRef, useState } from "react";

import type { AiUsage, AuthorReview, DecisionType, SolutionStatus } from "@/lib/api";
import { apiPost } from "@/lib/client-api";
import { AI_USAGE_OPTIONS } from "@/lib/labels";

import { CopyPhotoPicker, type PickedPhotos } from "./CopyPhotoPicker";
import { Checkbox, Field, FormMessage, SubmitButton, inputClass, primaryButtonClass, secondaryButtonClass, smallSecondaryButtonClass } from "./Form";
import { MODEL_CONSENT_LABEL } from "./ModelCopy";
import { Verdict } from "./Verdict";

// Une solution est la copie manuscrite, en photos : rien ne se tape.
const NO_PHOTOS: PickedPhotos = { token: null, count: 0 };
const PHOTOS_NEEDED = "Joins les photos de ta copie : scanne le QR code avec ton téléphone.";

/** Usage de l'IA, déclaré par l'auteur : il module les points, jamais la relecture. */
export function AiUsageChoice({
  name,
  value,
  onChange,
}: {
  name: string;
  value: AiUsage;
  onChange: (value: AiUsage) => void;
}) {
  return (
    <fieldset className="space-y-2">
      <legend className="font-semibold text-ink-deep">As-tu utilisé une IA ?</legend>
      {AI_USAGE_OPTIONS.map((option) => (
        <label key={option.value} className="flex gap-2">
          <input
            type="radio"
            name={name}
            value={option.value}
            checked={value === option.value}
            onChange={() => onChange(option.value)}
            className="shrink-0"
          />
          <span>
            {option.label} <span className="block text-sm text-body">{option.help}</span>
          </span>
        </label>
      ))}
    </fieldset>
  );
}

export function SolutionForm({ exerciseId }: { exerciseId: number }) {
  const router = useRouter();
  const [aiUsage, setAiUsage] = useState<AiUsage>("aucune");
  const [picked, setPicked] = useState<PickedPhotos>(NO_PHOTOS);
  const [modelConsent, setModelConsent] = useState(false);
  // Changée après l'envoi : un nouvel envoi de photos pour la prochaine solution.
  const [round, setRound] = useState(0);
  const [error, setError] = useState<string | null>(null);
  const [pending, setPending] = useState(false);

  async function onSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (picked.count === 0 || !picked.token) return setError(PHOTOS_NEEDED);
    setPending(true);
    setError(null);
    const result = await apiPost(`/exercises/${exerciseId}/solutions`, {
      ai_usage: aiUsage,
      photo_upload: picked.token,
      model_consent: modelConsent,
    });
    setPending(false);
    if (!result.ok) return setError(result.error);
    setPicked(NO_PHOTOS);
    setRound((value) => value + 1);
    router.refresh();
  }

  return (
    <form onSubmit={onSubmit} className="mt-3 space-y-6">
      <fieldset className="space-y-2">
        <legend className="font-semibold text-ink-deep">Ta copie, écrite à la main</legend>
        <CopyPhotoPicker key={round} source={{ exerciseId }} onChange={setPicked} />
      </fieldset>
      <AiUsageChoice name="ai_usage" value={aiUsage} onChange={setAiUsage} />
      <div className="text-sm text-body">
        <Checkbox checked={modelConsent} onChange={setModelConsent}>
          {MODEL_CONSENT_LABEL} <span className="text-mute">Facultatif, et modifiable ensuite.</span>
        </Checkbox>
      </div>
      <FormMessage error={error} />
      <SubmitButton pending={pending}>Envoyer en relecture</SubmitButton>
    </form>
  );
}

const VERDICTS: { value: AuthorReview["verdict"]; label: string; help: string; advice: string }[] = [
  {
    value: "correcte",
    label: "Correcte",
    help: "Complète et juste",
    advice: "Dis ce qui est bien mené, ou ce qui pourrait être plus court.",
  },
  {
    value: "lacunes",
    label: "Correcte avec lacunes",
    help: "Une étape à justifier",
    advice: "Cite l'étape à justifier, et ce qu'il faut y ajouter.",
  },
  {
    value: "incorrecte",
    label: "Incorrecte",
    help: "Une erreur l'invalide",
    advice: "Cite la ligne de la première erreur, et dis pourquoi elle est fausse.",
  },
];

const AFTER_REVIEW: Record<SolutionStatus, string> = {
  under_review: "La copie attend encore d'autres relecteurs.",
  validated: "La copie est validée.",
  needs_work: "La copie est à reprendre par son auteur.",
  hidden: "La copie est masquée.",
};

/** La correction d'une copie : un verdict, un commentaire. `more` : d'autres copies attendent ;
 * `due` : jusqu'à quand la rendre. */
export function ReviewForm({ reviewId, more = false, due }: { reviewId: number; more?: boolean; due?: string }) {
  // Aucun verdict d'avance : un relecteur pressé validerait sans l'avoir choisi.
  const [verdict, setVerdict] = useState<AuthorReview["verdict"] | null>(null);
  const [feedback, setFeedback] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [status, setStatus] = useState<SolutionStatus | null>(null);
  const [pending, setPending] = useState(false);
  const chosen = VERDICTS.find((option) => option.value === verdict);

  async function onSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (!verdict) return setError("Choisis un verdict : correcte, avec lacunes ou incorrecte.");
    setPending(true);
    setError(null);
    const response = await apiPost<{ solution_status: SolutionStatus }>(`/reviews/${reviewId}`, { verdict, feedback });
    setPending(false);
    if (!response.ok) return setError(response.error);
    // Pas de router.refresh() ici : la copie quitterait la liste avec ce message.
    setStatus(response.data.solution_status);
  }

  if (status && chosen) {
    return (
      <ReviewSent more={more}>
        <Verdict value={chosen.value}>{chosen.label}</Verdict>
        <p className="mt-3 whitespace-pre-line text-ink">{feedback}</p>
        <p className="mt-4 text-sm text-mute">{AFTER_REVIEW[status]}</p>
      </ReviewSent>
    );
  }
  return (
    <form onSubmit={onSubmit} className="space-y-6">
      <fieldset>
        <legend className="font-semibold text-ink-deep">Ton verdict</legend>
        <div className="mt-1.5 space-y-0.5">
          {VERDICTS.map((option) => (
            <label key={option.value} className="choix-verdict">
              <input
                type="radio"
                name={`verdict-${reviewId}`}
                value={option.value}
                checked={verdict === option.value}
                onChange={() => setVerdict(option.value)}
                required
              />
              <Verdict value={option.value}>{option.label}</Verdict>{" "}
              <span className="text-sm text-mute lg:text-xs">{option.help}</span>
            </label>
          ))}
        </div>
      </fieldset>
      <div>
        <label htmlFor={`feedback-${reviewId}`} className="font-semibold text-ink-deep">
          Ton commentaire pour l&apos;auteur
        </label>
        {/* Le champ et son bouton d'un seul tenant, comme on écrit un message. */}
        <div className="redaction">
          <textarea
            id={`feedback-${reviewId}`}
            aria-describedby={`feedback-${reviewId}-aide`}
            required
            rows={4}
            maxLength={5000}
            value={feedback}
            onChange={(event) => setFeedback(event.target.value)}
          />
          <p>
            <span>{due}</span>
            <SubmitButton pending={pending}>Envoyer ma relecture</SubmitButton>
          </p>
        </div>
        <FormMessage error={error} />
        <p id={`feedback-${reviewId}-aide`} className="mt-2.5 text-sm text-mute lg:text-xs">
          {chosen?.advice ?? "Ce qui est juste, ce qui manque, ce qui est faux."} Il le recevra tel quel.
        </p>
      </div>
    </form>
  );
}

/** Ce que l'auteur vient de recevoir, à la place du formulaire ; puis la copie suivante. */
function ReviewSent({ more, children }: { more: boolean; children: React.ReactNode }) {
  const router = useRouter();
  const ref = useRef<HTMLDivElement>(null);
  // Le bouton d'envoi a disparu avec le formulaire : le clavier et le lecteur d'écran repartent d'ici.
  useEffect(() => ref.current?.focus(), []);
  return (
    <div ref={ref} tabIndex={-1} role="status" className="scroll-mt-24 outline-none">
      <p className="mb-4 text-lg text-ink-deep">Merci, l&apos;auteur a reçu ta correction.</p>
      {children}
      {more && (
        <button
          type="button"
          onClick={() => {
            router.refresh();
            window.scrollTo(0, 0);
          }}
          className={`mt-6 ${primaryButtonClass}`}
        >
          Copie suivante
        </button>
      )}
    </div>
  );
}

export function VoteButton({
  path,
  count,
  disabledReason,
}: {
  path: string;
  count: number;
  disabledReason: string | null;
}) {
  const [votes, setVotes] = useState(count);
  const [voted, setVoted] = useState(false);
  const [message, setMessage] = useState<string | null>(null);
  // « Utile » seul ne disait pas ce que fait le bouton : on vote pour l'exercice.
  const label = `Exercice utile (${votes})`;

  if (disabledReason) {
    return (
      <span title={disabledReason} className="inline-flex min-h-9 items-center text-body">
        {label}
      </span>
    );
  }
  return (
    <span className="inline-flex items-center gap-2">
      <button
        type="button"
        aria-pressed={voted}
        disabled={voted}
        title="Cet exercice t'a été utile ? Ton vote rapporte un point à son auteur."
        onClick={async () => {
          const result = await apiPost(path);
          if (result.ok) {
            setVotes(votes + 1);
            setVoted(true);
          } else if (result.status === 409) {
            setVoted(true);
          } else {
            setMessage(result.error);
          }
        }}
        className={`${smallSecondaryButtonClass} aria-pressed:border-success aria-pressed:text-success`}
      >
        {label}
      </button>
      {voted && !message && <span className="text-sm text-mute">Merci, un point pour l&apos;auteur.</span>}
      {message && <span role="alert" className="text-sm text-mute">{message}</span>}
    </span>
  );
}

/** Faire appel d'une décision : un autre modérateur l'examine sous 7 jours. */
export function AppealForm({ type, id }: { type: DecisionType; id: number }) {
  const router = useRouter();
  const [open, setOpen] = useState(false);
  const [statement, setStatement] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [pending, setPending] = useState(false);

  if (!open) {
    return (
      <button type="button" onClick={() => setOpen(true)} className="lien mt-3 inline-flex min-h-9 items-center">
        Faire appel
      </button>
    );
  }

  async function onSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setPending(true);
    setError(null);
    const result = await apiPost("/appeals", { type, id, statement });
    setPending(false);
    if (!result.ok) return setError(result.error);
    router.refresh();
  }

  return (
    <form onSubmit={onSubmit} className="mt-3 space-y-3">
      <Field label="Pourquoi la décision te semble injuste" htmlFor={`appeal-${type}-${id}`}>
        <textarea
          id={`appeal-${type}-${id}`}
          required
          minLength={10}
          maxLength={3000}
          rows={4}
          value={statement}
          onChange={(event) => setStatement(event.target.value)}
          className={inputClass}
        />
      </Field>
      <FormMessage error={error} />
      <div className="flex gap-3">
        <SubmitButton pending={pending}>Envoyer l&apos;appel</SubmitButton>
        <button type="button" onClick={() => setOpen(false)} className={secondaryButtonClass}>
          Annuler
        </button>
      </div>
    </form>
  );
}

/** Reprendre sa solution : à compléter, ou validée (plus de 20 % de changement la renvoie en relecture). */
export function ReviseSolution({
  solutionId,
  exerciseId,
  validated,
}: {
  solutionId: number;
  exerciseId: number;
  validated: boolean;
}) {
  const router = useRouter();
  const [open, setOpen] = useState(false);
  const [picked, setPicked] = useState<PickedPhotos>(NO_PHOTOS);
  const [error, setError] = useState<string | null>(null);
  const [pending, setPending] = useState(false);

  if (!open) {
    return (
      <button type="button" onClick={() => setOpen(true)} className="lien mt-3 inline-flex min-h-9 items-center">
        {validated ? "Remplacer ma copie" : "Compléter ma copie"}
      </button>
    );
  }

  async function onSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (picked.count === 0 || !picked.token) return setError(PHOTOS_NEEDED);
    setPending(true);
    const saved = await apiPost(`/solutions/${solutionId}/revise`, { photo_upload: picked.token });
    setPending(false);
    if (!saved.ok) return setError(saved.error);
    setOpen(false);
    router.refresh();
  }

  return (
    <form onSubmit={onSubmit} className="mt-3 space-y-4">
      <fieldset className="space-y-2">
        <legend className="font-semibold text-ink-deep">Nouvelles photos de ta copie, complète</legend>
        <p className="text-sm text-mute">
          Elles remplacent les précédentes, et ta solution repart en relecture
          {validated ? "" : ", auprès de trois nouveaux relecteurs"}.
        </p>
        <CopyPhotoPicker source={{ exerciseId }} onChange={setPicked} />
      </fieldset>
      <FormMessage error={error} />
      <div className="flex items-center gap-4">
        <SubmitButton pending={pending}>Envoyer</SubmitButton>
        <button type="button" onClick={() => setOpen(false)} className="text-sm text-mute hover:text-ink">
          Annuler
        </button>
      </div>
    </form>
  );
}

/** Choisir de relire une copie en attente : elle rejoint « mes relectures ». */
/** Prend une copie à relire, et l'ouvre aussitôt dans le poste de correction. */
export function VolunteerButton({ solutionId, label = "Je relis" }: { solutionId: number; label?: string }) {
  const router = useRouter();
  const [error, setError] = useState<string | null>(null);
  const [pending, setPending] = useState(false);
  return (
    <span className="inline-flex items-center gap-2">
      <button
        type="button"
        disabled={pending}
        onClick={async () => {
          setPending(true);
          setError(null);
          const taken = await apiPost<{ id: number }>(`/solutions/${solutionId}/volunteer`);
          if (taken.ok) {
            router.push(`/relectures?copie=${taken.data.id}`);
            // Le menu aussi : il compte les copies à relire.
            return router.refresh();
          }
          setPending(false);
          setError(taken.error);
        }}
        className={secondaryButtonClass}
      >
        {label}
      </button>
      {error && <span role="alert" className="text-sm text-danger-text">{error}</span>}
    </span>
  );
}
