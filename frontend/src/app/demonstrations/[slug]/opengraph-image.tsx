import { fetchCourseNote, nullOnError } from "@/lib/api";
import { OG_CONTENT_TYPE, OG_SIZE, fallbackCard, ogCard } from "@/lib/og-card";

export const alt = "Démonstration d'un théorème de maths sur XiMaths";
export const size = OG_SIZE;
export const contentType = OG_CONTENT_TYPE;

export default async function Image({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  const proof = await fetchCourseNote(slug).catch(nullOnError);
  if (!proof) return fallbackCard();
  return ogCard({
    eyebrow: `Démonstration · ${proof.programs}`,
    title: proof.title,
    detail: "Énoncé, idée de la preuve et démonstration complète",
  });
}
