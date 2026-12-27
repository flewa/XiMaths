import type { AppNotification } from "./api";
import { plural } from "./labels";

/** Une ligne de la page Notifications : une nouvelle, ou plusieurs qui disent la même chose. */
export type NotificationLine = { items: AppNotification[]; title: string; body: string };

// Seules ces nouvelles se réunissent : elles mènent à la même page et ne diffèrent que par
// l'exercice. Les autres (un avis, un badge, une décision) ont chacune quelque chose à dire. On
// compte des demandes et non des copies à relire : une partie a pu être rendue ou réattribuée.
const MERGED: Record<string, string> = {
  relecture_attribuee: "demandes de relecture",
  relecture_relance: "rappels de relecture",
};

const SHOWN_EXERCISES = 3;

/** Les exercices cités entre guillemets par ces nouvelles, chacun une fois : les premiers, puis
 * le compte des autres. Les espaces des guillemets sont insécables, `\s` les reconnaît. */
function exercisesOf(items: AppNotification[]) {
  const titles = [...new Set(items.flatMap((item) => item.body.match(/«\s*(.+?)\s*»/)?.[1] ?? []))];
  const shown = titles.slice(0, SHOWN_EXERCISES).join(", ");
  const others = titles.length - SHOWN_EXERCISES;
  return others > 0 ? `${shown} et ${plural(others, "autre exercice", "autres exercices")}` : shown;
}

/** Neuf demandes de relecture font une ligne, et non neuf, à la place de la plus récente. */
export function notificationLines(items: AppNotification[]): NotificationLine[] {
  const groups = new Map<string, AppNotification[]>();
  for (const item of items) {
    const key = item.kind in MERGED ? `${item.kind} ${item.url} ${item.read}` : String(item.id);
    const group = groups.get(key);
    if (group) group.push(item);
    else groups.set(key, [item]);
  }
  return [...groups.values()].map((group) => {
    const [first] = group;
    if (group.length === 1) return { items: group, title: first.title, body: first.body };
    return { items: group, title: `${group.length} ${MERGED[first.kind]}`, body: exercisesOf(group) };
  });
}
