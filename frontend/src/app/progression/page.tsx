import { redirect } from "next/navigation";

import { fetchMe } from "@/lib/api";
import { profilePath } from "@/lib/labels";

/** Ancienne adresse de la progression, encore dans les emails et les notifications : elle est
 * maintenant le premier onglet de son propre profil. */
export default async function ProgressPage() {
  const me = await fetchMe();
  redirect(me ? profilePath(me.username) : "/connexion?suivant=/progression");
}
