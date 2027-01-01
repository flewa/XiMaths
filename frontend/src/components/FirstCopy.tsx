"use client";

import Link from "@/components/Link";
import { useEffect, useRef, useState } from "react";

import { prepareImage } from "@/lib/image";
import { keepCopy, keptCopy } from "@/lib/kept-copy";
import { photoCount } from "@/lib/photo-upload";

import { FormMessage, primaryButtonClass, secondaryButtonClass } from "./Form";
import { Icon } from "./Icon";

const MAX_PHOTOS = 3;

type Page = { file: Blob; url: string };

/** Pour un visiteur : photographier sa copie d'abord, créer le compte ensuite. Les photos restent
 * dans son navigateur ; elles partent quand il revient sur l'exercice avec son compte. */
export function FirstCopy({ exerciseId }: { exerciseId: number }) {
  const input = useRef<HTMLInputElement>(null);
  const [pages, setPages] = useState<Page[]>([]);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const next = encodeURIComponent(`/exercices/${exerciseId}#ta-solution`);

  useEffect(() => {
    let live = true;
    void keptCopy(exerciseId).then((files) => {
      if (live && files.length > 0) setPages(files.map((file) => ({ file, url: URL.createObjectURL(file) })));
    });
    return () => {
      live = false;
    };
  }, [exerciseId]);

  async function change(pages: Page[]) {
    setPages(pages);
    if (!(await keepCopy(exerciseId, pages.map((page) => page.file)))) {
      setError("Ton navigateur ne peut pas garder ta copie. Crée d'abord ton compte : tu la photographieras ensuite.");
      setPages([]);
    }
  }

  async function onFiles(event: React.ChangeEvent<HTMLInputElement>) {
    const files = Array.from(event.target.files ?? []);
    event.target.value = ""; // pour pouvoir reprendre la même photo
    if (files.length === 0) return;
    const room = MAX_PHOTOS - pages.length;
    setError(files.length > room ? `3 photos au plus : seules les ${room} premières sont gardées.` : null);
    setBusy(true);
    const added: Page[] = [];
    for (const file of files.slice(0, room)) {
      const image = (await prepareImage(file)) ?? file;
      added.push({ file: image, url: URL.createObjectURL(image) });
    }
    await change([...pages, ...added]);
    setBusy(false);
  }

  function remove(page: Page) {
    URL.revokeObjectURL(page.url);
    void change(pages.filter((other) => other !== page));
  }

  const ready = pages.length > 0;
  return (
    <div className="mt-3 space-y-5">
      <p className="text-body">
        Écris ta solution à la main et photographie-la. Trois étudiants la relisent, ou l&apos;équipe de XiMaths quand
        ils ne sont pas assez nombreux, et te disent ce qui est juste.
      </p>
      {ready && (
        <ol aria-label="Photos de ta copie" className="flex flex-wrap gap-3">
          {pages.map((page, index) => (
            <li key={page.url} className="space-y-1">
              {/* eslint-disable-next-line @next/next/no-img-element -- photo locale, sans adresse à optimiser */}
              <img
                src={page.url}
                alt={`Page ${index + 1} de ta copie`}
                className="h-32 w-auto rounded-lg border border-hairline bg-white"
              />
              <button
                type="button"
                onClick={() => remove(page)}
                className="inline-flex min-h-9 items-center gap-1 text-sm text-mute hover:text-ink"
              >
                <Icon name="close" size={16} />
                Retirer la page {index + 1}
              </button>
            </li>
          ))}
        </ol>
      )}
      <div className="flex flex-wrap gap-3">
        {ready && (
          <Link href={`/inscription?suivant=${next}`} className={primaryButtonClass}>
            Créer un compte et envoyer
          </Link>
        )}
        {pages.length < MAX_PHOTOS && (
          <button
            type="button"
            onClick={() => input.current?.click()}
            disabled={busy}
            className={ready ? secondaryButtonClass : primaryButtonClass}
          >
            {ready ? "Ajouter une page" : "Photographier ma copie"}
          </button>
        )}
        <input ref={input} type="file" accept="image/*" multiple hidden onChange={onFiles} />
      </div>
      <FormMessage error={error} />
      <p className="text-sm text-mute">
        {ready
          ? `${photoCount(pages.length)} ${pages.length > 1 ? "gardées" : "gardée"} dans ton navigateur, pas encore ${
              pages.length > 1 ? "envoyées" : "envoyée"
            }. Le compte est gratuit.`
          : "Une page par photo, 3 au plus. Tu ne crées ton compte, gratuit, qu'au moment d'envoyer."}{" "}
        <Link href={`/connexion?suivant=${next}`} className="lien">
          J&apos;ai déjà un compte
        </Link>
      </p>
    </div>
  );
}
