import Image from "next/image";
import Link from "@/components/Link";

import type { CourseNoteSummary, DailyChallenge, ExerciseDetail, ExerciseSummary, Level, Topic } from "@/lib/api";
import { demonstrationPath, notePath } from "@/lib/course-notes";
import { pdfPath } from "@/lib/fiches-pdf";
import { figureFor, figureOf } from "@/lib/figures";
import { LEVEL_TRACKS, plural } from "@/lib/labels";
import { chapterPath, levelPath } from "@/lib/seo-pages";
import { insecables } from "@/lib/typography";

import { ExerciseList } from "./ExerciseList";
import { largePrimaryButtonClass, primaryButtonClass, secondaryButtonClass } from "./Form";
import { Trace } from "./MathFigure";
import { MathMarkdown } from "./MathMarkdown";
import { MathText } from "./MathText";
import { RolleFigure } from "./RolleFigure";
import { SurfaceTournante } from "./SurfaceTournante";
import { TourneSurface } from "./TourneSurface";

export type LandingData = {
  levels: Level[];
  topics: Topic[];
  /** Les exercices les plus suivis, et leur nombre total sur le site. */
  exercises: ExerciseSummary[];
  exerciseCount: number;
  challenges: DailyChallenge[];
  notes: CourseNoteSummary[];
  proofs: CourseNoteSummary[];
  /** Un exercice court et facile, avec son énoncé : la page se termine dessus. */
  first: ExerciseDetail | null;
};

/**
 * L'accueil d'un visiteur. Il montre le site plutôt que de le décrire : de vrais exercices, le
 * défi du jour, une figure par chapitre, une copie relue, un théorème à manipuler, de vraies
 * fiches. Tout ce qui est compté vient de l'API ; une section sans contenu publié disparaît.
 */
export function Landing(data: LandingData) {
  return (
    <div className="landing page-wide">
      <Opening />
      <Now data={data} />
      <Chapters topics={data.topics} />
      <Reviews />
      <Proof proofs={data.proofs} />
      <Sheets notes={data.notes} proofs={data.proofs} />
      <Publish />
      <Afterwards />
      <Closing first={data.first} topics={data.topics} />
    </div>
  );
}

function Opening() {
  const figure = figureOf("accueil")!;
  return (
    <section className="relative -mt-16 overflow-hidden bg-canvas min-[75rem]:-mt-24">
      <div aria-hidden="true" className="figure-maths figure-accueil">
        <Image src={figure.craie} width={figure.width} height={figure.height} alt="" sizes="(min-width: 768px) 62vw, 112vw" loading="eager" fetchPriority="high" />
        <Trace name="accueil" figure={figure} />
        <SurfaceTournante />
      </div>
      <div className="cadre relative flex min-h-[min(56rem,100svh)] flex-col pb-8 pt-16 min-[75rem]:pt-24">
        <div className="my-auto pt-[38svh] md:pt-0">
          <h1 className="max-w-[10.2em] !text-[clamp(2.7rem,min(1.1rem+5vw,12vh),5.6rem)] !leading-[1.02]">
            Ta copie de maths, corrigée par d&apos;autres étudiants
          </h1>
          <p className="mt-6 max-w-[26em] text-pretty text-lg text-ink sm:mt-8 sm:text-xl sm:leading-normal">
            Des exercices de la L1 au M2 et en prépa. Écris ta solution à la main, envoie une photo, et trois
            relecteurs te disent ce qui est juste.
          </p>
          <div className="mt-8 flex flex-wrap items-center gap-x-8 gap-y-3 sm:mt-10">
            <Link href="/inscription" className={largePrimaryButtonClass}>
              Créer un compte
            </Link>
            <Link href="/exercices" className="inline-flex min-h-12 items-center text-lg font-semibold text-ink-deep hover:text-accent-text">
              Voir les exercices
            </Link>
          </div>
        </div>
        <p className="mt-12 text-sm text-mute md:ml-auto md:text-right">
          <MathText>{figure.caption}</MathText> <TourneSurface>Fais-la tourner</TourneSurface>
        </p>
      </div>
    </section>
  );
}

/** Ce qu'on peut faire tout de suite : les exercices suivis en ce moment, et le défi du jour. */
function Now({ data }: { data: LandingData }) {
  const { exercises, challenges, levels } = data;
  return (
    <section aria-labelledby="exercices" className="cadre pt-16 sm:pt-20">
      <div className={`grid gap-x-20 gap-y-14 ${challenges.length > 0 ? "lg:grid-cols-[minmax(0,1fr)_27rem]" : ""}`}>
        <div>
          <h2 id="exercices" className="grand-titre">
            Les exercices du moment
          </h2>
          {exercises.length > 0 && (
            <div className="mt-6">
              <ExerciseList exercises={exercises} showAuthor={false} />
            </div>
          )}
          <p className="mt-7">
            <Link href="/exercices" className={secondaryButtonClass}>
              {data.exerciseCount > exercises.length ? `Voir les ${data.exerciseCount} exercices` : "Voir les exercices"}
            </Link>
          </p>
        </div>
        {challenges.length > 0 && <Daily challenges={challenges} />}
      </div>
      <dl className="mt-16 grid gap-x-12 gap-y-6 sm:grid-cols-3">
        {LEVEL_TRACKS.map(({ track, label }) => (
          <div key={track}>
            <dt className="text-mute">{label}</dt>
            <dd className="mt-1 flex flex-wrap gap-x-5">
              {levels
                .filter((level) => level.track === track)
                .map((level) => (
                  <Link
                    key={level.code}
                    href={levelPath(level.code)}
                    title={`Exercices de maths en ${level.name}`}
                    className="font-titre inline-flex min-h-10 items-center text-xl hover:!text-accent-text"
                  >
                    {level.code}
                  </Link>
                ))}
            </dd>
          </div>
        ))}
      </dl>
    </section>
  );
}

function Daily({ challenges }: { challenges: DailyChallenge[] }) {
  const minutes = challenges[0].minutes;
  return (
    <section aria-labelledby="defi-du-jour" className="panneau self-start">
      <h2 id="defi-du-jour">Le défi d&apos;aujourd&apos;hui</h2>
      <p className="mt-3 text-body">
        Un exercice par année d&apos;études, une seule tentative. Il ferme à minuit et compte dans le classement de la
        semaine.
      </p>
      <ul className="mt-6 space-y-4">
        {challenges.map((challenge) => (
          <li key={challenge.id}>
            <span className="block text-sm text-mute">{challenge.group_label.split("·")[0].trim()}</span>
            <span className="font-titre block text-xl leading-snug">
              <MathText>{challenge.exercise_title}</MathText>
            </span>
          </li>
        ))}
      </ul>
      <p className="mt-8">
        <Link href="/defi" className={primaryButtonClass}>
          Commencer, {minutes} minutes
        </Link>
      </p>
    </section>
  );
}

// La place de chaque chapitre dans la grille : une grande figure, une petite, puis l'inverse.
const CHAPTERS = [
  { slug: "analyse", span: "lg:col-span-7", position: "50% 50%" },
  { slug: "arithmetique", span: "lg:col-span-5", position: "50% 50%" },
  { slug: "topologie", span: "lg:col-span-5", position: "50% 50%" },
  { slug: "algebre", span: "lg:col-span-7", position: "0% 100%" },
  { slug: "algebre-lineaire", span: "lg:col-span-4", position: "50% 50%" },
  { slug: "probabilites", span: "lg:col-span-4", position: "50% 56%" },
  { slug: "geometrie", span: "lg:col-span-4", position: "50% 50%" },
];

function Chapters({ topics }: { topics: Topic[] }) {
  const shown = CHAPTERS.flatMap((item) => {
    const topic = topics.find((candidate) => candidate.slug === item.slug);
    const figure = figureOf(item.slug);
    return topic && figure ? [{ ...item, topic, figure }] : [];
  });
  if (shown.length === 0) return null;
  return (
    <section aria-labelledby="chapitres" className="cadre pt-20 sm:pt-40">
      <h2 id="chapitres" className="grand-titre">
        Choisis ton chapitre
      </h2>
      <p className="mt-4 max-w-[52ch] text-lg text-body">
        Chaque dessin est un objet du chapitre, calculé. En corail, ce qu&apos;il faut y regarder.
      </p>
      <ul className="mt-8 grid grid-cols-2 gap-x-4 gap-y-7 sm:mt-10 sm:gap-x-6 sm:gap-y-12 lg:grid-cols-12">
        {shown.map(({ slug, span, position, topic, figure }) => (
          <li key={slug} className={`group relative max-sm:last:odd:col-span-2 ${span}`}>
            <div className="figure-maths figure-tracee h-36 rounded-xl bg-planche sm:h-72 lg:h-[23rem]">
              <Image
                src={figure.craie}
                width={figure.width}
                height={figure.height}
                alt=""
                sizes="50vw"
                className="size-full object-cover"
                style={{ objectPosition: position }}
              />
              <Trace name={slug} figure={figure} position={position} />
            </div>
            <h3 className="mt-3 sm:mt-4 sm:!text-2xl">
              <Link href={chapterPath(slug)} className="after:absolute after:inset-0 group-hover:text-accent-text">
                {topic.name}
              </Link>
            </h3>
            {/* Sur téléphone, deux dessins par ligne : la légende attend dans la page du chapitre. */}
            <p className="mt-1 max-w-[44ch] text-mute max-sm:hidden">
              <MathText>{figure.caption}</MathText>
            </p>
          </li>
        ))}
      </ul>
    </section>
  );
}

const COPY = `Soit $H_n = \\sum_{k=1}^{n} \\frac1k$. Montrons que $(H_n)$ diverge.

Pour $n \\geq 1$, on a

$$H_{2n} - H_n = \\sum_{k=n+1}^{2n} \\frac1k.$$

C'est une somme de $n$ termes, tous au moins égaux à $1/(2n)$, donc

$$H_{2n} - H_n \\geq n \\times \\frac{1}{2n} = \\frac12.$$

> Donc $(H_n)$ diverge. Comme elle est croissante, elle tend vers $+\\infty$.`;

const REVIEWS = [
  {
    verdict: "Correcte",
    color: "text-success",
    comment: "La minoration $H_{2n} - H_n \\geq \\frac12$ est juste, et tu dis bien pourquoi : $n$ termes, tous au moins égaux à $\\frac{1}{2n}$.",
  },
  {
    verdict: "Correcte avec lacunes",
    color: "text-warning",
    comment:
      "Il manque une phrase. Si $(H_n)$ convergeait, $H_{2n} - H_n$ tendrait vers $0$, ce que ta minoration interdit. C'est elle qui fait la preuve.",
  },
  {
    verdict: "Correcte",
    color: "text-success",
    comment: "Tu ne t'arrêtes pas à «\u00a0diverge\u00a0»\u00a0: avec la croissance, tu obtiens la limite $+\\infty$. C'est la conclusion attendue.",
  },
];

/** Une copie d'exemple et les trois avis qu'elle reçoit, côte à côte. */
function Reviews() {
  return (
    <section aria-labelledby="avis" className="cadre pt-20 sm:pt-40">
      <h2 id="avis" className="grand-titre max-w-[15em]">
        Trois relecteurs, trois avis écrits
      </h2>
      <p className="mt-4 max-w-[54ch] text-lg text-body">
        Ils sont tirés au sort et anonymes. Chacun donne son verdict et l&apos;explique. Voici un exemple, avec une copie
        retapée pour la lecture.
      </p>
      <div data-vue="" className="avis mt-12 grid items-start gap-x-16 gap-y-12 lg:grid-cols-[minmax(0,1fr)_minmax(0,1.05fr)]">
        <div className="copie border-t border-hairline-strong pt-3 text-lg text-ink-deep">
          <MathMarkdown>{COPY}</MathMarkdown>
        </div>
        <div className="border-t border-hairline-strong pt-6">
          <ol className="space-y-9">
            {REVIEWS.map((review, index) => (
              <li key={index} style={{ "--rang": index } as React.CSSProperties}>
                <p className="text-mute">
                  Relecteur {index + 1}&nbsp;: <span className={`verdict font-semibold ${review.color}`}>{review.verdict}</span>
                </p>
                <p className="mt-1.5 max-w-[42ch] text-xl leading-normal text-ink-deep">
                  <MathText>{review.comment}</MathText>
                </p>
              </li>
            ))}
          </ol>
          <p className="valide mt-9 max-w-[46ch] border-t border-hairline pt-6 text-body">
            <strong className="font-semibold text-success">Copie validée.</strong> Les trois la jugent juste, même avec
            une lacune&nbsp;: elle rapporte ses points.
          </p>
        </div>
      </div>
    </section>
  );
}

const ROLLE = "theoreme-de-rolle-et-accroissements-finis";
// Les preuves nommées sous la figure ; toutes les autres sont à un clic.
const SHOWN_PROOFS = 8;

/** Le théorème de Rolle, à manipuler, et les autres preuves du site. */
function Proof({ proofs }: { proofs: CourseNoteSummary[] }) {
  const rolle = proofs.find((proof) => proof.slug === ROLLE);
  const others = proofs.filter((proof) => proof.slug !== ROLLE).slice(0, SHOWN_PROOFS);
  return (
    <section aria-labelledby="preuves" className="cadre pt-20 sm:pt-40">
      <div className="grid items-center gap-x-16 gap-y-10 lg:grid-cols-[minmax(0,1.2fr)_minmax(0,1fr)]">
        <RolleFigure slopeLabel={<MathText>{"$f'(x) =$"}</MathText>} zeroLabel={<MathText>{"$f'(c) = 0$"}</MathText>} />
        <div className="max-lg:order-first">
          <h2 id="preuves" className="grand-titre">
            Comprends la preuve avant de l&apos;apprendre
          </h2>
          <div className="mt-6 text-lg text-ink-deep">
            <MathMarkdown>
              {
                "**Théorème de Rolle.** Soit $a < b$ et $f : [a, b] \\to \\R$ continue sur $[a, b]$, dérivable sur $]a, b[$, telle que $f(a) = f(b)$. Alors il existe $c \\in \\, ]a, b[$ tel que $f'(c) = 0$."
              }
            </MathMarkdown>
          </div>
          <p className="mt-4 text-body">
            Sur un segment, une fonction continue atteint ses bornes. Si elle n&apos;est pas constante, l&apos;une
            d&apos;elles est atteinte à l&apos;intérieur, et la tangente y est horizontale.
          </p>
          {rolle && (
            <p className="mt-7">
              <Link href={demonstrationPath(ROLLE)} className={secondaryButtonClass}>
                Lire la démonstration
              </Link>
            </p>
          )}
        </div>
      </div>
      {others.length > 0 && (
        <div className="mt-12 sm:mt-20">
          <p className="text-body">{plural(proofs.length, "démonstration")} sur le site, dont&nbsp;:</p>
          <ul className="mt-3 grid gap-x-14 sm:grid-cols-2">
            {others.map((proof) => (
              <li key={proof.slug} className="border-b border-hairline max-sm:nth-[n+5]:hidden">
                <Link href={demonstrationPath(proof.slug)} className="font-titre block py-3.5 sm:py-4 text-xl leading-snug hover:!text-accent-text">
                  {insecables(proof.title)}
                </Link>
              </li>
            ))}
          </ul>
          <p className="mt-6">
            <Link href="/demonstrations" className="lien">
              Toutes les démonstrations
            </Link>
          </p>
        </div>
      )}
    </section>
  );
}

const SHEETS = [
  { slug: "formulaire-trigonometrie", width: 1100, height: 1556 },
  { slug: "developpements-limites", width: 800, height: 1132 },
  { slug: "integrale-de-gauss", width: 800, height: 1132 },
];

/** De vraies fiches, telles qu'elles s'impriment. */
function Sheets({ notes, proofs }: { notes: CourseNoteSummary[]; proofs: CourseNoteSummary[] }) {
  const printable = [...notes, ...proofs].filter((note) => note.published && pdfPath(note.slug));
  const shown = SHEETS.flatMap((sheet) => {
    const note = printable.find((item) => item.slug === sheet.slug);
    return note ? [{ ...sheet, note }] : [];
  });
  if (shown.length === 0) return null;
  const [first, ...rest] = shown;
  const caption = (note: CourseNoteSummary) => (
    <figcaption className="mt-3 flex flex-wrap gap-x-4">
      <Link href={notePath(note)} className="lien">
        {insecables(note.title)}
      </Link>
      <a href={pdfPath(note.slug)!} className="lien" data-umami-event="fiche-pdf" data-umami-event-fiche={note.slug}>
        PDF
      </a>
    </figcaption>
  );
  return (
    <section aria-labelledby="fiches" className="cadre pt-20 sm:pt-40">
      <div>
        <div className="grid items-start gap-x-14 gap-y-12 lg:grid-cols-[minmax(0,1.15fr)_minmax(0,1fr)]">
          <figure className="max-lg:order-2">
            <Image
              src={`/accueil/${first.slug}.webp`}
              width={first.width}
              height={first.height}
              sizes="(min-width: 1024px) 48vw, 92vw"
              alt={`Première page de la fiche « ${first.note.title} », telle qu'elle s'imprime.`}
              className="h-auto w-full rounded-md"
            />
            {caption(first.note)}
          </figure>
          <div className="contents lg:block">
            <div className="max-lg:order-1">
              <h2 id="fiches" className="grand-titre">
                {printable.length} fiches à imprimer
              </h2>
              <p className="mt-4 max-w-[42ch] text-lg text-body">
                Formulaires, résumés de cours et démonstrations, en PDF et sans inscription. Un QR code ramène aux
                exercices du chapitre.
              </p>
              <p className="mt-6">
                <Link href="/fiches-revision" className={secondaryButtonClass}>
                  Voir toutes les fiches
                </Link>
              </p>
            </div>
            {rest.length > 0 && (
              <div className="grid grid-cols-2 gap-6 max-lg:order-3 max-sm:hidden lg:mt-14">
                {rest.map((sheet) => (
                  <figure key={sheet.slug}>
                    <Image
                      src={`/accueil/${sheet.slug}.webp`}
                      width={sheet.width}
                      height={sheet.height}
                      sizes="(min-width: 1024px) 20vw, 45vw"
                      alt={`Première page de la fiche « ${sheet.note.title} », telle qu'elle s'imprime.`}
                      className="h-auto w-full rounded-md"
                    />
                    {caption(sheet.note)}
                  </figure>
                ))}
              </div>
            )}
          </div>
        </div>
      </div>
    </section>
  );
}

const SOURCE = `Soit $f : [0, 1] \\to \\R$ continue.
Montrer que

$$
\\lim_{n \\to +\\infty} \\int_0^1 f(x^n) \\, dx = f(0).
$$`;

function Publish() {
  return (
    <section aria-labelledby="proposer" className="cadre pt-20 sm:pt-40">
      <h2 id="proposer" className="grand-titre">
        Propose ton exercice en LaTeX
      </h2>
      <p className="mt-4 max-w-[56ch] text-lg text-body">
        Colle ton énoncé, les formules s&apos;affichent pendant que tu écris. Tu gagnes 5 points la première fois
        qu&apos;un autre membre le résout, puis 3 à chaque nouvelle résolution.
      </p>
      <div className="mt-10 grid gap-x-16 gap-y-8 md:grid-cols-2">
        <div className="min-w-0 border-t border-hairline-strong pt-5">
          <p className="text-mute">Tu écris</p>
          <pre className="mt-4 whitespace-pre-wrap font-mono text-sm leading-loose text-ink">{SOURCE}</pre>
        </div>
        <div className="min-w-0 border-t border-hairline-strong pt-5">
          <p className="text-mute">Les autres lisent</p>
          <div className="mt-3 text-xl text-ink-deep">
            <MathMarkdown>{SOURCE}</MathMarkdown>
          </div>
        </div>
      </div>
      <p className="mt-6 max-w-[56ch] text-body">
        Ton énoncé reste à ton nom, sous licence{" "}
        <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.fr" className="lien">
          CC BY-SA 4.0
        </a>
        &nbsp;: chacun peut le réutiliser en te citant.
      </p>
    </section>
  );
}

const ANSWERS = [
  {
    question: "Qui la lit ?",
    answer:
      "Tes relecteurs, et l'équipe du site si elle doit prendre le relais. Les autres voient seulement combien de copies ont été envoyées et validées.",
  },
  {
    question: "Quand ai-je une réponse ?",
    answer:
      "Chaque relecteur a 72 heures, et tu lis son avis dès qu'il l'envoie. Si la relecture n'est pas finie au bout de 3 jours, l'équipe du site s'en charge.",
  },
  {
    question: "Et si elle est fausse ?",
    answer: "Tu sais où et pourquoi. Tu la complètes, puis tu la renvoies à trois nouveaux relecteurs.",
  },
  {
    question: "Et si je bloque ?",
    answer:
      "Déplie une indication, puis une autre. Il y a aussi un corrigé, avec un compte : une fois ouvert, tu ne peux plus envoyer de copie sur cet exercice, ni y gagner de points.",
  },
  {
    question: "Faut-il taper la solution ?",
    answer: "Non. Tu l'écris sur papier et tu la photographies avec ton téléphone, grâce à un QR code.",
  },
];

function Afterwards() {
  return (
    <section aria-labelledby="apres" className="cadre pt-20 sm:pt-40">
      <div className="grid gap-x-16 gap-y-8 lg:grid-cols-[minmax(0,1fr)_minmax(0,1.6fr)]">
        <h2 id="apres" className="grand-titre">
          Ce que devient ta copie
        </h2>
        <dl className="divide-y divide-hairline">
          {ANSWERS.map((item) => (
            <div key={item.question} className="py-7 first:pt-1">
              <dt className="font-titre text-2xl">{item.question}</dt>
              <dd className="mt-2 max-w-[54ch] text-lg text-body">{item.answer}</dd>
            </div>
          ))}
        </dl>
      </div>
    </section>
  );
}

/** La fin de la page : un vrai exercice à chercher, et le dessin de son chapitre. */
function Closing({ first, topics }: { first: ExerciseDetail | null; topics: Topic[] }) {
  const figure = figureOf((first && figureFor(topics, [...first.topics, ...first.notions])) ?? "geometrie")!;
  return (
    <section aria-labelledby="commencer" className="cadre pt-20 sm:pt-40">
      <div className="grid items-start gap-x-16 gap-y-12 lg:grid-cols-[minmax(0,1fr)_minmax(0,1.05fr)]">
        <div>
          <h2 id="commencer" className="grand-titre">
            Envoie ta première copie
          </h2>
          <p className="mt-4 max-w-[46ch] text-lg text-body">
            Choisis un exercice, écris ta solution et prends-la en photo. C&apos;est gratuit et sans publicité.
          </p>
          {first && (
            <div className="mt-8 border-t border-hairline-strong pt-5">
              <h3 className="text-balance !text-2xl">
                <Link href={`/exercices/${first.id}`} className="hover:text-accent-text">
                  <MathText>{first.title}</MathText>
                </Link>
              </h3>
              <div className="mt-1 text-lg text-ink-deep">
                <MathMarkdown>{first.statement}</MathMarkdown>
              </div>
            </div>
          )}
          <p className="mt-8 flex flex-wrap items-center gap-x-8 gap-y-3">
            <Link href="/inscription" className={largePrimaryButtonClass}>
              Créer un compte
            </Link>
            <Link href="/connexion" className="inline-flex min-h-12 items-center text-lg font-semibold text-ink-deep hover:text-accent-text">
              J&apos;ai déjà un compte
            </Link>
          </p>
        </div>
        <div aria-hidden="true" className="figure-maths max-sm:hidden">
          <Image src={figure.src} width={figure.width} height={figure.height} alt="" sizes="(min-width: 1024px) 48vw, 92vw" className="h-auto w-full" />
        </div>
      </div>
    </section>
  );
}
