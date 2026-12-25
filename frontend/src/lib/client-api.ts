// Appels d'écriture depuis le navigateur, via le proxy /api du front.
// Django exige l'en-tête X-CSRFToken, recopié du cookie csrftoken.

export type ApiResult<T> =
  | { ok: true; data: T }
  /** fields : ce qui ne va pas, champ par champ, quand le serveur le dit ; body : la réponse
   * JSON de l'erreur, quand elle porte plus qu'un message. */
  | { ok: false; status: number; error: string; fields: Record<string, string>; body?: unknown };

const FIELD_LABELS: Record<string, string> = {
  username: "pseudo",
  email: "email",
  password: "mot de passe",
  title: "titre",
  statement: "énoncé",
  difficulty: "difficulté",
  body: "solution",
  feedback: "commentaire",
  note: "ce qui change",
};

function readCookie(name: string) {
  return document.cookie
    .split("; ")
    .find((cookie) => cookie.startsWith(`${name}=`))
    ?.slice(name.length + 1);
}

async function csrfToken() {
  if (!readCookie("csrftoken")) {
    await fetch("/api/auth/csrf", { credentials: "same-origin" });
  }
  return readCookie("csrftoken") ?? "";
}

type Invalid = { loc: string[]; type?: string; ctx?: { min_length?: number; max_length?: number } };

/** Ce qu'on reproche à un champ, d'après l'erreur de validation de Django Ninja. */
function complaint({ type, ctx }: Invalid) {
  if (ctx?.min_length) return ctx.min_length === 1 ? "À remplir." : `Au moins ${ctx.min_length} caractères.`;
  if (ctx?.max_length) return `Au plus ${ctx.max_length} caractères.`;
  if (type === "missing") return "À remplir.";
  if (type === "string_pattern_mismatch") return "Lettres, chiffres, points et tirets seulement.";
  return "Cette valeur ne convient pas.";
}

/** Le message de chaque champ refusé, par nom de champ. */
export function fieldErrors(body: unknown): Record<string, string> {
  const { detail, field } = (body ?? {}) as { detail?: unknown; field?: unknown };
  if (typeof detail === "string" && typeof field === "string") return { [field]: detail };
  if (!Array.isArray(detail)) return {};
  return Object.fromEntries(detail.map((error: Invalid) => [error.loc.at(-1) ?? "", complaint(error)]));
}

export function errorMessage(status: number, body: unknown) {
  if (status === 429) return "Trop de tentatives : réessaie dans quelques minutes.";
  const detail = (body as { detail?: unknown } | null)?.detail;
  if (typeof detail === "string") return detail;
  if (Array.isArray(detail)) {
    // Erreurs de validation de Django Ninja : [{ loc: [..., "champ"], msg }]
    const fields = detail.map((error: { loc: string[] }) => {
      const field = error.loc.at(-1) ?? "";
      return FIELD_LABELS[field] ?? field;
    });
    return `À corriger : ${[...new Set(fields)].join(", ")}.`;
  }
  if (status >= 500) return "Le site a un problème de son côté. Réessaie dans quelques minutes.";
  return "Ça n'a pas marché. Recharge la page, puis réessaie.";
}

async function apiRequest<T>(method: string, path: string, body?: unknown): Promise<ApiResult<T>> {
  // Un formulaire multipart garde le Content-Type que le navigateur lui donne.
  const json = !(body instanceof FormData);
  try {
    const response = await fetch(`/api${path}`, {
      method,
      credentials: "same-origin",
      headers: {
        ...(json ? { "Content-Type": "application/json" } : {}),
        "X-CSRFToken": await csrfToken(),
      },
      body: body === undefined ? undefined : json ? JSON.stringify(body) : (body as FormData),
    });
    if (!response.ok) {
      // Réponse sans JSON : message générique.
      const errorBody = await response.json().catch(() => null);
      return {
        ok: false,
        status: response.status,
        error: errorMessage(response.status, errorBody),
        fields: fieldErrors(errorBody),
        body: errorBody,
      };
    }
    // Une réponse réussie peut être vide (204, ou 201 sans contenu, comme un appel envoyé).
    const text = await response.text();
    const data = text ? JSON.parse(text) : undefined;
    return { ok: true, data: data as T };
  } catch {
    const error = navigator.onLine
      ? "Le site ne répond pas. Réessaie dans quelques minutes."
      : "Tu es hors connexion. Réessaie quand le réseau reviendra.";
    return { ok: false, status: 0, error, fields: {} };
  }
}

export function apiPost<T = unknown>(path: string, body?: unknown) {
  return apiRequest<T>("POST", path, body);
}

/** Envoi de fichiers (multipart). */
export function apiUpload<T = unknown>(path: string, form: FormData) {
  return apiRequest<T>("POST", path, form);
}

export function apiPut<T = unknown>(path: string, body: unknown) {
  return apiRequest<T>("PUT", path, body);
}

export function apiDelete<T = unknown>(path: string) {
  return apiRequest<T>("DELETE", path);
}
