import { readFile } from "node:fs/promises";
import { join } from "node:path";

import { ImageResponse } from "next/og";
import sharp from "sharp";

// Images d'aperçu (Open Graph) : ce qu'affichent WhatsApp, Discord, Messenger ou Google
// quand on partage une page. Le titre de la page, sur la figure de son chapitre.

export const OG_SIZE = { width: 1200, height: 630 };
export const OG_CONTENT_TYPE = "image/jpeg";

// Lues une fois, au chargement du module (voir assets/og/LISEZMOI.md).
const DIRECTORY = join(process.cwd(), "assets/og");
const [titles, math, body] = await Promise.all(
  ["ximaths-titres.ttf", "latinmodern-math.otf", "ximaths-texte-500.ttf"].map((name) => readFile(join(DIRECTORY, name))),
);

const COLORS = { canvas: "#111110", title: "#fff8ec", text: "#cbc6bc", accent: "#ff8d72" };
const TITLE_FONT = "Titres, Symboles";
const TEXT_FONT = "Texte, Titres, Symboles";

/** Taille du titre selon sa longueur : un titre court en grand, un long sur quatre lignes. */
function titleSize(title: string) {
  if (title.length <= 26) return 88;
  if (title.length <= 48) return 74;
  if (title.length <= 80) return 62;
  return 50;
}

function clip(text: string, max: number) {
  return text.length <= max ? text : `${text.slice(0, max - 1).trimEnd()}…`;
}

/** Le fond d'un chapitre (son slug, voir lib/figures.ts), ou celui du site. */
async function background(figure: string | null | undefined) {
  const file = (name: string) => readFile(join(DIRECTORY, `fond-${name}.jpg`));
  const image = await file(figure ?? "accueil").catch(() => file("accueil"));
  return `data:image/jpeg;base64,${image.toString("base64")}`;
}

/** Une image 1200 × 630 : le nom du site en haut, le titre et ses précisions en bas. En JPEG :
 * les figures pèsent cinq fois moins qu'en PNG, et WhatsApp ignore les images trop lourdes. */
export async function ogCard({
  title,
  details,
  figure,
}: {
  title: string;
  details: (string | null | undefined)[];
  figure?: string | null;
}) {
  const text = clip(title, 130);
  const card = new ImageResponse(
    (
      <div style={{ width: "100%", height: "100%", display: "flex", background: COLORS.canvas }}>
        {/* eslint-disable-next-line @next/next/no-img-element -- dessinée par ImageResponse, pas par le navigateur */}
        <img src={await background(figure)} alt="" width={OG_SIZE.width} height={OG_SIZE.height} style={{ position: "absolute" }} />
        <div
          style={{
            display: "flex",
            flexDirection: "column",
            justifyContent: "space-between",
            width: 850,
            height: "100%",
            padding: "58px 0 62px 72px",
          }}
        >
          <div style={{ display: "flex", alignItems: "center", fontFamily: TITLE_FONT, fontSize: 44, color: COLORS.title }}>
            <span style={{ color: COLORS.accent, marginRight: 16 }}>ξ</span>
            XiMaths
          </div>
          <div style={{ display: "flex", flexDirection: "column" }}>
            <div
              style={{
                display: "flex",
                fontFamily: TITLE_FONT,
                fontSize: titleSize(text),
                lineHeight: 1.12,
                letterSpacing: "-0.015em",
                color: COLORS.title,
              }}
            >
              {text}
            </div>
            {details.filter(Boolean).map((detail, index) => (
              <div
                key={detail}
                style={{
                  display: "flex",
                  marginTop: index === 0 ? 28 : 8,
                  fontFamily: TEXT_FONT,
                  fontSize: 30,
                  color: COLORS.text,
                }}
              >
                {clip(detail!, 56)}
              </div>
            ))}
          </div>
        </div>
      </div>
    ),
    {
      ...OG_SIZE,
      fonts: [
        { name: "Titres", data: titles, style: "normal", weight: 400 },
        { name: "Symboles", data: math, style: "normal", weight: 400 },
        { name: "Texte", data: body, style: "normal", weight: 400 },
      ],
    },
  );
  const jpeg = await sharp(await card.arrayBuffer()).jpeg({ quality: 86, chromaSubsampling: "4:4:4" }).toBuffer();
  return new Response(new Uint8Array(jpeg), {
    headers: { "Content-Type": OG_CONTENT_TYPE, "Cache-Control": card.headers.get("Cache-Control") ?? "" },
  });
}

/** L'image du site, quand la page n'existe pas ou que l'API ne répond pas. */
export function fallbackCard() {
  return ogCard({
    title: "Des exercices de maths du supérieur, et ta copie relue par des étudiants",
    details: ["De la L1 au M2 et en prépa"],
  });
}
