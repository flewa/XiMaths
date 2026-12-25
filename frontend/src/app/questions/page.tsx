import type { Metadata } from "next";
import Link from "next/link";
import { redirect } from "next/navigation";

import { ApiUnavailable, logApiError } from "@/components/ExerciseMeta";
import { Icon } from "@/components/Icon";
import { MathText } from "@/components/MathText";
import { AnswerQuestion, OpenQuestion } from "@/components/Questions";
import { PageIntro } from "@/components/PageIntro";
import { type ComprehensionQuestion, fetchMyQuestions } from "@/lib/api";

export const metadata: Metadata = { title: "Questions de compréhension" };

const dateTime = new Intl.DateTimeFormat("fr-FR", { dateStyle: "long", timeStyle: "short" });

const WAITING: ComprehensionQuestion["status"][] = ["envoyee", "ouverte"];

const OUTCOMES: Partial<Record<ComprehensionQuestion["status"], { text: string; className: string }>> = {
  repondue: { text: "Réponse envoyée : un relecteur expérimenté l'évalue.", className: "text-body" },
  reussie: { text: "Réponse validée : les points de ta solution sont accordés.", className: "text-success" },
  insuffisante: {
    text: "Réponse jugée insuffisante : ta solution reste publiée, sans ses points de classement. Ce n'est pas une sanction.",
    className: "text-mute",
  },
  sans_reponse: {
    text: "Pas de réponse dans le délai : ta solution reste publiée, sans ses points de classement. Ce n'est pas une sanction.",
    className: "text-mute",
  },
};

const RULES = [
  "Tu as 72 heures pour ouvrir la question, puis 5 minutes pour répondre, sans document.",
  "Un relecteur expérimenté lit ta réponse et décide.",
  "Si elle est réussie, tu gagnes les points de ta solution, et aucune nouvelle question pendant 30 jours.",
  "Sans réponse, ou si elle est insuffisante, ta solution reste publiée, sans ses points de classement. Ce n'est pas une sanction.",
];

function ExerciseLink({ question }: { question: ComprehensionQuestion }) {
  return (
    <Link href={`/exercices/${question.exercise_id}`} className="text-ink-deep hover:text-accent-text">
      <MathText>{question.exercise_title}</MathText>
    </Link>
  );
}

/** Une question qui attend le membre : à ouvrir, ou ouverte (le chrono tourne). */
function WaitingQuestion({ question }: { question: ComprehensionQuestion }) {
  return (
    <li className="panneau">
      <p className="font-semibold text-accent-text">
        {question.status === "ouverte" ? "Question ouverte : réponds avant la fin du chrono" : "Une question sur ta solution"}
      </p>
      <p className="font-titre mt-1 text-2xl leading-tight">
        <ExerciseLink question={question} />
      </p>
      {question.status === "envoyee" ? (
        <div className="mt-4 space-y-3">
          {question.open_until && (
            <p className="max-w-[56ch] text-body">
              À ouvrir avant le <strong className="font-semibold text-ink-deep">{dateTime.format(new Date(question.open_until))}</strong>.
              Une fois ouverte, tu as 5 minutes, sans document. Choisis un moment au calme.
            </p>
          )}
          <OpenQuestion questionId={question.id} />
        </div>
      ) : (
        <AnswerQuestion question={question} />
      )}
    </li>
  );
}

function PastQuestion({ question }: { question: ComprehensionQuestion }) {
  const outcome = OUTCOMES[question.status];
  return (
    <li className="py-4">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <ExerciseLink question={question} />
        <span
          className={`inline-flex items-center gap-1 text-sm font-semibold ${outcome?.className ?? ""}`}
        >
          {question.status === "reussie" && <Icon name="check" size={16} />}
          {question.status_label}
        </span>
      </div>
      {outcome && <p className="mt-2 text-sm text-body">{outcome.text}</p>}
      {question.question && <p className="mt-2 text-sm text-mute">Question : {question.question}</p>}
      {question.evaluation_note && <p className="mt-1 text-sm text-mute">Motif : {question.evaluation_note}</p>}
    </li>
  );
}

export default async function QuestionsPage() {
  let questions;
  try {
    questions = await fetchMyQuestions();
  } catch (error) {
    logApiError(error);
    return <ApiUnavailable />;
  }
  if (!questions) redirect("/connexion?suivant=/questions");

  // Le serveur range déjà les questions en attente en tête.
  const waiting = questions.filter((question) => WAITING.includes(question.status));
  const past = questions.filter((question) => !WAITING.includes(question.status));

  return (
    <div className="max-w-[720px]">
      <h1>Questions de compréhension</h1>
      <PageIntro id="questions">
        Parfois, sur une solution classée ou qui rapporte beaucoup, on te pose une question courte sur ta propre
        solution. On ne t&apos;accuse de rien, on vérifie que tu l&apos;as comprise, et la réussite
        accorde ses points.
      </PageIntro>

      {waiting.length > 0 && (
        <section aria-labelledby="en-attente" className="mt-8">
          <h2 id="en-attente" className="sr-only">
            En attente
          </h2>
          <ul className="space-y-3">
            {waiting.map((question) => (
              <WaitingQuestion key={question.id} question={question} />
            ))}
          </ul>
        </section>
      )}

      {questions.length === 0 ? (
        <p className="mt-10 max-w-[62ch] text-lg text-body">
          Aucune question pour toi. Si l&apos;une t&apos;est posée, une notification te préviendra, et un email
          sauf si tu les as coupés dans tes réglages.
        </p>
      ) : (
        past.length > 0 && (
          <section aria-labelledby="historique" className="mt-10">
            <h2 id="historique">Historique</h2>
            <ul className="mt-2 divide-y divide-hairline border-b border-hairline">
              {past.map((question) => (
                <PastQuestion key={question.id} question={question} />
              ))}
            </ul>
          </section>
        )
      )}

      <section aria-labelledby="regles" className="mt-14">
        <h2 id="regles">Comment une question se passe</h2>
        <ul className="mt-3 max-w-[62ch] list-disc space-y-2 pl-5 text-body marker:text-stone">
          {RULES.map((rule) => (
            <li key={rule}>{rule}</li>
          ))}
        </ul>
      </section>
    </div>
  );
}
