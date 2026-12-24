import type { Metadata } from "next";
import Link from "next/link";
import { redirect } from "next/navigation";

import { ApiUnavailable, logApiError } from "@/components/ExerciseMeta";
import { NotificationList } from "@/components/NotificationList";
import { fetchNotifications } from "@/lib/api";

export const metadata: Metadata = { title: "Notifications", robots: { index: false } };

export default async function NotificationsPage() {
  let data;
  try {
    data = await fetchNotifications();
  } catch (error) {
    logApiError(error);
    return <ApiUnavailable />;
  }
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
