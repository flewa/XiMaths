import { fetchLevels } from "@/lib/api";
import { OG_CONTENT_TYPE, OG_SIZE, fallbackCard, ogCard } from "@/lib/og-card";

export const alt = "Exercices de maths d'un niveau sur XiMaths";
export const size = OG_SIZE;
export const contentType = OG_CONTENT_TYPE;

export default async function Image({ params }: { params: Promise<{ code: string }> }) {
  const { code } = await params;
  const level = (await fetchLevels().catch(() => [])).find((item) => item.code.toLowerCase() === code.toLowerCase());
  if (!level) return fallbackCard();
  return ogCard({
    eyebrow: level.track === "universite" ? "Licence et master" : "Prépa",
    title: `Exercices de maths en ${level.track === "universite" ? level.code : level.name.replace(/^Prépa /, "")}`,
    detail: `${level.name} · ta copie relue par trois étudiants`,
  });
}
