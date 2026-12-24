import { fetchCourseNote, fetchTopics, nullOnError } from "@/lib/api";
import { figureChapter } from "@/lib/figures";
import { OG_CONTENT_TYPE, OG_SIZE, fallbackCard, ogCard } from "@/lib/og-card";

export const alt = "Article de maths sur XiMaths";
export const size = OG_SIZE;
export const contentType = OG_CONTENT_TYPE;

export default async function Image({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  const [article, topics] = await Promise.all([fetchCourseNote(slug).catch(nullOnError), fetchTopics().catch(() => [])]);
  if (!article) return fallbackCard();
  return ogCard({
    title: article.title,
    details: ["Article, avec des exemples et des exercices", article.programs],
    figure: figureChapter(topics, article.topic ? [article.topic] : []),
  });
}
