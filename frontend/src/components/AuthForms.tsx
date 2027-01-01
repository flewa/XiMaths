"use client";

import Link from "@/components/Link";
import { useRouter } from "next/navigation";
import { useEffect, useRef, useState } from "react";

import { noterInscription } from "@/lib/annonces";
import type { Level } from "@/lib/api";
import { apiPost } from "@/lib/client-api";
import { keptCopy } from "@/lib/kept-copy";
import { useFailure } from "@/lib/use-failure";

import { Field, FormMessage, SubmitButton, inputClass, primaryButtonClass } from "./Form";
import { LevelOptions } from "./LevelOptions";
import { PasswordInput } from "./PasswordInput";

export function LoginForm({ next }: { next: string }) {
  const router = useRouter();
  const [error, setError] = useState<string | null>(null);
  const [pending, setPending] = useState(false);

  async function onSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const form = new FormData(event.currentTarget);
    setPending(true);
    const result = await apiPost("/auth/login", {
      login: form.get("login"),
      password: form.get("password"),
    });
    // Le bouton reste en attente jusqu'à l'arrivée de la page : rien ne dit sinon que c'est bon.
    if (!result.ok) {
      setPending(false);
      return setError(result.error);
    }
    router.push(next);
    router.refresh();
  }

  return (
    <form onSubmit={onSubmit} className="space-y-5">
      <Field label="Pseudo ou email" htmlFor="login">
        <input id="login" name="login" required autoComplete="username" className={inputClass} />
      </Field>
      <Field label="Mot de passe" htmlFor="password">
        <PasswordInput
          id="password"
          name="password"
          required
          autoComplete="current-password"
        />
      </Field>
      <FormMessage error={error} />
      <SubmitButton pending={pending}>Se connecter</SubmitButton>
      <p className="flex flex-wrap gap-x-6 gap-y-1">
        <Link href="/mot-de-passe-oublie" className="lien inline-flex min-h-8 items-center">
          Mot de passe oublié ?
        </Link>
        <Link
          href={next === "/" ? "/inscription" : `/inscription?suivant=${encodeURIComponent(next)}`}
          className="lien inline-flex min-h-8 items-center"
        >
          Créer un compte
        </Link>
      </p>
    </form>
  );
}

/** Lien vers la connexion Google : une simple navigation, le serveur fait l'aller-retour. */
export function GoogleButton({ next }: { next: string }) {
  return (
    <a
      href={`/api/auth/google/start?next=${encodeURIComponent(next)}`}
      className="flex h-11 w-full items-center justify-center gap-2.5 rounded-bouton border border-hairline-strong bg-surface-soft font-semibold text-ink-deep hover:border-ink"
    >
      {/* Le « G » de Google, dans ses couleurs : c'est ce que ses règles de marque demandent. */}
      <svg aria-hidden="true" width="18" height="18" viewBox="0 0 48 48">
        <path
          fill="#EA4335"
          d="M24 9.5c3.54 0 6.71 1.22 9.21 3.6l6.85-6.85C35.9 2.38 30.47 0 24 0 14.62 0 6.51 5.38 2.56 13.22l7.98 6.19C12.43 13.72 17.74 9.5 24 9.5z"
        />
        <path
          fill="#4285F4"
          d="M46.98 24.55c0-1.57-.15-3.09-.38-4.55H24v9.02h12.94c-.58 2.96-2.26 5.48-4.78 7.18l7.73 6c4.51-4.18 7.09-10.36 7.09-17.65z"
        />
        <path
          fill="#FBBC05"
          d="M10.53 28.59c-.48-1.45-.76-2.99-.76-4.59s.27-3.14.76-4.59l-7.98-6.19C.92 16.46 0 20.12 0 24c0 3.88.92 7.54 2.56 10.78l7.97-6.19z"
        />
        <path
          fill="#34A853"
          d="M24 48c6.48 0 11.93-2.13 15.89-5.81l-7.73-6c-2.15 1.45-4.92 2.3-8.16 2.3-6.26 0-11.57-4.22-13.47-9.91l-7.98 6.19C6.51 42.62 14.62 48 24 48z"
        />
      </svg>
      Continuer avec Google
    </a>
  );
}

export function ForgotPasswordForm() {
  const [sent, setSent] = useState(false);
  const failure = useFailure(["email"]);
  const [pending, setPending] = useState(false);

  async function onSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setPending(true);
    const result = await apiPost("/auth/password-reset", { email: new FormData(event.currentTarget).get("email") });
    setPending(false);
    if (result.ok) setSent(true);
    else failure.fail(result);
  }

  if (sent) {
    return (
      <FormMessage success="Si un compte existe avec cette adresse, un lien vient d'y être envoyé. Il est valable 3 jours." />
    );
  }
  return (
    <form onSubmit={onSubmit} className="space-y-5">
      <Field label="Adresse email" htmlFor="email" error={failure.of("email")}>
        <input id="email" name="email" type="email" required autoComplete="email" className={inputClass} />
      </Field>
      <FormMessage error={failure.general} />
      <SubmitButton pending={pending}>Recevoir un lien</SubmitButton>
    </form>
  );
}

export function ResetPasswordForm({ uid, token }: { uid: string; token: string }) {
  const [done, setDone] = useState(false);
  const failure = useFailure(["password"]);
  const [pending, setPending] = useState(false);

  async function onSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setPending(true);
    const result = await apiPost("/auth/password-reset/confirm", {
      uid,
      token,
      password: new FormData(event.currentTarget).get("password"),
    });
    setPending(false);
    if (result.ok) setDone(true);
    else failure.fail(result);
  }

  if (done) {
    return (
      <div className="space-y-5">
        <FormMessage success="Mot de passe changé." />
        <Link href="/connexion" className="underline underline-offset-4">
          Se connecter
        </Link>
      </div>
    );
  }
  return (
    <form onSubmit={onSubmit} className="space-y-5">
      <Field label="Nouveau mot de passe" htmlFor="password" error={failure.of("password")} hint="8 caractères au moins ; une phrase est plus sûre qu'un mot.">
        <PasswordInput
          id="password"
          name="password"
          required
          minLength={8}
          autoComplete="new-password"
        />
      </Field>
      <FormMessage error={failure.general} />
      <SubmitButton pending={pending}>Changer le mot de passe</SubmitButton>
    </form>
  );
}

export function SignupForm({ levels, next = "/" }: { levels: Level[]; next?: string }) {
  const router = useRouter();
  const failure = useFailure(["username", "email", "password"]);
  const [pending, setPending] = useState(false);

  async function onSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const form = new FormData(event.currentTarget);
    setPending(true);
    const result = await apiPost("/auth/signup", {
      username: form.get("username"),
      email: form.get("email"),
      password: form.get("password"),
      declared_level: form.get("declared_level") || null,
      next,
    });
    if (!result.ok) {
      setPending(false);
      return failure.fail(result);
    }
    noterInscription();
    router.push(next);
    router.refresh();
  }

  return (
    <form onSubmit={onSubmit} className="space-y-5">
      <Field label="Pseudo" htmlFor="username" error={failure.of("username")} hint="Public. Lettres, chiffres, points et tirets.">
        <input
          id="username"
          name="username"
          required
          minLength={3}
          maxLength={30}
          pattern="[\w.\-]+"
          autoComplete="username"
          className={inputClass}
        />
      </Field>
      <Field label="Email" htmlFor="email" error={failure.of("email")} hint="Jamais affiché. Un lien de confirmation t'y sera envoyé.">
        <input id="email" name="email" type="email" required autoComplete="email" className={inputClass} />
      </Field>
      <Field label="Mot de passe" htmlFor="password" error={failure.of("password")} hint="8 caractères au moins.">
        <PasswordInput
          id="password"
          name="password"
          required
          minLength={8}
          autoComplete="new-password"
        />
      </Field>
      <Field label="Ton niveau" htmlFor="declared_level" hint="Sert à te proposer des exercices et des relectures.">
        <select id="declared_level" name="declared_level" defaultValue="" className={inputClass}>
          <option value="">Je préfère ne pas le dire</option>
          <LevelOptions levels={levels} />
        </select>
      </Field>
      <FormMessage error={failure.general} />
      <SubmitButton pending={pending}>Créer mon compte</SubmitButton>
      <p className="text-body">
        Tu as déjà un compte ?{" "}
        <Link
          href={next === "/" ? "/connexion" : `/connexion?suivant=${encodeURIComponent(next)}`}
          className="lien"
        >
          Se connecter
        </Link>
      </p>
    </form>
  );
}

const VERIFICATIONS = {
  principale: { path: "/auth/verify-email", success: "Adresse confirmée : tu peux publier, résoudre et voter." },
  academique: {
    path: "/auth/academic/verify",
    success: "Adresse académique confirmée : le badge « Étudiant vérifié » apparaît sur ton profil.",
  },
};

/** Où mène la page de confirmation : là où le membre en était, sinon aux exercices. */
function nextLabel(next: string, kept: boolean) {
  if (kept) return "Envoyer ma copie";
  if (next.startsWith("/exercices/")) return "Revenir à l'exercice";
  if (next.startsWith("/defi")) return "Voir le défi du jour";
  return next === "/" ? "Choisir un exercice" : "Continuer";
}

export function VerifyEmail({
  token,
  kind = "principale",
  next = "/",
  signedIn = true,
}: {
  token: string;
  kind?: keyof typeof VERIFICATIONS;
  next?: string;
  /** Le lien peut s'ouvrir dans un autre navigateur que celui de l'inscription. */
  signedIn?: boolean;
}) {
  const router = useRouter();
  const [kept, setKept] = useState(false);
  const [state, setState] = useState<{ ok: boolean; message: string } | null>(null);
  const sent = useRef(false);

  useEffect(() => {
    // Un seul envoi, même quand React monte l'effet deux fois en développement.
    if (sent.current) return;
    sent.current = true;
    const { path, success } = VERIFICATIONS[kind];
    apiPost(path, { token }).then((result) => {
      setState(result.ok ? { ok: true, message: success } : { ok: false, message: result.error });
      if (result.ok) router.refresh();
    });
  }, [token, kind, router]);

  useEffect(() => {
    const exercise = /^\/exercices\/(\d+)/.exec(next);
    if (exercise) void keptCopy(Number(exercise[1])).then((files) => setKept(files.length > 0));
  }, [next]);

  if (!state) return <p className="text-mute">Vérification en cours…</p>;
  return (
    <div className="space-y-5">
      <FormMessage error={state.ok ? null : state.message} success={state.ok ? state.message : null} />
      {kind === "academique" ? (
        <Link href="/reglages" className="lien">
          Revenir aux réglages
        </Link>
      ) : !signedIn ? (
        <Link href={`/connexion?suivant=${encodeURIComponent(next)}`} className={primaryButtonClass}>
          Me connecter
        </Link>
      ) : state.ok ? (
        <Link href={next} className={primaryButtonClass}>
          {nextLabel(next, kept)}
        </Link>
      ) : (
        <Link href={next} className="lien">
          {nextLabel(next, false)}
        </Link>
      )}
    </div>
  );
}
