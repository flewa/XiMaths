import { describe, expect, it } from "vitest";

import { errorMessage, fieldErrors } from "./client-api";

describe("errorMessage", () => {
  it("repeats the API's own message", () => {
    expect(errorMessage(409, { detail: "Tu as déjà fait appel de cette décision." })).toBe(
      "Tu as déjà fait appel de cette décision.",
    );
  });

  it("names the invalid fields of a validation error, once each", () => {
    const body = { detail: [{ loc: ["body", "payload", "body"] }, { loc: ["body", "payload", "body"] }, { loc: ["body", "payload", "title"] }] };
    expect(errorMessage(422, body)).toBe("À corriger : solution, titre.");
  });

  it("asks to wait when rate limited", () => {
    expect(errorMessage(429, null)).toMatch(/quelques minutes/);
  });
});

describe("fieldErrors", () => {
  it("met le message du serveur sous le champ qu'il nomme", () => {
    expect(fieldErrors({ detail: "Ce pseudo est déjà pris.", field: "username" })).toEqual({
      username: "Ce pseudo est déjà pris.",
    });
  });

  it("dit en français ce que la validation reproche à chaque champ", () => {
    const detail = [
      { loc: ["body", "payload", "password"], type: "string_too_short", ctx: { min_length: 8 } },
      { loc: ["body", "payload", "username"], type: "string_pattern_mismatch", ctx: { pattern: "x" } },
      { loc: ["body", "payload", "email"], type: "missing" },
    ];
    expect(fieldErrors({ detail })).toEqual({
      password: "Au moins 8 caractères.",
      username: "Lettres, chiffres, points et tirets seulement.",
      email: "À remplir.",
    });
  });

  it("ne dit rien d'un champ quand l'erreur est générale", () => {
    expect(fieldErrors({ detail: "Pseudo, email ou mot de passe incorrect." })).toEqual({});
    expect(fieldErrors(null)).toEqual({});
  });
});
