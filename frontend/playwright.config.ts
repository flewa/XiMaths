import { defineConfig, devices } from "@playwright/test";

// Parcours complets, sur une base de démonstration neuve et le site construit (`npm run build`) :
//   npm run e2e
const BASE = "http://localhost:3010";
// Le port que le site construit connaît (next.config.ts).
const API = "http://127.0.0.1:8000";

export default defineConfig({
  testDir: "e2e",
  // Les parcours écrivent dans la même base : l'un après l'autre dans un fichier, les fichiers ensemble.
  fullyParallel: false,
  workers: 2,
  timeout: 45_000,
  expect: { timeout: 8_000 },
  retries: 0,
  reporter: process.env.CI ? [["list"], ["html", { open: "never" }]] : "list",
  use: { baseURL: BASE, actionTimeout: 10_000, locale: "fr-FR", timezoneId: "Europe/Paris", trace: "retain-on-failure" },
  projects: [{ name: "chromium", use: { ...devices["Desktop Chrome"] } }],
  webServer: [
    { command: "bash e2e/serveur.sh", url: `${API}/api/health`, timeout: 120_000, reuseExistingServer: !process.env.CI },
    {
      command: "npx next start -p 3010",
      url: `${BASE}/cgu`,
      timeout: 60_000,
      reuseExistingServer: !process.env.CI,
      env: { API_URL: API },
    },
    // Le même site avec le pixel d'OpenAI Ads, donc son bandeau : e2e/annonces.spec.ts.
    {
      command: "npx next start -p 3011",
      url: "http://localhost:3011/cgu",
      timeout: 60_000,
      reuseExistingServer: !process.env.CI,
      env: { API_URL: API, OPENAI_ADS_PIXEL_ID: "pixel-de-test" },
    },
  ],
});
