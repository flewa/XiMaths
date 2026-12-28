import type { AuthorReview } from "@/lib/api";
import { Icon, type IconName } from "./Icon";

const MARQUES: Record<AuthorReview["verdict"], IconName> = {
  correcte: "check",
  lacunes: "presque",
  incorrecte: "close",
};

/** Un verdict : une marque de correcteur et un mot, à sa couleur, pour qui corrige comme pour qui
 * reçoit la correction. */
export function Verdict({ value, children }: { value: AuthorReview["verdict"]; children: React.ReactNode }) {
  return (
    <span className="verdict" data-verdict={value}>
      <Icon name={MARQUES[value]} size={17} />
      {children}
    </span>
  );
}
