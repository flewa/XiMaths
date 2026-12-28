import type { AuthorReview } from "@/lib/api";

/** Un verdict, encadré comme on encadre un résultat au bas d'une copie : la même marque pour qui
 * corrige et pour qui reçoit la correction. */
export function Verdict({ value, children }: { value: AuthorReview["verdict"]; children: React.ReactNode }) {
  return (
    <span className="encadre" data-verdict={value}>
      {children}
    </span>
  );
}
