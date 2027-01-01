import type { Metadata } from "next";
import Link from "@/components/Link";

import { Cadran } from "@/components/Cadran";
import { Difficulty } from "@/components/ExerciseMeta";
import { VerifyEmailNotice } from "@/components/AccountControls";
import { primaryButtonClass } from "@/components/Form";
import { PageFigure } from "@/components/MathFigure";
import { SideColumn } from "@/components/SideColumn";
import { Signe } from "@/components/Signe";
import { ChallengeStart } from "@/components/Training";
import { type DailyChallenge, type Me, type Topic, fetchDailyChallenges, fetchMe, fetchTopics } from "@/lib/api";
import { MathText } from "@/components/MathText";
import { figureFor } from "@/lib/figures";
import { plural } from "@/lib/labels";
import { chapitreParmi } from "@/lib/signes";

export const metadata: Metadata = {
  title: "Défi du jour",
  description:
    "Un défi chronométré chaque jour, de la 1re année au master : 30 minutes, une seule tentative, un énoncé tiré pour toi, une copie écrite à la main.",
  alternates: { canonical: "/defi" },
};

// Ce que l'introduction ne dit pas déjà. Le reste (minute de grâce, sorties d'onglet, prix d'une
// indication) s'affiche pendant l'épreuve, au moment où il sert.
const RULES = [
  "Ton cours est autorisé, l'IA est interdite.",
  "Le défi change à minuit. Abandonner consomme ta tentative.",
  "Le chrono continue si tu fermes l'onglet.",
  "Tu envoies 3 photos au plus, depuis ton téléphone.",
  "Chacun a ses propres valeurs : tu peux partager ta méthode.",
  "De 20 à 50 points, et jusqu'à 25 % de plus si tu es rapide. Ouvrir une indication réduit ce bonus.",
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

/** Le défi porte sur un exercice dont il a déjà lu le corrigé. */
function AlreadyRead() {
  return <p className="text-body">Tu as ouvert le corrigé de cet exercice : ce défi t&apos;est fermé. Le prochain s&apos;ouvre à minuit.</p>;
}

type Row = { challenge: DailyChallenge; me: Me | null; topics: Topic[] };

function facts(challenge: DailyChallenge) {
  return `${challenge.minutes} minutes, jusqu'à ${challenge.points_max} points, ${plural(challenge.hint_count, "indication")}`;
}

/** Le défi de ton année, ou le premier de la liste pour un visiteur : celui qu'on propose de
 * relever. Son temps est sur un cadran, à côté du titre ou, sur téléphone, au-dessus. */
function MainChallenge({ challenge, me, topics }: Row) {
  return (
    <section
      aria-labelledby="mon-defi"
      data-craie={chapitreParmi(topics, challenge.topics) ?? undefined}
      className="panneau mt-10 grid grid-cols-[minmax(0,1fr)_auto] items-center gap-x-6 sm:gap-x-10 sm:*:col-start-1"
    >
      <p className="font-semibold text-(--teinte)">{groupName(challenge)}</p>
      <Cadran minutes={challenge.minutes} className="w-28 sm:!col-start-2 sm:row-span-4 sm:row-start-1 sm:w-48" />
      <h2 id="mon-defi" className="mt-3 !text-2xl max-sm:col-span-2 sm:mt-2 sm:!text-[2.1rem]">
        <MathText>{challenge.exercise_title}</MathText>
      </h2>
      <p className="mt-3 flex flex-wrap items-center gap-x-4 gap-y-1 text-body max-sm:col-span-2">
        <Difficulty value={challenge.difficulty} />
        {facts(challenge)}
      </p>
      <div className="mt-6 max-sm:col-span-2">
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
        ) : challenge.correction_opened ? (
          <AlreadyRead />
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

function OtherChallenge({ challenge, me, topics }: Row) {
  const chapitre = chapitreParmi(topics, challenge.topics);
  return (
    <li
      data-craie={chapitre ?? undefined}
      className="grid grid-cols-[2.25rem_minmax(0,1fr)] items-center gap-x-4 gap-y-3 py-5 *:last:max-sm:col-start-2 sm:grid-cols-[3rem_minmax(0,1fr)_auto] sm:gap-x-6"
    >
      {chapitre ? <Signe chapitre={chapitre} className="size-9 sm:size-12" /> : <span />}
      <div>
        <p className="text-sm text-mute">{groupName(challenge)}</p>
        <h3 className="mt-0.5 !text-xl">
          <MathText>{challenge.exercise_title}</MathText>
        </h3>
        <p className="mt-1 flex flex-wrap items-center gap-x-4 gap-y-1 text-sm text-body">
          <Difficulty value={challenge.difficulty} />
          {facts(challenge)}
        </p>
      </div>
      {challenge.attempt ? (
        <Attempt attempt={challenge.attempt} />
      ) : challenge.correction_opened ? (
        <p className="text-sm text-body">Corrigé déjà ouvert</p>
      ) : (
        me?.email_verified && <ChallengeStart challengeId={challenge.id} secondary />
      )}
    </li>
  );
}

export default async function ChallengePage() {
  const [me, challenges, topics] = await Promise.all([fetchMe(), fetchDailyChallenges(), fetchTopics()]);
  // Le groupe de ton niveau déclaré d'abord : c'est le défi de tes pairs.
  const mine = (challenge: DailyChallenge) =>
    Boolean(me?.declared_level && challenge.group_levels.includes(me.declared_level));
  const ordered = [...challenges].sort((a, b) => Number(mine(b)) - Number(mine(a)));

  const [main, ...others] = ordered;

  return (
    <>
      {main && <PageFigure name={figureFor(topics, main.topics)} />}
      <h1>Défi du jour</h1>
      <p className="mt-5 max-w-[58ch] text-lg text-body">
        Un exercice par année d&apos;études, 30 minutes, une seule tentative. Tu écris ta copie à la main et tu la
        prends en photo avant la fin du temps.
      </p>

      {main ? (
        <MainChallenge challenge={main} me={me} topics={topics} />
      ) : (
        <p className="mt-10 text-lg text-body">Pas de défi ouvert pour l&apos;instant. Le prochain ouvre à minuit.</p>
      )}

      <SideColumn label="Règles du défi" className="max-xl:mt-10">
        <details className="xl:hidden">
          <summary className="py-1.5 text-ink-deep hover:underline">Les règles du défi</summary>
          <Rules />
        </details>
        <div className="max-xl:hidden">
          <h2 className="!text-xl">Les règles</h2>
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
              <OtherChallenge key={challenge.id} challenge={challenge} me={me} topics={topics} />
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
