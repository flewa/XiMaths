import type { Metadata } from "next";

import { JsonLd, breadcrumb } from "@/components/JsonLd";
import { PageFigure } from "@/components/MathFigure";
import { TextList } from "@/components/Texts";
import { fetchTopics } from "@/lib/api";
import { guidePath, guides, toolPath, tools } from "@/lib/guides";
import { chapitreDe } from "@/lib/signes";

export const metadata: Metadata = {
  title: "Réviser les maths : partiels, colles, concours",
  description:
    "Plans de révision de maths pour la licence et la prépa : partiels de L1, colles, écrits et oraux des concours, entrée en prépa. Avec cours, démonstrations et exercices.",
  alternates: { canonical: "/reviser" },
};

/** L'entrée des révisions : une page par échéance de l'année, les fiches, les outils de calcul. */
export default async function RevisionIndexPage() {
  const topics = await fetchTopics();
  return (
    <div>
      <PageFigure name="accueil" />
      <JsonLd data={breadcrumb([["Accueil", "/"], ["Réviser", "/reviser"]])} />
      <h1>Réviser</h1>
      <p className="mt-5 max-w-[58ch] text-lg text-body">
        Une page par échéance de l&apos;année&nbsp;: les chapitres dans l&apos;ordre, ce qu&apos;il faut savoir refaire
        sans notes, et les exercices à chercher.
      </p>
      <TextList rows={guides().map((guide) => ({ key: guide.slug, href: guidePath(guide.slug), title: guide.title, detail: guide.levels.join(", ") }))} />

      <section aria-labelledby="cours" className="mt-16">
        <h2 id="cours">Le cours</h2>
        <TextList
          rows={[
            { key: "fiches", href: "/fiches-revision", title: "Fiches de révision en PDF", detail: "À imprimer" },
            { key: "cours", href: "/rappels", title: "Résumés de cours", detail: "Chapitre par chapitre" },
            { key: "demonstrations", href: "/demonstrations", title: "Démonstrations", detail: "Les grands théorèmes" },
          ]}
        />
      </section>

      <section aria-labelledby="outils" className="mt-16">
        <h2 id="outils">Vérifier un calcul</h2>
        <TextList
          rows={tools().map((tool) => ({
            key: tool.slug,
            href: toolPath(tool.slug),
            title: tool.title,
            chapitre: chapitreDe(topics, tool.topic),
            levels: tool.levels,
          }))}
        />
      </section>
    </div>
  );
}
