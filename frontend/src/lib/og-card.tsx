import { readFile } from "node:fs/promises";
import { join } from "node:path";

import { ImageResponse } from "next/og";

// Images d'aperçu (Open Graph) : ce qu'affichent WhatsApp, Discord, Messenger ou Google
// quand on partage une page. Le titre de la page y figure, dans le style de l'image du site.

export const OG_SIZE = { width: 1200, height: 630 };
export const OG_CONTENT_TYPE = "image/png";

// Lues une fois, au chargement du module (voir assets/og/LISEZMOI.md).
const FONT_DIR = join(process.cwd(), "assets/og");
const [serif, math, sans] = await Promise.all(
  ["lmroman10-regular.otf", "latinmodern-math.otf", "lmsans10-bold.otf"].map((name) => readFile(join(FONT_DIR, name))),
);

const COLORS = { canvas: "#191919", ink: "#e2e2e2", mute: "#8c8c8c", accent: "#f28b82" };

/** Taille du titre selon sa longueur : un titre court en grand, un long sur trois lignes. */
function titleSize(title: string) {
  if (title.length <= 32) return 72;
  if (title.length <= 60) return 60;
  if (title.length <= 95) return 50;
  return 42;
}

function clip(text: string, max: number) {
  return text.length <= max ? text : `${text.slice(0, max - 1).trimEnd()}…`;
}

/** Une image 1200 × 630 : le ξ du site, une ligne de contexte, le titre, une ligne de détail. */
export function ogCard({ eyebrow, title, detail }: { eyebrow: string; title: string; detail?: string }) {
  const text = clip(title, 130);
  return new ImageResponse(
    (
      <div
        style={{
          width: "100%",
          height: "100%",
          display: "flex",
          alignItems: "center",
          background: COLORS.canvas,
          padding: "0 90px 0 70px",
        }}
      >
        <div
          style={{
            display: "flex",
            width: 230,
            justifyContent: "center",
            fontFamily: "Latin Modern Math",
            fontSize: 300,
            color: COLORS.accent,
            lineHeight: 1,
          }}
        >
          ξ
        </div>
        <div style={{ display: "flex", flexDirection: "column", flex: 1, marginLeft: 50 }}>
          <div style={{ display: "flex", fontFamily: "Latin Modern Sans", fontSize: 28, color: COLORS.accent }}>
            {clip(eyebrow, 60)}
          </div>
          <div
            style={{
              display: "flex",
              marginTop: 22,
              fontFamily: "Latin Modern Roman, Latin Modern Math",
              fontSize: titleSize(text),
              lineHeight: 1.15,
              color: COLORS.ink,
            }}
          >
            {text}
          </div>
          {detail && (
            <div
              style={{
                display: "flex",
                marginTop: 26,
                fontFamily: "Latin Modern Roman, Latin Modern Math",
                fontSize: 30,
                color: COLORS.mute,
              }}
            >
              {clip(detail, 80)}
            </div>
          )}
          <div style={{ display: "flex", marginTop: 34, fontFamily: "Latin Modern Sans", fontSize: 30, color: COLORS.accent }}>
            ximaths.fr
          </div>
        </div>
      </div>
    ),
    {
      ...OG_SIZE,
      fonts: [
        { name: "Latin Modern Roman", data: serif, style: "normal", weight: 400 },
        { name: "Latin Modern Math", data: math, style: "normal", weight: 400 },
        { name: "Latin Modern Sans", data: sans, style: "normal", weight: 700 },
      ],
    },
  );
}

/** L'image du site, quand la page n'existe pas ou que l'API ne répond pas. */
export function fallbackCard() {
  return ogCard({
    eyebrow: "XiMaths",
    title: "Des exercices de maths du supérieur, et ta copie corrigée par des étudiants.",
    detail: "De la L1 au M2 et en prépa.",
  });
}
