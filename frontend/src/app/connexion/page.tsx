import type { Metadata } from "next";
import { redirect } from "next/navigation";

import { GoogleButton, LoginForm } from "@/components/AuthForms";
import { FormMessage } from "@/components/Form";
import { PageFigure } from "@/components/MathFigure";
import { MathText } from "@/components/MathText";
import { fetchMe, fetchProviders, nullOnError } from "@/lib/api";
import { safeNext } from "@/lib/safe-next";
import { signInReason } from "@/lib/sign-in-reason";

export const metadata: Metadata = { title: "Connexion", robots: { index: false } };

export default async function LoginPage({
  searchParams,
}: {
  searchParams: Promise<{ suivant?: string; erreur?: string }>;
}) {
  const { suivant, erreur } = await searchParams;
  const next = safeNext(suivant);
  if (await fetchMe().catch(nullOnError)) redirect(next);
  const [providers, reason] = await Promise.all([fetchProviders().catch(() => ({ google: false })), signInReason(next)]);
  return (
    <>
      <PageFigure name="accueil" whole />
      <div className="max-w-[27rem] lg:min-h-[76svh]">
        <h1>Connexion</h1>
        {reason && (
          <p className="mt-5 text-lg text-body">
            <MathText>{reason}</MathText>
          </p>
        )}
        {erreur === "google" && (
          <div className="mt-6">
            <FormMessage error="La connexion avec Google n'a pas abouti. Réessaie, ou connecte-toi avec ton mot de passe." />
          </div>
        )}
        {providers.google && (
          <div className="mt-8 border-b border-hairline pb-8">
            <GoogleButton next={next} />
          </div>
        )}
        <div className="mt-8">
          <LoginForm next={next} />
        </div>
      </div>
    </>
  );
}
