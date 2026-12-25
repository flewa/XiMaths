import type { Metadata } from "next";
import { redirect } from "next/navigation";

import { ChoixNiveau } from "@/components/ChoixNiveau";
import { PageFigure } from "@/components/MathFigure";
import { fetchLevels, fetchMe } from "@/lib/api";
import { safeNext } from "@/lib/safe-next";

export const metadata: Metadata = { title: "Ton niveau", robots: { index: false } };

/** Après une première connexion avec Google, qui ne dit pas le niveau d'études. */
export default async function WelcomePage({ searchParams }: { searchParams: Promise<{ suivant?: string }> }) {
  const next = safeNext((await searchParams).suivant);
  const [me, levels] = await Promise.all([fetchMe(), fetchLevels()]);
  if (!me) redirect(`/connexion?suivant=${encodeURIComponent(next)}`);
  if (me.declared_level) redirect(next);
  return (
    <>
      <PageFigure name="accueil" whole />
      <div className="max-w-[34rem] lg:min-h-[70svh]">
        <h1>Quel est ton niveau&nbsp;?</h1>
        <p className="mb-9 mt-5 text-lg text-body">
          On te propose des exercices à ta portée, et des copies que tu peux relire. Tu pourras le changer dans les
          réglages.
        </p>
        <ChoixNiveau levels={levels} next={next} />
      </div>
    </>
  );
}
