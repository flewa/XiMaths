import NextLink from "next/link";

/** Le lien du site, à prendre à la place de celui de Next.js (ESLint le rappelle). Next.js demande à
 * l'avance la page de chaque lien visible, près de cent par page avec le menu. Ici chaque page est
 * composée à la demande : cette avance ne rapporte que son titre, le clic la redemande en entier, et
 * le serveur, occupé à tout préparer, fait attendre la page que l'on a vraiment ouverte. */
export default function Link(props: React.ComponentProps<typeof NextLink>) {
  return <NextLink prefetch={false} {...props} />;
}
