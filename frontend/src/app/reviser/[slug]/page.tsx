import type { Metadata } from "next";
import Link from "@/components/Link";
import { notFound } from "next/navigation";

import { secondaryButtonClass } from "@/components/Form";
import { JsonLd, breadcrumb } from "@/components/JsonLd";
import { PageFigure } from "@/components/MathFigure";
import { MathMarkdown } from "@/components/MathMarkdown";
import { Outline } from "@/components/Outline";
import { RevisionSections } from "@/components/Revision";
import { SideColumn } from "@/components/SideColumn";
import { Signature } from "@/components/Signature";
import { Trail } from "@/components/Texts";
import { fetchTopics } from "@/lib/api";
import { anchorOf, frenchSpacing } from "@/lib/course-notes";
import { figureFor } from "@/lib/figures";
import { guide, guidePath, guides } from "@/lib/guides";
import { pageDescription, pageTitle } from "@/lib/seo";
import { levelPath } from "@/lib/seo-pages";
import { EDITORS, SITE_URL } from "@/lib/site";
import { insecables } from "@/lib/typography";

type Props = { params: Promise<{ slug: string }> };

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const page = guide((await params).slug);
  if (!page) return { title: "Réviser" };
  const description = pageDescription(page.description);
  return {
    title: pageTitle(page.seoTitle),
    description,
    alternates: { canonical: guidePath(page.slug) },
    openGraph: { title: page.title, description, url: guidePath(page.slug), type: "article" },
  };
}

/** Une page de révision : pour une échéance, les chapitres dans l'ordre, ce qu'il faut savoir
 * refaire, le cours à relire et les exercices à chercher (content/reviser/). */
export default async function RevisionPage({ params }: Props) {
  const page = guide((await params).slug);
  if (!page) notFound();
  const topics = await fetchTopics().catch(() => []);
  const path = guidePath(page.slug);
  const sections = page.sections.map(({ title }) => ({ id: anchorOf(title), title }));
  const others = guides().filter((item) => item.slug !== page.slug);

  return (
    <article>
      <PageFigure name={figureFor(topics, [page.topic]) ?? "accueil"} />
      <JsonLd
        data={[
          breadcrumb([["Accueil", "/"], ["Réviser", "/reviser"], [page.title, path]]),
          {
            "@context": "https://schema.org",
            "@type": "LearningResource",
            name: page.title,
            description: page.description,
            url: `${SITE_URL}${path}`,
            inLanguage: "fr",
            learningResourceType: "Plan de révision",
            educationalLevel: page.levels,
            isAccessibleForFree: true,
            dateModified: page.updated,
            author: EDITORS,
            publisher: { "@type": "Organization", name: "XiMaths", url: SITE_URL },
          },
        ]}
      />
      <Trail items={[{ href: "/reviser", label: "Réviser" }]} />
      <h1>{insecables(page.title)}</h1>
      <Signature updatedAt={page.updated} />
      <div className="mt-5 text-lg text-body">
        <MathMarkdown>{frenchSpacing(page.intro)}</MathMarkdown>
      </div>
      <SideColumn label="Sommaire" className="mt-6">
        <Outline items={sections} />
      </SideColumn>

      <RevisionSections page={page} />

      <section aria-labelledby="relire" className="panneau mt-16">
        <h2 id="relire">Fais relire ta copie</h2>
        <p className="mt-2 max-w-[56ch] text-body">
          Cherche un exercice sur papier, envoie la photo de ta copie&nbsp;: d&apos;autres étudiants te disent si elle est
          juste et ce qui manque. C&apos;est gratuit.
        </p>
        <p className="mt-4 flex flex-wrap items-center gap-x-5 gap-y-2">
          <Link href="/exercices" className={secondaryButtonClass}>
            Choisir un exercice
          </Link>
          {page.levels.slice(0, 5).map((code) => (
            <Link key={code} href={levelPath(code)} className="lien inline-flex min-h-8 items-center">
              {code}
            </Link>
          ))}
        </p>
      </section>

      <nav aria-labelledby="autres" className="mt-14">
        <h2 id="autres">Les autres pages pour réviser</h2>
        <ul className="mt-3">
          {others.map((item) => (
            <li key={item.slug}>
              <Link href={guidePath(item.slug)} className="lien inline-flex min-h-9 items-center">
                {insecables(item.title)}
              </Link>
            </li>
          ))}
        </ul>
      </nav>
    </article>
  );
}
