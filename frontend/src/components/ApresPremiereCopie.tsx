import Link from "@/components/Link";

import { type ExerciseSummary, type Me, canReview, fetchOpenSolutions, fetchPushKey } from "@/lib/api";

import { MathText } from "./MathText";
import { PushInvite } from "./PushSettings";

/** Quoi faire d'ici la réponse : relire quelqu'un si une copie attend, sinon chercher encore. */
function Next({ me, waiting, related }: { me: Me; waiting: number; related: ExerciseSummary | undefined }) {
  if (me.declared_level === null && !canReview(me)) {
    return (
      <>
        <p className="font-semibold text-ink-deep">Relire les copies des autres</p>
        <p className="mt-1 text-body">Il suffit d&apos;indiquer ton niveau : on te confie celles que tu peux juger.</p>
        <p className="mt-3">
          <Link href="/bienvenue?suivant=/relectures" className="lien inline-flex min-h-9 items-center">
            Indiquer mon niveau
          </Link>
        </p>
      </>
    );
  }
  if (waiting > 0) {
    return (
      <>
        <p className="font-semibold text-ink-deep">Relire la copie de quelqu&apos;un</p>
        <p className="mt-1 text-body">
          {waiting > 1 ? `${waiting} copies attendent un avis. ` : "Une copie attend un avis. "}
          C&apos;est anonyme, et un avis juste rapporte des points.
        </p>
        <p className="mt-3">
          <Link
            href="/relectures"
            className="lien inline-flex min-h-9 items-center"
            data-umami-event="premiere-copie-relecture"
          >
            Voir les copies à relire
          </Link>
        </p>
      </>
    );
  }
  return (
    <>
      <p className="font-semibold text-ink-deep">Chercher un autre exercice</p>
      <p className="mt-1 text-body">
        {related ? "Un exercice proche de celui-ci :" : "Il y en a pour chaque chapitre de ton programme."}
      </p>
      <p className="mt-3">
        <Link
          href={related ? `/exercices/${related.id}` : "/exercices"}
          className="lien inline-flex min-h-9 items-center"
          data-umami-event="premiere-copie-exercice"
        >
          {related ? <MathText>{related.title}</MathText> : "Voir les exercices"}
        </Link>
      </p>
    </>
  );
}

/** La première copie vient de partir, et sa relecture prend des heures ou des jours : comment
 * savoir qu'elle est relue, et quoi faire d'ici là. */
export async function ApresPremiereCopie({ me, related }: { me: Me; related: ExerciseSummary | undefined }) {
  const [pushKey, open] = await Promise.all([
    fetchPushKey().catch(() => null),
    fetchOpenSolutions().catch(() => []),
  ]);
  return (
    <section aria-labelledby="en-attendant" className="mt-8">
      <h3 id="en-attendant">En attendant la réponse</h3>
      <div className="mt-5 grid gap-x-12 gap-y-8 sm:grid-cols-2">
        <div>
          <p className="font-semibold text-ink-deep">Savoir quand ta copie est relue</p>
          <p className="mt-1 text-body">
            {me.email_notifications
              ? "Tu reçois un email au premier avis, puis un autre au résultat."
              : "Tes emails sont coupés : les avis arrivent dans tes notifications, sur le site."}
          </p>
          {pushKey && (
            <div className="mt-3 space-y-3">
              <PushInvite publicKey={pushKey} />
            </div>
          )}
        </div>
        <div>
          <Next me={me} waiting={open.length} related={related} />
        </div>
      </div>
    </section>
  );
}
