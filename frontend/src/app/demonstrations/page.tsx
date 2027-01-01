import type { Metadata } from "next";
import Link from "@/components/Link";
import { notFound } from "next/navigation";

import { PageFigure } from "@/components/MathFigure";
import { SideColumn, SideList } from "@/components/SideColumn";
import { DraftNotice, TextList } from "@/components/Texts";
import { fetchDemonstrations, fetchMe, fetchTopics, nullOnError } from "@/lib/api";
import { PROOF_STATUS, demonstrationPath, programList, proofSections } from "@/lib/course-notes";
import { chapitreDe } from "@/lib/signes";

export const metadata: Metadata = {
  title: "Démonstrations de théorèmes, niveau MP et L2",
  description:
    "Les démonstrations complètes des grands théorèmes de MP et de L2 : réduction, séries entières, suites de fonctions, probabilités, et des classiques.",
  alternates: { canonical: "/demonstrations" },
};

export default async function DemonstrationsPage() {
  const [proofs, me, topics] = await Promise.all([fetchDemonstrations(), fetchMe().catch(nullOnError), fetchTopics()]);
  // Rien de publié, et pas de l'équipe : la page n'existe pas encore pour ce visiteur.
  if (proofs.length === 0) notFound();
  const review = me?.is_staff ?? false;
  const drafts = proofs.filter((proof) => !proof.published).length;

  const sections = proofSections(proofs);

  return (
    <div className="page-wide">
      <PageFigure name="algebre-lineaire" />
      <h1>Démonstrations</h1>
      <p className="mt-5 max-w-[58ch] text-lg text-body">
        Les démonstrations complètes des grands théorèmes de deuxième année (MP, MPI) et de L2, étape par étape,
        puis quelques classiques qui sortent du cours.
      </p>
      <SideColumn label="Parties et PDF" className="max-xl:mt-6">
        <SideList
          title="Parties"
          wideOnly
          items={sections.map((section) => ({ href: `#partie-${section.id}`, label: section.title }))}
        />
        <p className="xl:mt-6 xl:text-sm">
          <Link href="/fiches-revision#demonstrations" className="lien">
            Toutes les démonstrations en PDF, à imprimer
          </Link>
        </p>
      </SideColumn>
      <p className="mt-4 max-w-[62ch] text-body">
        Chaque démonstration indique sa place dans le programme de prépa (MPSI, MP) : à savoir refaire, énoncé au
        programme dont la preuve ne l&apos;est pas, ou hors programme.
      </p>
      {review && drafts > 0 && (
        <DraftNotice>
          {drafts} {drafts > 1 ? "démonstrations en brouillon, visibles" : "démonstration en brouillon, visible"} de
          l&apos;équipe seulement. Ouvre-les, relis-les, puis publie-les depuis leur page.
        </DraftNotice>
      )}

      {sections.map((section) => (
        <section key={section.id} aria-labelledby={`partie-${section.id}`} className="mt-14">
          <h2 id={`partie-${section.id}`} className="scroll-mt-20">
            {section.title}
          </h2>
          <TextList
            ordered
            rows={section.proofs.map((proof) => ({
              key: proof.slug,
              href: demonstrationPath(proof.slug),
              title: proof.title,
              detail: proof.topic_name,
              chapitre: chapitreDe(topics, proof.topic),
              levels:
                proof.status === "preuve-hors-programme" ? [PROOF_STATUS[proof.status].short] : programList(proof),
              draft: review && !proof.published,
            }))}
          />
        </section>
      ))}
    </div>
  );
}
