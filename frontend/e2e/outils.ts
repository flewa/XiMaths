import { readFileSync } from "node:fs";
import { join } from "node:path";

import { type Page, expect } from "@playwright/test";

export const MOT_DE_PASSE = "demo-ximaths-2026";

type Cookies = Awaited<ReturnType<ReturnType<Page["context"]>["cookies"]>>;
const sessions = new Map<string, Cookies>();

/** Le formulaire de connexion la première fois, puis la même session : le site n'accepte que dix
 * connexions par minute depuis une adresse, et les parcours vont plus vite que ça. */
export async function connecter(page: Page, pseudo: string) {
  const ouverte = sessions.get(pseudo);
  if (ouverte) return page.context().addCookies(ouverte);
  await page.goto("/connexion");
  await page.getByLabel("Pseudo ou email").fill(pseudo);
  await page.getByLabel("Mot de passe", { exact: true }).fill(MOT_DE_PASSE);
  await page.getByRole("button", { name: "Se connecter" }).click();
  await page.waitForURL((url) => url.pathname !== "/connexion");
  const cookies = await page.context().cookies();
  sessions.set(pseudo, cookies.filter(({ name }) => name === "sessionid" || name === "csrftoken"));
}

/** Le dernier lien envoyé par email, lu dans le journal de l'API de développement. */
export async function lienRecu(chemin: string) {
  let lien = "";
  await expect(async () => {
    const journal = readFileSync(join(__dirname, "api.log"), "utf8");
    lien = [...journal.matchAll(new RegExp(`https?://\\S+${chemin}\\S*`, "g"))].at(-1)?.[0] ?? "";
    expect(lien).not.toBe("");
  }).toPass({ timeout: 10_000 });
  return lien;
}

/** Ce que la console du navigateur reproche à la page : erreurs de script, contenu bloqué. */
export function reproches(page: Page) {
  const messages: string[] = [];
  page.on("pageerror", (error) => messages.push(error.message));
  page.on("console", (message) => {
    // Un refus attendu (formulaire mal rempli) s'écrit aussi dans la console : ce n'est pas une panne.
    if (message.type() === "error" && !/status of 4\d\d/.test(message.text())) messages.push(message.text());
  });
  return messages;
}

/** Une page de cahier, en PNG : ce que donnerait une photo de copie. */
export async function photoDeCopie(page: Page) {
  const feuille = await page.context().newPage();
  await feuille.setViewportSize({ width: 600, height: 800 });
  await feuille.setContent("<body style='font:28px cursive;padding:40px'>Soit ε &gt; 0. On pose…</body>");
  const buffer = await feuille.screenshot();
  await feuille.close();
  return { name: "copie.png", mimeType: "image/png", buffer };
}
