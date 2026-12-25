import { mkdirSync, mkdtempSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";

import AxeBuilder from "@axe-core/playwright";
import { type Page, chromium, expect, test } from "@playwright/test";

import { connecter, reproches } from "./outils";

const VISITEUR = [
  "/",
  "/exercices",
  "/recherche?q=integrale",
  "/rappels",
  "/rappels/series-numeriques",
  "/demonstrations/integrale-de-gauss",
  "/exercices/1",
  "/chapitres/analyse",
  "/niveaux/L1",
  "/classements",
  "/defi",
  "/inscription",
  "/connexion",
  "/en",
  "/confidentialite",
  "/articles",
  "/professeurs",
  "/exercice-de-la-semaine",
];
const MEMBRE = ["/", "/reglages", "/relectures", "/progression", "/notifications", "/exercices/nouveau", "/membres/camille"];

async function verifier(page: Page, adresse: string) {
  const reponse = await page.goto(adresse);
  expect(reponse?.status(), adresse).toBe(200);
  const { violations } = await new AxeBuilder({ page })
    .withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"])
    .analyze();
  expect(
    violations.map((faute) => `${adresse} : ${faute.id}, ${faute.nodes.map((node) => node.target.join(" ")).slice(0, 3)}`),
  ).toEqual([]);
}

/** Rien ne dépasse sur le côté : la page ne défile qu'en hauteur. */
async function tientEnLargeur(page: Page, adresse: string) {
  await page.goto(adresse);
  const { contenu, ecran } = await page.evaluate(() => ({
    contenu: document.documentElement.scrollWidth,
    ecran: document.documentElement.clientWidth,
  }));
  expect(contenu, adresse).toBeLessThanOrEqual(ecran);
}

for (const colorScheme of ["dark", "light"] as const) {
  test.describe(`thème ${colorScheme === "dark" ? "sombre" : "clair"}`, () => {
    test.use({ colorScheme, reducedMotion: "reduce" });
    test("les pages publiques sont accessibles", async ({ page, context }) => {
      test.setTimeout(120_000);
      if (colorScheme === "light") await context.addCookies([{ name: "theme", value: "light", url: "http://localhost:3010" }]);
      const plaintes = reproches(page);
      for (const adresse of VISITEUR) await verifier(page, adresse);
      expect(plaintes).toEqual([]);
    });
    test("l'espace membre est accessible", async ({ page, context }) => {
      test.setTimeout(120_000);
      if (colorScheme === "light") await context.addCookies([{ name: "theme", value: "light", url: "http://localhost:3010" }]);
      const plaintes = reproches(page);
      await connecter(page, "camille");
      for (const adresse of MEMBRE) await verifier(page, adresse);
      expect(plaintes).toEqual([]);
    });
  });
}

for (const largeur of [320, 390, 768, 1280]) {
  test(`les pages tiennent dans ${largeur} pixels`, async ({ page }) => {
    await page.setViewportSize({ width: largeur, height: 800 });
    for (const adresse of VISITEUR) await tientEnLargeur(page, adresse);
  });
}

test("les pages tiennent avec un texte deux fois plus grand", async () => {
  // (34 pixels : les 17 du site, doublés.) Le réglage « taille de police » du navigateur, et non un zoom : seul le texte grandit.
  const profil = mkdtempSync(join(tmpdir(), "grand-texte-"));
  mkdirSync(join(profil, "Default"));
  writeFileSync(
    join(profil, "Default", "Preferences"),
    JSON.stringify({ webkit: { webprefs: { default_font_size: 32 } } }),
  );
  const contexte = await chromium.launchPersistentContext(profil, {
    channel: "chromium",
    baseURL: "http://localhost:3010",
    viewport: { width: 1280, height: 800 },
  });
  const page = await contexte.newPage();
  for (const adresse of VISITEUR) {
    await tientEnLargeur(page, adresse);
    expect(await page.evaluate(() => getComputedStyle(document.documentElement).fontSize)).toBe("34px");
  }
  await contexte.close();
});

test("un exercice et l'affiche s'impriment chacun sur une seule feuille", async ({ page }) => {
  await page.goto("/exercices");
  const exercice = await page.locator('main a[href^="/exercices/"]').first().getAttribute("href");
  for (const adresse of ["/affiche", exercice!]) {
    await page.goto(adresse);
    const pdf = (await page.pdf({ preferCSSPageSize: true })).toString("latin1");
    expect(pdf.match(/\/Type\s*\/Page\b/g), adresse).toHaveLength(1);
  }
});
