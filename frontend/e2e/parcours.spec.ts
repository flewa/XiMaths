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

  // Les relecteurs tirés au sort rendent leur avis.
  let avis = 0;
  for (const relecteur of ["camille", "relecteur1", "relecteur2", "relecteur3"]) {
    const contexte = await browser.newContext();
    const autre = await contexte.newPage();
    await connecter(autre, relecteur);
    await autre.goto("/relectures");
    const carte = autre.locator("article, li, section").filter({ hasText: "Irrationalité de √2" }).last();
    if (await carte.count()) {
      const lienCopie = autre.getByRole("link", { name: /Irrationalité de √2/ }).first();
      if (await lienCopie.count()) await lienCopie.click();
      await autre.getByRole("radio", { name: /^Correcte La preuve/ }).first().check();
      await autre
        .getByLabel("Ton commentaire pour l'auteur")
        .first()
        .fill("La preuve est complète : la parité de p puis de q est bien utilisée, et la contradiction est claire.");
      await autre.getByRole("button", { name: "Envoyer ma relecture" }).first().click();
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

test("sur téléphone, le compte s'ouvre en une carte : profil, chiffres et pages", async ({ page }) => {
  const plaintes = reproches(page);
  await page.setViewportSize({ width: 390, height: 844 });
  await connecter(page, "yanis");
  await page.goto("/exercices");
  await page.getByRole("button", { name: /Menu/ }).click();
  const menu = page.getByRole("dialog", { name: "Menu" });
  const compte = menu.locator("summary", { hasText: "yanis" });
  await compte.click();
  await expect(menu.getByRole("link", { name: /^Niveau \d+ .*points? sur \d+/ })).toHaveAttribute("href", "/progression");
  await expect(menu.getByRole("img", { name: /[Jj]ours? actif/ })).toBeVisible();
  await expect(menu.getByRole("button", { name: "Déconnexion" })).toBeVisible();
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
