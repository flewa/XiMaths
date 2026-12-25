"use client";

import { useRouter } from "next/navigation";
import { useState } from "react";

import type { Level, Me } from "@/lib/api";
import { apiPost } from "@/lib/client-api";
import { dateFormat } from "@/lib/labels";
import { DEFAULT_THEME, THEME_COOKIE, type Theme } from "@/lib/site";
import { useFailure } from "@/lib/use-failure";

import { Checkbox, Field, FormMessage, SubmitButton, inputClass } from "./Form";
import { LevelOptions } from "./LevelOptions";
import { PasswordInput } from "./PasswordInput";

export function PreferencesForm({ me, levels }: { me: Me; levels: Level[] }) {
  const router = useRouter();
  const [level, setLevel] = useState(me.declared_level ?? "");
  const [visible, setVisible] = useState(me.leaderboard_visible);
  const [emails, setEmails] = useState(me.email_notifications);
  const [digest, setDigest] = useState(me.weekly_digest);
  const [challenge, setChallenge] = useState(me.daily_challenge_notifications);
  const [result, setResult] = useState<{ error?: string; success?: string }>({});
  const [pending, setPending] = useState(false);

  async function onSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setPending(true);
    const saved = await apiPost("/auth/preferences", {
      declared_level: level,
      leaderboard_visible: visible,
      email_notifications: emails,
      weekly_digest: digest,
      daily_challenge_notifications: challenge,
    });
    setPending(false);
    setResult(saved.ok ? { success: "Réglages enregistrés." } : { error: saved.error });
    if (saved.ok) router.refresh();
  }

  return (
    <form onSubmit={onSubmit} className="space-y-5">
      <Field label="Niveau déclaré" htmlFor="declared_level" hint="Il choisit ton fil d'accueil, tes pairs dans les classements, et les copies que tu peux relire : celles de ton niveau et en dessous.">
        <select id="declared_level" value={level} onChange={(event) => setLevel(event.target.value)} className={inputClass}>
          <option value="">Aucun</option>
          <LevelOptions levels={levels} />
        </select>
      </Field>
      <fieldset className="space-y-2">
        <legend className="font-semibold text-ink-deep">Classements</legend>
        <Checkbox checked={visible} onChange={setVisible}>
          Apparaître dans les classements et montrer mes points sur mon profil
        </Checkbox>
      </fieldset>
      <fieldset className="space-y-2">
        <legend className="font-semibold text-ink-deep">Emails</legend>
        <Checkbox checked={emails} onChange={setEmails}>
          Ce qui me concerne directement
          <span className="block text-sm text-mute">
            Premier avis et résultat d&apos;une copie, retrait d&apos;un contenu, décision de modération, question à mon
            sujet.
          </span>
        </Checkbox>
        <Checkbox checked={digest} onChange={setDigest}>
          Résumé hebdomadaire
          <span className="block text-sm text-mute">Un email le lundi, s&apos;il s&apos;est passé quelque chose.</span>
        </Checkbox>
        <p className="text-sm text-mute">Jamais d&apos;email entre 22 h et 8 h : ils partent à 8 h.</p>
      </fieldset>
      <fieldset className="space-y-2">
        <legend className="font-semibold text-ink-deep">Notifications</legend>
        <Checkbox checked={challenge} onChange={setChallenge}>
          Défi du jour
          <span className="block text-sm text-mute">Une notification à son ouverture, dans mon niveau déclaré.</span>
        </Checkbox>
      </fieldset>
      <FormMessage error={result.error} success={result.success} />
      <SubmitButton pending={pending}>Enregistrer</SubmitButton>
    </form>
  );
}

const THEMES: { value: Theme; label: string }[] = [
  { value: "dark", label: "Sombre" },
  { value: "light", label: "Clair" },
  { value: "system", label: "Comme le système" },
];

function saveThemeCookie(value: Theme) {
  // Le sombre est le thème par défaut : pas besoin de cookie pour lui.
  document.cookie =
    value === DEFAULT_THEME
      ? `${THEME_COOKIE}=; path=/; max-age=0; samesite=lax`
      : `${THEME_COOKIE}=${value}; path=/; max-age=31536000; samesite=lax`;
}

/** Le thème est une préférence d'affichage : un cookie du navigateur, pas un réglage du compte. */
export function ThemeChoice({ current }: { current: Theme }) {
  const router = useRouter();
  const [theme, setTheme] = useState(current);

  function choose(value: Theme) {
    setTheme(value);
    saveThemeCookie(value);
    router.refresh();
  }

  return (
    <fieldset className="space-y-2">
      <legend className="sr-only">Thème</legend>
      {THEMES.map((option) => (
        <label key={option.value} className="flex gap-2">
          <input
            type="radio"
            name="theme"
            value={option.value}
            checked={theme === option.value}
            onChange={() => choose(option.value)}
            className="shrink-0"
          />
          <span>{option.label}</span>
        </label>
      ))}
    </fieldset>
  );
}

export function AcademicEmailForm({ me }: { me: Me }) {
  const [success, setSuccess] = useState<string | null>(null);
  const failure = useFailure(["email"]);
  const [pending, setPending] = useState(false);

  async function onSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const formElement = event.currentTarget;
    const email = String(new FormData(formElement).get("academic_email") ?? "");
    setPending(true);
    const sent = await apiPost("/auth/academic", { email });
    setPending(false);
    if (sent.ok) formElement.reset();
    failure.fail(sent.ok ? null : sent);
    setSuccess(sent.ok ? `Lien envoyé à ${email.trim()} : il est valable 3 jours.` : null);
  }

  return (
    <div className="space-y-4">
      {me.academic_verified_at ? (
        <p>
          Vérifiée le {dateFormat.format(new Date(me.academic_verified_at))}, avec une adresse @{me.academic_domain}.
        </p>
      ) : (
        <p className="text-body">
          Une adresse de ton université ou de ton école donne le badge « Étudiant vérifié ». Elle peut être
          différente de celle de ton compte.
        </p>
      )}
      <form onSubmit={onSubmit} className="space-y-4">
        <Field
          label={me.academic_verified_at ? "Vérifier une autre adresse" : "Adresse académique"}
          htmlFor="academic_email"
          error={failure.of("email")}
          hint="On ne garde pas cette adresse : seulement son domaine, et une empreinte qui l'empêche de servir à un second compte."
        >
          <input
            id="academic_email"
            name="academic_email"
            type="email"
            required
            autoComplete="off"
            placeholder="prenom.nom@etu.univ-exemple.fr"
            className={inputClass}
          />
        </Field>
        <FormMessage error={failure.general} success={success} />
        <SubmitButton pending={pending}>Recevoir le lien</SubmitButton>
      </form>
    </div>
  );
}

export function PasswordForm({ hasPassword }: { hasPassword: boolean }) {
  const [success, setSuccess] = useState<string | null>(null);
  const failure = useFailure(["current_password", "new_password"]);
  const [pending, setPending] = useState(false);

  async function onSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const formElement = event.currentTarget;
    const form = new FormData(formElement);
    setPending(true);
    const saved = await apiPost("/auth/password", {
      current_password: form.get("current_password") ?? "",
      new_password: form.get("new_password"),
    });
    setPending(false);
    if (saved.ok) formElement.reset();
    failure.fail(saved.ok ? null : saved);
    setSuccess(saved.ok ? "Mot de passe changé." : null);
  }

  return (
    <form onSubmit={onSubmit} className="space-y-4">
      {hasPassword ? (
        <Field label="Mot de passe actuel" htmlFor="current_password" error={failure.of("current_password")}>
          <PasswordInput
            id="current_password"
            name="current_password"
            required
            autoComplete="current-password"
          />
        </Field>
      ) : (
        <p className="text-body">Ton compte a été créé avec Google : tu peux aussi choisir un mot de passe.</p>
      )}
      <Field label="Nouveau mot de passe" htmlFor="new_password" error={failure.of("new_password")}>
        <PasswordInput
          id="new_password"
          name="new_password"
          required
          minLength={8}
          autoComplete="new-password"
        />
      </Field>
      <FormMessage error={failure.general} success={success} />
      <SubmitButton pending={pending}>{hasPassword ? "Changer" : "Choisir"} le mot de passe</SubmitButton>
    </form>
  );
}

export function DeleteAccountForm({ hasPassword }: { hasPassword: boolean }) {
  const router = useRouter();
  const failure = useFailure(["confirmation", "password"]);
  const [pending, setPending] = useState(false);

  async function onSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const form = new FormData(event.currentTarget);
    setPending(true);
    const deleted = await apiPost("/auth/delete", {
      confirmation: form.get("confirmation"),
      password: form.get("password") ?? "",
    });
    setPending(false);
    if (!deleted.ok) return failure.fail(deleted);
    // Session fermée côté serveur : l'accueil se recharge en visiteur.
    router.push("/");
    router.refresh();
  }

  return (
    <form onSubmit={onSubmit} className="space-y-4">
      <p className="text-body">
        Tes données personnelles sont effacées. Tes exercices et solutions restent publiés, sans ton pseudo,
        comme le prévoit leur licence. C&apos;est définitif.
      </p>
      <Field label="Écris SUPPRIMER pour confirmer" htmlFor="confirmation" error={failure.of("confirmation")}>
        <input id="confirmation" name="confirmation" required autoComplete="off" className={inputClass} />
      </Field>
      {hasPassword && (
        <Field label="Mot de passe" htmlFor="delete_password" error={failure.of("password")}>
          <PasswordInput
            id="delete_password"
            name="password"
            required
            autoComplete="current-password"
          />
        </Field>
      )}
      <FormMessage error={failure.general} />
      <SubmitButton pending={pending} danger>
        Supprimer mon compte
      </SubmitButton>
    </form>
  );
}
