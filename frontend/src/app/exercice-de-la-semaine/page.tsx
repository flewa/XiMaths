import type { Metadata } from "next";
import Link from "@/components/Link";

import { WeeklyExerciseConfirm, WeeklyExerciseForm } from "@/components/WeeklyExercise";
import { fetchLevels } from "@/lib/api";

const DESCRIPTION = "Un exercice de maths de ton niveau, de la L1 au master et en prépa, chaque lundi par email. Gratuit, sans compte.";

export const metadata: Metadata = {
  title: "L'exercice de maths de la semaine, par email",
  description: DESCRIPTION,
  alternates: { canonical: "/exercice-de-la-semaine" },
};

export default async function WeeklyExercisePage({
  searchParams,
}: {
  searchParams: Promise<{ confirmer?: string; niveau?: string }>;
}) {
  const { confirmer, niveau } = await searchParams;
  if (confirmer) {
    return (
      <div className="max-w-[27rem]">
        <h1>Une dernière étape</h1>
        <p className="mt-5 text-lg text-body">Confirme que tu veux recevoir un exercice chaque lundi.</p>
        <div className="mt-6">
          <WeeklyExerciseConfirm token={confirmer} />
        </div>
      </div>
    );
  }
  const levels = await fetchLevels();
  return (
    <div className="max-w-[32rem]">
      <h1>L&apos;exercice de la semaine</h1>
      <p className="mt-5 text-lg text-body">
        Chaque lundi matin, un exercice de ton niveau dans ta boîte mail. Pas besoin de compte.
      </p>
      <div className="mt-8">
        <WeeklyExerciseForm levels={levels} level={levels.find((level) => level.code === niveau)?.code} />
      </div>
      <p className="mt-8 text-sm text-mute">
        Ton adresse ne sert qu&apos;à cet envoi. Un lien dans chaque email te désabonne et l&apos;efface.{" "}
        <Link href="/confidentialite" className="lien">
          Confidentialité
        </Link>
      </p>
    </div>
  );
}
