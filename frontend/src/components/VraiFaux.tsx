import { VRAI_FAUX } from "@/lib/vrai-faux";

import { MathText } from "./MathText";
import { QuestionsVraiFaux } from "./QuestionsVraiFaux";

export const VRAI_FAUX_ID = "vrai-ou-faux";

/** Au bout d'une fiche de cours : des affirmations à juger, tirées de ses pièges fréquents. Les
 * formules sont composées ici ; seul le choix du lecteur demande du JavaScript. */
export function VraiFaux({ slug }: { slug: string }) {
  const affirmations = VRAI_FAUX[slug];
  if (!affirmations) return null;
  return (
    <section id={VRAI_FAUX_ID} aria-labelledby={`${VRAI_FAUX_ID}-titre`} className="course-note print-hidden scroll-mt-20">
      <h2 id={`${VRAI_FAUX_ID}-titre`}>Vrai ou faux ?</h2>
      <QuestionsVraiFaux
        slug={slug}
        questions={affirmations.map(({ enonce, vrai, raison }) => ({
          vrai,
          enonce: <MathText>{enonce}</MathText>,
          raison: <MathText>{raison}</MathText>,
        }))}
      />
    </section>
  );
}
