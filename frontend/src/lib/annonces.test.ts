// @vitest-environment jsdom
import { beforeEach, describe, expect, it, vi } from "vitest";

import { chargerPixel, lireAccord, noterAccord, noterInscription, pageMesurable } from "./annonces";

const scripts = () => document.querySelectorAll('script[src*="openai.com"]');

beforeEach(() => {
  delete window.oaiq;
  document.head.innerHTML = "";
  document.cookie = "annonces=; path=/; max-age=0";
});

describe("le pixel d'OpenAI Ads", () => {
  it("n'est chargé qu'avec l'accord du visiteur", () => {
    noterAccord("non", "pixel");
    expect(document.cookie).toContain("annonces=non");
    expect(window.oaiq).toBeUndefined();
    expect(scripts()).toHaveLength(0);
  });

  it("donne l'accord avant d'être initialisé, et ne se charge qu'une fois", () => {
    noterAccord("oui", "pixel");
    expect(document.cookie).toContain("annonces=oui");
    expect(window.oaiq?.q).toEqual([
      ["consent", true],
      ["init", { pixelId: "pixel", debug: true }],
    ]);
    chargerPixel("pixel");
    expect(scripts()).toHaveLength(1);
  });

  it("compte une inscription, seulement s'il est chargé", () => {
    noterInscription();
    expect(window.oaiq).toBeUndefined();
    noterAccord("oui", "pixel");
    noterInscription();
    expect(window.oaiq?.q?.at(-1)).toEqual(["measure", "registration_completed", { type: "customer_action" }]);
  });

  it("se tait quand l'accord est retiré", () => {
    const oaiq = vi.fn();
    window.oaiq = oaiq;
    noterAccord("non", "pixel");
    expect(oaiq).toHaveBeenCalledWith("consent", false);
  });
});

it("la page d'envoi de photos, dont l'adresse porte un jeton, n'est pas mesurée", () => {
  expect(pageMesurable("/photos/Zk3_9aQ")).toBe(false);
  expect(pageMesurable("/exercices/12")).toBe(true);
});

it("un cookie inconnu ne vaut pas accord", () => {
  expect(lireAccord("oui")).toBe("oui");
  expect(lireAccord("1")).toBeNull();
  expect(lireAccord(undefined)).toBeNull();
});
