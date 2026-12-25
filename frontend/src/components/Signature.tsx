import { dateFormat } from "@/lib/labels";

const englishDate = new Intl.DateTimeFormat("en-GB", { dateStyle: "long" });

/** Qui signe un texte, et sa dernière mise à jour. */
export function Signature({ updatedAt, english = false }: { updatedAt?: string | null; english?: boolean }) {
  const date = updatedAt ? new Date(updatedAt) : null;
  return (
    <p className="mt-2 text-sm text-mute">
      {english ? "XiMaths editors" : "Rédaction XiMaths"}
      {date && (
        <>
          {english ? ", updated " : ", mis à jour le "}
          <time dateTime={date.toISOString().slice(0, 10)}>{(english ? englishDate : dateFormat).format(date)}</time>
        </>
      )}
    </p>
  );
}
