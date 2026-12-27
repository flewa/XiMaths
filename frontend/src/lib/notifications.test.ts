import { describe, expect, it } from "vitest";

import type { AppNotification } from "./api";
import { notificationLines } from "./notifications";

const item = (id: number, kind: string, title: string, body = "", read = false) =>
  ({ id, kind, title, body, url: "/relectures", created_at: "", read }) as AppNotification;
const review = (id: number, exercise: string, read = false) =>
  item(id, "relecture_attribuee", "Une solution t'attend en relecture", `Exercice «\u00a0${exercise}\u00a0». Relecture anonyme, à rendre sous 72 heures.`, read);

describe("notificationLines", () => {
  it("laisse une nouvelle seule telle quelle", () => {
    const only = review(1, "Séries de Riemann");
    expect(notificationLines([only])).toEqual([{ items: [only], title: only.title, body: only.body }]);
  });

  it("réunit les demandes de relecture à la place de la plus récente", () => {
    const badge = item(8, "badge", "Badge obtenu");
    const lines = notificationLines([review(9, "A"), badge, review(7, "B")]);
    expect(lines.map(({ items, title, body }) => [items.map(({ id }) => id), title, body])).toEqual([
      [[9, 7], "2 demandes de relecture", "A, B"],
      [[8], "Badge obtenu", ""],
    ]);
  });

  it("cite trois exercices, chacun une fois, et compte les autres", () => {
    const five = notificationLines(["A", "A", "B", "C", "D", "E"].map((title, id) => review(id, title)));
    expect(five).toHaveLength(1);
    expect(five[0].title).toBe("6 demandes de relecture");
    expect(five[0].body).toBe("A, B, C et 2 autres exercices");
    const four = notificationLines(["A", "B", "C", "D"].map((title, id) => review(id, title)));
    expect(four[0].body).toBe("A, B, C et 1 autre exercice");
  });

  it("ne mêle pas les nouvelles déjà lues aux autres", () => {
    const lines = notificationLines([review(4, "A"), review(3, "B"), review(2, "C", true), review(1, "D", true)]);
    expect(lines.map(({ body }) => body)).toEqual(["A, B", "C, D"]);
  });

  it("garde à part les nouvelles qui ont chacune quelque chose à dire", () => {
    const reviewed = [1, 2].map((id) => item(id, "solution_relue", "Ta copie a été relue", `Un avis (${id} sur 3).`));
    expect(notificationLines(reviewed)).toHaveLength(2);
  });
});
