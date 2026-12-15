import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";

import { ApiUnavailable, logApiError } from "@/components/ExerciseMeta";
import { fetchArticles, fetchMe, nullOnError } from "@/lib/api";
import { articlePath, newestFirst } from "@/lib/course-notes";

export const metadata: Metadata = {
  title: "Articles de maths : méthodes et compléments, prépa et licence",
  description:
    "Des articles de maths pour la prépa et la licence : méthodes expliquées pas à pas, démonstrations et compléments de cours, avec des exercices pour s'entraîner.",
  alternates: { canonical: "/articles" },
};

export default async function ArticlesPage() {
  let data;
  try {
    const [articles, me] = await Promise.all([fetchArticles(), fetchMe().catch(nullOnError)]);
    data = { articles: newestFirst(articles), me };
  } catch (error) {
    logApiError(error);
    return <ApiUnavailable />;
  }
  const { articles, me } = data;
  const review = me?.is_staff ?? false;
  // Aucun article visible et pas de l'équipe : la page n'existe pas encore pour ce visiteur.
  if (articles.length === 0 && !review) notFound();
  const drafts = articles.filter((article) => !article.published).length;

  return (
    <>
      <h1>Articles</h1>
      <p className="mt-4 max-w-[65ch] text-lg text-body">
        Des méthodes expliquées pas à pas, des démonstrations et des compléments de cours, de la prépa à la licence.
      </p>
      {review && drafts > 0 && (
        <p className="mt-6 rounded-lg bg-accent-soft px-3 py-2 text-sm text-accent-text">
          {drafts} {drafts > 1 ? "articles en brouillon, visibles" : "article en brouillon, visible"} de
          l&apos;équipe seulement. Ouvre-les, relis-les, puis publie-les depuis leur page.
        </p>
      )}

      {articles.length === 0 && (
        <p className="mt-6 rounded-lg bg-surface-card px-3 py-2 text-sm text-body">
          Aucun article pour l&apos;instant. Les prochains arriveront ici en brouillon, visibles de l&apos;équipe
          seulement ; les visiteurs verront cette page dès le premier article publié.
        </p>
      )}

      <ol className="mt-8 border-t border-hairline">
        {articles.map((article) => (
          <li key={article.slug} className="border-b border-hairline">
            <Link
              href={articlePath(article.slug)}
              className="-mx-3 flex flex-wrap items-baseline gap-x-3 gap-y-1 rounded-lg px-3 py-3 hover:bg-hover"
            >
              <span className="font-serif text-lg text-ink-deep">{article.title}</span>
              {article.topic_name && <span className="text-sm text-mute">{article.topic_name}</span>}
              <span className="ml-auto flex flex-wrap gap-2">
                <span className="text-sm text-mute">{article.programs}</span>
                {review && (
                  <span
                    className={`rounded-full px-2 py-0.5 text-xs font-medium ${
                      article.published ? "bg-surface-card text-body" : "bg-accent-soft text-accent-text"
                    }`}
                  >
                    {article.published ? "Publié" : "Brouillon"}
                  </span>
                )}
              </span>
            </Link>
          </li>
        ))}
      </ol>
    </>
  );
}
