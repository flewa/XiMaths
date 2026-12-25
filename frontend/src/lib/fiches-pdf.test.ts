import { createHash } from "node:crypto";
import { existsSync, readFileSync, readdirSync } from "node:fs";
import { join } from "node:path";

import { describe, expect, it } from "vitest";

import { pdfPath, sheetPreview } from "./fiches-pdf";
import manifest from "./fiches-pdf.json";

const NOTES = join(__dirname, "../../../backend/courses/notes");
const PUBLIC = join(__dirname, "../../public");

function notes() {
  return ["sup", "spe", "licence", "demonstrations"].flatMap((folder) =>
    readdirSync(join(NOTES, folder))
      .filter((name) => name.endsWith(".md"))
      .map((name) => ({ slug: name.replace(/\.md$/, ""), text: readFileSync(join(NOTES, folder, name), "utf8") })),
  );
}

describe("fiches PDF", () => {
  const entries: Record<string, { hash: string; engine?: string; pages?: number }> = manifest;

  it.each(notes())("$slug : le PDF suit la dernière version de la fiche", ({ slug, text }) => {
    const hash = createHash("sha256").update(text).digest("hex");
    // Fiche modifiée : relancer « npm run fiches-pdf » avec le site lancé en local.
    expect(entries[slug]?.hash, `PDF à refaire : npm run fiches-pdf (${slug})`).toBe(hash);
    expect(existsSync(join(PUBLIC, "fiches-pdf", `${slug}.pdf`))).toBe(true);
    // Composée en LaTeX, et une fiche de révision : deux pages au plus.
    expect(entries[slug].engine).toBe("latex");
    expect(entries[slug].pages).toBeLessThanOrEqual(2);
  });

  it.each(Object.keys(manifest))("%s : l'aperçu annoncé existe", (slug) => {
    const preview = sheetPreview(slug);
    if (preview) expect(existsSync(join(PUBLIC, preview.src)), "npm run fiches-pdf").toBe(true);
  });

  it("donne l'adresse d'un PDF connu, et rien pour une fiche inconnue", () => {
    expect(pdfPath("formulaire-trigonometrie")).toBe("/fiches-pdf/formulaire-trigonometrie.pdf");
    expect(pdfPath("fiche-inconnue")).toBeNull();
  });
});

describe("fiches retirées", () => {
  it("n'ont plus de PDF, et la fiche qui les remplace en a un", async () => {
    const retired = (await import("./retired-notes.json")).default as Record<string, string>;
    const manifest = (await import("./fiches-pdf.json")).default as Record<string, unknown>;
    for (const [from, to] of Object.entries(retired)) {
      expect(manifest[from], from).toBeUndefined();
      expect(manifest[to], to).toBeDefined();
    }
  });
});
