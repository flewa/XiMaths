import type { Metadata } from "next";
import Link from "next/link";

import { ApiUnavailable, Difficulty, logApiError } from "@/components/ExerciseMeta";
import { VerifyEmailNotice } from "@/components/AccountControls";
import { primaryButtonClass } from "@/components/Form";
import { SideColumn } from "@/components/SideColumn";
import { ChallengeStart } from "@/components/Training";
import { type DailyChallenge, type Me, fetchDailyChallenges, fetchMe } from "@/lib/api";
import { MathText } from "@/components/MathText";
import { plural } from "@/lib/labels";

export const metadata: Metadata = {
  title: "Défi du jour",
  description:
    "Un défi chronométré chaque jour, de la 1re année au master : 30 minutes, une seule tentative, un énoncé tiré pour toi, une copie écrite à la main.",
};

const RULES = [
  "Une seule tentative par défi, jusqu'à minuit. L'abandonner la consomme, sans autre pénalité.",
  "Ton énoncé est tiré pour toi : les autres ont d'autres valeurs. Partager ta méthode est permis.",
  "Tu écris sur papier. Au départ, scanne le QR code avec ton téléphone, puis prends tes pages en photo, 3 au plus, avant la fin du temps. Tu as une minute de plus pour l'envoi.",
  "Ton cours est autorisé, l'IA est interdite. Les sorties d'onglet sont comptées, jamais pénalisées.",
  "Le chrono continue si tu fermes l'onglet. Tu peux revenir, et les photos déjà arrivées sont rendues à la fin du temps.",
  "Une copie validée rapporte de 20 à 50 points selon la difficulté, et jusqu'à 25 % de plus si tu es rapide. Chaque indication ouverte réduit ce bonus de 10 %.",
];

/** Où en est le membre sur ce défi, et de quoi le reprendre ou le revoir. */
function Attempt({ attempt }: { attempt: NonNullable<DailyChallenge["attempt"]> }) {
  if (attempt.status === "en_cours" || attempt.status === "en_pause") {
    return (
      <Link href={`/entrainement/${attempt.session_id}`} className={primaryButtonClass}>
        Reprendre, le chrono tourne
      </Link>
    );
  }
  if (attempt.status === "abandonnee") return <p className="text-body">Abandonné pour aujourd&apos;hui.</p>;
  return (
    <p className="text-body">
      Copie rendue.{" "}
      <Link href={`/entrainement/${attempt.session_id}`} className="lien">
        Revoir ma copie
      </Link>
    </p>
  );
}

function facts(challenge: DailyChallenge) {
  return `${challenge.minutes} minutes, jusqu'à ${challenge.points_max} points, ${plural(challenge.hint_count, "indication")}`;
}

/** Le défi de ton année, ou le premier de la liste pour un visiteur : celui qu'on propose de relever. */
function MainChallenge({ challenge, me }: { challenge: DailyChallenge; me: Me | null }) {
  return (
    <section aria-labelledby="mon-defi" className="panneau mt-10">
      <p className="font-semibold text-body">{groupName(challenge)}</p>
      <h2 id="mon-defi" className="mt-2 !text-[1.9rem]">
        <MathText>{challenge.exercise_title}</MathText>
      </h2>
      <p className="mt-3 flex flex-wrap items-center gap-x-4 gap-y-1 text-body">
        <Difficulty value={challenge.difficulty} />
        {facts(challenge)}
      </p>
      <div className="mt-6">
        {challenge.attempt ? (
          <Attempt attempt={challenge.attempt} />
        ) : !me ? (
          <p className="flex flex-wrap items-center gap-x-5 gap-y-2">
            <Link href="/inscription?suivant=/defi" className={primaryButtonClass}>
              Créer un compte
            </Link>
            <Link href="/connexion?suivant=/defi" className="lien inline-flex min-h-10 items-center">
              J&apos;ai déjà un compte
            </Link>
          </p>
        ) : me.email_verified ? (
          <ChallengeStart challengeId={challenge.id} />
        ) : (
          <VerifyEmailNotice email={me.email} action="relever le défi" />
        )}
      </div>
    </section>
  );
}

/** « 1re année · L1 et sup » : l'année, puis les classes concernées. */
function groupName(challenge: DailyChallenge) {
  return challenge.group_label.replace(" · ", ", ");
}

function OtherChallenge({ challenge, me }: { challenge: DailyChallenge; me: Me | null }) {
  return (
    <li className="grid gap-x-8 gap-y-3 py-5 sm:grid-cols-[minmax(0,1fr)_auto] sm:items-center">
      <div>
        <p className="text-sm text-mute">{groupName(challenge)}</p>
        <h3 className="mt-0.5 !text-[1.32rem]">
          <MathText>{challenge.exercise_title}</MathText>
        </h3>
        <p className="mt-1 flex flex-wrap items-center gap-x-4 gap-y-1 text-sm text-body">
          <Difficulty value={challenge.difficulty} />
          {facts(challenge)}
        </p>
      </div>
      {challenge.attempt ? (
        <Attempt attempt={challenge.attempt} />
      ) : (
        me?.email_verified && <ChallengeStart challengeId={challenge.id} secondary />
      )}
    </li>
  );
}

export default async function ChallengePage() {
  let data;
  try {
    data = await Promise.all([fetchMe(), fetchDailyChallenges()]);
  } catch (error) {
    logApiError(error);
    return <ApiUnavailable />;
  }
  const [me, challenges] = data;
  // Le groupe de ton niveau déclaré d'abord : c'est le défi de tes pairs.
  const mine = (challenge: DailyChallenge) =>
    Boolean(me?.declared_level && challenge.group_levels.includes(me.declared_level));
  const ordered = [...challenges].sort((a, b) => Number(mine(b)) - Number(mine(a)));

  const [main, ...others] = ordered;

  return (
    <>
      <h1>Défi du jour</h1>
      <p className="mt-5 max-w-[58ch] text-lg text-body">
        Un exercice par année d&apos;études, 30 minutes, une seule tentative. Tu écris ta copie à la main et tu la
        prends en photo avant la fin du temps.
      </p>

      {main ? (
        <MainChallenge challenge={main} me={me} />
      ) : (
        <p className="mt-10 text-lg text-body">Pas de défi ouvert pour l&apos;instant. Le prochain ouvre à minuit.</p>
      )}

      <SideColumn label="Règles du défi" className="max-xl:mt-10">
        <details className="xl:hidden">
          <summary className="py-1.5 text-accent-text hover:underline">Les règles du défi</summary>
          <Rules />
        </details>
        <div className="max-xl:hidden">
          <h2 className="!text-[1.4rem]">Les règles</h2>
          <Rules />
        </div>
      </SideColumn>

      {others.length > 0 && (
        <section aria-labelledby="autres" className="mt-16">
          <h2 id="autres">Les autres années</h2>
          <p className="mt-2 max-w-[62ch] text-body">
            Tu peux relever n&apos;importe quel défi : les points comptent dans le classement du niveau de
            l&apos;exercice.
          </p>
          <ul className="mt-4 divide-y divide-hairline border-y border-hairline">
            {others.map((challenge) => (
              <OtherChallenge key={challenge.id} challenge={challenge} me={me} />
            ))}
          </ul>
        </section>
      )}
      {me && (
        <p className="mt-8 text-body">
          <Link href="/reglages" className="lien">
            Être prévenu à l&apos;ouverture du défi
          </Link>
        </p>
      )}
    </>
  );
}

function Rules() {
  return (
    <ul className="mt-3 space-y-3 text-sm text-body">
      {RULES.map((rule) => (
        <li key={rule}>{rule}</li>
      ))}
    </ul>
  );
}
