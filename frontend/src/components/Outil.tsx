import { JsonLd, breadcrumb } from "@/components/JsonLd";
import { PageFigure } from "@/components/MathFigure";
import { MathMarkdown } from "@/components/MathMarkdown";
import { RevisionSections } from "@/components/Revision";
import { Trail } from "@/components/Texts";
import { fetchTopics } from "@/lib/api";
import { frenchSpacing } from "@/lib/course-notes";
import { figureFor } from "@/lib/figures";
import { toolPath, tools } from "@/lib/guides";
import { pageDescription, pageTitle } from "@/lib/seo";
import { EDITORS, SITE_URL } from "@/lib/site";
import { insecables } from "@/lib/typography";

/** Le texte d'un outil (content/outils/). Error s'il manque : l'adresse et le fichier vont ensemble. */
function toolPage(slug: string) {
  const page = tools().find((item) => item.slug === slug);
  if (!page) throw new Error(`content/outils/${slug}.md manque.`);
  return page;
}

/** Titre et résumé d'un outil. Un calcul (?a=…) garde l'adresse de l'outil comme référence. */
export function toolMetadata(slug: string) {
  const page = toolPage(slug);
  const description = pageDescription(page.description);
  return {
    title: pageTitle(page.seoTitle),
    description,
    alternates: { canonical: toolPath(slug) },
    openGraph: { title: page.title, description, url: toolPath(slug) },
  };
}

/** La page d'un outil : le calcul d'abord, puis la méthode, le cours et les exercices. */
export async function Outil({ slug, children }: { slug: string; children: React.ReactNode }) {
  const page = toolPage(slug);
  const topics = await fetchTopics().catch(() => []);
  return (
    <div>
      <PageFigure name={figureFor(topics, [page.topic]) ?? "accueil"} />
      <JsonLd
        data={[
          breadcrumb([["Accueil", "/"], ["Réviser", "/reviser"], [page.title, toolPath(slug)]]),
          {
            "@context": "https://schema.org",
            "@type": "WebApplication",
            name: page.title,
            description: page.description,
            url: `${SITE_URL}${toolPath(slug)}`,
            inLanguage: "fr",
            applicationCategory: "EducationalApplication",
            operatingSystem: "Tout navigateur",
            isAccessibleForFree: true,
            offers: { "@type": "Offer", price: "0", priceCurrency: "EUR" },
            author: EDITORS,
          },
        ]}
      />
      <Trail items={[{ href: "/reviser", label: "Réviser" }]} />
      <h1>{insecables(page.title)}</h1>
      <div className="mt-5 max-w-[62ch] text-lg text-body">
        <MathMarkdown>{frenchSpacing(page.intro)}</MathMarkdown>
      </div>
      {children}
      <RevisionSections page={page} />
    </div>
  );
}
