import type { Metadata } from "next";
import Link from "@/components/Link";

import { FormMessage } from "@/components/Form";

export const metadata: Metadata = { title: "Désabonnement", robots: { index: false } };

export default async function UnsubscribedPage({ searchParams }: { searchParams: Promise<{ ok?: string; exercice?: string }> }) {
  const { ok, exercice } = await searchParams;
  return (
    <div className="max-w-[27rem]">
      <h1>Désabonnement</h1>
      <div className="mt-6 space-y-4">
        {exercice ? (
          <FormMessage success="C'est fait : tu ne recevras plus l'exercice de la semaine, et ton adresse est effacée." />
        ) : ok ? (
          <FormMessage success="C'est fait : tu ne recevras plus d'emails de XiMaths, ni immédiats ni résumés." />
        ) : (
          <FormMessage error="Ce lien n'est pas valable. Tu peux régler tes emails dans les réglages." />
        )}
        <Link href={exercice ? "/exercices" : "/reglages"} className="block underline underline-offset-4">
          {exercice ? "Voir les exercices" : "Régler mes emails"}
        </Link>
      </div>
    </div>
  );
}
