import type { AiUsage, SolutionStatus } from "@/lib/api";

export const AI_USAGE_OPTIONS: { value: AiUsage; label: string; help: string }[] = [
  { value: "aucune", label: "Aucune", help: "Raisonnement et rédaction personnels." },
  {
    value: "relecture",
    label: "Relecture ou mise en forme",
    help: "L'IA a corrigé la forme, pas le raisonnement. Points pleins.",
  },
  {
    value: "aide_idee",
    label: "Aide sur une idée",
    help: "L'IA t'a débloqué sur une étape. Points divisés par deux.",
  },
  {
    value: "generee",
    label: "Solution générée",
    help: "Publiée avec une étiquette, sans points.",
  },
];

/** Étiquette publique d'une solution ; rien quand l'IA n'a pas servi. */
export const AI_USAGE_BADGES: Record<AiUsage, string | null> = {
  aucune: null,
  relecture: "IA : relecture",
  aide_idee: "IA : aide sur une idée",
  generee: "Générée par IA",
};

export const SOLUTION_STATUS_LABELS: Record<SolutionStatus, string> = {
  under_review: "En relecture",
  validated: "Validée",
  needs_work: "À reprendre",
  hidden: "Masquée",
};

/** Ce que veut dire chaque cran de difficulté, de 1 à 5. */
export const DIFFICULTIES = [
  { value: 1, label: "Application directe du cours" },
  { value: 2, label: "Exercice classique" },
  { value: 3, label: "Demande une idée" },
  { value: 4, label: "Difficile" },
  { value: 5, label: "Très difficile" },
];

/** Les familles de niveaux, dans l'ordre des menus (champ `track` d'un niveau). */
export const LEVEL_TRACKS = [
  { track: "universite", label: "Université" },
  { track: "prepa", label: "Prépa scientifique" },
  { track: "prepa_eco", label: "Prépa ECG et B/L" },
];

export const dateFormat = new Intl.DateTimeFormat("fr-FR", { dateStyle: "long" });

// À l'heure de Paris : la page est rendue par un serveur réglé sur UTC.
const deadlineFormat = new Intl.DateTimeFormat("fr-FR", {
  day: "numeric",
  month: "short",
  hour: "numeric",
  minute: "2-digit",
  timeZone: "Europe/Paris",
});

/** Échéance lisible, après « à rendre » : « dans 5 h » quand elle approche, sinon « avant
 * 14 nov., 18:05 » ; null une fois passée. */
export function dueLabel(iso: string, now = new Date()) {
  const hours = Math.floor((new Date(iso).getTime() - now.getTime()) / 3_600_000);
  if (hours < 0) return null;
  if (hours < 1) return "dans moins d'une heure";
  if (hours < 24) return `dans ${hours} h`;
  return `avant ${deadlineFormat.format(new Date(iso)).replaceAll(" ", "\u00a0")}`;
}

/** Le temps qui reste, en court : « 2 j 23 h », « 5 h », « moins d'une heure » ; null une fois passé. */
export function timeLeft(iso: string, now: Date) {
  const hours = Math.floor((new Date(iso).getTime() - now.getTime()) / 3_600_000);
  if (hours < 0) return null;
  if (hours < 1) return "moins d'une heure";
  if (hours < 24) return `${hours}\u00a0h`;
  return [`${Math.floor(hours / 24)}\u00a0j`, hours % 24 > 0 && `${hours % 24}\u00a0h`].filter(Boolean).join(" ");
}

/** Une décimale, à la française : « 2,4 ». */
export const oneDecimal = new Intl.NumberFormat("fr-FR", { minimumFractionDigits: 1, maximumFractionDigits: 1 });

const monthYearFormat = new Intl.DateTimeFormat("fr-FR", { month: "long", year: "numeric", timeZone: "UTC" });

/** « octobre 2026 », d'une date du serveur. */
export function monthYear(date: string) {
  return monthYearFormat.format(new Date(date));
}

const monthFormat = new Intl.DateTimeFormat("fr-FR", { month: "long", timeZone: "UTC" });

/** « 1 tendance », « 3 tendances » : en français, 0 et 1 restent au singulier. */
export function plural(count: number, singular: string, pluralForm = `${singular}s`) {
  return `${count} ${count > 1 ? pluralForm : singular}`;
}

/** « à l'instant », « il y a 5 min », « il y a 3 h », « hier », « il y a 4 jours », puis la date.
 * `now` vient du serveur, pour que le rendu du navigateur soit le même. */
export function relativeTime(iso: string, now: string) {
  const minutes = Math.floor((new Date(now).getTime() - new Date(iso).getTime()) / 60_000);
  if (minutes < 1) return "à l'instant";
  if (minutes < 60) return `il y a ${minutes} min`;
  const hours = Math.floor(minutes / 60);
  if (hours < 24) return `il y a ${hours} h`;
  const days = Math.floor(hours / 24);
  if (days === 1) return "hier";
  if (days < 7) return `il y a ${days} jours`;
  return dateFormat.format(new Date(iso));
}

/** 1er, 2e, 3e… */
export function ordinal(rank: number) {
  return rank === 1 ? "1er" : `${rank}e`;
}

/** « du 19 au 25 octobre », « du 26 octobre au 1er novembre », depuis deux dates ISO. */
export function weekRange(start: string, end: string) {
  const [from, to] = [start, end].map((iso) => new Date(`${iso}T00:00:00Z`));
  const day = (date: Date) => (date.getUTCDate() === 1 ? "1er" : String(date.getUTCDate()));
  const month = (date: Date) => monthFormat.format(date);
  return month(from) === month(to)
    ? `du ${day(from)} au ${day(to)} ${month(to)}`
    : `du ${day(from)} ${month(from)} au ${day(to)} ${month(to)}`;
}


/** Le classement de la semaine s'ouvre à ce nombre de participants : à deux, ce n'en est pas un. */
export const MIN_RANKED = 5;

/** La page d'un membre. La sienne s'ouvre sur sa progression, que les autres ne voient pas. */
export const profilePath = (username: string) => `/membres/${encodeURIComponent(username)}`;
