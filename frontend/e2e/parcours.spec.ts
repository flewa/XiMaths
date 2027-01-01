import { expect, test } from "@playwright/test";

import { connecter, lienRecu, photoDeCopie, reproches } from "./outils";

test("un visiteur cherche un exercice, photographie sa copie, s'inscrit, et trois avis la valident", async ({
  page,
  browser,
}) => {
  test.setTimeout(120_000);
  const plaintes = reproches(page);

  // Chercher, sans accent, depuis l'accueil.
  await page.goto("/");
  await page.getByRole("link", { name: "Chercher sur le site" }).click();
  await page.getByRole("main").getByRole("searchbox").fill("irrationalite");
  await page.keyboard.press("Enter");
  await expect(page).toHaveURL(/\/recherche\?q=irrationalite/);
  // La démonstration porte le même nom : on prend l'exercice.
  await page.locator("main a[href^='/exercices/']").filter({ hasText: "Irrationalité de √2" }).click();
  await expect(page.getByRole("heading", { level: 1 })).toContainText("Irrationalité");
  const exercice = new URL(page.url()).pathname;

  // Photographier d'abord, sans compte.
  await page.locator("#ta-solution input[type=file]").setInputFiles(await photoDeCopie(page));
  await expect(page.getByText("1 photo gardée dans ton navigateur")).toBeVisible();
  await page.getByRole("link", { name: "Créer un compte et envoyer" }).click();

  // Une erreur s'affiche sous le champ concerné, et le curseur y revient.
  await page.getByLabel("Pseudo").fill("camille");
  await page.getByLabel("Email").fill("nour@exemple.fr");
  await page.getByLabel("Mot de passe", { exact: true }).fill("tangente-hyperbolique-26");
  await page.getByRole("button", { name: "Créer mon compte" }).click();
  await expect(page.getByLabel("Pseudo")).toBeFocused();
  await expect(page.getByLabel("Pseudo")).toHaveAccessibleDescription(/déjà pris/);
  await page.getByLabel("Pseudo").fill("nour");
  await page.getByRole("button", { name: "Créer mon compte" }).click();
  await page.waitForURL(`**${exercice}*`);

  // L'adresse confirmée, la copie photographiée avant l'inscription est déjà là.
  await expect(page.getByText(/confirme ton adresse/i).first()).toBeVisible();
  await expect(page.getByText("Ta photo est gardée dans ce navigateur.")).toBeVisible();
  const lien = new URL(await lienRecu("/verifier-email\\?token="));
  await page.goto(lien.pathname + lien.search);
  await expect(page.getByText(/confirmée/i).first()).toBeVisible();
  // Le lien de l'email ramène à l'exercice, pas à l'accueil.
  await page.getByRole("link", { name: "Envoyer ma copie" }).click();
  await expect(page).toHaveURL(new RegExp(`${exercice}#ta-solution$`));
  await expect(page.getByAltText("Page 1 de ta copie")).toBeVisible();
  await page.getByRole("button", { name: "Envoyer en relecture" }).click();
  await expect(page.getByText("Copie en relecture").or(page.getByText(/en relecture/i)).first()).toBeVisible();
  // Première copie : on lui dit comment il saura, et quoi faire d'ici là.
  await expect(page.getByRole("heading", { name: "En attendant la réponse" })).toBeVisible();
  // Sans niveau, l'accueil le demande ; un geste suffit, et on revient où l'on était.
  await page.goto("/");
  await page.getByRole("link", { name: "Indiquer ton niveau" }).click();
  await page.getByRole("button", { name: "L1", exact: true }).click();
  await expect(page).toHaveURL(/\/$/);
  await expect(page.getByRole("main").getByText("Licence 1").first()).toBeVisible();

  // Les relecteurs tirés au sort rendent leur avis : trois parmi ces six, tous essayés.
  let avis = 0;
  for (const relecteur of ["camille", "relecteur1", "relecteur2", "relecteur3", "lea", "yanis"]) {
    const contexte = await browser.newContext();
    const autre = await contexte.newPage();
    await connecter(autre, relecteur);
    await autre.goto("/relectures");
    const file = autre.getByRole("navigation", { name: "Copies à relire" });
    // La file va de la plus urgente à la plus récente : la copie du visiteur est la dernière.
    const copie = file.getByRole("button", { name: /Irrationalité de √2/ }).last();
    if (await copie.count()) {
      await copie.click();
      await expect(autre.getByRole("heading", { level: 2, name: /Irrationalité de √2/ })).toBeVisible();
      await autre.getByRole("radio", { name: /^Correcte Complète et juste/ }).check();
      await autre
        .getByRole("textbox", { name: "Ton commentaire pour l'auteur" })
        .fill("La preuve est complète : la parité de p puis de q est bien utilisée, et la contradiction est claire.");
      await autre.getByRole("button", { name: "Envoyer ma relecture" }).click();
      await expect(autre.getByText(/Merci/).first()).toBeVisible();
      avis += 1;
    }
    await contexte.close();
  }
  expect(avis).toBeGreaterThanOrEqual(2);
  await page.goto(exercice);
  await expect(page.getByText(/validée/i).first()).toBeVisible();
  expect(plaintes).toEqual([]);
});

test("un membre s'entraîne en temps limité, et l'abandon demande confirmation", async ({ page }) => {
  const plaintes = reproches(page);
  await connecter(page, "yanis");
  await page.goto("/exercices");
  await page.locator("main a[href^='/exercices/']").filter({ hasNotText: /^$/ }).first().click();
  const chrono = page.getByRole("link", { name: "S'entraîner en temps limité" });
  await chrono.click();
  await page.getByRole("button", { name: /Commencer|Démarrer|Lancer/ }).click();
  await page.getByRole("button", { name: /Abandonner/ }).click();
  const fenetre = page.getByRole("dialog");
  await expect(fenetre).toBeVisible();
  await page.keyboard.press("Escape");
  await expect(fenetre).toBeHidden();
  await page.getByRole("button", { name: /Abandonner/ }).click();
  await fenetre.getByRole("button", { name: /Abandonner/ }).click();
  await expect(fenetre).toBeHidden();
  expect(plaintes).toEqual([]);
});

test("ouvrir le corrigé se confirme, puis ferme l'envoi de copie sur cet exercice", async ({ page }) => {
  const plaintes = reproches(page);
  await page.goto("/recherche?q=ccinp+41");
  await page.locator("main a[href^='/exercices/']").filter({ hasText: "sur un cercle" }).click();
  const corrige = page.getByRole("region", { name: "Corrigé" });
  // Un visiteur sait qu'il existe, et comment le lire.
  await expect(corrige.getByRole("link", { name: "Créer un compte" })).toBeVisible();
  await expect(corrige.locator(".katex")).toHaveCount(0);

  const adresse = new URL(page.url()).pathname;
  await connecter(page, "yanis");
  await page.goto(adresse);
  await corrige.getByRole("button", { name: "Lire le corrigé" }).click();
  await expect(corrige.getByText("C'est définitif.")).toBeVisible();
  await corrige.getByRole("button", { name: "Continuer à chercher" }).click();
  await expect(corrige.locator(".katex")).toHaveCount(0);
  await expect(page.getByRole("link", { name: "S'entraîner en temps limité" })).toBeVisible();

  await corrige.getByRole("button", { name: "Lire le corrigé" }).click();
  await corrige.getByRole("button", { name: "Ouvrir le corrigé" }).click();
  await expect(corrige.locator(".katex").first()).toBeVisible();
  await page.reload();
  await expect(corrige.locator(".katex").first()).toBeVisible();
  await expect(page.getByText("l'envoi de copie est fermé pour toi sur cet exercice")).toBeVisible();
  await expect(page.getByRole("link", { name: "S'entraîner en temps limité" })).toHaveCount(0);
  await page.goto(`${adresse}/chrono`);
  await expect(page.getByText("l'envoi de copie y est fermé pour toi")).toBeVisible();
  await expect(page.getByRole("button", { name: /Commencer|Démarrer|Lancer/ })).toHaveCount(0);
  expect(plaintes).toEqual([]);
});

test("un membre choisit la bannière de son profil, que les autres voient", async ({ page, browser }) => {
  const plaintes = reproches(page);
  await connecter(page, "yanis");
  await page.goto("/membres/yanis");
  await page.getByRole("link", { name: "Personnaliser" }).click();
  await page.getByText("Spirale d'Euler").click();
  await page.getByLabel("Présentation").fill("En ce moment : intégrales.");
  await page.getByRole("button", { name: "Enregistrer mon profil" }).click();
  await expect(page.getByText("Profil enregistré.")).toBeVisible();

  const visiteur = await browser.newPage();
  await visiteur.goto("/membres/yanis");
  await expect(visiteur.getByText("En ce moment : intégrales.")).toBeVisible();
  await expect(visiteur.locator("main .figure-tracee img").first()).toHaveAttribute("src", /integrales-craie/);
  await expect(visiteur.getByRole("link", { name: "Personnaliser" })).toBeHidden();
  await visiteur.close();

  // Chez soi, chaque onglet est là, même vide.
  await page.goto("/membres/yanis");
  const onglets = page.getByRole("navigation", { name: "Profil de yanis" });
  await onglets.getByRole("link", { name: "Exercices" }).click();
  await expect(page).toHaveURL(/onglet=exercices/);
  await expect(onglets.getByRole("link", { name: "Exercices" })).toHaveAttribute("aria-current", "page");
  expect(plaintes).toEqual([]);
});

test("la progression est le premier onglet de son profil, et personne d'autre ne la voit", async ({ page, browser }) => {
  const plaintes = reproches(page);
  await connecter(page, "yanis");
  // L'ancienne adresse, encore dans les emails et les notifications.
  await page.goto("/progression");
  await expect(page).toHaveURL(/\/membres\/yanis$/);
  const onglets = page.getByRole("navigation", { name: "Profil de yanis" });
  await expect(onglets.getByRole("link", { name: "Progression" })).toHaveAttribute("aria-current", "page");
  await expect(page.getByRole("heading", { name: "Ta régularité" })).toBeVisible();
  await expect(page.getByRole("heading", { name: "Mes objectifs" })).toBeVisible();
  // Son profil tel que les autres le voient, puis le retour.
  await page.getByRole("link", { name: "Voir mon profil comme les autres" }).click();
  await expect(page.getByText("Voici ce que les autres voient.")).toBeVisible();
  await expect(onglets.getByRole("link", { name: "Progression" })).toHaveCount(0);
  await expect(page.getByRole("link", { name: "Personnaliser" })).toHaveCount(0);
  await page.getByRole("link", { name: "Revenir à mon profil" }).click();
  await expect(page.getByRole("heading", { name: "Mes objectifs" })).toBeVisible();

  // Le profil d'un autre membre n'a pas cet onglet, même en écrivant son adresse.
  await page.goto("/membres/camille?onglet=progression");
  const autre = page.getByRole("navigation", { name: "Profil de camille" });
  await expect(autre.getByRole("link", { name: "Aperçu" })).toHaveAttribute("aria-current", "page");
  await expect(autre.getByRole("link", { name: "Progression" })).toHaveCount(0);
  await expect(page.getByRole("heading", { name: "Mes copies" })).toHaveCount(0);

  const visiteur = await browser.newPage();
  await visiteur.goto("/membres/yanis?onglet=progression");
  await expect(visiteur.getByRole("heading", { level: 1, name: "yanis" })).toBeVisible();
  await expect(visiteur.getByText("Mes objectifs")).toHaveCount(0);
  await visiteur.goto("/progression");
  await expect(visiteur).toHaveURL(/\/connexion\?suivant=/);
  await visiteur.close();
  expect(plaintes).toEqual([]);
});

test("sur téléphone, le compte s'ouvre en une carte : profil, chiffres et pages", async ({ page }) => {
  const plaintes = reproches(page);
  await page.setViewportSize({ width: 390, height: 844 });
  await connecter(page, "yanis");
  await page.goto("/exercices");
  await page.getByRole("button", { name: /Menu/ }).click();
  const menu = page.getByRole("dialog", { name: "Menu" });
  const compte = menu.locator("summary", { hasText: "yanis" });
  await compte.click();
  await expect(menu.getByRole("link", { name: /^Niveau \d+ .*points? sur \d+/ })).toHaveAttribute("href", "/membres/yanis");
  await expect(menu.getByRole("img", { name: /[Jj]ours? actif/ })).toBeVisible();
  await expect(menu.getByRole("button", { name: "Déconnexion" })).toBeVisible();
  // Elle tient en entier sur un téléphone peu haut, sans barre de défilement.
  const carte = menu.locator(".carte-compte");
  for (const [width, height] of [[384, 700], [384, 660], [360, 600]]) {
    await page.setViewportSize({ width, height });
    await expect.poll(() => carte.evaluate((boite) => boite.scrollHeight - boite.clientHeight), `${width} × ${height}`).toBe(0);
  }
  await page.setViewportSize({ width: 390, height: 844 });
  // Toucher à côté referme la carte, pas le menu.
  const reglages = menu.getByRole("link", { name: "Réglages" });
  await page.mouse.click(150, 60);
  await expect(reglages).toBeHidden();
  await expect(menu.getByRole("link", { name: "Démonstrations" })).toBeVisible();
  await compte.click();
  await reglages.click();
  await expect(page).toHaveURL(/\/reglages/);
  expect(plaintes).toEqual([]);
});

test("le rôle dans l'équipe est annoncé sur le profil et dans la carte du compte, qui tient toujours sans défiler", async ({
  page,
  browser,
}) => {
  const visiteur = await browser.newPage();
  const role = visiteur.getByRole("main").locator(".pastille-role");
  await visiteur.goto("/membres/moderateur");
  await expect(role).toHaveText("Administrateur");
  await visiteur.goto("/membres/sacha");
  await expect(role).toHaveText("Modérateur");
  await visiteur.goto("/membres/yanis");
  await expect(visiteur.getByRole("heading", { name: "yanis", level: 1 })).toBeVisible();
  await expect(role).toHaveCount(0);
  await visiteur.close();

  await page.setViewportSize({ width: 390, height: 844 });
  await connecter(page, "moderateur");
  await page.goto("/exercices");
  const menu = page.getByRole("dialog", { name: "Menu" });
  await page.getByRole("button", { name: /Menu/ }).click();
  await menu.locator("summary", { hasText: "moderateur" }).click();
  const carte = menu.locator(".carte-compte");
  await expect(carte.locator(".pastille-role")).toHaveText("Administrateur");
  for (const [width, height] of [[384, 700], [384, 660], [360, 600]]) {
    await page.setViewportSize({ width, height });
    await expect.poll(() => carte.evaluate((boite) => boite.scrollHeight - boite.clientHeight), `${width} × ${height}`).toBe(0);
  }
});

test("d'une page à l'autre, la page seule bouge et les menus répondent pendant le mouvement", async ({ page }) => {
  const plaintes = reproches(page);
  await page.emulateMedia({ reducedMotion: "no-preference" });
  await connecter(page, "yanis");
  await page.goto("/exercices");
  const images = () => page.evaluate(() => document.getAnimations().filter((a) => (a.effect as KeyframeEffect).pseudoElement?.includes("(page)")).length);
  const menu = page.getByRole("navigation", { name: "Navigation principale" });
  await menu.getByRole("link", { name: "Classements" }).click();
  await expect.poll(images, { intervals: [10] }).toBeGreaterThan(0);
  // Un second choix pendant le passage n'est pas perdu.
  const cible = (await menu.getByRole("link", { name: "Cours" }).boundingBox())!;
  await page.mouse.click(cible.x + 40, cible.y + cible.height / 2);
  await expect(page).toHaveURL(/\/rappels$/);
  await expect.poll(images).toBe(0);
  await expect(page.getByRole("heading", { level: 1 })).toBeVisible();
  // Le retour du navigateur, puis la même page mise à jour : rien ne reste de travers.
  await page.goBack();
  await expect(page).toHaveURL(/\/classements$/);
  await expect.poll(() => page.locator(".feuille").evaluate((feuille) => feuille.getAnimations().length)).toBe(0);
  await expect(page.locator(".feuille")).toHaveCSS("scale", "none");
  expect(plaintes).toEqual([]);
});

test("sur téléphone, la page pivote pour laisser voir le menu, puis revient de face", async ({ page }) => {
  const plaintes = reproches(page);
  await page.emulateMedia({ reducedMotion: "no-preference" });
  await page.setViewportSize({ width: 390, height: 844 });
  await connecter(page, "yanis");
  await page.goto("/exercices");
  const plateau = page.locator(".plateau");
  const bouton = page.getByRole("button", { name: /^Menu/ });
  const tiroir = page.getByRole("dialog", { name: "Menu" });
  await bouton.click();
  await expect(plateau).toHaveCSS("transform", /^matrix3d/);
  await expect(tiroir.getByText("yanis")).toBeInViewport({ ratio: 1 });
  // Le bord de la page laisse un espace à côté du menu, sans le recouvrir.
  const espace = () =>
    page.evaluate(() => {
      const bord = (selecteur: string) => document.querySelector(selecteur)!.getBoundingClientRect();
      return Math.round(bord(".voile").left - bord(".tiroir").right);
    });
  await expect.poll(espace).toBe(16);
  expect(await page.evaluate(() => [window.innerWidth, document.documentElement.scrollWidth])).toEqual([390, 390]);
  await page.keyboard.press("Escape");
  await expect(tiroir).toHaveCount(0);
  await expect(plateau).toHaveCSS("transform", "none");
  await expect(bouton).toBeFocused();

  // Choisir une page dans le menu : elle revient de face, et le menu s'en va.
  await bouton.click();
  await tiroir.getByRole("link", { name: "Classements" }).click();
  await expect(page).toHaveURL(/\/classements$/);
  await expect(tiroir).toHaveCount(0);
  await expect(plateau).toHaveCSS("transform", "none");

  // Sans animations, le menu s'ouvre par-dessus la page.
  await page.emulateMedia({ reducedMotion: "reduce" });
  await bouton.click();
  await expect(tiroir).toBeVisible();
  await expect(plateau).toHaveCSS("transform", "none");
  await page.keyboard.press("Escape");
  await expect(tiroir).toHaveCount(0);
  expect(plaintes).toEqual([]);
});

test("aucun lien ne fait préparer sa page avant le clic : le serveur garde son temps pour la page ouverte", async ({ page }) => {
  const avance: string[] = [];
  page.on("request", (request) => {
    if (request.headers()["next-router-prefetch"]) avance.push(new URL(request.url()).pathname);
  });
  await page.goto("/exercices", { waitUntil: "networkidle" });
  await page.getByRole("navigation", { name: "Navigation principale" }).getByRole("link", { name: "Classements" }).click();
  await expect(page).toHaveURL(/\/classements$/);
  await page.waitForLoadState("networkidle");
  expect(avance).toEqual([]);
});

test("un lien vers une partie des fiches PDF la trouve dépliée", async ({ page }) => {
  const plaintes = reproches(page);
  const partie = page.locator("details#demonstrations");
  await page.goto("/fiches-revision");
  await expect(partie).not.toHaveAttribute("open");
  // Depuis une autre page du site, puis à l'ouverture directe de l'adresse.
  await page.goto("/demonstrations");
  await page.locator('main a[href="/fiches-revision#demonstrations"]').click();
  await expect(partie).toHaveAttribute("open");
  await expect(partie.getByRole("heading", { name: /^Démonstrations/ })).toBeInViewport();
  await page.goto("/cgu");
  await page.goto("/fiches-revision#demonstrations");
  await expect(partie).toHaveAttribute("open");
  await expect(partie.getByRole("heading", { name: /^Démonstrations/ })).toBeInViewport();
  expect(plaintes).toEqual([]);
});

test("un exercice de concours dit d'où il vient et sous quelle licence", async ({ page }) => {
  const plaintes = reproches(page);
  await page.goto("/reviser/banque-ccinp-mp");
  await page.getByRole("link", { name: /sur un cercle/ }).click();
  await expect(page).toHaveTitle(/^CCINP exercice 41 :/);
  const main = page.getByRole("main");
  await expect(main.getByRole("link", { name: "CCINP 41" })).toHaveAttribute("href", "/reviser/banque-ccinp-mp");
  await expect(main.getByRole("link", { name: /session 2027, exercice 41/ })).toHaveAttribute("href", /concours-commun-inp\.fr/);
  await expect(main.getByRole("link", { name: "CC BY-NC-SA 3.0 FR" })).toBeVisible();
  // Il se trouve aussi par son numéro.
  await page.goto("/recherche?q=ccinp+41");
  await expect(page.locator("main a[href^='/exercices/']").filter({ hasText: "sur un cercle" })).toBeVisible();
  expect(plaintes).toEqual([]);
});

test("l'équipe ouvre l'administration avec son mot de passe, puis un code reçu par email", async ({ page }) => {
  await connecter(page, "moderateur");
  await page.goto("/moderation");
  await expect(page.getByRole("heading", { level: 1 })).toBeVisible();
  const reponse = await page.goto("http://127.0.0.1:8000/admin/");
  // Une autre adresse que le site : sans session, l'admin demande d'abord le mot de passe.
  expect(reponse?.url()).toContain("/admin/login/");
  await page.getByLabel(/pseudo|utilisateur/i).fill("moderateur");
  await page.getByLabel(/mot de passe/i).fill("demo-ximaths-2026");
  await page.getByRole("button", { name: "Connexion" }).click();
  await expect(page).toHaveURL(/\/admin\/code\//);
});
