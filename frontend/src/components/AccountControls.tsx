"use client";

import { usePathname, useRouter } from "next/navigation";
import { useEffect, useState } from "react";

import { apiPost } from "@/lib/client-api";
import { keptCopy } from "@/lib/kept-copy";

import { Icon } from "./Icon";

export function LogoutButton({
  className = "text-mute hover:text-ink",
  children = "Déconnexion",
}: {
  className?: string;
  children?: React.ReactNode;
}) {
  const router = useRouter();
  return (
    <button
      type="button"
      className={className}
      onClick={async () => {
        await apiPost("/auth/logout");
        router.push("/");
        router.refresh();
      }}
    >
      {children}
    </button>
  );
}

/** Masquer ou réafficher sa présence dans les classements. */
export function LeaderboardVisibility({ visible }: { visible: boolean }) {
  const router = useRouter();
  const [error, setError] = useState<string | null>(null);
  return (
    <p className="text-sm text-mute">
      {visible ? "Tu apparais dans les classements." : "Ta présence dans les classements est masquée."}{" "}
      <button
        type="button"
        className="font-medium underline underline-offset-4"
        onClick={async () => {
          const result = await apiPost("/auth/leaderboard-visibility", { visible: !visible });
          if (result.ok) router.refresh();
          else setError(result.error);
        }}
      >
        {visible ? "Masquer ma présence" : "Réapparaître"}
      </button>
      {error && <span role="alert"> {error}</span>}
    </p>
  );
}

export function VerifyBanner({ email }: { email: string }) {
  const [message, setMessage] = useState<string | null>(null);
  return (
    <div className="print-hidden bg-accent-soft">
      <p className="mx-auto flex max-w-[88rem] gap-2.5 px-5 py-2.5 text-sm leading-relaxed sm:px-10">
        <Icon name="alert" size={18} className="mt-0.5 text-accent-text" />
        <span>
          Confirme ton adresse <strong>{email}</strong> pour publier, résoudre et voter : le lien
          t&apos;a été envoyé par email.{" "}
          {message ?? (
            <button
              type="button"
              className="font-medium underline underline-offset-4"
              onClick={async () => {
                const result = await apiPost("/auth/resend-verification");
                setMessage(result.ok ? "Email renvoyé." : result.error);
              }}
            >
              Renvoyer l&apos;email
            </button>
          )}
        </span>
      </p>
    </div>
  );
}

/** Sur place, là où l'action est bloquée : l'adresse à confirmer et de quoi renvoyer le lien.
 * Le bandeau du haut dit la même chose, mais il est sorti de l'écran quand on arrive ici. */
export function VerifyEmailNotice({
  email,
  action,
  compact = false,
  next,
  exerciseId,
}: {
  email: string;
  action: string;
  compact?: boolean;
  /** Où le lien de l'email ramène ; par défaut, la page où l'on est. */
  next?: string;
  /** L'exercice dont une copie, photographiée avant d'avoir un compte, attend dans ce navigateur. */
  exerciseId?: number;
}) {
  const router = useRouter();
  const path = usePathname();
  const [message, setMessage] = useState<string | null>(null);
  const [kept, setKept] = useState(0);

  useEffect(() => {
    if (exerciseId === undefined) return;
    let live = true;
    void keptCopy(exerciseId).then((files) => {
      if (live) setKept(files.length);
    });
    return () => {
      live = false;
    };
  }, [exerciseId]);

  // Le lien s'ouvre souvent dans un autre onglet : au retour sur celui-ci, la page est à jour.
  useEffect(() => {
    const refresh = () => {
      if (document.visibilityState === "visible") router.refresh();
    };
    document.addEventListener("visibilitychange", refresh);
    return () => document.removeEventListener("visibilitychange", refresh);
  }, [router]);

  const resend = async () => {
    const result = await apiPost("/auth/resend-verification", { next: next ?? path });
    setMessage(result.ok ? `Email renvoyé à ${email}. Pense à regarder dans les indésirables.` : result.error);
  };
  // Une ligne, quand le cadre complet est déjà plus haut sur la même page.
  if (compact) {
    return (
      <p className="text-body">
        Confirme ton adresse email pour {action}.{" "}
        {message ? (
          <span role="status">{message}</span>
        ) : (
          <button type="button" className="font-medium underline underline-offset-4" onClick={resend}>
            Renvoyer l&apos;email
          </button>
        )}
      </p>
    );
  }
  return (
    <div className="rounded-xl bg-accent-soft px-4 py-3 leading-relaxed">
      <p className="flex gap-2.5">
        <Icon name="alert" size={18} className="mt-1 shrink-0 text-accent-text" />
        <span>
          Confirme ton adresse <strong>{email}</strong> pour {action} : clique sur le lien reçu par email.
        </span>
      </p>
      {kept > 0 && (
        <p className="mt-2 pl-7">
          {kept > 1
            ? "Tes photos sont gardées dans ce navigateur. Ouvre le lien sur cet appareil : tu n'auras plus qu'à les envoyer."
            : "Ta photo est gardée dans ce navigateur. Ouvre le lien sur cet appareil : tu n'auras plus qu'à l'envoyer."}
        </p>
      )}
      <p className="mt-2 pl-7 text-sm">
        {message ? (
          <span role="status">{message}</span>
        ) : (
          <button
            type="button"
            className="inline-flex min-h-8 items-center font-medium underline underline-offset-4"
            onClick={resend}
          >
            Renvoyer l&apos;email
          </button>
        )}
      </p>
    </div>
  );
}
