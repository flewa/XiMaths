import type { Metadata } from "next";

import { VerifyEmail } from "@/components/AuthForms";
import { FormMessage } from "@/components/Form";
import { fetchMe, nullOnError } from "@/lib/api";
import { safeNext } from "@/lib/safe-next";

export const metadata: Metadata = { title: "Confirmation de l'adresse email" };

export default async function VerifyEmailPage({
  searchParams,
}: {
  searchParams: Promise<{ token?: string; academique?: string; suivant?: string }>;
}) {
  const { token, academique, suivant } = await searchParams;
  const me = await fetchMe().catch(nullOnError);
  return (
    <div className="max-w-[27rem]">
      <h1>Confirmation de l&apos;adresse{academique && " académique"}</h1>
      <div className="mt-6">
        {academique ? (
          <VerifyEmail token={academique} kind="academique" />
        ) : token ? (
          <VerifyEmail token={token} next={safeNext(suivant)} signedIn={Boolean(me)} />
        ) : (
          <FormMessage error="Ce lien est incomplet. Ouvre le lien complet reçu par email." />
        )}
      </div>
    </div>
  );
}
