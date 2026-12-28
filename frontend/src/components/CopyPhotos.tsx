import Image from "next/image";

import type { CopyPhoto } from "@/lib/api";

import { MathText } from "./MathText";

const SIZES = {
  // Une vignette, dans une liste.
  compact: { list: "my-3 flex flex-wrap gap-2", page: "w-fit rounded-lg border", image: "h-28 w-auto" },
  normal: { list: "my-3 space-y-3", page: "w-fit rounded-lg border", image: "h-auto w-full max-w-[640px]" },
  // Toute la place : la copie qu'on corrige, d'un bord à l'autre d'un téléphone.
  grande: {
    list: "space-y-4",
    page: "max-sm:-mx-(--bord) sm:rounded-lg sm:border",
    image: "h-auto w-full",
  },
};

/** Pages d'une copie manuscrite, dans l'ordre. Chaque page s'ouvre en grand dans un
 * nouvel onglet. `unoptimized` : le navigateur charge la photo lui-même, avec sa session,
 * et l'API vérifie qu'il a le droit de la voir. */
export function CopyPhotoList({ photos, compact = false, large = false }: { photos: CopyPhoto[]; compact?: boolean; large?: boolean }) {
  if (photos.length === 0) return null;
  const size = SIZES[large ? "grande" : compact ? "compact" : "normal"];
  return (
    <ol
      aria-label={photos.length > 1 ? `Copie manuscrite, ${photos.length} pages` : "Copie manuscrite"}
      className={size.list}
    >
      {photos.map((photo, index) => (
        <li key={photo.id}>
          <a
            href={photo.url}
            target="_blank"
            rel="noopener"
            className={`block overflow-hidden border-hairline bg-white hover:border-hairline-strong ${size.page}`}
          >
            <Image
              unoptimized
              src={photo.url}
              width={photo.width}
              height={photo.height}
              alt={`Page ${index + 1} de la copie`}
              loading="lazy"
              className={size.image}
            />
          </a>
        </li>
      ))}
    </ol>
  );
}

/** Le résultat attendu, pour vérifier vite la fin d'une copie : en défi, celui des valeurs tirées
 * pour l'auteur. `latex` vide (« lambda ») : la réponse telle que l'exercice la donne. */
export function ExpectedAnswer({ value, latex }: { value: string; latex: string }) {
  if (!value.trim()) return null;
  return (
    <div>
      <p className="flex flex-wrap items-center justify-between gap-x-4 gap-y-2">
        <span className="font-semibold text-ink-deep">Résultat attendu</span>
        <span className="text-xl text-ink-deep">
          {latex ? <MathText>{`$\\displaystyle ${latex}$`}</MathText> : <code>{value}</code>}
        </span>
      </p>
      <p className="mt-1 text-sm text-mute lg:text-xs">Le raisonnement compte autant que le résultat</p>
    </div>
  );
}
