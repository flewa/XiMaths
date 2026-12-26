import Link from "next/link";

import { type CourseNoteSummary, type ExerciseSummary, fetchCourseNotes, fetchDemonstrations, fetchExercises } from "@/lib/api";
import { anchorOf, frenchSpacing, notePath } from "@/lib/course-notes";
import { type Guide, exercisesOf, notesOf } from "@/lib/guides";
import { insecables } from "@/lib/typography";

import { Difficulty } from "./ExerciseMeta";
import { MathMarkdown } from "./MathMarkdown";
import { MathText } from "./MathText";

const KINDS: { kind: CourseNoteSummary["kind"]; one: string; many: string }[] = [
  { kind: "fiche", one: "Le cours", many: "Le cours" },
  { kind: "demonstration", one: "Démonstration", many: "Démonstrations" },
  { kind: "article", one: "Article", many: "Articles" },
];

/** Les textes à relire pour une partie du programme, une ligne par nature. */
function Notes({ notes }: { notes: CourseNoteSummary[] }) {
  if (notes.length === 0) return null;
  return (
    <dl className="mt-4 space-y-0.5">
      {KINDS.map(({ kind, one, many }) => {
        const some = notes.filter((note) => note.kind === kind);
        if (some.length === 0) return null;
        return (
          <div key={kind} className="flex flex-wrap items-baseline gap-x-4">
            <dt className="text-mute">{some.length > 1 ? many : one}</dt>
            {some.map((note) => (
              <dd key={note.slug}>
                <Link href={notePath(note)} className="lien inline-flex min-h-8 items-center">
                  {insecables(note.title)}
                </Link>
              </dd>
            ))}
          </div>
        );
      })}
    </dl>
  );
}

/** Les exercices d'une partie, sur une ligne chacun : ici on suit un ordre, on ne parcourt pas le
 * catalogue. */
function Exercises({ exercises }: { exercises: ExerciseSummary[] }) {
  if (exercises.length === 0) return null;
  return (
    <ul className="mt-5 divide-y divide-hairline border-y border-hairline">
      {exercises.map((exercise) => (
        <li key={exercise.id} className="group relative flex items-baseline justify-between gap-x-5 py-2.5">
          <Link
            href={`/exercices/${exercise.id}`}
            className="font-titre text-pretty text-lg leading-snug after:absolute after:inset-0 group-hover:!text-accent-text"
          >
            <MathText>{exercise.title}</MathText>
          </Link>
          <Difficulty value={exercise.difficulty} />
        </li>
      ))}
    </ul>
  );
}

/** Les parties d'une page de révision ou d'un outil : le texte, puis le cours et les exercices que
 * chacune appelle. Si l'API ne répond pas, le texte reste. */
export async function RevisionSections({ page }: { page: Guide }) {
  const [exercises, ...lists] = await Promise.all([
    fetchExercises().catch(() => []),
    fetchCourseNotes().catch(() => []),
    fetchDemonstrations().catch(() => []),
    fetchCourseNotes(undefined, "article").catch(() => []),
  ]);
  const notes = lists.flat();
  return page.sections.map((section) => {
    const id = anchorOf(section.title);
    return (
      <section key={id} id={id} aria-labelledby={`${id}-titre`} className="mt-14 scroll-mt-20">
        <h2 id={`${id}-titre`}>{insecables(section.title)}</h2>
        {section.text && (
          <div className="mt-3">
            <MathMarkdown>{frenchSpacing(section.text)}</MathMarkdown>
          </div>
        )}
        <Notes notes={notesOf(section, notes)} />
        <Exercises exercises={exercisesOf(section, exercises)} />
      </section>
    );
  });
}
