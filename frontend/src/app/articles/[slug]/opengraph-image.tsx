import { fetchCourseNote, nullOnError } from "@/lib/api";
import { OG_CONTENT_TYPE, OG_SIZE, fallbackCard, ogCard } from "@/lib/og-card";

export const alt = "Article de maths sur XiMaths";
export const size = OG_SIZE;
export const contentType = OG_CONTENT_TYPE;

export default async function Image({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  const article = await fetchCourseNote(slug).catch(nullOnError);
  if (!article) return fallbackCard();
  return ogCard({
    eyebrow: `Article · ${article.programs}`,
    title: article.title,
    detail: "Explications pas à pas, exemples et exercices",
  });
}
