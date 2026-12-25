import type { Metadata } from "next";
import { cookies } from "next/headers";
import { redirect } from "next/navigation";

import { ApiUnavailable, logApiError } from "@/components/ExerciseMeta";
import { secondaryButtonClass } from "@/components/Form";
import { Icon } from "@/components/Icon";
import { ProfileForm } from "@/components/ProfileForm";
import { ProseSection } from "@/components/Prose";
import { PushSettings } from "@/components/PushSettings";
import { SideColumn } from "@/components/SideColumn";
import {
  AcademicEmailForm,
  DeleteAccountForm,
  PasswordForm,
  PreferencesForm,
  ThemeChoice,
} from "@/components/Settings";
import { fetchBadges, fetchLevels, fetchMe, fetchProfileOptions, fetchPushKey, fetchTopics } from "@/lib/api";
import { DEFAULT_THEME, THEME_COOKIE, type Theme } from "@/lib/site";

export const metadata: Metadata = { title: "Réglages", robots: { index: false } };

/** Les sections de la page, pour y sauter directement. */
function sections(withPush: boolean) {
  return [
    { id: "profil", label: "Profil public" },
    { id: "preferences", label: "Préférences" },
    ...(withPush ? [{ id: "appareil", label: "Cet appareil" }] : []),
    { id: "apparence", label: "Apparence" },
    { id: "email-academique", label: "Email académique" },
    { id: "mot-de-passe", label: "Mot de passe" },
    { id: "donnees", label: "Mes données" },
  ];
}

export default async function SettingsPage() {
  let data;
  try {
    data = await Promise.all([fetchMe(), fetchLevels(), fetchPushKey(), fetchProfileOptions(), fetchBadges(), fetchTopics()]);
  } catch (error) {
    logApiError(error);
    return <ApiUnavailable />;
  }
  const [me, levels, pushKey, profileOptions, badges, topics] = data;
  if (!me) redirect("/connexion?suivant=/reglages");
  const theme = ((await cookies()).get(THEME_COOKIE)?.value ?? DEFAULT_THEME) as Theme;

  return (
    <>
      <h1>Réglages</h1>
      <p className="mt-5 text-lg text-body">
        {me.username}, {me.email}
        {me.google_linked && ", compte Google lié"}
      </p>

      <SideColumn label="Sections des réglages" className="max-xl:mt-6">
        <ul className="xl:text-sm max-xl:flex max-xl:flex-wrap max-xl:gap-x-5">
          {sections(Boolean(pushKey)).map((section) => (
            <li key={section.id}>
              <a href={`#${section.id}`} className="block py-1.5 text-body hover:text-accent-text hover:underline">
                {section.label}
              </a>
            </li>
          ))}
          {/* En rouge : une action définitive ne se range pas parmi les préférences. */}
          <li className="xl:mt-4">
            <a href="#suppression" className="block py-1.5 text-danger-text hover:underline">
              Supprimer mon compte
            </a>
          </li>
        </ul>
      </SideColumn>

      <div className="max-w-[42rem]">
      <section id="profil" className="mt-10 scroll-mt-20">
        <h2>Profil public</h2>
        <p className="mt-2 text-body">
          Ce que les autres voient sur{" "}
          <a href={`/membres/${encodeURIComponent(me.username)}`} className="lien">
            ton profil
          </a>{" "}
          et dans les classements.
        </p>
        <div className="mt-5">
          <ProfileForm me={me} options={profileOptions} badges={badges} topics={topics} />
        </div>
      </section>

      <ProseSection id="preferences" title="Préférences">
        <PreferencesForm me={me} levels={levels} />
      </ProseSection>

      {pushKey && (
        <ProseSection id="appareil" title="Notifications sur cet appareil">
          <PushSettings publicKey={pushKey} />
        </ProseSection>
      )}

      <ProseSection id="apparence" title="Apparence">
        <ThemeChoice current={theme} />
      </ProseSection>

      <ProseSection id="email-academique" title="Email académique">
        <AcademicEmailForm me={me} />
      </ProseSection>

      <ProseSection id="mot-de-passe" title="Mot de passe">
        <PasswordForm hasPassword={me.has_password} />
      </ProseSection>

      <ProseSection id="donnees" title="Mes données">
        <p>
          Toutes tes données (compte, contributions, points, sessions) dans un fichier JSON, lisible et
          réutilisable.
        </p>
        <p>
          <a href="/api/auth/export" download className={secondaryButtonClass}>
            <Icon name="download" size={18} /> Télécharger mes données
          </a>
        </p>
      </ProseSection>

      <ProseSection id="suppression" title="Supprimer mon compte">
        <DeleteAccountForm hasPassword={me.has_password} />
      </ProseSection>
      </div>
    </>
  );
}
