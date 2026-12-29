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
  "/reviser",
  "/reviser/partiels-l1",
  "/reviser/banque-ccinp-mp",
  "/outils/pgcd",
  "/outils/determinant?n=5",
  "/membres/camille",
  "/membres/moderateur",
  "/membres/sacha",
];
const MEMBRE = ["/", "/reglages", "/relectures", "/notifications", "/exercices/nouveau", "/membres/camille", "/membres/camille?vue=public", "/membres/camille?onglet=badges"];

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

test("une fiche propose un exercice du chapitre dès le premier écran", async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 800 });
  await page.goto("/rappels/series-numeriques");
  const exercice = page.getByRole("complementary", { name: "Un exercice du chapitre" }).getByRole("link");
  await expect(exercice).toBeInViewport({ ratio: 1 });
  await exercice.click();
  await expect(page.getByRole("heading", { level: 1 })).toHaveText("Une série de Riemann");
});

/** Les animations jouées depuis l'ouverture de la page, et le corail qui se trace. */
async function jouees(page: Page) {
  await page.addInitScript(() => {
    const vues = new Set<string>();
    Object.assign(window, { vues });
    const noter = () => {
      for (const animation of document.getAnimations()) vues.add((animation as CSSAnimation).animationName ?? "transition");
      if (document.querySelector("canvas.corail")) vues.add("corail");
      requestAnimationFrame(noter);
    };
    noter();
  });
  return () => page.evaluate(() => [...(window as unknown as { vues: Set<string> }).vues]);
}

test("un appareil sans animations n'en voit pas, sauf si on les demande", async ({ browser }) => {
  const contexte = await browser.newContext({ reducedMotion: "reduce" });
  const page = await contexte.newPage();
  const erreurs = reproches(page);
  const vues = await jouees(page);
  await page.goto("/");
  await page.waitForTimeout(1200);
  expect(await vues()).toEqual([]);

  await page.getByRole("button", { name: "Jouer les animations" }).click();
  await expect(page.locator("html")).toHaveAttribute("data-mouvement", "toujours");
  await page.goto("/");
  await expect.poll(vues).toEqual(expect.arrayContaining(["grave", "corail"]));
  await page.goto("/exercices/1");
  await expect.poll(vues).toContain("corail");

  await connecter(page, "camille");
  await page.goto("/reglages");
  const choix = page.getByRole("checkbox", { name: /Toujours jouer les animations/ });
  await expect(choix).toBeChecked();
  await choix.click();
  await expect(page.locator("html")).not.toHaveAttribute("data-mouvement");
  await expect(choix).not.toBeChecked();
  expect(erreurs).toEqual([]);
  await contexte.close();
});

test("la surface de l'accueil n'est jamais coupée, même tournée", async ({ page }) => {
  await page.goto("/");
  for (const [width, height] of [[1024, 700], [1274, 571], [1366, 650], [1536, 730], [1920, 950]]) {
    await page.setViewportSize({ width, height });
    // Le disque où elle tourne : RAYON et LARGEUR dans lib/clebsch.ts.
    const reste = await page.locator(".figure-accueil .surface").evaluate((surface) => {
      const boite = surface.getBoundingClientRect();
      return document.documentElement.clientWidth - (boite.left + boite.width * (0.5 + 2.05 / 5.1));
    });
    expect(reste, `${width} × ${height}`).toBeGreaterThan(8);
  }
});
