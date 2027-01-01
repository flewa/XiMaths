import type { Metadata } from "next";
import Link from "@/components/Link";

import { AudienceOptOut } from "@/components/Audience";
import { Bullets, ProseSection } from "@/components/Prose";
import { CONTACT_EMAIL } from "@/lib/legal";

export const metadata: Metadata = {
  title: "Confidentialité",
  description: "Données collectées par XiMaths, mesure d'audience, finalités, durées de conservation et droits.",
  alternates: { canonical: "/confidentialite" },
};

export default function PrivacyPage() {
  return (
    <article className="max-w-[720px]">
      <h1>Confidentialité</h1>

      <ProseSection title="Qui est responsable">
        <p>
          Le responsable de tes données est l&apos;éditeur de XiMaths (voir les{" "}
          <Link href="/mentions-legales" className="underline underline-offset-4">
            mentions légales
          </Link>
          ). Elles sont hébergées chez OVH. Pour toute question :{" "}
          <a href={`mailto:${CONTACT_EMAIL}`} className="underline underline-offset-4">
            {CONTACT_EMAIL}
          </a>
          .
        </p>
      </ProseSection>

      <ProseSection title="Ce que nous collectons">
        <Bullets
          items={[
            "Compte : pseudo, adresse email, mot de passe chiffré, niveau déclaré, préférences.",
            "Contributions : exercices, solutions, relectures, votes, signalements.",
            "Modération : les signalements que tu déposes, les décisions qui te concernent (motif, appel), et le journal où l'équipe les inscrit. Seule l'équipe de modération les lit ; si tu supprimes ton compte, ton pseudo en disparaît.",
            "Messages sous les exercices : publics, avec ton pseudo. Tu peux retirer les tiens ; un message retiré n'est plus montré à personne.",
            "Photos de copie, qui sont tes solutions (en libre, en entraînement et au défi du jour) : 3 pages au plus, réencodées à la réception, ce qui efface leurs métadonnées (lieu de la prise, appareil). Elles restent privées, même validées : seuls leurs relecteurs et l'équipe du site (modération et administration) les voient.",
            "Copie photographiée avant d'avoir un compte : elle reste dans ton navigateur, une semaine au plus. Elle n'est envoyée qu'une fois ton compte créé, sur la page de l'exercice.",
            "Copie modèle : seulement si tu coches la case d'accord, et si l'équipe choisit ta copie validée. Elle est alors montrée, sans ton pseudo, aux membres qui ont envoyé leur propre copie sur l'exercice. Tu retires ton accord quand tu veux, depuis la page de l'exercice : la copie cesse aussitôt d'être montrée. Le site retient aussi qui a ouvert la copie modèle d'un exercice, car une copie envoyée ensuite ne rapporte plus de points.",
            "Corrigés : le site retient quels corrigés tu as ouverts, et quand, car l'envoi de copie se ferme alors pour toi sur l'exercice. Cette liste n'est montrée à personne ; elle est dans l'export de tes données et disparaît avec ton compte.",
            "Activité : points, badges, sessions chronométrées (temps, nombre de sorties d'onglet, taille des collages venus d'ailleurs, jamais leur contenu), jours actifs, objectifs et mode vacances.",
            "Questions de compréhension, si l'une t'est posée : la question, ta réponse et l'évaluation.",
            "Lecture des exercices : pour chaque exercice que tu ouvres une fois connecté, la date de la première ouverture. Elle sert aux statistiques de l'exercice (combien l'ont lu, tenté, résolu) et n'est montrée à personne. Sans compte, la lecture est seulement comptée, sans rien retenir de toi.",
            "Exercice de la semaine par email, si tu t'y inscris : ton adresse et ton niveau, sans compte. Une demande jamais confirmée est effacée au bout de 7 jours ; se désabonner efface l'adresse aussitôt.",
            "Connexion Google, si tu l'utilises : ton adresse email et l'identifiant de ton compte Google.",
            "Notifications push, si tu les actives sur un appareil : l'adresse du service de push de ton navigateur et ses clés de chiffrement.",
            "Email académique, si tu en vérifies un : seulement son domaine et une empreinte chiffrée, qui l'empêche de vérifier un second compte. L'adresse elle-même n'est pas conservée.",
          ]}
        />
      </ProseSection>

      <ProseSection title="Pourquoi">
        <Bullets
          items={[
            "Faire fonctionner le service : publication, relecture par les pairs, points et classements.",
            "Protéger la communauté : limites de débit, détection des doublons, comptes liés. Aucune sanction n'est automatique.",
            "T'envoyer les emails que tu as choisis dans les réglages.",
          ]}
        />
        <p>
          Quand il est activé, le modèle Claude d&apos;Anthropic reçoit des énoncés publiés, pour la
          détection des doublons, et, si une question de compréhension t&apos;est posée, ta solution (les
          photos de ta copie) et ta réponse, pour préparer la question et l&apos;évaluation. Ni ton pseudo ni ton adresse
          ne lui sont transmis, et la décision reste toujours humaine.
        </p>
        <p>Pas de publicité, pas de revente de données, pas de traceur tiers.</p>
      </ProseSection>

      <ProseSection title="Sur quelle base">
        <Bullets
          items={[
            "Le contrat que tu acceptes en créant un compte : le compte, tes contributions, la relecture, les points, et les emails qui vont avec (confirmation d'adresse, mot de passe oublié, réponse à ta copie ; ce dernier se coupe dans les réglages).",
            "Ton consentement, que tu retires quand tu veux : la copie modèle, les notifications push, l'email académique, le résumé hebdomadaire, l'exercice de la semaine et les autres emails facultatifs.",
            "Notre intérêt légitime à protéger le site et à l'améliorer : limites de débit, lutte contre la fraude, modération, mesure d'audience. Tu peux t'y opposer.",
            "La loi, quand elle impose de garder ou de retirer un contenu signalé.",
          ]}
        />
      </ProseSection>

      <ProseSection title="Qui d'autre y a accès">
        <p>Des prestataires, pour ce seul travail :</p>
        <Bullets
          items={[
            "OVH (France) : l'hébergement du site.",
            "Brevo (France) : l'envoi des emails. Il reçoit ton adresse et le contenu du message.",
            "Anthropic (États-Unis) : seulement dans les cas décrits plus haut, sans ton pseudo ni ton adresse.",
            "Google : seulement si tu te connectes avec ton compte Google.",
          ]}
        />
      </ProseSection>

      <ProseSection title="Mesure d'audience">
        <p>
          Pour savoir combien de personnes utilisent XiMaths et quelles pages servent, nous comptons les visites
          avec Umami, installé sur notre propre serveur : rien ne part chez un tiers, et il ne pose aucun cookie.
          Pour chaque page vue : son adresse (sans les jetons qu&apos;elle peut contenir), le site d&apos;où tu
          viens, l&apos;appareil (type, système, taille d&apos;écran), le navigateur, la langue, et la ville ou le
          pays déduits de ton adresse IP. Celle-ci n&apos;est pas enregistrée : avec ton navigateur, elle sert à
          calculer un identifiant chiffré, renouvelé chaque mois, qui compte les visiteurs sans les reconnaître
          d&apos;un mois à l&apos;autre. Ces mesures ne sont pas reliées à ton compte. Si ton navigateur demande à
          ne pas être suivi (« Do Not Track »), rien n&apos;est compté.
        </p>
        <AudienceOptOut />
      </ProseSection>

      <ProseSection title="Cookies">
        <p>
          Seulement ceux nécessaires au service : la session, la protection contre la falsification de
          requêtes (CSRF), ton choix de thème et d&apos;animations, et la liste des pages dont tu as déjà lu l&apos;explication
          (pour la replier ensuite). La mesure d&apos;audience n&apos;en pose pas. Aucun ne demande ton consentement, et il n&apos;y a pas
          de bandeau.
        </p>
      </ProseSection>

      <ProseSection title="Combien de temps">
        <Bullets
          items={[
            "Compte et activité : tant que le compte existe.",
            "Notifications : 6 mois.",
            "Photos de copie jamais jointes à une solution : effacées au bout d'un jour.",
            "Abonnements push : jusqu'à ce que tu les désactives, ou que ton navigateur les révoque.",
            "Décisions de modération pour plagiat : effacées au plus tard 1 an après la décision.",
            "Questions de compréhension : tant que le compte existe ; elles sont effacées avec lui.",
            "Mesure d'audience : 25 mois, puis effacée.",
          ]}
        />
      </ProseSection>

      <ProseSection title="Tes droits">
        <p>
          Depuis les{" "}
          <Link href="/reglages" className="underline underline-offset-4">
            réglages
          </Link>
          , tu peux télécharger toutes tes données et supprimer ton compte. La suppression efface tes
          données personnelles ; tes contributions restent publiées sans ton pseudo, conformément à leur
          licence. Pour corriger une information, t&apos;opposer à un traitement ou poser une question, écris à{" "}
          <a href={`mailto:${CONTACT_EMAIL}`} className="underline underline-offset-4">
            {CONTACT_EMAIL}
          </a>
          . Tu peux aussi saisir la CNIL.
        </p>
      </ProseSection>
    </article>
  );
}
