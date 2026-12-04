import type { NextConfig } from "next";

import retiredNotes from "./src/lib/retired-notes.json";

const API_URL = process.env.API_URL ?? "http://127.0.0.1:8000";

const nextConfig: NextConfig = {
  // Image Docker : un serveur Node autonome (voir Dockerfile).
  output: "standalone",
  // La transcription d'une photo de copie peut prendre près d'une minute (30 s par défaut).
  experimental: { proxyTimeout: 60_000 },
  // Le navigateur parle à l'API via /api sur la même origine que le front :
  // le cookie de session et le jeton CSRF de Django fonctionnent sans CORS.
  // En production, le proxy HTTPS (Caddyfile) envoie /api directement à l'API.
  async rewrites() {
    return [{ source: "/api/:path*", destination: `${API_URL}/api/:path*` }];
  },
  // Fiches retirées parce qu'elles doublaient une autre : leur adresse et celle de leur PDF
  // mènent à la fiche qui les remplace (voir backend/courses/sources.py, RETIRED).
  async redirects() {
    return Object.entries(retiredNotes as Record<string, string>).flatMap(([from, to]) => [
      { source: `/rappels/${from}`, destination: `/rappels/${to}`, permanent: true },
      { source: `/fiches-pdf/${from}.pdf`, destination: `/fiches-pdf/${to}.pdf`, permanent: true },
    ]);
  },
  // Le service worker se revalide à chaque visite : une nouvelle version s'installe aussitôt.
  async headers() {
    return [
      {
        source: "/sw.js",
        headers: [
          { key: "Content-Type", value: "application/javascript; charset=utf-8" },
          { key: "Cache-Control", value: "no-cache, no-store, must-revalidate" },
          { key: "Content-Security-Policy", value: "default-src 'self'; script-src 'self'" },
        ],
      },
    ];
  },
};

export default nextConfig;
