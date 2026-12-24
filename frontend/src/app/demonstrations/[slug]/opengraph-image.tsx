import { fetchCourseNote, fetchTopics, nullOnError } from "@/lib/api";
import { figureChapter } from "@/lib/figures";
import { OG_CONTENT_TYPE, OG_SIZE, fallbackCard, ogCard } from "@/lib/og-card";

export const alt = "Démonstration d'un théorème de maths sur XiMaths";
export const size = OG_SIZE;
export const contentType = OG_CONTENT_TYPE;

export default async function Image({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  const [proof, topics] = await Promise.all([fetchCourseNote(slug).catch(nullOnError), fetchTopics().catch(() => [])]);
  if (!proof) return fallbackCard();
  return ogCard({
    title: proof.title,
    details: ["Démonstration complète", proof.programs],
    figure: figureChapter(topics, proof.topic ? [proof.topic] : []),
  });
}
