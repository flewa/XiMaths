"use client";

/** Dernier recours : le gabarit du site lui-même a échoué. Ce document remplace toute la page, sans
 * la feuille de styles ni les polices du site : il porte donc ses propres styles. */
export default function GlobalError({ retry }: { error: unknown; retry: () => void }) {
  return (
    <html lang="fr">
      <body
        style={{
          margin: 0,
          minHeight: "100vh",
          display: "grid",
          placeContent: "center",
          padding: "1.5rem",
          background: "#111110",
          color: "#cbc6bc",
          font: "400 1.125rem/1.6 system-ui, sans-serif",
        }}
      >
        <title>Page indisponible · XiMaths</title>
        <main role="alert" style={{ maxWidth: "34rem" }}>
          <h1 style={{ color: "#fff8ec", font: "400 2.25rem/1.2 Georgia, serif", margin: 0 }}>
            XiMaths n&apos;a pas pu s&apos;afficher
          </h1>
          <p>Le problème vient de nous, pas de toi. Réessaie dans quelques minutes.</p>
          <button
            type="button"
            onClick={() => retry()}
            style={{
              minHeight: "2.75rem",
              padding: "0 1.25rem",
              border: 0,
              borderRadius: "0.5rem",
              background: "#ece7db",
              color: "#161614",
              font: "600 1rem system-ui, sans-serif",
              cursor: "pointer",
            }}
          >
            Réessayer
          </button>
        </main>
      </body>
    </html>
  );
}
