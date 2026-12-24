import type { Metadata } from "next";
import { redirect } from "next/navigation";

import { ApiUnavailable, logApiError } from "@/components/ExerciseMeta";
import { ExerciseForm } from "@/components/ExerciseForm";
import { VerifyEmailNotice } from "@/components/AccountControls";
import { fetchLevels, fetchMe, fetchTopics } from "@/lib/api";

export const metadata: Metadata = { title: "Publier un exercice" };

export default async function NewExercisePage() {
  let data;
  try {
    data = await Promise.all([fetchMe(), fetchLevels(), fetchTopics()]);
  } catch (error) {
    logApiError(error);
    return <ApiUnavailable />;
  }
  const [me, levels, topics] = data;
  if (!me) redirect("/connexion?suivant=/exercices/nouveau");

  return (
    <>
      <h1>Publier un exercice</h1>
      <p className="mt-5 max-w-[58ch] text-lg text-body">
        Tu gagnes 5 points quand un autre membre le résout pour la première fois, puis 3 points par membre qui le
        résout.
      </p>
      <div className="mt-10 max-w-[48rem]">
        {me.email_verified ? (
          <ExerciseForm levels={levels} topics={topics} defaultLevel={me.declared_level} />
        ) : (
          <VerifyEmailNotice email={me.email} action="publier un exercice" />
        )}
      </div>
    </>
  );
}
