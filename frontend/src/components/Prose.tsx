/** Page de texte : sections titrées. */
export function ProseSection({ title, id, children }: { title: string; id?: string; children: React.ReactNode }) {
  return (
    <section id={id} className="mt-14 scroll-mt-20">
      <h2>{title}</h2>
      <div className="mt-3 space-y-3 text-body">{children}</div>
    </section>
  );
}

/** Liste à puces. */
export function Bullets({ items }: { items: React.ReactNode[] }) {
  return (
    <ul className="list-disc space-y-1 pl-5 marker:text-stone">
      {items.map((item, index) => (
        <li key={index}>{item}</li>
      ))}
    </ul>
  );
}
