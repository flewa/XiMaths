import type { Metadata, Viewport } from "next";
import { cookies, headers } from "next/headers";
import localFont from "next/font/local";
import "katex/dist/katex.min.css";

import { VerifyBanner } from "@/components/AccountControls";
import { Annonces } from "@/components/Annonces";
import { AudienceTracker } from "@/components/Audience";
import { BottomNav } from "@/components/BottomNav";
import { EnVue } from "@/components/EnVue";
import { Passage } from "@/components/Passage";
import { SiteFooter } from "@/components/SiteFooter";
import { Sidebar, type NavAccount } from "@/components/SidebarNav";
import { SiteHeader } from "@/components/SiteHeader";
import { Suivi } from "@/components/Suivi";
import { ACCORD_COOKIE, lireAccord } from "@/lib/annonces";
import { canReview, fetchArticles, fetchLevels, fetchMe, fetchTopics, isTeam, nullOnError } from "@/lib/api";
import { bannerOf } from "@/lib/figures";
import { chaptersOf } from "@/lib/seo-pages";
import { SCRIPT_MOUVEMENT, TOUJOURS } from "@/lib/mouvement";
import { preloadFormulaFonts } from "@/lib/polices";
import {
  DEFAULT_THEME,
  LANGUAGE_HEADER,
  MOUVEMENT_COOKIE,
  NONCE_HEADER,
  SITE_DESCRIPTION,
  SITE_URL,
  THEME_COOKIE,
  type Theme,
} from "@/lib/site";

import "./globals.css";

// Le texte courant, et les titres (voir src/fonts/LISEZMOI.md) ; les formules ont la police de KaTeX.
const texte = localFont({
  variable: "--font-texte",
  src: "../fonts/hanken-grotesk.woff2",
  weight: "100 900",
});
// À part, sans préchargement : seules quelques pages ont un mot en italique.
const italique = localFont({
  variable: "--font-italique",
  src: "../fonts/hanken-grotesk-italique.woff2",
  weight: "100 900",
  style: "italic",
  preload: false,
});
const titre = localFont({
  variable: "--font-titre-face",
  src: "../fonts/ximaths-titres.woff2",
  weight: "400",
});

export const metadata: Metadata = {
  metadataBase: new URL(SITE_URL),
  title: { default: "XiMaths", template: "%s · XiMaths" },
  description: SITE_DESCRIPTION,
  openGraph: { siteName: "XiMaths", locale: "fr_FR", type: "website", description: SITE_DESCRIPTION },
  twitter: { card: "summary_large_image" },
  // Installée sur l'écran d'accueil d'un iPhone, la PWA s'ouvre sans la barre de Safari.
  appleWebApp: { capable: true, title: "XiMaths", statusBarStyle: "default" },
};

/** Le thème choisi dans les réglages ; sans choix, le sombre. */
async function chosenTheme() {
  return ((await cookies()).get(THEME_COOKIE)?.value ?? DEFAULT_THEME) as Theme;
}

const BAR_COLORS = { light: "#ffffff", dark: "#111110" };

export async function generateViewport(): Promise<Viewport> {
  const theme = await chosenTheme();
  return {
    // Le contenu va jusqu'aux bords arrondis de l'écran ; la barre du bas réserve la zone du geste d'accueil.
    viewportFit: "cover",
    themeColor:
      theme === "system"
        ? [
            { media: "(prefers-color-scheme: light)", color: BAR_COLORS.light },
            { media: "(prefers-color-scheme: dark)", color: BAR_COLORS.dark },
          ]
        : BAR_COLORS[theme],
  };
}

export default async function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  const theme = await chosenTheme();
  const toujours = (await cookies()).get(MOUVEMENT_COOKIE)?.value === TOUJOURS;
  preloadFormulaFonts();
  const requested = await headers();
  const nonce = requested.get(NONCE_HEADER) ?? undefined;
  const english = requested.get(LANGUAGE_HEADER) === "en";
  const [me, levels, allTopics, articles] = await Promise.all([
    fetchMe().catch(nullOnError),
    fetchLevels().catch(() => []),
    fetchTopics().catch(() => []),
    // Le menu ne propose les articles qu'une fois le premier publié (ou en brouillon pour l'équipe).
    fetchArticles()
      .then((list) => list.length > 0)
      .catch(() => false),
  ]);
  const topics = chaptersOf(allTopics);
  const account: NavAccount | null = me && {
    username: me.username,
    avatar: me.avatar,
    points: me.points,
    level: me.contributor_level,
    pendingQuestions: me.pending_questions,
    pendingReviews: me.pending_reviews,
    unreadNotifications: me.unread_notifications,
    levelName: levels.find((level) => level.code === me.declared_level)?.name ?? null,
    bio: me.bio,
    banner: bannerOf(me.banner, allTopics, me.favorite_topics, me.username),
    badges: me.featured_badges,
    team: isTeam(me),
    reviewer: canReview(me),
    moderationPending: me.moderation_pending,
    staff: me.is_staff,
  };
  // Site déclaré dans Umami (deploy/statistiques.sh), lu au démarrage du serveur : sans lui,
  // aucune mesure d'audience.
  const audience = process.env.UMAMI_WEBSITE_ID;
  // Pixel d'OpenAI Ads, lu au démarrage lui aussi : sans lui, ni pixel ni question.
  const pixel = process.env.OPENAI_ADS_PIXEL_ID;
  const accord = lireAccord((await cookies()).get(ACCORD_COOKIE)?.value);
  return (
    <html lang={english ? "en" : "fr"} data-theme={theme} data-mouvement={toujours ? TOUJOURS : undefined}>
      {/* Sous 1024 px, la barre d'onglets du bas recouvrirait la fin de la page : on lui fait de la place. */}
      <body
        className={`${texte.variable} ${italique.variable} ${titre.variable} pb-[calc(3.75rem+env(safe-area-inset-bottom))] font-sans antialiased has-[.landing]:pb-0 lg:pb-0`}
      >
        {toujours && <script nonce={nonce} dangerouslySetInnerHTML={{ __html: SCRIPT_MOUVEMENT }} />}
        <a
          href="#contenu"
          className="sr-only z-50 rounded-bouton bg-accent px-4 py-2 font-semibold text-accent-ink focus:not-sr-only focus:fixed focus:left-4 focus:top-3"
        >
          {english ? "Skip to content" : "Aller au contenu"}
        </a>
        {/* La barre latérale, puis la page ; l'accueil du visiteur n'a pas de barre. */}
        <div className="lg:has-[>.barre]:grid lg:has-[>.barre]:grid-cols-[var(--barre)_minmax(0,1fr)]">
          <Sidebar account={account} levels={levels} topics={topics} articles={articles} />
          <div className="plateau min-w-0">
            <SiteHeader account={account} levels={levels} topics={topics} articles={articles} />
            {me && !me.email_verified && <VerifyBanner email={me.email} />}
            {/* La largeur commune : voir .feuille dans globals.css. */}
            <Passage>
              {/* La colonne de lecture garde sa largeur ; une page qui contient .page-wide (une
                  liste, un tableau de bord) prend toute la largeur. */}
              <main id="contenu" tabIndex={-1} className="relative py-8 outline-none has-[.landing]:p-0 sm:py-14">
                <div className="max-w-[48rem] has-[.page-wide]:max-w-none">{children}</div>
              </main>
              <SiteFooter levels={levels} topics={topics} articles={articles} toujours={toujours} />
            </Passage>
          </div>
        </div>
        <Suivi />
        <EnVue />
        <BottomNav username={me?.username ?? null} />
        {pixel && <Annonces pixelId={pixel} accord={accord} />}
        {audience && (
          <AudienceTracker
            websiteId={audience}
            domain={new URL(SITE_URL).hostname}
            nonce={nonce}
          />
        )}
      </body>
    </html>
  );
}
