/** Une copie photographiée avant d'avoir un compte : elle reste dans ce navigateur, jamais envoyée,
 * jusqu'à ce que son auteur ouvre la page de l'exercice avec son compte (CopyPhotoPicker la dépose
 * alors). Oubliée au bout d'une semaine. */

const DATABASE = "ximaths";
const STORE = "copies";
const KEEP_MS = 7 * 24 * 3600 * 1000;

type Kept = { files: Blob[]; at: number };

function open(): Promise<IDBDatabase> {
  return new Promise((resolve, reject) => {
    const request = indexedDB.open(DATABASE, 1);
    request.onupgradeneeded = () => request.result.createObjectStore(STORE);
    request.onsuccess = () => resolve(request.result);
    request.onerror = () => reject(request.error);
  });
}

/** Une opération sur les copies gardées ; null si le navigateur n'en garde pas (navigation privée). */
async function run<T>(mode: IDBTransactionMode, work: (store: IDBObjectStore) => IDBRequest<T>): Promise<T | null> {
  try {
    const database = await open();
    try {
      return await new Promise<T>((resolve, reject) => {
        const request = work(database.transaction(STORE, mode).objectStore(STORE));
        request.onsuccess = () => resolve(request.result);
        request.onerror = () => reject(request.error);
      });
    } finally {
      database.close();
    }
  } catch {
    return null;
  }
}

/** Garde ces photos pour l'exercice, à la place des précédentes. Dit si c'est fait. */
export async function keepCopy(exerciseId: number, files: Blob[]) {
  if (files.length === 0) {
    await forgetCopy(exerciseId);
    return true;
  }
  return (await run("readwrite", (store) => store.put({ files, at: Date.now() } satisfies Kept, exerciseId))) !== null;
}

export async function keptCopy(exerciseId: number): Promise<Blob[]> {
  const kept = await run<Kept | undefined>("readonly", (store) => store.get(exerciseId));
  if (!kept) return [];
  if (Date.now() - kept.at < KEEP_MS) return kept.files;
  await forgetCopy(exerciseId);
  return [];
}

export async function forgetCopy(exerciseId: number) {
  await run("readwrite", (store) => store.delete(exerciseId));
}
