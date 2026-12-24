import { fetchTopics } from "@/lib/api";
import { figureChapter } from "@/lib/figures";
import { plural } from "@/lib/labels";
import { OG_CONTENT_TYPE, OG_SIZE, fallbackCard, ogCard } from "@/lib/og-card";
import { ofChapter } from "@/lib/seo-pages";

export const alt = "Exercices de maths d'un chapitre sur XiMaths";
export const size = OG_SIZE;
export const contentType = OG_CONTENT_TYPE;

export default async function Image({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  const topics = await fetchTopics().catch(() => []);
  const topic = topics.find((item) => item.slug === slug);
  if (!topic) return fallbackCard();
  return ogCard({
    title: `Exercices ${ofChapter(topic.name)}`,
    details: [`${plural(topic.exercises, "exercice")}, de la L1 au M2 et en prépa`, "Ta copie relue par trois étudiants"],
    figure: figureChapter(topics, [topic.slug]),
  });
}
