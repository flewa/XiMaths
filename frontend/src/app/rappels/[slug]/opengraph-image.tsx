import { fetchCourseNote, nullOnError } from "@/lib/api";
import { isFormulaSheet } from "@/lib/course-notes";
import { pdfPath } from "@/lib/fiches-pdf";
import { OG_CONTENT_TYPE, OG_SIZE, fallbackCard, ogCard } from "@/lib/og-card";

export const alt = "Fiche de cours de maths sur XiMaths";
export const size = OG_SIZE;
export const contentType = OG_CONTENT_TYPE;

export default async function Image({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  const note = await fetchCourseNote(slug).catch(nullOnError);
  if (!note) return fallbackCard();
  return ogCard({
    eyebrow: `${isFormulaSheet(note) ? "Formulaire" : "Résumé de cours"} · ${note.programs}`,
    title: note.title,
    detail: pdfPath(note.slug) ? "Fiche de révision en PDF, gratuite" : (note.topic_name ?? undefined),
  });
}
