"use client";

import Link from "@/components/Link";
import { useEffect, useRef } from "react";

/** Barre d'onglets, dont le trait glisse de l'un à l'autre. Filet sous la barre, défilement
 * horizontal quand elle déborde.
 * L'onglet actif est ramené dans la vue ; sur mobile, un fondu à droite signale les onglets qui
 * dépassent. */
export function Tabs({
  label,
  className = "",
  children,
}: {
  label: string;
  className?: string;
  children: React.ReactNode;
}) {
  const strip = useRef<HTMLElement>(null);
  const line = useRef<HTMLSpanElement>(null);

  // Un seul trait pour toute la barre, posé sous l'onglet actif. Sans script, chaque onglet a le sien.
  useEffect(() => {
    const container = strip.current;
    const bar = line.current;
    const active = container?.querySelector<HTMLElement>('[aria-current="page"]');
    if (!container || !bar) return;
    const place = () => {
      bar.style.transform = active ? `translateX(${active.offsetLeft}px) scaleX(${active.offsetWidth})` : "scaleX(0)";
      // Posé d'abord sans glisser : c'est l'attribut qui donne sa transition au trait.
      bar.getBoundingClientRect();
      container.dataset.glisse = "";
      container.toggleAttribute("data-suite", container.scrollWidth > container.clientWidth);
    };
    // Au premier rendu, puis quand la police arrive ou que la fenêtre change.
    const observer = new ResizeObserver(place);
    observer.observe(active ?? container);
    return () => observer.disconnect();
  }, [children]);

  useEffect(() => {
    const container = strip.current;
    const active = container?.querySelector<HTMLElement>('[aria-current="page"]');
    if (!container || !active) return;
    // Centré, sans faire défiler la page elle-même.
    container.scrollLeft = active.offsetLeft - (container.clientWidth - active.offsetWidth) / 2;
  }, []);

  return (
    <nav
      ref={strip}
      aria-label={label}
      className={`relative flex gap-6 overflow-x-auto border-b border-hairline-strong [scrollbar-width:none] max-md:data-suite:[mask-image:linear-gradient(to_right,#000_88%,transparent)] ${className}`}
    >
      {children}
      <span ref={line} aria-hidden="true" className="onglet-trait" />
    </nav>
  );
}

/** Onglet : gris au repos, souligné quand il est actif. Changer d'onglet ne fait pas défiler la page. */
export function FilterChip({
  href,
  label,
  title,
  active,
}: {
  href: string;
  label: string;
  title?: string;
  active: boolean;
}) {
  return (
    <Link
      href={href}
      scroll={false}
      title={title}
      aria-current={active ? "page" : undefined}
      className={`onglet -mb-px shrink-0 whitespace-nowrap border-b-3 py-2 text-base ${
        active ? "border-ink-deep font-semibold text-ink-deep" : "border-transparent font-medium text-body hover:text-accent-text"
      }`}
    >
      {label}
    </Link>
  );
}
