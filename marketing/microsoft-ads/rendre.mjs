// Rend les images de la campagne Microsoft Ads dans images/ : node marketing/microsoft-ads/rendre.mjs [visuel…]
// Il faut Playwright et son Chromium (ceux du front : npm ci dans frontend/).
import { createRequire } from "node:module";
import { dirname, join } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const ici = dirname(fileURLToPath(import.meta.url));
const { chromium } = createRequire(join(ici, "../../frontend/package.json"))("playwright");

const VISUELS = ["photo", "exercice", "avis", "surface", "chapitres"];
// Les tailles conseillées par Microsoft, rendues au double pour les écrans fins.
const FORMATS = { large: [1200, 628], carre: [1200, 1200], haut: [600, 1200], bandeau: [1200, 300] };

const voulus = process.argv.slice(2);
const navigateur = await chromium.launch({ args: ["--allow-file-access-from-files"], executablePath: process.env.CHROMIUM });
await Promise.all(
  Object.entries(FORMATS).map(async ([format, [width, height]]) => {
    const page = await navigateur.newPage({ viewport: { width, height }, deviceScaleFactor: 2 });
    for (const visuel of VISUELS.filter((nom) => !voulus.length || voulus.includes(nom))) {
      await page.goto(`${pathToFileURL(join(ici, "src/index.html"))}?v=${visuel}&f=${format}`);
      await page.evaluate(() => Promise.all([document.fonts.ready, ...[...document.images].map((image) => image.decode())]));
      await page.screenshot({ path: join(ici, `images/ximaths-${visuel}-${width}x${height}.jpg`), type: "jpeg", quality: 90 });
    }
  }),
);
await navigateur.close();
