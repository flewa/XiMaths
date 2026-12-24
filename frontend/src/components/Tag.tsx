/** Étiquette, écrite dans la phrase plutôt que dans une pastille. `strong` : en corail,
 * pour ce qui attend ou doit ressortir ; sinon discrète. */
export function Tag({ children, strong = false }: { children: React.ReactNode; strong?: boolean }) {
  return (
    <span className={`whitespace-nowrap text-sm font-semibold ${strong ? "text-accent-text" : "text-mute"}`}>{children}</span>
  );
}
