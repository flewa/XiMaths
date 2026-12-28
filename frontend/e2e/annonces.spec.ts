import AxeBuilder from "@axe-core/playwright";
import { type Page, expect, test } from "@playwright/test";

import { reproches } from "./outils";

// Le même site, avec un pixel déclaré (voir playwright.config.ts).
test.use({ baseURL: "http://localhost:3011" });

/** OpenAI, joué ici : rien ne sort, et on voit ce que le site lui demande. */
async function openai(page: Page) {
  const demandes: string[] = [];
  await page.route(/^https:\/\/[a-z]+\.openai\.com\//, (route) => {
    demandes.push(route.request().url());
    return route.fulfill({
      contentType: "application/javascript",
      headers: { "access-control-allow-origin": "*" },
      // Comme le vrai SDK : il lit la file d'attente, puis parle à ses deux serveurs.
      body: `window.appels = [...window.oaiq.q]; window.oaiq = (...appel) => window.appels.push(appel);
        fetch("https://bzrcdn.openai.com/pixel-config/v1/x.json"); fetch("https://bzr.openai.com/v1/sdk/events", { method: "POST", mode: "no-cors" });`,
    });
  });
  return demandes;
}
const bandeau = (page: Page) => page.getByRole("region", { name: "Mesure de nos annonces" });

test("sans accord, rien ne part chez OpenAI", async ({ page }) => {
  const demandes = await openai(page);
  await page.goto("/");
  const { violations } = await new AxeBuilder({ page }).include('section[aria-label="Mesure de nos annonces"]').analyze();
  expect(violations).toEqual([]);
  await bandeau(page).getByRole("button", { name: "Refuser" }).click();
  await expect(bandeau(page)).toBeHidden();
  await page.goto("/exercices");
  await expect(page.getByRole("heading", { level: 1 })).toBeVisible();
  await expect(bandeau(page)).toBeHidden();
  expect(demandes).toEqual([]);
});

test("avec accord, le pixel se charge ; on peut changer d'avis", async ({ page }) => {
  const plaintes = reproches(page);
  const demandes = await openai(page);
  await page.goto("/exercices?oppref=abc");
  await bandeau(page).getByRole("button", { name: "Accepter" }).click();
  await expect(bandeau(page)).toBeHidden();
  await expect.poll(() => demandes.length).toBe(3);

  // À la page suivante, il se charge seul.
  await page.goto("/confidentialite");
  await expect.poll(() => demandes.length).toBe(6);
  await page.getByRole("button", { name: "La couper" }).click();
  await expect(page.getByText("Cette mesure est coupée sur cet appareil.")).toBeVisible();
  expect(await page.evaluate(() => (window as unknown as { appels: unknown[] }).appels.at(-1))).toEqual(["consent", false]);

  await page.reload();
  await expect(page.getByRole("button", { name: "L'accepter" })).toBeVisible();
  expect(demandes).toHaveLength(6);
  // La CSP laisse passer le pixel.
  expect(plaintes).toEqual([]);
});

/** Les inscriptions signalées au pixel depuis l'ouverture de la page. */
const inscriptions = (page: Page) =>
  page.evaluate(() => (window as unknown as { appels: unknown[][] }).appels.filter(([, nom]) => nom === "registration_completed").length);

test("un compte créé est compté une fois, par email comme avec Google", async ({ page, context }) => {
  await context.addCookies([{ name: "annonces", value: "oui", url: "http://localhost:3011" }]);
  const demandes = await openai(page);
  await page.goto("/inscription");
  await expect.poll(() => demandes.length).toBe(3);
  await page.getByLabel("Pseudo").fill("annonce");
  await page.getByLabel("Email").fill("annonce@exemple.fr");
  await page.getByLabel("Mot de passe", { exact: true }).fill("tangente-hyperbolique-26");
  await page.getByRole("button", { name: "Créer mon compte" }).click();
  await page.waitForURL((url) => url.pathname === "/");
  expect(await inscriptions(page)).toBe(1);

  // Sans niveau déclaré, la page du retour de Google s'ouvre ; rechargée, elle ne recompte pas.
  await page.goto("/bienvenue?suivant=%2Fdefi&nouveau=1");
  await expect(page).toHaveURL("/bienvenue?suivant=%2Fdefi");
  await expect.poll(() => demandes.length).toBe(6);
  expect(await inscriptions(page)).toBe(1);
  await page.reload();
  await expect.poll(() => demandes.length).toBe(9);
  expect(await inscriptions(page)).toBe(0);
});

test("le numéro du clic sur l'annonce survit à un changement de page avant la réponse", async ({ page }) => {
  await openai(page);
  await page.goto("/?oppref=clic-annonce");
  await page.getByRole("link", { name: "Voir les exercices" }).first().click();
  await page.waitForURL((url) => url.pathname === "/exercices" && !url.search);
  expect((await page.context().cookies()).map(({ name }) => name)).not.toContain("__oppref");
  await bandeau(page).getByRole("button", { name: "Accepter" }).click();
  await expect
    .poll(() => page.evaluate(() => (window as unknown as { appels?: unknown[][] }).appels?.find(([nom]) => nom === "init")?.[1]))
    .toMatchObject({ oppref: "clic-annonce" });
});
