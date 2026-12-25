// Écrit dans l'en-tête de chaque texte anglais (content/en) la date de sa dernière modification,
// lue dans l'historique git : `node scripts/dates-anglais.mjs`, à lancer avant d'envoyer un texte
// modifié. Un fichier pas encore enregistré prend la date du jour. Changer la seule date ne compte pas.
import { execFileSync } from "node:child_process";
import { readFileSync, readdirSync, writeFileSync } from "node:fs";

const FOLDER = new URL("../content/en/", import.meta.url);
const git = (...args) => execFileSync("git", args, { cwd: FOLDER, encoding: "utf8" }).trim();
const LINE = /^updated: .*\n/m;

const today = new Date().toISOString().slice(0, 10);
const changed = new Set(
  git("status", "--porcelain", ".").split("\n").filter(Boolean).map((line) => line.split("/").at(-1)),
);

for (const name of readdirSync(FOLDER).filter((file) => file.endsWith(".md"))) {
  const file = new URL(name, FOLDER);
  const text = readFileSync(file, "utf8");
  const known = LINE.exec(text)?.[0].slice("updated: ".length).trim();
  if (known && !changed.has(name)) continue;
  const date = changed.has(name) ? today : git("log", "-1", "--format=%cs", "--", name) || today;
  const end = text.indexOf("\n---\n", 4);
  writeFileSync(file, `${text.slice(0, end + 1).replace(LINE, "")}updated: ${date}\n${text.slice(end + 1)}`);
}
