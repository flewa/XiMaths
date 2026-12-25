"use client";

import { useEffect, useRef, useState } from "react";

/** Les parties d'un texte, à côté de lui : un point suit celle qu'on lit. */
export function OutlineList({ items }: { items: { id: string; label: React.ReactNode }[] }) {
  const list = useRef<HTMLOListElement>(null);
  const [mark, setMark] = useState({ index: -1, y: 0 });
  const ids = items.map((item) => item.id).join(" ");

  useEffect(() => {
    let frame = 0;
    const headings = ids.split(" ").map((id) => document.getElementById(id));
    function follow() {
      frame = 0;
      // La partie lue : la dernière dont le titre a passé le tiers haut de l'écran.
      const index = headings.findLastIndex((heading) => heading && heading.getBoundingClientRect().top < window.innerHeight * 0.34);
      const link = list.current?.children[index] as HTMLElement | undefined;
      setMark((mark) => (mark.index === index ? mark : { index, y: link ? link.offsetTop : mark.y }));
    }
    const wake = () => {
      frame ||= requestAnimationFrame(follow);
    };
    wake();
    window.addEventListener("scroll", wake, { passive: true });
    window.addEventListener("resize", wake);
    return () => {
      cancelAnimationFrame(frame);
      window.removeEventListener("scroll", wake);
      window.removeEventListener("resize", wake);
    };
  }, [ids]);

  return (
    <div className="relative mt-1">
      <span
        aria-hidden="true"
        className="lecture"
        style={{ transform: `translateY(${mark.y}px)`, opacity: mark.index < 0 ? 0 : 1 }}
      />
      <ol ref={list}>
        {items.map((item, index) => (
          <li key={item.id}>
            <a
              href={`#${item.id}`}
              aria-current={mark.index === index ? "true" : undefined}
              className={`block py-1 leading-snug hover:text-accent-text hover:underline ${
                mark.index === index ? "text-ink-deep" : "text-body"
              }`}
            >
              {item.label}
            </a>
          </li>
        ))}
      </ol>
    </div>
  );
}
