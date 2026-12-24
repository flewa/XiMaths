import { fetchExercise, fetchTopics, nullOnError } from "@/lib/api";
import { figureChapter } from "@/lib/figures";
import { OG_CONTENT_TYPE, OG_SIZE, fallbackCard, ogCard } from "@/lib/og-card";

export const alt = "Énoncé d'un exercice de maths sur XiMaths";
export const size = OG_SIZE;
export const contentType = OG_CONTENT_TYPE;

export default async function Image({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const [exercise, topics] = await Promise.all([fetchExercise(id).catch(nullOnError), fetchTopics().catch(() => [])]);
  if (!exercise) return fallbackCard();
  const levels = exercise.levels.length > 0 ? exercise.levels : [exercise.primary_level];
  return ogCard({
    title: exercise.title_text,
    details: [
      [`Exercice de difficulté ${exercise.difficulty} sur 5`, exercise.topics[0]].filter(Boolean).join(", "),
      `${levels.slice(0, 6).join(", ")}${levels.length > 6 ? "…" : ""}`,
    ],
    figure: figureChapter(topics, [...exercise.topics, ...exercise.notions]),
  });
}
