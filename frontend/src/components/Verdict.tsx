import type { AuthorReview } from "@/lib/api";

/** Un verdict, entouré au stylo : la même marque pour qui corrige et pour qui reçoit la correction.
 * Le trait part du haut, fait le tour et repasse un peu sur son départ, comme à la main. */
export function Verdict({ value, children }: { value: AuthorReview["verdict"]; children: React.ReactNode }) {
  return (
    <span className="verdict" data-verdict={value}>
      {children}
      <svg aria-hidden="true" viewBox="0 0 100 40" preserveAspectRatio="none">
        <path d="M60 2.6C37-.6 7 4 2.6 17.5-1.6 31 25 39.4 51 38.6 79 37.8 100.6 31.4 97.8 17.8 95 5.6 68 .6 37 6.4" />
      </svg>
    </span>
  );
}
