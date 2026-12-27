import type { Metadata } from "next";
import { notFound } from "next/navigation";

import { PageFigure } from "@/components/MathFigure";
import { DraftNotice, TextList } from "@/components/Texts";
import { fetchArticles, fetchMe, fetchTopics, nullOnError } from "@/lib/api";
import { articlePath, newestFirst, programList } from "@/lib/course-notes";
import { chapitreDe } from "@/lib/signes";

export const metadata: Metadata = {
  title: "Articles de maths pour la prépa et la licence",
  description:
    "Des articles de maths pour la prépa et la licence : méthodes expliquées pas à pas, démonstrations et compléments de cours, avec des exercices pour s'entraîner.",
  alternates: { canonical: "/articles" },
};

export default async function ArticlesPage() {
  const [articles, me, topics] = await Promise.all([
    fetchArticles().then(newestFirst),
    fetchMe().catch(nullOnError),
    fetchTopics(),
  ]);
  const review = me?.is_staff ?? false;
  // Aucun article visible et pas de l'équipe : la page n'existe pas encore pour ce visiteur.
  if (articles.length === 0 && !review) notFound();
  const drafts = articles.filter((article) => !article.published).length;

  return (
    <div className="page-wide">
      <PageFigure name="arithmetique" />
      <h1>Articles</h1>
      <p className="mt-5 max-w-[58ch] text-lg text-body">
        Des méthodes expliquées pas à pas, des démonstrations et des compléments de cours, de la prépa à la licence.
      </p>
      {review && drafts > 0 && (
        <DraftNotice>
          {drafts} {drafts > 1 ? "articles en brouillon, visibles" : "article en brouillon, visible"} de
          l&apos;équipe seulement. Ouvre-les, relis-les, puis publie-les depuis leur page.
        </DraftNotice>
      )}

      {articles.length === 0 ? (
        <DraftNotice>
          Aucun article pour l&apos;instant. Les prochains arriveront ici en brouillon, visibles de l&apos;équipe
          seulement ; les visiteurs verront cette page dès le premier article publié.
        </DraftNotice>
      ) : (
        <div className="mt-12 lg:mt-32">
          <TextList
            ordered
            rows={articles.map((article) => ({
              key: article.slug,
              href: articlePath(article.slug),
              title: article.title,
              detail: article.topic_name,
              chapitre: chapitreDe(topics, article.topic),
              levels: programList(article),
              draft: review && !article.published,
            }))}
          />
        </div>
      )}
    </div>
  );
}
