"use client";

import { useEffect, useRef, useState } from "react";

import { douce, guette } from "@/lib/en-vue";

// f(x) = x(1 - x)(K - x), ramenée à [a, b] : f(a) = f(b), un maximum et un minimum à l'intérieur.
const K = 0.64;
const f = (x: number) => x * (1 - x) * (K - x);
const slope = (x: number) => 3 * x * x - 2 * (1 + K) * x + K;
const ROOT = Math.sqrt((1 + K) ** 2 - 3 * K);
const ZEROS = [(1 + K - ROOT) / 3, (1 + K + ROOT) / 3];

const W = 760;
const H = 470;
// L'axe des abscisses.
const BASE = 430;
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
const trip = (part: number) => START + (ZEROS[0] - START) * douce(part);

/** Le point choisi, posé sur un zéro de la dérivée s'il en est tout près, et où mettre les calques
 * qui bougent : le pointillé, la tangente, la lettre. Ils glissent et tournent sans être redessinés. */
function place(raw: number) {
  const zero = ZEROS.find((c) => Math.abs(c - raw) < SNAP);
  const x = zero ?? raw;
  const m = zero === undefined ? slope(x) : 0;
  const at = (left: number, top: number) => `translate(${((100 * left) / W).toFixed(3)}%, ${((100 * top) / H).toFixed(3)}%)`;
  const turn = (Math.atan2(-m * 1750, 600) * 180) / Math.PI;
  const point = at(px(x), py(f(x)));
  return { zero, x, m, layers: [point, `${point} rotate(${turn.toFixed(3)}deg)`, at(px(x), 0)] };
}

const DOTS = { strokeDasharray: "2 7", strokeLinecap: "round" } as const;
const LETTER = {
  textAnchor: "middle",
  style: { fontFamily: "KaTeX_Math, KaTeX_Main, serif", fontStyle: "italic", fontSize: 28 },
} as const;

/** Un calque de la figure, dont l'origine se pose où l'on veut. */
const LAYER = {
  "data-calque": "",
  "aria-hidden": true,
  viewBox: `0 0 ${W} ${H}`,
  className: "pointer-events-none absolute left-0 top-0 size-full origin-top-left overflow-visible will-change-transform",
} as const;

/** Ce qui ne bouge pas : l'axe, la courbe et ses deux bouts. */
const GRAPH = (
  <svg
    viewBox={`0 0 ${W} ${H}`}
    role="img"
    aria-label="Le graphe d'une fonction f, de même hauteur en a et en b, avec sa tangente au point choisi."
    className="h-auto w-full"
  >
    <g stroke="var(--hairline-strong)" strokeWidth="1.5" fill="none">
      <path d={`M30 ${BASE}H${W - 20}`} />
      <path {...DOTS} d={`M${px(0)} ${py(0)}V${BASE}M${px(1)} ${py(0)}V${BASE}`} />
    </g>
    <path d={CURVE} fill="none" stroke="var(--ink-deep)" strokeWidth="3.5" strokeLinecap="round" strokeLinejoin="round" />
    <g fill="var(--ink-deep)">
      <circle cx={px(0)} cy={py(0)} r="5" />
      <circle cx={px(1)} cy={py(0)} r="5" />
      <text x={px(0)} y="460" {...LETTER}>
        a
      </text>
      <text x={px(1)} y="460" {...LETTER}>
        b
      </text>
    </g>
  </svg>
);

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
  const halt = useRef(() => {});

  useEffect(() => {
    const element = root.current!;
    let frame = 0;
    const stop = guette([element], {
      joue: () => {
        // Tout le trajet est confié d'avance au navigateur, qui le joue sans nous attendre ; le
        // curseur et le nombre suivent, une image sur deux.
        const stops = Array.from({ length: 91 }, (_, i) => place(trip(i / 90)).layers);
        const moves = [...element.querySelectorAll("[data-calque]")].map((layer, k) =>
          layer.animate(stops.map((stop) => ({ transform: stop[k] })), { duration: TRIP_MS, fill: "forwards" }),
        );
        let odd = false;
        const step = () => {
          const part = Number(moves[0].currentTime ?? 0) / TRIP_MS;
          odd = !odd;
          if (part >= 1) return halt.current();
          if (odd) setRaw(trip(part));
          frame = requestAnimationFrame(step);
        };
        frame = requestAnimationFrame(step);
        halt.current = () => {
          halt.current = () => {};
          cancelAnimationFrame(frame);
          setRaw(ZEROS[0]);
          frame = requestAnimationFrame(() => moves.forEach((move) => move.cancel()));
        };
      },
    });
    // Elle attend au départ, hors de l'écran.
    if (element.dataset.etat === "attente") frame = requestAnimationFrame(() => setRaw(START));
    return () => {
      stop();
      cancelAnimationFrame(frame);
    };
  }, []);
  const { zero, x, m, layers: poses } = place(raw);
  const color = zero === undefined ? "var(--mute)" : "var(--accent)";
  return (
    <div ref={root}>
      <div className="relative overflow-clip">
        {GRAPH}
        <div className="absolute inset-x-0 top-0 overflow-hidden" style={{ height: `${(100 * BASE) / H}%` }}>
          <svg {...LAYER} style={{ height: `${(100 * H) / BASE}%`, transform: poses[0] }}>
            <path stroke="var(--hairline-strong)" strokeWidth="1.5" {...DOTS} d={`M0 0V${BASE}`} />
          </svg>
        </div>
        <svg {...LAYER} style={{ transform: poses[1] }}>
          <path d="M-135 0H135" stroke={color} strokeWidth="3" strokeLinecap="round" />
          <circle r="8" fill={color} stroke="var(--canvas)" strokeWidth="3" />
        </svg>
        <svg {...LAYER} style={{ transform: poses[2], opacity: x > 0.06 && x < 0.94 ? 1 : 0 }}>
          <text y="460" fill={color} {...LETTER}>
            {zero === undefined ? "x" : "c"}
          </text>
        </svg>
      </div>
      <label className="mt-4 flex flex-wrap items-center gap-x-6 gap-y-2">
        <span className="text-body">Déplace le point</span>
        <input
          type="range"
          min={MIN}
          max={MAX}
          step={0.005}
          value={raw}
          onChange={(event) => {
            halt.current();
            setRaw(Number(event.target.value));
          }}
          aria-valuetext={zero === undefined ? `Pente ${number.format(slope(raw))}` : "Tangente horizontale"}
          className="h-8 min-w-48 flex-1 cursor-grab accent-accent will-change-transform active:cursor-grabbing"
        />
        <span aria-hidden="true" className={`h-8 w-36 text-lg/8 tabular-nums will-change-transform [contain:strict] ${zero === undefined ? "text-ink" : "text-accent-text"}`}>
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
