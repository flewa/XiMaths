import { cloneElement, isValidElement } from "react";

import { Icon } from "./Icon";

export const inputClass =
  "w-full rounded-champ border border-hairline-strong bg-surface-soft px-3.5 py-2.5 text-ink outline-none placeholder:text-mute focus:border-accent focus:ring-3 focus:ring-accent/20 aria-invalid:border-danger-text";

// Trois tailles de bouton sur tout le site : petit, moyen (par défaut) et grand (l'action unique
// d'un écran d'accueil). Plein, couleur de craie : ce que l'élève vient faire. Encadré : le reste.
// Tous s'enfoncent un peu sous le doigt.
const button =
  "inline-flex items-center justify-center gap-2 rounded-bouton text-center font-semibold leading-tight transition-[scale,background-color,border-color] duration-150 active:not-disabled:scale-[0.965] active:not-disabled:duration-75";
const small = "min-h-9 px-3 py-1 text-sm";
const medium = "min-h-11 px-5 py-2 text-base";
const large = "min-h-13 px-7 py-2.5 text-lg";
const primary =
  "bg-action text-action-ink hover:bg-action-hover disabled:bg-surface-card disabled:text-mute disabled:hover:bg-surface-card";
const secondary =
  "border border-hairline-strong text-ink-deep hover:border-ink hover:bg-hover disabled:border-hairline-strong disabled:text-mute";

export const primaryButtonClass = `${button} ${medium} ${primary}`;
export const largePrimaryButtonClass = `${button} ${large} ${primary}`;
export const secondaryButtonClass = `${button} ${medium} ${secondary}`;
export const smallSecondaryButtonClass = `${button} ${small} ${secondary}`;
export const smallOutlineButtonClass = `${button} ${small} ${secondary}`;
export const dangerButtonClass = `${button} ${medium} bg-danger text-white hover:brightness-90 disabled:bg-surface-card disabled:text-mute`;

/** Une valeur à choisir parmi d'autres (un niveau, un chapitre) : case à cocher ou bouton
 * `aria-pressed`, partout la même forme. */
export const choiceClass =
  "inline-flex min-h-9 cursor-pointer items-center rounded-bouton border border-hairline-strong px-3.5 text-sm text-body hover:text-ink-deep has-checked:border-ink has-checked:bg-selected has-checked:text-ink-deep aria-pressed:border-ink aria-pressed:bg-selected aria-pressed:text-ink-deep disabled:opacity-40 has-focus-visible:outline-2 has-focus-visible:outline-accent has-focus-visible:outline";

/** La même, en case à cocher : toute la surface se clique. */
export function ChoiceChip({
  label,
  ...input
}: { label: string } & Omit<React.InputHTMLAttributes<HTMLInputElement>, "type" | "className">) {
  return (
    <label className={choiceClass}>
      <input type="checkbox" {...input} className="sr-only" />
      {label}
    </label>
  );
}

/** Un champ, son nom, son aide et ce qu'on lui reproche. L'aide et l'erreur sont reliées au champ :
 * un lecteur d'écran les lit en y arrivant. */
export function Field({
  label,
  htmlFor,
  hint,
  error,
  children,
}: {
  label: string;
  htmlFor?: string;
  hint?: string;
  error?: string;
  children: React.ReactNode;
}) {
  const hintId = hint && htmlFor ? `${htmlFor}-aide` : undefined;
  const errorId = error && htmlFor ? `${htmlFor}-erreur` : undefined;
  const described = [errorId, hintId].filter(Boolean).join(" ");
  const control =
    described && isValidElement<React.AriaAttributes>(children)
      ? cloneElement(children, { "aria-describedby": described, ...(error ? { "aria-invalid": true } : {}) })
      : children;
  return (
    <div className="space-y-1.5">
      <label htmlFor={htmlFor} className="block font-semibold text-ink-deep">
        {label}
      </label>
      {control}
      {error && (
        <p id={errorId} role="alert" className="flex gap-1.5 text-sm text-danger-text">
          <Icon name="alert" size={16} className="mt-0.5 shrink-0" />
          {error}
        </p>
      )}
      {hint && (
        <p id={hintId} className="text-sm text-mute">
          {hint}
        </p>
      )}
    </div>
  );
}

export function FormMessage({ error, success }: { error?: string | null; success?: string | null }) {
  if (error) {
    return (
      <p role="alert" className="flex gap-2 rounded-lg bg-accent-soft px-3 py-2 text-danger-text">
        <Icon name="alert" className="mt-0.5" />
        {error}
      </p>
    );
  }
  if (success) {
    return (
      <p role="status" className="flex gap-2 rounded-lg bg-surface-soft px-3 py-2">
        <Icon name="check" className="mt-0.5 text-success" />
        {success}
      </p>
    );
  }
  return null;
}

/** Case à cocher avec son libellé, à la couleur du site. */
export function Checkbox({
  checked,
  onChange,
  name,
  children,
}: {
  checked: boolean;
  onChange: (checked: boolean) => void;
  name?: string;
  children: React.ReactNode;
}) {
  return (
    <label className="flex cursor-pointer gap-2.5">
      <input
        type="checkbox"
        name={name}
        checked={checked}
        onChange={(event) => onChange(event.target.checked)}
        className="shrink-0"
      />
      <span>{children}</span>
    </label>
  );
}

export function SubmitButton({
  pending,
  danger = false,
  children,
}: {
  pending: boolean;
  danger?: boolean;
  children: React.ReactNode;
}) {
  return (
    <button type="submit" disabled={pending} className={danger ? dangerButtonClass : primaryButtonClass}>
      <PendingLabel pending={pending}>{children}</PendingLabel>
    </button>
  );
}

/** Le texte d'un bouton, et « Un instant… » à sa place pendant l'envoi : le bouton garde sa taille,
 * et ce qui l'entoure ne bouge pas. */
export function PendingLabel({ pending, children }: { pending: boolean; children: React.ReactNode }) {
  return (
    <span className="relative inline-flex items-center justify-center">
      <span className={pending ? "invisible" : undefined}>{children}</span>
      {pending && <span className="absolute whitespace-nowrap">Un instant…</span>}
    </span>
  );
}
