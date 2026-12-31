import { fetchSitemap } from "@/lib/api";
import { englishNotes, englishPath } from "@/lib/english-notes";
import { pdfPath } from "@/lib/fiches-pdf";
import { guidePath, guides, toolPath, tools } from "@/lib/guides";
import { plural } from "@/lib/labels";
import { chapterPath, levelPath } from "@/lib/seo-pages";
import { SITE_DESCRIPTION, SITE_URL } from "@/lib/site";

// /llms.txt : le site présenté aux assistants (ChatGPT, Perplexity, Claude…) qui le lisent
// pour répondre, au format proposé sur llmstxt.org. Construit à chaque lecture, comme le
// plan du site : l'API n'est pas joignable pendant le build.
export const dynamic = "force-dynamic";

function link(title: string, path: string, note?: string) {
  return `- [${title}](${SITE_URL}${path})${note ? ` : ${note}` : ""}`;
}

export async function GET() {
  const lines = [
    "# XiMaths",
    "",
    `> ${SITE_DESCRIPTION}`,
    "",
    "XiMaths est un site gratuit et sans publicité, en français. Les étudiants de prépa (MPSI, MP2I, PCSI, PTSI, MP, MPI, PSI, PC, PT, BCPST, ECG, B/L) et de licence ou de master cherchent les exercices à la main, envoient une photo de leur copie, et trois autres étudiants la relisent. Le site propose aussi des résumés de cours, des fiches de révision en PDF et des démonstrations des grands théorèmes.",
    "",
    "## Pages principales",
    "",
    link("Tous les exercices", "/exercices", "énoncés avec indications, filtrables par niveau et par chapitre ; certains ont un corrigé, lisible avec un compte gratuit"),
    link("Exercices par chapitre", "/chapitres"),
    link("Cours", "/rappels", "résumés de cours de prépa et de licence, chapitre par chapitre"),
    link("Fiches de révision en PDF", "/fiches-revision", "formulaires et résumés de cours à imprimer, deux pages au plus"),
    link("Démonstrations", "/demonstrations", "les grands théorèmes prouvés pas à pas"),
    link("Défi du jour", "/defi", "un exercice chronométré par niveau, chaque jour"),
    link("Exercice de la semaine", "/exercice-de-la-semaine", "un exercice par email chaque lundi, sans compte"),
    link("Pour les professeurs", "/professeurs", "donner des exercices en lien, imprimer les fiches, reprendre un énoncé"),
  ];
  lines.push(
    "",
    "## Réviser",
    "",
    ...guides().map((guide) => link(guide.title, guidePath(guide.slug), guide.levels.join(", "))),
    ...tools().map((tool) => link(tool.title, toolPath(tool.slug), "outil de calcul exact, étapes écrites")),
    "",
    "## In English",
    "",
    link("Maths formula sheets and proofs", "/en"),
    ...englishNotes().map((note) => link(note.title, englishPath(note.slug), note.levels)),
  );
  try {
    const { levels, topics, courseNotes, demonstrations, articles } = await fetchSitemap();
    lines.push("", "## Exercices par niveau", "", ...levels.map((level) => link(level.name, levelPath(level.code))));
    const chapters = topics.filter((topic) => topic.parent === null && topic.exercises > 0);
    lines.push(
      "",
      "## Exercices par chapitre",
      "",
      ...chapters.map((topic) => link(topic.name, chapterPath(topic.slug), plural(topic.exercises, "exercice"))),
    );
    if (courseNotes.length > 0) {
      lines.push(
        "",
        "## Résumés de cours",
        "",
        ...courseNotes.map((note) => {
          const pdf = pdfPath(note.slug);
          return link(note.title, `/rappels/${note.slug}`, `${note.programs}${pdf ? ` ; PDF : ${SITE_URL}${pdf}` : ""}`);
        }),
      );
    }
    if (demonstrations.length > 0) {
      lines.push(
        "",
        "## Démonstrations",
        "",
        ...demonstrations.map((proof) => link(proof.title, `/demonstrations/${proof.slug}`, proof.programs)),
      );
    }
    if (articles.length > 0) {
      lines.push(
        "",
        "## Articles",
        "",
        ...articles.map((article) => link(article.title, `/articles/${article.slug}`, article.programs)),
      );
    }
  } catch {
    // Sans l'API, la présentation et les pages principales suffisent.
  }
  return new Response(`${lines.join("\n")}\n`, {
    headers: { "Content-Type": "text/plain; charset=utf-8", "Cache-Control": "public, max-age=3600" },
  });
}
