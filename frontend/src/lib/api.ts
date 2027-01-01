// Client de l'API Django pour les composants serveur. Il transmet les cookies
// du visiteur, pour que Django reconnaisse sa session.
import { cookies } from "next/headers";
import { unstable_rethrow } from "next/navigation";

// 127.0.0.1 plutôt que localhost : Node résout localhost en ::1, où runserver n'écoute pas.
const API_URL = process.env.API_URL ?? "http://127.0.0.1:8000";

/** Pour un `.catch` : null en cas d'erreur, sauf les signaux internes de Next
 * (rendu dynamique, redirection), qui doivent remonter. */
export function nullOnError(error: unknown): null {
  unstable_rethrow(error);
  return null;
}

export type Level = {
  code: string;
  name: string;
  track: string;
  year: number;
};

/** Chapitre (parent null) ou notion, rangée sous son chapitre. */
export type Topic = {
  name: string;
  slug: string;
  /** Slug du chapitre d'une notion ; null pour un chapitre. */
  parent: string | null;
  /** Exercices publiés. */
  exercises: number;
};

export type ExerciseSummary = {
  id: number;
  /** Titre ; ses formules sont écrites entre $…$ (voir MathText). */
  title: string;
  /** Le même titre en texte, formules en clair : pour l'onglet, les moteurs, les partages. */
  title_text: string;
  difficulty: number;
  primary_level: string;
  levels: string[];
  /** Noms des chapitres. */
  topics: string[];
  /** Noms des notions (sous-chapitres). */
  notions: string[];
  validated_solutions: number;
  /** Solutions envoyées (en relecture, validées ou à reprendre) : les solutions restent privées. */
  submitted_solutions: number;
  votes: number;
  published_at: string;
  /** Un corrigé existe. Son texte ne vient qu'à l'ouverture, par un membre : voir Correction. */
  has_correction: boolean;
  /** Publié depuis moins d'une semaine. */
  is_new: boolean;
  /** Auteur, quand c'est un membre ; vide pour les exercices de la rédaction. */
  author_profile: MemberRef | null;
  /** Banque publique d'où vient l'énoncé (lib/banques.ts), et son numéro officiel ; vides sinon. */
  bank: string;
  bank_number: number | null;
  /** Repris d'un concours par la rédaction (CCINP, Mines-Ponts, Centrale). */
  from_contest: boolean;
};

/** Exercice du fil d'accueil, avec la raison de sa présence. */
export type FeedItem = ExerciseSummary & {
  reason: "tendance" | "a_resoudre" | "exploration";
  reason_label: string;
};

export type ExerciseSort = "recent" | "popular" | "trending" | "unsolved";

export type AiUsage = "aucune" | "relecture" | "aide_idee" | "generee";

/** Photo d'une page de copie manuscrite. L'adresse, sur /api, vérifie qui la demande. */
export type CopyPhoto = { id: number; url: string; width: number; height: number };

export type ExerciseLink = { id: number; title: string };

export type ExerciseDetail = ExerciseSummary & {
  statement: string;
  hints: string[];
  author: string | null;
  source_type: string;
  source_reference: string;
  license: string;
  /** Exercice canonique, si celui-ci a été fusionné comme doublon. */
  merged_into: number | null;
  variants: ExerciseLink[];
  stats: ExerciseStats;
};

/** Des personnes, pas des copies : qui a lu l'énoncé, qui a envoyé une copie, qui l'a réussi. */
export type ExerciseStats = { readers: number; senders: number; solvers: number };

export type SimilarityBand = "quasi_copie" | "tres_similaire" | "variante" | "peut_etre_lie";

/** Exercice publié proche d'un énoncé en cours de rédaction. */
export type SimilarExercise = {
  id: number;
  title: string;
  statement: string;
  primary_level: string;
  validated_solutions: number;
  band: SimilarityBand;
  band_label: string;
  score: number | null;
};

export type Me = {
  id: number;
  username: string;
  email: string;
  email_verified: boolean;
  declared_level: string | null;
  trust_level: number;
  points: number;
  /** Niveau de contributeur, de 1 à 30. */
  contributor_level: number;
  pending_reviews: number;
  /** Questions de compréhension à ouvrir ou à finir : il y a un délai. */
  pending_questions: number;
  leaderboard_visible: boolean;
  email_notifications: boolean;
  weekly_digest: boolean;
  daily_challenge_notifications: boolean;
  /** Faux pour un compte créé avec Google, tant qu'il n'a pas choisi de mot de passe. */
  has_password: boolean;
  google_linked: boolean;
  unread_notifications: number;
  academic_verified_at: string | null;
  /** Domaine de l'adresse académique vérifiée ; l'adresse elle-même n'est pas gardée. */
  academic_domain: string;
  /** Équipe du site (accès à l'admin) : relit et publie les rappels de cours. */
  is_staff: boolean;
  /** Équipe de modération : ce qui attend dans ses files ; 0 pour les autres membres. */
  moderation_pending: number;
  /** Profil public. */
  bio: string;
  avatar: Avatar;
  /** Dessin choisi en bannière ; vide, celui d'un chapitre favori (bannerOf). */
  banner: string;
  featured_badges: string[];
  /** Slugs des chapitres et notions favoris. */
  favorite_topics: string[];
};

export type AppNotification = {
  id: number;
  kind: string;
  title: string;
  body: string;
  url: string;
  created_at: string;
  read: boolean;
};

export type TrainingOptions = {
  durations: number[];
  recommended: number;
};

export type TrainingStatus = "en_cours" | "en_pause" | "rendue" | "abandonnee";

/** Session chronométrée, entraînement ou défi du jour ; le temps est celui du serveur. */
export type TrainingSession = {
  id: number;
  kind: "entrainement" | "defi";
  exercise_id: number;
  exercise_title: string;
  statement: string;
  hints: string[];
  status: TrainingStatus;
  duration_s: number;
  limit_s: number;
  elapsed_s: number;
  remaining_s: number;
  pauses_left: number;
  focus_losses: number;
  /** Photos de la copie arrivées depuis le téléphone. */
  photo_count: number;
  solution_id: number | null;
  solution_status: SolutionStatus | null;
  median_elapsed_s: number | null;
  self_rating: number | null;
  started_at: string;
  submitted_at: string | null;
  /** En défi, `hints` ne contient que les indications ouvertes. */
  hint_count: number;
  hints_opened: number;
  challenge_closes_at: string | null;
  points_max: number | null;
  bonus: number | null;
  /** Défi : points gagnés quand la copie sera validée par les pairs. */
  justification_points: number;
};

export type DailyChallenge = {
  id: number;
  /** Niveau de l'exercice tiré : ses points comptent pour ce niveau. */
  level: string;
  level_name: string;
  /** Groupe de niveaux auquel le défi s'adresse (« 1re année · L1 et sup »), et ses niveaux. */
  group_label: string;
  group_levels: string[];
  exercise_title: string;
  /** Noms des chapitres de l'exercice. */
  topics: string[];
  difficulty: number;
  minutes: number;
  points_max: number;
  closes_at: string;
  hint_count: number;
  attempt: {
    session_id: number;
    status: TrainingStatus;
    justification_points: number;
  } | null;
  /** Il a ouvert le corrigé de cet exercice : ce défi lui est fermé. */
  correction_opened: boolean;
};

export type WeekStatus = "atteint" | "joker" | "vacances" | "manque";

export type PersonalGoal = {
  id: number;
  kind: "solutions" | "chrono_semaine";
  title: string;
  target: number;
  done: number;
  deadline: string;
  topic: string | null;
  per_week: boolean;
};

export type Progress = {
  week: string;
  goal_days: number;
  days: { date: string; active: boolean; future: boolean }[];
  active_days: number;
  achieved: boolean;
  streak: number;
  jokers_left: number;
  vacation: { start: string; end: string } | null;
  history: {
    week: string;
    week_start: string;
    goal: number;
    active_days: number;
    status: WeekStatus;
    status_label: string;
  }[];
  goals: PersonalGoal[];
  contributor: ContributorLevel;
  skills: Skill[];
  summary: ProgressSummary;
  /** Copies récentes : celles à reprendre, puis en cours, puis validées. */
  copies: MyCopy[];
  /** Badges pas encore obtenus, les plus avancés d'abord. */
  next_badges: BadgeProgress[];
};

export type ProgressSummary = {
  /** Exercices différents réussis (solution validée). */
  validated_exercises: number;
  copies_sent: number;
  in_review: number;
  needs_work: number;
  points_week: number;
  reviews_done: number;
};

export type MyCopy = {
  id: number;
  exercise_id: number;
  exercise_title: string;
  status: SolutionStatus;
  reviews_done: number;
  reviews_expected: number;
  published_at: string | null;
  validated_at: string | null;
};

export type BadgeProgress = { slug: string; name: string; criterion: string; done: number; target: number };

/** Niveau de contributeur, de 1 à 30 ; `next` est null au niveau 30. */
export type ContributorLevel = {
  level: number;
  points: number;
  floor: number;
  next: number | null;
};

/** Maîtrise d'un chapitre, de 0 à 5, et l'exercice proposé un cran au-dessus. */
export type Skill = {
  topic: string;
  slug: string;
  mastery: number;
  solved: number;
  target: number;
  next: { id: number; title: string; difficulty: number } | null;
};

/** Avatar d'un membre : nom de couleur (voir AVATAR_TINTS) et symbole, ou son initiale. */
export type Avatar = { color: string; symbol: string; custom_symbol: boolean };

export type BadgeRef = { slug: string; name: string };

/** Un membre en petit : pseudo, avatar et vitrine (jusqu'à trois badges). */
export type MemberRef = { username: string; avatar: Avatar; featured_badges: BadgeRef[] };

export type EarnedBadge = { slug: string; name: string; criterion: string; awarded_at: string };

export type LeaderboardEntry = {
  rank: number;
  username: string;
  declared_level: string | null;
  points: number;
  is_me: boolean;
  avatar: Avatar;
  /** Vitrine du membre : jusqu'à trois badges. */
  featured_badges: BadgeRef[];
};

export type Leaderboard = {
  /** "global", un code de niveau, ou "pantheon". */
  board: string;
  board_label: string;
  /** Semaine ISO, « 2026-W44 » ; null pour le Panthéon. */
  week: string | null;
  week_start: string | null;
  week_end: string | null;
  /** Définitif 24 h après la fin de la semaine. */
  final: boolean;
  previous_week: string | null;
  next_week: string | null;
  peers_level: string | null;
  total: number;
  top: LeaderboardEntry[];
  me: {
    rank: number | null;
    points: number | null;
    /** Pourquoi le visiteur n'est pas classé. */
    message: string | null;
    /** Voisins de chaque côté, quand le visiteur est hors du top 50. */
    neighbours: LeaderboardEntry[];
  } | null;
};

export type ReportTarget = "exercise" | "solution";

export type DecisionType = "sanction" | "report" | "signal" | "message";

export type Decision = {
  type: DecisionType;
  id: number;
  title: string;
  reason: string;
  decided_at: string | null;
  ends_at: string | null;
  /** Pour une sanction : en cours, terminée ou levée. */
  state: "en_cours" | "terminee" | "levee" | null;
  appeal_deadline: string | null;
  can_appeal: boolean;
  appeal_status: "en_attente" | "maintenue" | "annulee" | "sans_objet" | null;
  appeal_status_label: string | null;
  appeal_note: string | null;
};

/** Un de mes signalements, avec son issue. */
export type MyReport = {
  id: number;
  target: ReportTarget;
  exercise_id: number;
  title: string;
  reason: string;
  reason_label: string;
  status: "ouvert" | "confirme" | "rejete";
  status_label: string;
  created_at: string;
  decided_at: string | null;
  /** Points du signalement confirmé, 0 sinon. */
  points: number;
};

export type BadgeInfo = {
  slug: string;
  name: string;
  criterion: string;
  /** Faux tant que la fonctionnalité dont dépend le badge n'existe pas. */
  available: boolean;
  holders: number;
  awarded_at: string | null;
};

export type TeamRole = "moderateur" | "administrateur";

export type Member = {
  username: string;
  is_me: boolean;
  declared_level: string | null;
  declared_level_name: string | null;
  trust_level: string;
  /** Rôle dans l'équipe, annoncé à côté du pseudo ; vide pour les autres membres. */
  role: TeamRole | "";
  joined: string;
  bio: string;
  avatar: Avatar;
  /** Dessin choisi en bannière ; vide, celui d'un chapitre favori (bannerOf). */
  banner: string;
  featured_badges: EarnedBadge[];
  favorite_topics: { slug: string; name: string }[];
  /** null, comme le niveau, si le membre a masqué sa présence dans les classements. */
  points: number | null;
  contributor_level: number | null;
  exercises_published: number;
  solutions_validated: number;
  reviews_done: number;
  streak_weeks: number;
  badges: EarnedBadge[];
  recent_exercises: ExerciseSummary[];
};

export type ProfileOptions = { colors: string[]; symbols: string[]; banners: string[] };

export type SolutionStatus = "under_review" | "validated" | "needs_work" | "hidden";

export type AuthorReview = {
  verdict: "correcte" | "lacunes" | "incorrecte";
  verdict_label: string;
  comment: string;
  submitted_at: string;
};

export type MySolution = {
  id: number;
  body: string;
  /** Défi du jour : l'énoncé reçu, avec ses propres valeurs ; vide pour une copie libre. */
  variant_statement: string;
  photos: CopyPhoto[];
  ai_usage: AiUsage;
  status: SolutionStatus;
  published_at: string | null;
  validated_at: string | null;
  /** Relectures rendues du tour en cours, anonymes : l'auteur les lit dès qu'elles arrivent. */
  reviews: AuthorReview[];
  /** Relectures attendues (trois au moins) ; 0 tant que la copie n'est pas en relecture. */
  reviews_expected: number;
  /** En relecture depuis plus de 72 heures : l'équipe est prévenue (« team »), ou l'auteur y est seul
   * et personne d'autre ne peut la relire (« nobody »). Vide sinon. */
  late: "" | "team" | "nobody";
  /** Copie modèle : l'accord de l'auteur, et si l'équipe a choisi cette copie. */
  model_consent: boolean;
  is_model: boolean;
  /** Envoyée après avoir ouvert la copie modèle : elle ne rapporte pas de points. */
  after_model: boolean;
};

/** La copie modèle d'un exercice, vue par le visiteur : les photos seulement s'il l'a ouverte. */
export type ModelCopy = {
  exists: boolean;
  can_open: boolean;
  opened: boolean;
  /** L'ouvrir privera de points une prochaine copie sur cet exercice. */
  costs_points: boolean;
  /** Copie d'un défi du jour : l'énoncé reçu par son auteur ; vide sinon, et avant l'ouverture. */
  variant_statement: string;
  photos: CopyPhoto[];
};

/** Le corrigé d'un exercice, vu par un membre. Ouvert, il ferme l'envoi de copies sur l'exercice. */
export type Correction = {
  opened: boolean;
  /** Ce qui le garde fermé pour l'instant ; vide s'il peut s'ouvrir, ou s'il l'est déjà. */
  lock: "" | "defi" | "chrono" | "relecture" | "question";
  /** Le texte, une fois ouvert ; vide avant. */
  body: string;
};

/** Pour l'équipe : une copie validée dont l'auteur accepte qu'elle serve de modèle. */
export type ModelCandidate = {
  id: number;
  variant_statement: string;
  photos: CopyPhoto[];
  validated_at: string | null;
  is_model: boolean;
};

export type ReviewTask = {
  id: number;
  /** La copie relue, pour pouvoir la signaler ; son auteur reste anonyme. */
  solution_id: number;
  /** Autre que « under_review » : l'équipe reprend une copie déjà décidée. */
  solution_status: SolutionStatus;
  assigned_at: string;
  /** Tirée au sort : à rendre avant `due_at`, sinon réattribuée. Spontanée : pas d'échéance. */
  assigned: boolean;
  due_at: string | null;
  exercise_id: number;
  exercise_title: string;
  exercise_statement: string;
  /** Défi du jour : cet énoncé a les valeurs tirées pour l'auteur, pas celles du titre. */
  challenge: boolean;
  primary_level: string;
  /** Noms des chapitres et des notions, mêlés. */
  topics: string[];
  solution_body: string;
  solution_photos: CopyPhoto[];
  /** Réponse attendue (en défi, pour les valeurs tirées) ; vide s'il n'y en a pas. */
  expected_answer: string;
  /** La même, écrite en maths ; vide si elle ne se lit pas. */
  expected_latex: string;
  ai_usage: AiUsage;
};

// Les réponses faites aux visiteurs sont gardées une minute : elles sont les mêmes pour tous. Si
// l'API redémarre, la dernière connue sert en attendant.
const VISITOR_CACHE_SECONDS = Number(process.env.VISITOR_CACHE_SECONDS ?? 60);
// Sauf celles dont l'adresse est libre (un mot cherché, une semaine) : elles rempliraient le disque.
const NEVER_CACHED = /[?&](q|week)=/;

/** null pour 401 et 404 ; une erreur pour le reste, dont l'API injoignable. */
async function get<T>(path: string): Promise<T | null> {
  const jar = await cookies();
  const signedIn = jar.has("sessionid");
  const response = await fetch(
    `${API_URL}/api${path}`,
    signedIn || NEVER_CACHED.test(path) || VISITOR_CACHE_SECONDS === 0
      ? { cache: "no-store", headers: signedIn ? { cookie: jar.toString() } : undefined }
      : { next: { revalidate: VISITOR_CACHE_SECONDS } },
  );
  if (response.status === 401 || response.status === 404) return null;
  if (!response.ok) throw new Error(`API ${path} : HTTP ${response.status}`);
  return (await response.json()) as T;
}

export type SitemapEntry = { id: number; updated_at: string };

/** Place d'une démonstration par rapport au programme de MP ; vide pour une fiche. */
export type ProofStatus = "" | "au-programme" | "preuve-hors-programme" | "hors-programme";

/** Fiche de rappels de cours de prépa, démonstration d'un théorème, ou article (les textes
 * ajoutés par la routine SEO). Non publié, seule l'équipe le voit. */
export type CourseNoteSummary = {
  slug: string;
  title: string;
  kind: "fiche" | "demonstration" | "article";
  status: ProofStatus;
  cycle: "sup" | "spe" | "lic";
  /** Filières dont le programme couvre la fiche, par exemple « MP, PSI ». */
  programs: string;
  position: number;
  /** Chapitre ou notion du site où la fiche est proposée. */
  topic: string | null;
  topic_name: string | null;
  published: boolean;
  updated_at: string;
};

export type CourseNote = CourseNoteSummary & {
  /** Markdown et LaTeX. */
  body: string;
  published_at: string | null;
  /** Titre et résumé pour les moteurs de recherche ; vides, le site les compose. */
  seo_title: string;
  description: string;
};

/** Données publiques, lues sans cookie de session. */
async function getPublic<T>(path: string): Promise<T> {
  const response = await fetch(`${API_URL}/api${path}`, { cache: "no-store" });
  if (!response.ok) throw new Error(`API ${path} : HTTP ${response.status}`);
  return response.json();
}

/** Ce que liste le plan du site : exercices publiés, niveaux, chapitres et rappels de cours
 * publiés (lus sans session : jamais les brouillons). */
export async function fetchSitemap() {
  const [exercises, levels, topics, courseNotes, demonstrations, articles] = await Promise.all([
    getPublic<SitemapEntry[]>("/sitemap"),
    getPublic<Level[]>("/levels"),
    getPublic<Topic[]>("/topics"),
    getPublic<CourseNoteSummary[]>("/course-notes"),
    getPublic<CourseNoteSummary[]>("/course-notes?kind=demonstration"),
    getPublic<CourseNoteSummary[]>("/course-notes?kind=article"),
  ]);
  return { exercises, levels, topics, courseNotes, demonstrations, articles };
}

/** Rappels de cours (ou démonstrations) visibles du visiteur : publiés, plus les brouillons
 * pour l'équipe. */
export async function fetchCourseNotes(topic?: string, kind: CourseNoteSummary["kind"] = "fiche") {
  const query = new URLSearchParams();
  if (topic) query.set("topic", topic);
  if (kind !== "fiche") query.set("kind", kind);
  const search = query.toString();
  return (await get<CourseNoteSummary[]>(`/course-notes${search ? `?${search}` : ""}`)) ?? [];
}

export function fetchDemonstrations(topic?: string) {
  return fetchCourseNotes(topic, "demonstration");
}

export function fetchArticles(topic?: string) {
  return fetchCourseNotes(topic, "article");
}

/** Fiches, démonstrations et articles qui parlent de ces mots, les mieux titrés d'abord. */
export async function searchTexts(query: string) {
  return (await get<CourseNoteSummary[]>(`/search?q=${encodeURIComponent(query)}`)) ?? [];
}

export function fetchCourseNote(slug: string) {
  return get<CourseNote>(`/course-notes/${encodeURIComponent(slug)}`);
}

export async function fetchLevels() {
  return (await get<Level[]>("/levels")) ?? [];
}

export async function fetchTopics() {
  return (await get<Topic[]>("/topics")) ?? [];
}

/** Exercices publiés ; `search` : mots cherchés dans le titre, l'énoncé et les chapitres. */
export async function fetchExercises(level?: string, sort: ExerciseSort = "recent", topic?: string, search?: string) {
  const query = new URLSearchParams({ sort });
  if (level) query.set("level", level);
  if (topic) query.set("topic", topic);
  if (search) query.set("q", search);
  return (await get<ExerciseSummary[]>(`/exercises?${query}`)) ?? [];
}

/** Fil d'accueil d'un niveau, ou de tous ; null si le niveau n'existe pas. */
export function fetchFeed(level?: string) {
  return get<FeedItem[]>(`/feed${level ? `?level=${encodeURIComponent(level)}` : ""}`);
}

export function fetchExercise(id: string) {
  return get<ExerciseDetail>(`/exercises/${encodeURIComponent(id)}`);
}

/** Exercices proches : même notion, puis même chapitre. */
export async function fetchRelated(id: number) {
  return (await get<ExerciseSummary[]>(`/exercises/${id}/related`)) ?? [];
}

/** Le visiteur connecté, ou null. */
export async function fetchMe() {
  return (await cookies()).has("sessionid") ? get<Me>("/auth/me") : null;
}

/** Un message du fil d'un exercice. Retiré, il n'a plus ni auteur ni texte. */
export type DiscussionReply = {
  id: number;
  author: MemberRef | null;
  team: boolean;
  exercise_author: boolean;
  body: string;
  created_at: string;
  removed: boolean;
  mine: boolean;
  /** Son auteur le retire ; l'équipe retire celui d'un autre, avec un motif. */
  can_remove: boolean;
  can_moderate: boolean;
  flagged: boolean;
};

export type DiscussionMessage = DiscussionReply & { replies: DiscussionReply[] };

export async function fetchMessages(exerciseId: number) {
  return (await get<DiscussionMessage[]>(`/exercises/${exerciseId}/messages`)) ?? [];
}

export async function fetchModelCopy(exerciseId: number) {
  return get<ModelCopy>(`/exercises/${exerciseId}/model-copy`);
}

/** Pour un membre connecté, sur un exercice qui a un corrigé. */
export async function fetchCorrection(exerciseId: number) {
  return get<Correction>(`/exercises/${exerciseId}/correction`);
}

/** Réservé à l'équipe du site : n'appeler que pour elle. */
export async function fetchModelCandidates(exerciseId: number) {
  return (await get<ModelCandidate[]>(`/exercises/${exerciseId}/model-candidates`)) ?? [];
}

export async function fetchMySolutions(exerciseId: number) {
  return (await get<MySolution[]>(`/exercises/${exerciseId}/my-solutions`)) ?? [];
}

export type ReviewDone = {
  id: number;
  exercise_id: number;
  exercise_title: string;
  primary_level: string;
  topics: string[];
  verdict: AuthorReview["verdict"];
  submitted_at: string;
  /** Le groupe a jugé comme lui ; null tant que la copie attend d'autres relecteurs. */
  agreed: boolean | null;
};

/** Ce que j'ai fait comme relecteur. */
export type Reviewer = {
  done: number;
  /** Relectures de copies déjà jugées, et celles où le groupe a jugé comme moi. */
  judged: number;
  agreed: number;
  points: number;
  recent: ReviewDone[];
};

/** null si le visiteur n'est pas connecté. */
export function fetchReviewer() {
  return get<Reviewer>("/reviews/mine");
}

export async function fetchReviewTasks() {
  return (await get<ReviewTask[]>("/reviews")) ?? [];
}

/** null si le classement ou la semaine n'existe pas. */
export async function fetchLeaderboard(params: { board: string; week?: string; peers?: boolean }) {
  const query = new URLSearchParams({ board: params.board });
  if (params.week) query.set("week", params.week);
  if (params.peers) query.set("peers", "true");
  return get<Leaderboard>(`/leaderboards?${query}`).catch((error: Error) => {
    // Semaine mal formée dans l'adresse : traitée comme introuvable.
    if (error.message.endsWith("HTTP 422")) return null;
    throw error;
  });
}

export function fetchTrainingOptions(exerciseId: string) {
  return get<TrainingOptions>(`/training/options/${encodeURIComponent(exerciseId)}`);
}

export async function fetchDailyChallenges() {
  return (await get<DailyChallenge[]>("/challenges/today")) ?? [];
}

export function fetchProgress() {
  return get<Progress>("/progress");
}

export function fetchTrainingSession(id: string) {
  return get<TrainingSession>(`/training/sessions/${encodeURIComponent(id)}`);
}

export function fetchNotifications() {
  return get<{ unread: number; items: AppNotification[] }>("/notifications");
}

/** Clé VAPID publique ; null si les notifications push ne sont pas configurées. */
export async function fetchPushKey() {
  return (await get<{ public_key: string | null }>("/push/key"))?.public_key ?? null;
}

export async function fetchProviders() {
  return (await get<{ google: boolean }>("/auth/providers")) ?? { google: false };
}

/** Copie en relecture que l'on peut choisir de relire (l'équipe : de corriger). */
export type OpenSolution = {
  solution_id: number;
  exercise_id: number;
  exercise_title: string;
  primary_level: string;
  topics: string[];
  published_at: string | null;
  /** Heures passées en relecture, depuis l'envoi ou la dernière révision. */
  waiting_hours: number;
  reviews_done: number;
  reviews_expected: number;
  /** Pas assez de relecteurs pour le consensus : seule l'équipe peut la débloquer. */
  short_staffed: boolean;
};

export type QuestionStatus =
  | "envoyee"
  | "ouverte"
  | "repondue"
  | "reussie"
  | "insuffisante"
  | "sans_reponse";

/** Question de compréhension : énoncé, solution et question arrivent une fois ouverte. */
export type ComprehensionQuestion = {
  id: number;
  exercise_id: number;
  exercise_title: string;
  status: QuestionStatus;
  status_label: string;
  open_until: string | null;
  answer_until: string | null;
  statement: string | null;
  solution_body: string | null;
  solution_photos: CopyPhoto[];
  question: string | null;
  answer: string;
  evaluation_note: string;
};

export type QuestionToEvaluate = {
  id: number;
  exercise_title: string;
  statement: string;
  solution_body: string;
  solution_photos: CopyPhoto[];
  question: string;
  expected_points: string[];
  answer: string;
  answered_at: string;
  llm_assessment: string | null;
  llm_assessment_label: string | null;
  llm_rationale: string;
};

/** Mes questions de compréhension ; null si le visiteur n'est pas connecté. */
export function fetchMyQuestions() {
  return get<ComprehensionQuestion[]>("/questions/mine");
}

/** Réponses à évaluer ; null pour qui n'est ni expert ni modérateur. */
export function fetchQuestionsToEvaluate() {
  return get<QuestionToEvaluate[]>("/questions/to-evaluate").catch((error: Error) => {
    if (error.message.endsWith("HTTP 403")) return null;
    throw error;
  });
}

export async function fetchOpenSolutions() {
  return (await get<OpenSolution[]>("/reviews/open")) ?? [];
}

/** Copie déjà validée ou à reprendre, que l'équipe peut corriger à nouveau. */
export type DecidedSolution = Pick<OpenSolution, "solution_id" | "exercise_title" | "primary_level" | "topics"> & {
  status: SolutionStatus;
};

/** Les dernières ; vide pour qui n'est pas de l'équipe. */
export async function fetchDecidedSolutions() {
  return (await get<DecidedSolution[]>("/reviews/decided")) ?? [];
}

/** Mes signalements ; null si le visiteur n'est pas connecté. */
export function fetchMyReports() {
  return get<MyReport[]>("/reports/mine");
}

export function fetchMyDecisions() {
  return get<Decision[]>("/decisions/mine");
}

export async function fetchBadges() {
  return (await get<BadgeInfo[]>("/badges")) ?? [];
}

/** Couleurs et symboles proposés pour l'avatar. */
export async function fetchProfileOptions() {
  return (await get<ProfileOptions>("/auth/profile-options")) ?? { colors: [], symbols: [], banners: [] };
}

export function fetchMember(username: string) {
  return get<Member>(`/members/${encodeURIComponent(username)}`);
}

// ---------------------------------------------------------------- équipe de modération

/** Niveau de confiance des modérateurs ; les administrateurs (is_staff) en font partie aussi. */
export const MODERATOR_TRUST_LEVEL = 4;
/** Niveau de confiance « Relecteur » : il permet de signaler des doublons. */
export const REVIEWER_TRUST_LEVEL = 2;

/** Peut relire : l'équipe, ou tout membre à l'adresse confirmée qui a déclaré son niveau ; il
 * relit les copies de son niveau et en dessous. Une relecture déjà confiée compte aussi. */
export function canReview(me: Me) {
  return isTeam(me) || (me.email_verified && me.declared_level !== null) || me.pending_reviews > 0;
}

export function isTeam(me: Me | null) {
  return Boolean(me && (me.is_staff || me.trust_level >= MODERATOR_TRUST_LEVEL));
}

export type SanctionKind = "avertissement" | "exclusion_classements" | "suspension" | "bannissement";

export type ModerationSummary = {
  reports: number;
  messages: number;
  appeals: number;
  appeals_overdue: number;
  duplicates: number;
};

/** Un membre dans une file : de quoi voir s'il récidive. */
export type MemberBrief = {
  username: string;
  status: string;
  status_label: string;
  active_sanction: string | null;
  past_decisions: number;
};

/** Prise en charge d'un dossier de modération par un membre de l'équipe. */
export type Claim = { username: string; since: string; mine: boolean };

export type ReportGroup = {
  id: number;
  reason: string;
  reason_label: string;
  target: "exercise" | "solution";
  exercise_id: number;
  exercise_title: string;
  statement: string;
  photos: CopyPhoto[];
  solution_status: string | null;
  author: MemberBrief | null;
  reports: { username: string; details: string; created_at: string }[];
  created_at: string;
  /** Ce que change la confirmation. */
  effect: string;
  can_decide: boolean;
  /** « Je m'en occupe » : qui a ouvert le dossier ; null si personne. */
  claim: Claim | null;
};

export type FlaggedMessage = {
  id: number;
  body: string;
  created_at: string;
  exercise_id: number;
  exercise_title: string;
  author: MemberBrief | null;
  in_reply_to: string | null;
  flags: { username: string; created_at: string }[];
  kept_before: boolean;
  can_decide: boolean;
  /** « Je m'en occupe » : qui a ouvert le dossier ; null si personne. */
  claim: Claim | null;
};

export type AppealItem = {
  id: number;
  member: MemberBrief;
  statement: string;
  created_at: string;
  due_at: string;
  overdue: boolean;
  decision_type: DecisionType;
  decision_title: string;
  decision_reason: string;
  decided_at: string | null;
  decided_by: string | null;
  url: string | null;
  can_decide: boolean;
  /** « Je m'en occupe » : qui a ouvert le dossier ; null si personne. */
  claim: Claim | null;
};

export type LogEntry = {
  id: number;
  created_at: string;
  actor: string | null;
  action: string;
  action_label: string;
  summary: string;
  member: string | null;
  url: string;
};

export type MemberRole = "nouveau" | "membre" | "relecteur" | "expert" | "moderateur" | "administrateur";

export type MemberFile = {
  username: string;
  joined_at: string;
  status: string;
  status_label: string;
  trust_level: number;
  trust_label: string;
  /** Le rôle, d'un mot ; changé par le formulaire unique de la fiche. */
  role: MemberRole;
  is_staff: boolean;
  is_moderator: boolean;
  email_verified: boolean;
  points: number;
  exercises: number;
  solutions: number;
  reviews: number;
  messages: number;
  reports_made: number;
  reports_confirmed: number;
  reports_rejected: number;
  sanctions: {
    id: number;
    kind: SanctionKind;
    label: string;
    reason: string;
    created_at: string;
    ends_at: string | null;
    active: boolean;
    decided_by: string | null;
    lifted_reason: string;
    appeal: string | null;
  }[];
  removals: {
    what: string;
    reason: string;
    decided_at: string | null;
    decided_by: string | null;
    url: string | null;
    appeal: string | null;
  }[];
  recent_messages: {
    id: number;
    body: string;
    created_at: string;
    exercise_id: number;
    exercise_title: string;
    removed: boolean;
  }[];
  log: LogEntry[];
  can_sanction: boolean;
  can_appoint: boolean;
  /** Administrateur : points, niveau, adresse, pseudo, suppression. */
  can_administer: boolean;
  /** Propriétaire du site : nommer ou retirer un administrateur. */
  can_make_admin: boolean;
};

/** Réservé à l'équipe : null pour un autre visiteur (l'API répond 403). */
async function teamGet<T>(path: string) {
  return get<T>(path).catch((error: Error) => {
    if (error.message.endsWith("HTTP 403")) return null;
    throw error;
  });
}

export function fetchModerationSummary() {
  return teamGet<ModerationSummary>("/moderation/summary");
}

export function fetchReportQueue() {
  return teamGet<ReportGroup[]>("/moderation/reports");
}

export function fetchFlaggedMessages() {
  return teamGet<FlaggedMessage[]>("/moderation/messages");
}

export function fetchAppealQueue() {
  return teamGet<AppealItem[]>("/moderation/appeals");
}

export function fetchModerationLog() {
  return teamGet<LogEntry[]>("/moderation/log");
}

export function fetchMemberFile(username: string) {
  return teamGet<MemberFile>(`/moderation/members/${encodeURIComponent(username)}`);
}

// ---------------------------------------------------------------- panneau d'administration

export type PanelDay = { date: string; signups: number; solutions: number; reviews: number };

export type PanelOverview = {
  members: number;
  members_week: number;
  members_active_week: number;
  reviewers: number;
  exercises: number;
  exercises_week: number;
  under_review: number;
  validated: number;
  needs_work: number;
  hidden: number;
  solutions_week: number;
  /** Copies qui attendent l'équipe (plus de 72 heures, ou relecteurs trop peu nombreux), sans
   * celles du membre qui regarde ni de ses comptes liés. */
  late: number;
  /** Ses propres copies dans ce cas : un autre membre de l'équipe s'en charge. */
  own_late: number;
  reviews_week: number;
  messages_week: number;
  moderation_pending: number;
  /** Les 14 derniers jours, du plus ancien au plus récent. */
  days: PanelDay[];
};

type PanelPage<T> = { total: number; page: number; pages: number; items: T[] };

export type PanelReview = {
  id: number;
  reviewer: string;
  team: boolean;
  assigned: boolean;
  verdict: "" | AuthorReview["verdict"];
  verdict_label: string;
  feedback: string;
  assigned_at: string;
  submitted_at: string | null;
  expired: boolean;
};

export type PanelSolution = {
  id: number;
  exercise_id: number;
  exercise_title: string;
  author: string | null;
  status: SolutionStatus;
  status_label: string;
  origin: string;
  origin_label: string;
  ai_usage: AiUsage;
  ai_usage_label: string;
  published_at: string | null;
  validated_at: string | null;
  waiting_hours: number | null;
  /** Attend l'équipe : plus de 72 heures en relecture, ou pas assez de relecteurs. */
  late: boolean;
  short_staffed: boolean;
  review_round: number;
  reviews_done: number;
  reviews_expected: number;
  reviews: PanelReview[];
  /** Points que la copie a rapportés à son auteur, annulations déduites. */
  points: number;
  /** Défi du jour : l'énoncé reçu par l'auteur, avec ses propres valeurs ; vide sinon. */
  variant_statement: string;
  photos: CopyPhoto[];
  is_model: boolean;
  after_model: boolean;
  /** L'administrateur peut la corriger lui-même : sa relecture vaut décision. */
  can_take: boolean;
};

export type PanelMember = {
  username: string;
  joined_at: string;
  last_login: string | null;
  status: string;
  status_label: string;
  trust_label: string;
  is_staff: boolean;
  is_moderator: boolean;
  email_verified: boolean;
  points: number;
  exercises: number;
  solutions: number;
  validated: number;
  reviews: number;
};

export type PanelExercise = {
  id: number;
  title: string;
  author: string | null;
  status: string;
  status_label: string;
  primary_level: string;
  difficulty: number;
  published_at: string | null;
  solutions: number;
  validated: number;
  under_review: number;
  readers: number;
  messages: number;
};

function panelQuery(params: Record<string, string | number | undefined>) {
  const query = new URLSearchParams();
  for (const [key, value] of Object.entries(params)) {
    if (value !== undefined && value !== "") query.set(key, String(value));
  }
  const text = query.toString();
  return text ? `?${text}` : "";
}

/** Réservé aux administrateurs : null pour les autres (l'API répond 403). */
export function fetchPanelOverview() {
  return teamGet<PanelOverview>("/panel/overview");
}

export function fetchPanelSolutions(params: { status?: string; q?: string; page?: number }) {
  return teamGet<PanelPage<PanelSolution>>(`/panel/solutions${panelQuery(params)}`);
}

export type PanelSort = { sort?: string; direction?: "asc" | "desc" };

export function fetchPanelMembers(params: { show?: string; q?: string; page?: number } & PanelSort) {
  return teamGet<PanelPage<PanelMember>>(`/panel/members${panelQuery(params)}`);
}

export function fetchPanelExercises(params: { status?: string; q?: string; page?: number } & PanelSort) {
  return teamGet<PanelPage<PanelExercise>>(`/panel/exercises${panelQuery(params)}`);
}

/** Un exercice tel que l'administration le modifie. */
export type PanelExerciseDetail = {
  id: number;
  title: string;
  statement: string;
  hints: string[];
  correction: string;
  final_answer: string;
  difficulty: number;
  primary_level: string;
  levels: string[];
  topics: string[];
  source_type: string;
  source_reference: string;
  status: string;
  status_label: string;
  author: string | null;
  published_at: string | null;
  edited_by_team_at: string | null;
  /** Exercice de la rédaction. */
  editorial: boolean;
};

export function fetchPanelExercise(id: number) {
  return teamGet<PanelExerciseDetail>(`/panel/exercises/${id}`);
}
