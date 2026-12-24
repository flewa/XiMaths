import { fetchCourseNote, fetchTopics, nullOnError } from "@/lib/api";
import { isFormulaSheet } from "@/lib/course-notes";
import { pdfPath } from "@/lib/fiches-pdf";
import { figureChapter } from "@/lib/figures";
import { OG_CONTENT_TYPE, OG_SIZE, fallbackCard, ogCard } from "@/lib/og-card";

export const alt = "Fiche de cours de maths sur XiMaths";
export const size = OG_SIZE;
export const contentType = OG_CONTENT_TYPE;

export default async function Image({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  const [note, topics] = await Promise.all([fetchCourseNote(slug).catch(nullOnError), fetchTopics().catch(() => [])]);
  if (!note) return fallbackCard();
  return ogCard({
    title: note.title,
    details: [
      `${isFormulaSheet(note) ? "Formulaire" : "Résumé de cours"}${pdfPath(note.slug) ? ", avec sa fiche PDF gratuite" : ""}`,
      note.programs,
    ],
    figure: figureChapter(topics, note.topic ? [note.topic] : []),
  });
}
