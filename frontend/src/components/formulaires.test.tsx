// @vitest-environment jsdom
import { cleanup, render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { useState } from "react";
import { afterEach, beforeAll, describe, expect, it, vi } from "vitest";

import { useFailure } from "@/lib/use-failure";

import { Confirmation, type Question } from "./Confirmation";
import { ChoiceChip, Field, FormMessage, SubmitButton } from "./Form";
import { PasswordInput } from "./PasswordInput";
import { SearchBox } from "./SearchBox";
import { Signature } from "./Signature";

afterEach(cleanup);

const describedBy = (element: HTMLElement) =>
  (element.getAttribute("aria-describedby") ?? "")
    .split(" ")
    .map((id) => document.getElementById(id)?.textContent)
    .filter(Boolean);

describe("Field", () => {
  it("relie l'erreur, puis l'aide, au champ", () => {
    render(
      <Field label="Pseudo" htmlFor="pseudo" hint="Lettres et chiffres." error="Ce pseudo est déjà pris.">
        <input id="pseudo" />
      </Field>,
    );
    const input = screen.getByLabelText("Pseudo");
    expect(input.getAttribute("aria-invalid")).toBe("true");
    expect(describedBy(input)).toEqual(["Ce pseudo est déjà pris.", "Lettres et chiffres."]);
    expect(screen.getByRole("alert").textContent).toBe("Ce pseudo est déjà pris.");
  });

  it("ne dit rien d'invalide sans erreur", () => {
    render(
      <Field label="Email" htmlFor="email">
        <input id="email" />
      </Field>,
    );
    const input = screen.getByLabelText("Email");
    expect(input.hasAttribute("aria-invalid")).toBe(false);
    expect(input.hasAttribute("aria-describedby")).toBe(false);
  });
});

function Signup() {
  const failure = useFailure(["username", "email"]);
  return (
    <form
      onSubmit={(event) => {
        event.preventDefault();
        const kind = new FormData(event.currentTarget).get("kind");
        failure.fail(
          kind === "champ"
            ? { error: "À corriger : email.", fields: { email: "Une adresse utilise déjà ce compte." } }
            : { error: "Le site a un problème de son côté.", fields: {} },
        );
      }}
    >
      <Field label="Pseudo" htmlFor="username" error={failure.of("username")}>
        <input id="username" />
      </Field>
      <Field label="Email" htmlFor="email" error={failure.of("email")}>
        <input id="email" />
      </Field>
      <input name="kind" aria-label="kind" />
      <FormMessage error={failure.general} />
      <button type="submit">Envoyer</button>
    </form>
  );
}

describe("useFailure", () => {
  it("met l'erreur sous son champ, et y ramène le curseur", async () => {
    render(<Signup />);
    await userEvent.type(screen.getByLabelText("kind"), "champ");
    await userEvent.click(screen.getByRole("button", { name: "Envoyer" }));
    expect(document.activeElement).toBe(screen.getByLabelText("Email"));
    // Une seule alerte : pas de message général en double.
    expect(screen.getAllByRole("alert")).toHaveLength(1);
  });

  it("garde au-dessus du bouton ce qui ne tient à aucun champ", async () => {
    render(<Signup />);
    await userEvent.click(screen.getByRole("button", { name: "Envoyer" }));
    expect(screen.getByRole("alert").textContent).toBe("Le site a un problème de son côté.");
    expect(screen.getByLabelText("Email").hasAttribute("aria-invalid")).toBe(false);
  });
});

describe("PasswordInput", () => {
  it("montre puis cache le mot de passe", async () => {
    render(<PasswordInput id="password" aria-label="Mot de passe" />);
    const input = screen.getByLabelText("Mot de passe") as HTMLInputElement;
    expect(input.type).toBe("password");
    await userEvent.click(screen.getByRole("button", { name: "Afficher le mot de passe" }));
    expect(input.type).toBe("text");
    await userEvent.click(screen.getByRole("button", { name: "Masquer le mot de passe" }));
    expect(input.type).toBe("password");
  });
});

describe("SubmitButton", () => {
  it("garde son texte dans la page pendant l'envoi : sa taille ne change pas", () => {
    const { rerender } = render(<SubmitButton pending={false}>Créer mon compte</SubmitButton>);
    expect(screen.getByRole("button").hasAttribute("disabled")).toBe(false);
    rerender(<SubmitButton pending>Créer mon compte</SubmitButton>);
    const button = screen.getByRole("button");
    expect(button.hasAttribute("disabled")).toBe(true);
    expect(button.textContent).toBe("Créer mon compteUn instant…");
  });
});

describe("ChoiceChip", () => {
  it("se coche au clavier comme une case", async () => {
    const onChange = vi.fn();
    render(<ChoiceChip label="MPSI" name="levels" value="MPSI" onChange={onChange} />);
    await userEvent.tab();
    await userEvent.keyboard(" ");
    expect(onChange).toHaveBeenCalledOnce();
    expect((screen.getByRole("checkbox", { name: "MPSI" }) as HTMLInputElement).checked).toBe(true);
  });
});

describe("Confirmation", () => {
  beforeAll(() => {
    // jsdom ne connaît pas encore la fenêtre native.
    HTMLDialogElement.prototype.showModal ??= function (this: HTMLDialogElement) {
      this.open = true;
    };
    HTMLDialogElement.prototype.close ??= function (this: HTMLDialogElement) {
      this.open = false;
      this.dispatchEvent(new Event("close"));
    };
  });

  function Copie({ onConfirm }: { onConfirm: () => void }) {
    const [question, setQuestion] = useState<Question | null>(null);
    return (
      <>
        <button
          type="button"
          onClick={() =>
            setQuestion({ title: "Abandonner ?", consequence: "Ta tentative sera perdue.", action: "Abandonner", onConfirm })
          }
        >
          Quitter
        </button>
        <Confirmation question={question} onClose={() => setQuestion(null)} />
      </>
    );
  }

  it("n'agit que si l'on confirme", async () => {
    const onConfirm = vi.fn();
    render(<Copie onConfirm={onConfirm} />);
    await userEvent.click(screen.getByRole("button", { name: "Quitter" }));
    expect(screen.getByRole("dialog", { name: "Abandonner ?" }).textContent).toContain("Ta tentative sera perdue.");
    await userEvent.click(screen.getByRole("button", { name: "Annuler" }));
    expect(onConfirm).not.toHaveBeenCalled();
    expect(screen.queryByRole("dialog")).toBeNull();

    await userEvent.click(screen.getByRole("button", { name: "Quitter" }));
    await userEvent.click(screen.getByRole("button", { name: "Abandonner" }));
    expect(onConfirm).toHaveBeenCalledOnce();
    expect(screen.queryByRole("dialog")).toBeNull();
  });
});

describe("SearchBox", () => {
  it("garde les filtres du catalogue pendant la recherche", () => {
    render(<SearchBox id="q" action="/exercices" defaultValue="série" keep={{ niveau: "MP", tri: undefined }} />);
    const form = screen.getByRole("search") as HTMLFormElement;
    expect(form.getAttribute("action")).toBe("/exercices");
    expect(Object.fromEntries(new FormData(form))).toEqual({ q: "série", niveau: "MP" });
  });
});

describe("Signature", () => {
  it("signe et date un texte, dans sa langue", () => {
    const { container, rerender } = render(<Signature updatedAt="2026-12-15T10:00:00Z" />);
    expect(container.textContent).toBe("Rédaction XiMaths, mis à jour le 15 décembre 2026");
    expect(container.querySelector("time")?.dateTime).toBe("2026-12-15");
    rerender(<Signature updatedAt="2026-12-15" english />);
    expect(container.textContent).toBe("XiMaths editors, updated 15 December 2026");
  });
});
