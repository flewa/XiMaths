import type { Metadata } from "next";
import Link from "@/components/Link";

import { secondaryButtonClass } from "@/components/Form";
import { ProseSection } from "@/components/Prose";
import { fetchExercises } from "@/lib/api";
import { plural } from "@/lib/labels";
import { CONTACT_EMAIL } from "@/lib/legal";

export const metadata: Metadata = {
  title: "Pour les professeurs de maths du supérieur",
  description:
    "Exercices de prépa et de licence à donner en lien, avec indications, fiches à imprimer, énoncés réutilisables (CC BY-SA). Gratuit, sans publicité.",
  alternates: { canonical: "/professeurs" },
};

/** Page adressée aux enseignants : on les vouvoie, contrairement aux étudiants. */
export default async function TeachersPage() {
  const exercises = await fetchExercises().catch(() => []);
  const corrected = exercises.filter((exercise) => exercise.has_correction).length;
  return (
    <article className="max-w-[720px]">
      <h1>Pour les professeurs</h1>
      <p className="mt-5 text-lg text-body">
        {exercises.length > 0 ? plural(exercises.length, "exercice") : "Des exercices"} de prépa, de licence et de master,
        à donner à vos élèves par un simple lien. Gratuit et sans publicité.
      </p>

      <ProseSection title="Donner une feuille d'exercices">
        <p>
          Dans le catalogue, choisissez un niveau, un chapitre et une difficulté. L&apos;adresse de la page garde vos
          choix&nbsp;: copiez-la dans un message ou sur votre cahier de textes, vos élèves retrouvent la même liste.
        </p>
        <p className="pt-2">
          <Link href="/exercices" className={secondaryButtonClass}>
            Choisir des exercices
          </Link>
        </p>
      </ProseSection>

      <ProseSection title="Ce que voient vos élèves">
        <p>
          L&apos;énoncé, puis des indications à déplier une par une.
          {corrected > 0 &&
            ` ${corrected} exercices ont aussi un corrigé, lisible avec un compte : l'élève qui l'ouvre ne peut plus envoyer de copie sur l'exercice, ni y gagner de points.`}
        </p>
        <p>
          Avec un compte, ils envoient la photo de leur copie. D&apos;autres étudiants, de leur niveau ou au-dessus, ou
          l&apos;équipe du site, leur disent si elle est juste et ce qui manque. Leurs copies ne sont pas publiées.
        </p>
      </ProseSection>

      <ProseSection title="Imprimer les fiches de cours">
        <p>
          Chaque chapitre a sa fiche de deux pages au plus, en PDF&nbsp;: définitions, théorèmes avec leurs hypothèses, et
          pièges fréquents.{" "}
          <Link href="/fiches-revision" className="lien">
            Voir les fiches à imprimer
          </Link>
        </p>
      </ProseSection>

      <ProseSection title="Reprendre un énoncé">
        <p>
          Les exercices et les fiches sont sous licence{" "}
          <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.fr" rel="license noopener" className="lien">
            CC BY-SA 4.0
          </a>
          . Vous pouvez les photocopier, les modifier et les mettre dans vos feuilles de TD, à condition de citer XiMaths
          et de garder la même licence. Les énoncés de la banque de l&apos;oral du CCINP gardent celle du concours, sans
          usage commercial.
        </p>
      </ProseSection>

      <ProseSection title="Relire en tant qu'enseignant">
        <p>
          Un compte enseignant relit les copies de tous les niveaux. Pour l&apos;obtenir, créez un compte, puis
          écrivez-nous depuis votre adresse académique à{" "}
          <a href={`mailto:${CONTACT_EMAIL}`} className="lien">
            {CONTACT_EMAIL}
          </a>
          , en donnant votre pseudo.
        </p>
        <p>À la même adresse&nbsp;: une erreur dans un énoncé, un chapitre qui manque, une idée.</p>
      </ProseSection>

      <ProseSection title="Faire connaître le site">
        <p>
          Une{" "}
          <Link href="/affiche" className="lien">
            affiche A4 avec un QR code
          </Link>{" "}
          est prête à imprimer pour la salle de classe ou le CDI.
        </p>
      </ProseSection>

      <ProseSection title="Les données de vos élèves">
        <p>
          Un pseudo et une adresse email suffisent pour s&apos;inscrire, à partir de 15 ans, ou plus jeune avec
          l&apos;accord d&apos;un parent. Lire les exercices et les fiches ne demande aucun compte.{" "}
          <Link href="/confidentialite" className="lien">
            Tout sur la confidentialité
          </Link>
        </p>
      </ProseSection>
    </article>
  );
}
