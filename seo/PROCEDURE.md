# Routine SEO de XiMaths

La procédure que la routine relit et applique à chaque passage. Pour changer la routine, on
change ce document.

## En bref

À chaque passage, un agent Claude part des chiffres de Google Search Console. Il refait les
textes qui ont de la marge, réécrit les titres qui attirent peu et écrit un texte neuf sur une
recherche que les gens font vraiment. Tout arrive dans une pull request, que le propriétaire
du site fusionne.

C'est un site de maths : **une formule fausse coûte plus cher qu'une page qui manque**. La
qualité ne repose pas sur la bonne volonté de l'agent mais sur des règles qui bloquent :

- chaque résultat chiffré, exemple et contre-exemple est recalculé par la machine
  (`seo/verifications/`) ;
- chaque texte est relu par un second agent chargé d'y trouver des erreurs ;
- un contrôle refuse les textes hors règles (`seo/controle.py`, en CI).

## Les briques

| Brique | Rôle | Quand |
| --- | --- | --- |
| Relevé Search Console | `.github/workflows/search-console.yml` lance `seo/search_console.py` : clics, impressions, taux de clic et position, par page, par requête et par couple (page, requête), sur 28 jours et les 28 d'avant. Gardé 14 jours comme artifact, jamais dans le dépôt. | Chaque nuit |
| Opportunités | `seo/opportunites.py rapport` : pages à refaire, titres à réécrire, requêtes orphelines, changements à juger. `seo/opportunites.py urls` : les adresses à faire indexer. | À chaque passage |
| Contrôle | `seo/controle.py` (titre, description, liens, brouillon, script de vérification) et `seo/verifier.py` (les calculs), en plus des tests du site (formules KaTeX, PDF, liens anglais ↔ français). | En CI, avant fusion |
| IndexNow | Bing est prévenu d'une page anglaise au déploiement (`deploy/update.sh`) et d'un texte français à sa publication (`backend/courses/indexnow.py`). | Automatique |
| Titre pour Google | `titre_seo` et `description` dans l'en-tête d'un texte français : les changer ne le repasse pas en brouillon. Pages anglaises : `title` et `description`. | À chaque réécriture |
| Journaux | `seo/journal-titres.csv`, `seo/journal-refontes.csv` : chaque changement, ses chiffres d'avant, puis son verdict. `seo/lecons.md` : la mémoire d'un passage à l'autre. | À chaque passage |
| Coupe-circuit | Si le fichier `seo/PAUSE` existe, la routine ne change rien : elle fait le relevé et le signale. | Toujours |

## Cadence

Par passage, au plus : **1 texte neuf** (avec sa version anglaise quand la requête existe en
anglais), **2 refontes**, **3 titres**. Mieux vaut un passage qui ne fait rien qu'une refonte
« de façade ». Le propriétaire peut baisser ces nombres ici.

## Le passage, étape par étape

### 0. Préparer

1. Si `seo/PAUSE` existe : s'arrêter là, le dire.
2. Lire ce document et `seo/lecons.md`.
3. Partir de `main` à jour, sur la branche de travail de la session.
4. Télécharger le dernier relevé :

   ```bash
   id=$(gh api "repos/flewa/XiMaths/actions/artifacts?name=search-console&per_page=1" --jq '.artifacts[0].id')
   gh api "repos/flewa/XiMaths/actions/artifacts/$id/zip" > /tmp/search-console.zip
   unzip -o /tmp/search-console.zip -d seo/donnees/
   python seo/opportunites.py rapport > /tmp/opportunites.md
   ```

   Sans relevé (secret pas encore en place, workflow en échec), le dire et ne faire que les
   étapes sans chiffres : le chantier de départ (plus bas) et un sujet de la banque.

### 1. Juger les changements passés

Section « Changements à juger » du rapport. Un titre « perdu » reprend son ancien titre. Une
refonte « perdue » est relue : qu'est-ce qui a pu dérouter les lecteurs ou Google ? On corrige.
Le verdict va dans la colonne `verdict` du journal.

### 2. Refaire jusqu'à 2 pages

Section « Pages à refaire » : beaucoup d'impressions, entre la 4e et la 20e place, moins de
clics qu'attendu. Pour chacune, lire les requêtes qui l'amènent, puis les premiers résultats
de Google sur la requête principale.

Ce qui compte comme apport en maths (au moins un, vérifié) :

- **répondre à la requête exacte** : si on cherche « … par récurrence » et que la page prouve
  autrement, ajouter cette preuve ; si on cherche un exemple, en donner un, calculé ;
- **une application classique** traitée jusqu'au bout (exercice type des concours ou des
  partiels) ;
- **un contre-exemple** qui montre pourquoi une hypothèse est là ;
- **les erreurs fréquentes**, d'après les rapports de jury des concours (source primaire, avec
  le lien) ;
- **des liens vers les exercices** du chapitre sur XiMaths.

Jamais : allonger pour allonger, synonymes, introduction générale, nombre de mots à atteindre.
Si rien de nouveau ne tient, ne pas refaire : passer à la page suivante.

Un texte français dont le corps change **repasse en brouillon** jusqu'à ce que le propriétaire
le republie dans l'admin : le noter dans la section « À republier » de la PR. Noter chaque
refonte dans `seo/journal-refontes.csv`, avec les chiffres d'avant.

### 3. Réécrire jusqu'à 3 titres

Section « Titres à réécrire » : bien placés, mais moins de 60 % du taux de clic attendu.

- Français : `titre_seo` et `description` dans l'en-tête (la page reste en ligne). Anglais :
  `title` et `description`.
- Le titre commence par la requête principale, telle que les gens la tapent (« théorème de
  Rolle », « intégrale de Gauss »), puis une promesse **que la page tient** : « démonstration »,
  « preuve et exemple corrigé », le niveau (« MPSI, L1 »). 60 caractères au plus.
- La description (110 à 160 caractères) donne le résultat en mots et ce que la page apporte.
- Pas de LaTeX dans un titre ni une description : Google l'affiche brut. Quelques symboles
  Unicode (√, ∫, ≡, π) au plus.
- Noter chaque changement dans `seo/journal-titres.csv` (ancien titre, ancienne description,
  position, taux de clic et impressions d'avant). Un texte français change d'empreinte : relancer
  `npm run fiches-pdf` dans `frontend`.

### 4. Choisir un sujet neuf

1. D'abord les **requêtes orphelines** du rapport : le site sort dans Google pour elles, sans
   texte fait pour elles.
2. Sinon la banque `seo/sujets.md`, calée sur le calendrier des étudiants.
3. Prouver la demande : suggestions de recherche Google sur la formulation, et lecture des
   premiers résultats (qu'apportent-ils, que peut apporter XiMaths de plus ?).
4. **Un sujet, une page.** Chercher d'abord s'il est déjà traité (`grep -ri` dans
   `backend/courses/notes` et `frontend/content/en`, liste `RETIRED` de
   `backend/courses/sources.py`). S'il l'est, refaire la page existante (étape 2) au lieu d'en
   créer une autre. Les intégrales de Wallis, par exemple, vivent dans la formule de Stirling.

### 5. Écrire le texte

- **Un texte neuf de la routine est un article** : `backend/courses/notes/articles/<nom>.md`,
  servi à `/articles/<nom>`, rangé dans la page Articles (du plus récent au plus ancien) et
  proposé sur la page de sa notion. Les rubriques Rappels de cours et Démonstrations restent
  celles de la rédaction : la routine y refait des pages existantes (étapes 2 et 3), elle n'y
  en ajoute pas. Le propriétaire l'a demandé ; aucune page ne dit comment les articles sont
  écrits.
- En-tête d'un article : `titre`, `programmes`, `ordre` (le plus grand numéro des articles,
  plus un : c'est l'ordre de parution), `notion` (une notion du site, obligatoire), et `statut`
  seulement si l'article démontre un théorème. Une démonstration garde le plan `## Énoncé`,
  `## Idée`, `## Démonstration`, `## Remarques` ; une méthode, `## Le problème`, `## La
  méthode`, `## Exemple corrigé`, `## Pièges`.
- Conventions françaises : `\ [p]` pour les congruences, `]a, b[`, virgule décimale `0{,}5772`,
  macros du site (`\R`, `\Z`, `\N`, `\K`…). Pas de ligne qui commence par `|`, pas de tableau.
- Le `statut` (au programme ou non) se vérifie dans les **programmes officiels** des classes
  préparatoires (Bulletin officiel), pas de mémoire.
- Version anglaise : `frontend/content/en/<nom-anglais>.md` (`title`, `kind: article`,
  `french`, `levels`, `description`), sections `## Statement`, `## Idea`, `## Proof`,
  `## Remarks` pour une démonstration, conventions anglaises (`\pmod{n}`, `(a, b)`, point
  décimal).
- Pages « Réviser » (`frontend/content/reviser/`) et outils (`frontend/content/outils/`) : en ligne
  dès le déploiement. Elles citent les textes par leur slug (`@cours`) et les exercices par leur
  titre exact (`@exercices`) ; les tests refusent un nom inconnu. Date de relecture : `relu`.
- Aussi long que la preuve le demande, pas plus. Deux liens au moins vers d'autres pages du
  site (le chapitre d'exercices, les démonstrations voisines).
- Pas de PDF pour un article (les PDF sont ceux des fiches et des démonstrations ; après la
  refonte de l'une d'elles : `cd frontend && npm run fiches-pdf`).

### 6. Vérifier les maths

1. **Script de vérification** `seo/verifications/<nom du texte français>.py` : un `assert` par
   résultat chiffré, valeur exacte, exemple, contre-exemple ou inégalité du texte, recalculé en
   arithmétique exacte, avec SymPy ou mpmath. Lancer `python seo/verifier.py <nom>`.
   Attention aux pièges : `sympy.summation` « somme » des séries divergentes par prolongement
   (ζ(1/2) pour Σ 1/√n) ; une simplification qui échoue n'est pas une preuve d'inégalité.
   Préférer les bornes explicites et les calculs exacts.
2. **Relecture adverse** : lancer un second agent, sans le contexte du passage, avec seulement
   le texte, chargé d'y trouver des erreurs : hypothèse manquante, ordre des quantificateurs,
   division par zéro, cas limites (n = 0, 1 ; p = 2), raisonnement circulaire (utiliser le
   résultat à prouver), statut au programme, attribution ou date historique. Chaque remarque
   est corrigée, ou réfutée par écrit dans la PR.
3. **Rien d'inventé** : pas de « tombé aux Mines en 2019 » sans le sujet sous les yeux, pas de
   date ni d'attribution sans source ouverte (MacTutor, l'article d'origine), pas de chiffre
   sur le site ou ses membres. Une phrase qu'aucune source ne confirme est retirée.

### 7. Mailler

Deux ou trois liens vers le texte neuf depuis les pages proches. De préférence depuis les pages
anglaises, ou des textes français déjà refaits dans le même passage : chaque texte français
touché repasse en brouillon.

### 8. Contrôler, pousser, ouvrir la PR

```bash
cd backend && .venv/bin/python manage.py test
cd frontend && npx tsc --noEmit -p . && npm run lint && npx vitest run
python seo/controle.py --base origin/main
python seo/verifier.py
```

Puis pousser sur la branche de travail, et ouvrir ou compléter la PR du passage avec ces
sections : **Nouveau**, **Refait**, **Titres**, **À republier dans l'admin**, **Adresses à
faire indexer** (`python seo/opportunites.py urls --depuis <dernier déploiement> --verifier`,
10 au plus), **Garde-fous** (vérifications passées, remarques de la relecture adverse et leur
sort).

### 9. Finir

Ajouter dans `seo/lecons.md` ce que le passage a appris (deux ou trois lignes datées), et
dire au propriétaire ce qu'il a à faire : fusionner, déployer, republier, faire indexer.

## Une fois par mois

- **Doublons et cannibalisation** : deux textes sur la même requête se différencient (titres,
  angle) ou fusionnent. Une fusion passe par la liste `RETIRED` (redirection automatique) et se
  décide avec le propriétaire.
- On ne supprime pas une démonstration parce qu'elle a peu de clics : en maths, une page rare
  mais juste garde sa valeur. On la relie mieux.

## Chantier de départ

Avant que les chiffres arrivent, et entre deux passages sans opportunité : remettre aux règles
les pages anglaises (au 15 décembre 2026, 83 descriptions sur 87 sortent de 110 à 160
caractères, 15 titres dépassent 60 caractères, 32 pages n'ont aucun lien interne), par lots de
10, en commençant par les pages qui ont des impressions. Côté français, `titre_seo` et
`description` se posent sans faire repasser les textes en brouillon.

## Ce qui reste humain

- Fusionner la PR, déployer (`sudo ./deploy/update.sh`), publier ou republier les textes
  français dans l'admin (`/admin/courses/coursenote/?published_at__isempty=1`, action
  « Publier »).
- Faire indexer à la main, dans la Search Console, les 10 adresses du jour (« Inspecter
  l'URL », puis « Demander l'indexation ») : Google ne permet pas de l'automatiser.
- Les choix : le plan, le ton, ce qu'on promet du site, la fusion ou le retrait d'un texte.
- Les liens entrants (plus bas) : ce sont des relations, pas des scripts.

## Liens entrants (backlinks) pour un site de maths

Un lien d'un site sérieux vers XiMaths compte plus que dix pages de plus. Ceux qui valent :

- **Professeurs de prépa et chargés de TD** : beaucoup tiennent une page de ressources. Un
  e-mail court et personnel : qui on est, la page précise qui sert leur chapitre, les PDF
  libres d'usage. Jamais d'envoi en masse.
- **Forums de maths** (les-mathematiques.net, ilemaths.net, maths-forum.com) et, en anglais,
  Mathematics Stack Exchange : répondre vraiment aux questions, et donner le lien seulement
  quand la page y répond exactement, en disant qu'on en est l'auteur. Respecter les règles de
  chaque forum sur l'autopromotion.
- **Communautés d'étudiants** : Discord de prépa, associations de maths des universités,
  communautés Reddit d'étudiants, selon leurs règles.
- **Listes de ressources** : par exemple la liste GitHub « awesome-math », pour les pages
  anglaises, si elles répondent à ses critères.
- **À ne jamais faire** : acheter des liens, échanger des liens en masse, annuaires douteux,
  commentaires de blog avec lien, ajouter XiMaths sur Wikipédia (conflit d'intérêts). Google
  pénalise, et la communauté s'en souvient.

Suivi : Search Console, rubrique « Liens », « Principaux sites de provenance ».

## Mesure d'audience

Le site a déjà sa mesure d'audience : **Umami**, sur son propre serveur, sans cookie
(`https://stats.ximaths.fr`). Elle donne les pages vues, d'où viennent les visiteurs, et des
événements (inscription depuis une fiche, téléchargement d'un PDF, partage). Pas besoin d'un
second outil comme PostHog : il enverrait les visites d'étudiants, parfois mineurs, à un service
extérieur, et demanderait un bandeau de consentement pour ses fonctions avancées.

## Mise en route (une fois)

1. **Accès en lecture à la Search Console**, pour le relevé de nuit :
   1. Sur console.cloud.google.com, créer un projet (par exemple « ximaths-seo »).
   2. « API et services », « Bibliothèque » : activer « Google Search Console API ».
   3. « IAM et administration », « Comptes de service » : créer un compte de service, sans
      rôle. Dans ce compte, « Clés », « Ajouter une clé », format JSON : un fichier se
      télécharge.
   4. Dans la Search Console : « Paramètres », « Utilisateurs et autorisations », ajouter
      l'adresse du compte de service (elle finit par `iam.gserviceaccount.com`), avec
      l'autorisation « Restreint » (lecture seule).
   5. Sur GitHub, dépôt flewa/XiMaths : « Settings », « Secrets and variables », « Actions »,
      « New repository secret ». Nom : `GSC_SERVICE_ACCOUNT_JSON` ; valeur : tout le contenu du
      fichier JSON. Puis supprimer le fichier de l'ordinateur. Cette clé ne passe jamais par la
      conversation avec Claude.
   6. Onglet « Actions », « Relevé Search Console », « Run workflow » : le relevé doit passer.

   **Si la Search Console refuse l'adresse** (« adresse e-mail introuvable ») : c'est un bug
   de Google, connu depuis avril 2026, sur les comptes de service récents. Le compte de
   service prouve alors lui-même qu'il gère le site, et devient propriétaire validé de la
   propriété `https://ximaths.fr/` (le relevé, lui, ne demande que la lecture) :
   1. Dans Google Cloud, activer aussi « Google Site Verification API ».
   2. « Run workflow » avec l'étape `jeton` : le résumé du run donne le nom et le contenu du
      fichier de validation, à mettre dans `frontend/public/` (une PR), puis déployer.
   3. « Run workflow » avec l'étape `validation` : Google lit le fichier ; le résumé doit
      montrer `https://ximaths.fr/ : siteOwner`. Le fichier reste en place
      (`frontend/public/googlef8d8ddacdb9448d9.html`) : s'il disparaît, Google retire la
      validation.
   4. « Run workflow » avec l'étape `releve` (celle de chaque nuit) : le relevé doit passer.

   **Si le relevé reste vide** alors que la Search Console du propriétaire montre des
   chiffres, la propriété du propriétaire est sans doute de type Domaine (`ximaths.fr`,
   validée par un enregistrement TXT `google-site-verification=…` dans le DNS), et
   `https://ximaths.fr/` est une propriété à part, sans historique. Le compte de service
   valide alors aussi le domaine :
   1. « Run workflow » avec l'étape `jeton-dns` : le résumé du run donne la valeur de
      l'enregistrement TXT.
   2. Chez OVH : « Domaines », `ximaths.fr`, « Zone DNS », « Ajouter une entrée », type
      TXT, sous-domaine vide, la valeur du résumé. Garder l'enregistrement
      `google-site-verification` déjà présent : chaque propriétaire a le sien.
   3. « Run workflow » avec l'étape `validation-dns` (quelques minutes à quelques heures
      plus tard, le temps que le DNS se propage) : le résumé doit montrer
      `sc-domain:ximaths.fr : siteOwner`.
   4. « Run workflow » avec l'étape `releve` : il prend de lui-même la propriété de domaine,
      historique compris. L'enregistrement TXT reste en place.

   Le compte de service apparaît alors dans « Utilisateurs et autorisations » comme
   propriétaire validé. Pour le retirer : supprimer le fichier de validation du site, puis
   annuler sa validation depuis la liste des propriétaires de la Search Console.
2. **Bing Webmaster Tools** (bing.com/webmasters) : se connecter, « Importer depuis Google
   Search Console ». IndexNow est déjà branché.
3. **La routine** : une tâche programmée de Claude Code qui lance un passage, avec pour
   consigne « Lis seo/PROCEDURE.md et fais le passage du jour ».

## Coût et limites

- **Coût** : Search Console, Bing Webmaster Tools, IndexNow, GitHub Actions et Umami sont
  gratuits. La seule dépense est l'usage de Claude, qui croît avec la cadence.
- **Le dépôt est public** : le relevé n'y est pas écrit, mais les artifacts d'un dépôt public
  sont lisibles par tout compte GitHub pendant 14 jours. Ce sont des statistiques agrégées,
  sans donnée personnelle.
- Les chiffres de Google ont deux à trois jours de retard, et un changement ne se juge que
  quand toute la période relevée lui est postérieure, soit un mois environ : la routine apprend
  lentement. Un site récent a peu d'impressions au début, et donc peu d'opportunités.
- La machine vérifie des calculs, pas des démonstrations : la justesse d'un raisonnement repose
  sur la relecture adverse et sur les sources.
- La routine suit des règles, elle n'a pas d'intuition : un sujet absent des requêtes et des
  suggestions lui échappe. Les idées du propriétaire et des membres restent les bienvenues.
