import { pdfPath } from "@/lib/fiches-pdf";

import { smallSecondaryButtonClass } from "./Form";

/** « Télécharger en PDF » sous le titre d'une fiche publiée qui a son PDF. */
export function PdfLink({ slug, published }: { slug: string; published: boolean }) {
  const href = pdfPath(slug);
  if (!href || !published) return null;
  return (
    <p className="print-hidden">
      <a href={href} className={smallSecondaryButtonClass} data-umami-event="fiche-pdf" data-umami-event-fiche={slug}>
        Télécharger en PDF
      </a>
    </p>
  );
}
