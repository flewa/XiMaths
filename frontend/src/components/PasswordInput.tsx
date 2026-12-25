"use client";

import { useState } from "react";

import { inputClass } from "./Form";

/** Un mot de passe qu'on peut relire avant de l'envoyer. */
export function PasswordInput(props: Omit<React.InputHTMLAttributes<HTMLInputElement>, "type" | "className">) {
  const [shown, setShown] = useState(false);
  return (
    <div className="relative">
      <input {...props} type={shown ? "text" : "password"} spellCheck={false} autoCapitalize="none" className={`${inputClass} pr-24`} />
      <button
        type="button"
        aria-pressed={shown}
        aria-controls={props.id}
        aria-label={shown ? "Masquer le mot de passe" : "Afficher le mot de passe"}
        onClick={() => setShown(!shown)}
        className="absolute inset-y-0 right-0 rounded-r-lg px-3.5 text-sm font-semibold text-body hover:text-ink-deep"
      >
        {shown ? "Masquer" : "Afficher"}
      </button>
    </div>
  );
}
