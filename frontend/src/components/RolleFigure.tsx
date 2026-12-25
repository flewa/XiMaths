"use client";

import { useEffect, useRef, useState } from "react";

import { guette } from "@/lib/en-vue";

// f(x) = x(1 - x)(K - x), ramenée à [a, b] : f(a) = f(b), un maximum et un minimum à l'intérieur.
const K = 0.64;
const f = (x: number) => x * (1 - x) * (K - x);
const slope = (x: number) => 3 * x * x - 2 * (1 + K) * x + K;
const ROOT = Math.sqrt((1 + K) ** 2 - 3 * K);
const ZEROS = [(1 + K - ROOT) / 3, (1 + K + ROOT) / 3];

const W = 760;
const H = 470;
const px = (x: number) => 90 + x * 600;
const py = (y: number) => 268 - y * 1750;
const CURVE = Array.from({ length: 121 }, (_, i) => `${i ? "L" : "M"}${px(i / 120).toFixed(1)} ${py(f(i / 120)).toFixed(1)}`).join("");

const MIN = 0.03;
const MAX = 0.97;
// À moins de deux centièmes d'un zéro de la dérivée, le point s'y pose.
const SNAP = 0.02;

// La première fois qu'on la voit, la tangente parcourt la courbe d'elle-même jusqu'au maximum.
const START = 0.93;
const TRIP_MS = 2600;

const number = new Intl.NumberFormat("fr-FR", { minimumFractionDigits: 2, maximumFractionDigits: 2 });

/** Le théorème de Rolle à manipuler : on déplace le point sur la courbe, la tangente le suit, et
 * devient horizontale là où la dérivée s'annule. */
export function RolleFigure({
  slopeLabel,
  zeroLabel,
}: {
  /** « f'(x) = » et « f'(c) = 0 », composés par le serveur : KaTeX n'est pas envoyé au navigateur. */
  slopeLabel: React.ReactNode;
  zeroLabel: React.ReactNode;
}) {
  const [raw, setRaw] = useState(ZEROS[0]);
  const root = useRef<HTMLDivElement>(null);
  const frame = useRef(0);

  useEffect(() => {
    const element = root.current!;
    const stop = guette([element], {
      joue: () => {
        let from = 0;
        const step = (now: number) => {
          from ||= now;
          const part = Math.min(1, (now - from) / TRIP_MS);
          // Départ et arrivée en douceur.
          const eased = part * part * part * (part * (6 * part - 15) + 10);
          setRaw(START + (ZEROS[0] - START) * eased);
          if (part < 1) frame.current = requestAnimationFrame(step);
        };
        frame.current = requestAnimationFrame(step);
      },
    });
    // Elle attend au départ, hors de l'écran.
    if (element.dataset.etat === "attente") frame.current = requestAnimationFrame(() => setRaw(START));
    return () => {
      stop();
      cancelAnimationFrame(frame.current);
    };
  }, []);
  const zero = ZEROS.find((c) => Math.abs(c - raw) < SNAP);
  const x = zero ?? raw;
  const m = zero === undefined ? slope(x) : 0;
  // La pente à l'écran, pour une tangente de longueur constante.
  const dx = 600;
  const dy = -m * 1750;
  const half = 135 / Math.hypot(dx, dy);
  const color = zero === undefined ? "var(--mute)" : "var(--accent)";
  const text = { fontFamily: "KaTeX_Math, KaTeX_Main, serif", fontStyle: "italic", fontSize: 28 } as const;
  return (
    <div ref={root}>
      <svg
        viewBox={`0 0 ${W} ${H}`}
        role="img"
        aria-label="Le graphe d'une fonction f, de même hauteur en a et en b, avec sa tangente au point choisi."
        className="h-auto w-full"
      >
        <g stroke="var(--hairline-strong)" strokeWidth="1.5" fill="none">
          <path d={`M30 430H${W - 20}`} />
          <path strokeDasharray="2 7" strokeLinecap="round" d={`M${px(0)} ${py(0)}V430M${px(1)} ${py(0)}V430M${px(x)} ${py(f(x))}V430`} />
        </g>
        <path d={CURVE} fill="none" stroke="var(--ink-deep)" strokeWidth="3.5" strokeLinecap="round" strokeLinejoin="round" />
        <path
          d={`M${px(x) - dx * half} ${py(f(x)) - dy * half}L${px(x) + dx * half} ${py(f(x)) + dy * half}`}
          stroke={color}
          strokeWidth="3"
          strokeLinecap="round"
        />
        <circle cx={px(0)} cy={py(0)} r="5" fill="var(--ink-deep)" />
        <circle cx={px(1)} cy={py(0)} r="5" fill="var(--ink-deep)" />
        <circle cx={px(x)} cy={py(f(x))} r="8" fill={color} stroke="var(--canvas)" strokeWidth="3" />
        <g fill="var(--ink-deep)" style={text} textAnchor="middle">
          <text x={px(0)} y="460">
            a
          </text>
          <text x={px(1)} y="460">
            b
          </text>
          {x > 0.06 && x < 0.94 && (
            <text x={px(x)} y="460" fill={color}>
              {zero === undefined ? "x" : "c"}
            </text>
          )}
        </g>
      </svg>
      <label className="mt-4 flex flex-wrap items-center gap-x-6 gap-y-2">
        <span className="text-body">Déplace le point</span>
        <input
          type="range"
          min={MIN}
          max={MAX}
          step={0.005}
          value={raw}
          onChange={(event) => {
            cancelAnimationFrame(frame.current);
            setRaw(Number(event.target.value));
          }}
          aria-valuetext={zero === undefined ? `Pente ${number.format(slope(raw))}` : "Tangente horizontale"}
          className="h-8 min-w-48 flex-1 cursor-grab accent-accent active:cursor-grabbing"
        />
        <span aria-hidden="true" className={`w-36 text-lg tabular-nums ${zero === undefined ? "text-ink" : "text-accent-text"}`}>
          {zero === undefined ? (
            <>
              {slopeLabel} <span className="font-titre !text-inherit">{number.format(m).replace("-", "−")}</span>
            </>
          ) : (
            zeroLabel
          )}
        </span>
      </label>
    </div>
  );
}
