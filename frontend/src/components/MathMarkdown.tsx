import { renderMarkdown } from "@/lib/markdown";
import { preloadTextFonts } from "@/lib/polices";

/** Markdown et LaTeX, rendus côté serveur. Le texte arrive déjà composé (lib/markdown.ts) : React
 * n'a pas à relire, au chargement, les milliers de morceaux de ses formules. */
export function MathMarkdown({ children, headingIds }: { children: string; headingIds?: string[] }) {
  preloadTextFonts(children);
  return <div className="math-markdown" dangerouslySetInnerHTML={{ __html: renderMarkdown(children, headingIds) }} />;
}
