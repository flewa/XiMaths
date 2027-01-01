"use client";

import Link from "@/components/Link";
import { useTransition } from "react";

import { primaryButtonClass, secondaryButtonClass } from "@/components/Form";

/** Une page n'a pas pu se charger, le plus souvent parce que l'API ne répond pas. La réponse porte
 * le code 500 : les moteurs de recherche reviennent plus tard au lieu d'enregistrer ce message. */
export default function PageError({ retry }: { error: unknown; retry: () => void }) {
  const [pending, startTransition] = useTransition();
  return (
    <div role="alert" className="max-w-[60ch]">
      <title>Page indisponible · XiMaths</title>
      <h1>Cette page n&apos;a pas pu se charger</h1>
      <p className="mt-5 text-lg text-body">
        Le problème vient de XiMaths, pas de toi. Réessaie dans quelques minutes. Si tu as un compte, tes copies et tes
        points ne sont pas perdus.
      </p>
      <p className="mt-6 flex flex-wrap gap-3">
        <button type="button" disabled={pending} onClick={() => startTransition(retry)} className={primaryButtonClass}>
          Réessayer
        </button>
        <Link href="/" className={secondaryButtonClass}>
          Retour à l&apos;accueil
        </Link>
      </p>
    </div>
  );
}
