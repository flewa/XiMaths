"use client";

import { useEffect, useState } from "react";

import type { ApiResult } from "./client-api";

type Failure = Pick<Extract<ApiResult<unknown>, { ok: false }>, "error" | "fields">;

/** L'échec d'un formulaire : chaque message va sous son champ, le reste au-dessus du bouton.
 * Le curseur revient au premier champ refusé. `known` : les champs que ce formulaire montre. */
export function useFailure(known: string[]) {
  const [failure, setFailure] = useState<Failure | null>(null);
  const refused = known.filter((name) => failure?.fields[name]);

  useEffect(() => {
    if (failure) document.querySelector<HTMLElement>("form [aria-invalid='true']")?.focus();
  }, [failure]);

  return {
    /** Le message d'un champ, à passer à <Field error>. */
    of: (name: string) => failure?.fields[name],
    /** Ce qui ne tient à aucun champ. */
    general: failure && refused.length === 0 ? failure.error : null,
    fail: setFailure,
    clear: () => setFailure(null),
  };
}
