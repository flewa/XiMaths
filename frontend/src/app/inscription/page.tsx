import type { Metadata } from "next";
import Link from "@/components/Link";
import { redirect } from "next/navigation";

import { GoogleButton, SignupForm } from "@/components/AuthForms";
import { PageFigure } from "@/components/MathFigure";
import { MathText } from "@/components/MathText";
import { fetchLevels, fetchMe, fetchProviders } from "@/lib/api";
import { safeNext } from "@/lib/safe-next";
import { signInReason } from "@/lib/sign-in-reason";

type Search = { searchParams: Promise<{ suivant?: string }> };

export async function generateMetadata({ searchParams }: Search): Promise<Metadata> {
  const { suivant } = await searchParams;
  return {
    title: "Créer un compte",
    description:
      "Crée ton compte XiMaths, gratuit et sans publicité : envoie tes copies de maths, reçois trois avis, et relis celles des autres.",
    alternates: { canonical: "/inscription" },
    // Chaque exercice mène ici avec son adresse de retour : une seule version est à indexer.
    ...(suivant ? { robots: { index: false, follow: true } } : {}),
  };
}

export default async function SignupPage({ searchParams }: Search) {
  // Venu d'un exercice, on y revient une fois le compte créé.
  const next = safeNext((await searchParams).suivant);
  const [me, levels, providers, reason] = await Promise.all([fetchMe(), fetchLevels(), fetchProviders(), signInReason(next)]);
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
