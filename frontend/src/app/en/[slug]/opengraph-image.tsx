import { englishNote } from "@/lib/english-notes";
import { OG_CONTENT_TYPE, OG_SIZE, fallbackCard, ogCard } from "@/lib/og-card";

export const alt = "A maths formula sheet or proof on XiMaths";
export const size = OG_SIZE;
export const contentType = OG_CONTENT_TYPE;

export default async function Image({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  const note = englishNote(slug);
  if (!note) return fallbackCard();
  // « Abel's lemma: proof » dit déjà ce que c'est.
  const kind = { sheet: "Formula sheet", proof: "Proof", article: "Article" }[note.kind];
  return ogCard({
    title: note.title,
    details: [note.title.toLowerCase().includes(kind.toLowerCase()) ? null : kind, note.levels],
  });
}
