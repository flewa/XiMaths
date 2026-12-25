import type { Metadata } from "next";
import Link from "next/link";
import { redirect } from "next/navigation";

import { GoogleButton, SignupForm } from "@/components/AuthForms";
import { ApiUnavailable, logApiError } from "@/components/ExerciseMeta";
import { PageFigure } from "@/components/MathFigure";
import { MathText } from "@/components/MathText";
import { fetchLevels, fetchMe, fetchProviders } from "@/lib/api";
import { safeNext } from "@/lib/safe-next";
import { signInReason } from "@/lib/sign-in-reason";

export const metadata: Metadata = { title: "Créer un compte" };

export default async function SignupPage({ searchParams }: { searchParams: Promise<{ suivant?: string }> }) {
  // Venu d'un exercice, on y revient une fois le compte créé.
  const next = safeNext((await searchParams).suivant);
  let data;
  try {
    data = await Promise.all([fetchMe(), fetchLevels(), fetchProviders(), signInReason(next)]);
  } catch (error) {
    logApiError(error);
    return <ApiUnavailable />;
  }
  const [me, levels, providers, reason] = data;
  if (me) redirect(next);
  return (
    <>
      <PageFigure name="accueil" whole />
      <div className="max-w-[27rem] lg:min-h-[76svh]">
        <h1>Créer un compte</h1>
        <p className="mt-5 text-lg text-body">
          <MathText>
            {reason ?? "Envoie tes copies, fais-les relire par trois étudiants, et relis celles des autres."}
          </MathText>{" "}
          C&apos;est gratuit et sans publicité.
        </p>
        {providers.google && (
          <div className="mt-8 border-b border-hairline pb-8">
            <GoogleButton next={next} />
          </div>
        )}
        <div className="mt-8">
          <SignupForm levels={levels} next={next} />
        </div>
        <p className="mt-8 text-sm text-mute">
          En créant un compte, tu acceptes les{" "}
          <Link href="/cgu" className="underline underline-offset-4">
            conditions d&apos;utilisation
          </Link>{" "}
          ; tes contributions sont publiées sous licence CC BY-SA 4.0.
        </p>
      </div>
    </>
  );
}
