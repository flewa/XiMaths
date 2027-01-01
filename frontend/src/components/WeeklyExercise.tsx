"use client";

import Link from "@/components/Link";
import { useState, type FormEvent } from "react";

import type { Level } from "@/lib/api";
import { apiPost } from "@/lib/client-api";
import { useFailure } from "@/lib/use-failure";

import { Field, FormMessage, SubmitButton, inputClass } from "./Form";
import { LevelOptions } from "./LevelOptions";

/** S'abonner à l'exercice de la semaine : une adresse, un niveau, et un lien à confirmer. */
export function WeeklyExerciseForm({ levels, level }: { levels: Level[]; level?: string }) {
  const [sent, setSent] = useState(false);
  const [pending, setPending] = useState(false);
  const failure = useFailure(["email", "level"]);

  async function onSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const form = new FormData(event.currentTarget);
    setPending(true);
    const result = await apiPost("/weekly-exercise", { email: form.get("email"), level: form.get("level") });
    setPending(false);
    if (result.ok) setSent(true);
    else failure.fail(result);
  }

  if (sent) {
    return (
      <FormMessage success="Regarde ta boîte mail : un lien t'attend pour confirmer. Il est valable 7 jours. Rien ne part avant." />
    );
  }
  return (
    <form onSubmit={onSubmit} className="space-y-5">
      <Field label="Niveau" htmlFor="semaine-niveau" error={failure.of("level")}>
        <select id="semaine-niveau" name="level" required defaultValue={level ?? ""} className={inputClass}>
          <option value="" disabled>
            Choisir
          </option>
          <LevelOptions levels={levels} />
        </select>
      </Field>
      <Field label="Adresse email" htmlFor="semaine-email" error={failure.of("email")}>
        <input id="semaine-email" name="email" type="email" required autoComplete="email" className={inputClass} />
      </Field>
      <FormMessage error={failure.general} />
      <SubmitButton pending={pending}>Recevoir l&apos;exercice de la semaine</SubmitButton>
    </form>
  );
}

/** Confirmer l'abonnement. Un bouton, et non l'ouverture du lien : certaines messageries ouvrent
 * d'elles-mêmes tous les liens reçus, et abonneraient sans accord. */
export function WeeklyExerciseConfirm({ token }: { token: string }) {
  const [pending, setPending] = useState(false);
  const [state, setState] = useState<{ level: string } | { error: string } | null>(null);

  async function confirm() {
    setPending(true);
    const result = await apiPost<{ level: string }>("/weekly-exercise/confirm", { token });
    setPending(false);
    setState(result.ok ? { level: result.data.level } : { error: result.error });
  }

  if (state && "level" in state) {
    return (
      <div className="space-y-5">
        <FormMessage success={`C'est noté : un exercice de ${state.level} t'arrivera chaque lundi matin.`} />
        <Link href="/exercices" className="lien inline-flex min-h-9 items-center">
          Voir les exercices
        </Link>
      </div>
    );
  }
  return (
    <form
      onSubmit={(event) => {
        event.preventDefault();
        void confirm();
      }}
      className="space-y-5"
    >
      <FormMessage error={state?.error} />
      <SubmitButton pending={pending}>Confirmer mon inscription</SubmitButton>
    </form>
  );
}
