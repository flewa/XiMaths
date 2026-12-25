import type { Metadata } from "next";
import { notFound, redirect } from "next/navigation";

import { TrainingRoom } from "@/components/Training";
import { fetchMe, fetchTrainingSession } from "@/lib/api";

export const metadata: Metadata = { title: "Session chronométrée" };

type Props = { params: Promise<{ id: string }> };

export default async function TrainingPage({ params }: Props) {
  const { id } = await params;
  const [me, session] = await Promise.all([fetchMe(), fetchTrainingSession(id)]);
  if (!me) redirect(`/connexion?suivant=/entrainement/${id}`);
  if (!session) notFound();
  return <TrainingRoom initial={session} />;
}
