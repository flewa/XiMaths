/** Barre de progression fine ; la valeur est dite à côté, en texte. */
export function ProgressBar({ done, target, className = "" }: { done: number; target: number; className?: string }) {
  const ratio = target > 0 ? Math.min(1, done / target) : 0;
  return (
    <span
      aria-hidden="true"
      data-vue=""
      className={`inline-block h-1.5 w-40 overflow-hidden rounded-full bg-hairline-strong align-middle ${className}`}
    >
      <span className="barre-pleine block h-full rounded-full bg-ink-deep" style={{ width: `${ratio * 100}%` }} />
    </span>
  );
}
