import { fetchExercise, nullOnError } from "@/lib/api";
import { OG_CONTENT_TYPE, OG_SIZE, fallbackCard, ogCard } from "@/lib/og-card";

export const alt = "Énoncé d'un exercice de maths sur XiMaths";
export const size = OG_SIZE;
export const contentType = OG_CONTENT_TYPE;

export default async function Image({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const exercise = await fetchExercise(id).catch(nullOnError);
  if (!exercise) return fallbackCard();
  const levels = exercise.levels.length > 0 ? exercise.levels : [exercise.primary_level];
  const subject = [...exercise.notions, ...exercise.topics][0];
  return ogCard({
    eyebrow: `Exercice · ${levels.slice(0, 5).join(", ")}${levels.length > 5 ? "…" : ""}`,
    title: exercise.title_text,
    detail: [subject, `difficulté ${exercise.difficulty}/5`].filter(Boolean).join(" · "),
  });
}
