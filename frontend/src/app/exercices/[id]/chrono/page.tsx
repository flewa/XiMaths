import type { Metadata } from "next";
import { notFound, redirect } from "next/navigation";

import { ApiUnavailable, logApiError } from "@/components/ExerciseMeta";
import { VerifyEmailNotice } from "@/components/AccountControls";
import { TrainingStart } from "@/components/Training";
import { fetchExercise, fetchMe, fetchTrainingOptions } from "@/lib/api";
import { Trail } from "@/components/Texts";

export const metadata: Metadata = { title: "Entraînement chronométré", robots: { index: false } };

type Props = { params: Promise<{ id: string }> };

const RULES = [
  "Cet entraînement n'est pas classé, et les documents sont autorisés.",
  "Tu as deux pauses. Si tu fermes l'onglet, le chrono s'arrête et la session se reprend.",
  "Tu écris ta copie à la main, sur papier. Au départ, scanne le QR code avec ton téléphone, puis photographie tes pages (3 au plus) avant la fin du temps, avec une minute de grâce.",
  "Le serveur compte le temps et le nombre de fois où tu quittes l'onglet, sans pénalité.",
  "À la fin du temps et de la minute de grâce, les photos arrivées sont rendues automatiquement.",
  "Ta copie part ensuite en relecture, auprès de trois membres tirés au sort.",
];

export default async function TrainingRulesPage({ params }: Props) {
  const { id } = await params;
  let data;
  try {
    data = await Promise.all([fetchMe(), fetchExercise(id), fetchTrainingOptions(id)]);
  } catch (error) {
    logApiError(error);
    return <ApiUnavailable />;
  }
  const [me, exercise, options] = data;
  if (!me) redirect(`/connexion?suivant=/exercices/${id}/chrono`);
  if (!exercise || !options) notFound();

  return (
    <div className="max-w-[640px]">
      <Trail items={[{ href: "/exercices", label: "Tous les exercices" }, { href: `/exercices/${exercise.id}`, label: exercise.title_text }]} />
      <h1>S&apos;entraîner en temps limité</h1>
      <ul className="mt-6 max-w-[62ch] list-disc space-y-2 pl-5 text-body marker:text-stone">
        {RULES.map((rule) => (
          <li key={rule}>{rule}</li>
        ))}
      </ul>
      <div className="panneau mt-10">
        {me.email_verified ? (
          <TrainingStart exerciseId={exercise.id} options={options} />
        ) : (
          <VerifyEmailNotice email={me.email} action="t'entraîner en temps limité" />
        )}
      </div>
    </div>
  );
}
