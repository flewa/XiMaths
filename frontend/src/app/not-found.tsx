import type { Metadata } from "next";
import Link from "@/components/Link";

import { primaryButtonClass, secondaryButtonClass } from "@/components/Form";
import { SearchBox } from "@/components/SearchBox";

export const metadata: Metadata = { title: "Page introuvable", robots: { index: false } };

/** Adresse inconnue : on dit ce qui se passe, et on propose où aller. */
export default function NotFound() {
  return (
    <div className="max-w-[60ch]">
      <h1>Cette page n&apos;existe pas</h1>
      <p className="mt-5 text-lg text-body">
        L&apos;adresse est peut-être mal écrite, ou la page a été retirée.
      </p>
      <SearchBox id="recherche-introuvable" className="mt-6 h-12 max-w-[26rem]" />
      <p className="mt-6 flex flex-wrap gap-3">
        <Link href="/exercices" className={primaryButtonClass}>
          Voir les exercices
        </Link>
        <Link href="/" className={secondaryButtonClass}>
          Retour à l&apos;accueil
        </Link>
      </p>
    </div>
  );
}
