"use client";

import Link from "@/components/Link";
import { useRouter } from "next/navigation";
import { useState } from "react";

import type { AppNotification } from "@/lib/api";
import { apiPost } from "@/lib/client-api";
import { dateFormat, relativeTime } from "@/lib/labels";
import { notificationLines } from "@/lib/notifications";

import { smallSecondaryButtonClass } from "./Form";

export function NotificationList({ initial, now }: { initial: AppNotification[]; now: string }) {
  const router = useRouter();
  const [items, setItems] = useState(initial);
  const unread = items.filter((item) => !item.read).length;

  async function markAllRead() {
    const result = await apiPost("/notifications/read");
    if (result.ok) {
      setItems(items.map((item) => ({ ...item, read: true })));
      router.refresh();
    }
  }

  if (items.length === 0) {
    return (
      <p className="mt-8 text-lg text-body">
        Rien pour l&apos;instant. Tu seras prévenu ici quand une copie t&apos;est confiée ou quand la tienne est relue.
      </p>
    );
  }
  // Ce qui n'est pas lu d'abord, à part : on voit d'un coup d'œil ce qui est nouveau.
  const groups = [
    { id: "nouvelles", title: "Nouvelles", items: items.filter((item) => !item.read) },
    { id: "lues", title: unread > 0 ? "Déjà lues" : null, items: items.filter((item) => item.read) },
  ].filter((group) => group.items.length > 0);
  return (
    <>
      {groups.map((group) => (
        <section key={group.id} aria-label={group.title ?? "Notifications"} className="mt-10">
          {group.title && (
            <div className="flex flex-wrap items-center justify-between gap-3">
              <h2>{group.title}</h2>
              {group.id === "nouvelles" && (
                <button type="button" onClick={markAllRead} className={smallSecondaryButtonClass}>
                  Tout marquer comme lu
                </button>
              )}
            </div>
          )}
          <ul className="mt-3 divide-y divide-hairline border-y border-hairline">
            {notificationLines(group.items).map(({ items: [item, ...others], title, body }) => (
              <li key={item.id}>
                <Link
                  href={item.url || "#"}
                  onClick={() => {
                    if (!item.read) for (const { id } of [item, ...others]) void apiPost(`/notifications/${id}/read`);
                  }}
                  className="group grid gap-x-8 gap-y-0.5 py-4 sm:grid-cols-[minmax(0,1fr)_auto]"
                >
                  <span className={`group-hover:text-accent-text ${item.read ? "text-ink" : "font-semibold text-ink-deep"}`}>
                    {title}
                  </span>
                  <time
                    dateTime={item.created_at}
                    title={dateFormat.format(new Date(item.created_at))}
                    className="text-sm text-mute max-sm:row-start-3"
                  >
                    {relativeTime(item.created_at, now)}
                  </time>
                  {body && <span className="max-w-[62ch] whitespace-pre-line text-body">{body}</span>}
                </Link>
              </li>
            ))}
          </ul>
        </section>
      ))}
    </>
  );
}
