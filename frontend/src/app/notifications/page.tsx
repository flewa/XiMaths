import type { Metadata } from "next";
import Link from "@/components/Link";
import { redirect } from "next/navigation";

import { NotificationList } from "@/components/NotificationList";
import { fetchNotifications } from "@/lib/api";

export const metadata: Metadata = { title: "Notifications", robots: { index: false } };

export default async function NotificationsPage() {
  const data = await fetchNotifications();
  if (!data) redirect("/connexion?suivant=/notifications");
  return (
    <>
      <h1>Notifications</h1>
      <p className="mt-5 text-lg text-body">
        Les emails se règlent dans{" "}
        <Link href="/reglages#preferences" className="lien">
          tes réglages
        </Link>
        .
      </p>
      <NotificationList initial={data.items} now={new Date().toISOString()} />
    </>
  );
}
