"use client";

import { useRouter } from "next/navigation";
import { useState } from "react";

import type { BadgeInfo, Me, ProfileOptions, Topic } from "@/lib/api";
import { apiPut } from "@/lib/client-api";
import { FIGURE_NAMES, bannerOf } from "@/lib/figures";
import { AVATAR_COLOR_NAMES, AVATAR_TINTS } from "@/lib/profile-art";

import { Avatar, chalk } from "./Avatar";
import { BadgeMedal } from "./BadgeMedal";
import { Field, FormMessage, SubmitButton, choiceClass, inputClass } from "./Form";
import { FigureCrop } from "./MathFigure";

const BIO_MAX = 200;
const FEATURED_MAX = 3;
const TOPICS_MAX = 3;

const legend = "mb-2 font-medium";
const notionSelect =
  "max-w-full rounded-champ border border-hairline bg-surface-soft px-3 py-1.5 text-ink outline-none focus:border-accent";
const choice =
  "cursor-pointer rounded-champ ring-offset-2 ring-offset-canvas has-[:checked]:ring-2 has-[:checked]:ring-ink has-[:focus-visible]:ring-2 has-[:focus-visible]:ring-accent";

/** Le profil public : avatar, bannière, présentation, vitrine de badges, chapitres favoris. */
export function ProfileForm({
  me,
  options,
  badges,
  topics,
}: {
  me: Me;
  options: ProfileOptions;
  badges: BadgeInfo[];
  topics: Topic[];
}) {
  const router = useRouter();
  const [color, setColor] = useState(me.avatar.color);
  const [symbol, setSymbol] = useState(me.avatar.custom_symbol ? me.avatar.symbol : "");
  const [banner, setBanner] = useState(me.banner);
  const [bio, setBio] = useState(me.bio);
  const [featured, setFeatured] = useState<string[]>(me.featured_badges);
  const [favorites, setFavorites] = useState<string[]>(me.favorite_topics);
  const [result, setResult] = useState<{ error?: string; success?: string }>({});
  const [pending, setPending] = useState(false);

  const owned = badges.filter((badge) => badge.awarded_at);
  const chapters = topics.filter((topic) => topic.parent === null);
  const chosenNotions = topics.filter((topic) => topic.parent !== null && favorites.includes(topic.slug));
  const favoritesFull = favorites.length >= TOPICS_MAX;
  const initial = me.username.slice(0, 1).toUpperCase();
  const preview = { color, symbol: symbol || initial, custom_symbol: Boolean(symbol) };

  function toggle(list: string[], value: string, max: number) {
    if (list.includes(value)) return list.filter((item) => item !== value);
    return list.length < max ? [...list, value] : list;
  }

  async function onSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setPending(true);
    const saved = await apiPut("/auth/profile", {
      bio,
      avatar_color: color,
      avatar_symbol: symbol,
      banner,
      featured_badges: featured,
      favorite_topics: favorites,
    });
    setPending(false);
    setResult(saved.ok ? { success: "Profil enregistré." } : { error: saved.error });
    if (saved.ok) router.refresh();
  }

  return (
    <form onSubmit={onSubmit} className="space-y-7">
      <div className="flex flex-wrap items-center gap-5">
        <Avatar avatar={preview} size={72} label="Aperçu de ton avatar" />
        <p className="text-sm text-mute">
          Ton avatar apparaît sur ton profil, dans les classements et à côté de ton pseudo.
        </p>
      </div>

      <fieldset>
        <legend className={legend}>Couleur</legend>
        <div className="flex flex-wrap gap-2">
          {options.colors.map((name) => (
            <label key={name} className={choice} title={AVATAR_COLOR_NAMES[name] ?? name}>
              <input
                type="radio"
                name="avatar_color"
                value={name}
                checked={color === name}
                onChange={() => setColor(name)}
                className="sr-only"
              />
              <span
                aria-hidden="true"
                className="grid size-9 place-items-center rounded-champ font-math text-lg leading-none"
                style={chalk(AVATAR_TINTS[name])}
              >
                {symbol || initial}
              </span>
              <span className="sr-only">{AVATAR_COLOR_NAMES[name] ?? name}</span>
            </label>
          ))}
        </div>
      </fieldset>

      <fieldset>
        <legend className={legend}>Symbole</legend>
        <div className="flex flex-wrap gap-2">
          {["", ...options.symbols].map((value) => (
            <label key={value || "initiale"} className={choice}>
              <input
                type="radio"
                name="avatar_symbol"
                value={value}
                checked={symbol === value}
                onChange={() => setSymbol(value)}
                className="sr-only"
              />
              <span className="grid size-9 place-items-center rounded-champ bg-surface-card font-titre text-lg text-ink">
                {value || initial}
              </span>
              {!value && <span className="sr-only">Ton initiale</span>}
            </label>
          ))}
        </div>
      </fieldset>

      <fieldset>
        <legend className={legend}>Bannière</legend>
        <div className="grid grid-cols-2 gap-x-3 gap-y-4 sm:grid-cols-4">
          {["", ...options.banners.filter((name) => name in FIGURE_NAMES)].map((value) => (
            <label key={value || "auto"} className="group cursor-pointer text-sm">
              <input
                type="radio"
                name="banner"
                value={value}
                checked={banner === value}
                onChange={() => setBanner(value)}
                className="sr-only"
              />
              <span
                className="relative isolate block h-16 overflow-hidden rounded-champ bg-planche ring-offset-2 ring-offset-canvas group-has-checked:ring-2 group-has-checked:ring-ink group-has-focus-visible:ring-2 group-has-focus-visible:ring-accent"
              >
                <FigureCrop name={value || bannerOf("", topics, favorites, me.username)} whole sizes="15rem" />
              </span>
              <span className="mt-1.5 block leading-tight text-mute group-has-checked:text-ink-deep">
                {value ? FIGURE_NAMES[value] : "Selon tes chapitres favoris"}
              </span>
            </label>
          ))}
        </div>
      </fieldset>

      <Field
        label="Présentation"
        htmlFor="bio"
        hint={`${bio.length} / ${BIO_MAX} caractères. Ta filière, ce que tu aimes en maths… Pas de lien, ni de nom complet.`}
      >
        <textarea
          id="bio"
          rows={3}
          maxLength={BIO_MAX}
          value={bio}
          onChange={(event) => setBio(event.target.value)}
          className={inputClass}
        />
      </Field>

      <fieldset>
        <legend className={legend}>
          Vitrine <span className="font-normal text-mute">({featured.length} sur {FEATURED_MAX})</span>
        </legend>
        {owned.length === 0 ? (
          <p className="text-sm text-mute">Tes badges apparaîtront ici dès que tu en auras obtenu un.</p>
        ) : (
          <div className="flex flex-wrap gap-3">
            {owned.map((badge) => {
              const on = featured.includes(badge.slug);
              const full = !on && featured.length >= FEATURED_MAX;
              return (
                <button
                  key={badge.slug}
                  type="button"
                  aria-pressed={on}
                  disabled={full}
                  onClick={() => setFeatured(toggle(featured, badge.slug, FEATURED_MAX))}
                  className={`flex w-24 flex-col items-center gap-1.5 rounded-bouton border p-2 text-xs ${
                    on ? "border-ink bg-selected text-ink-deep" : "border-hairline text-mute hover:text-ink"
                  } disabled:opacity-40`}
                >
                  <BadgeMedal slug={badge.slug} size={44} />
                  {badge.name}
                </button>
              );
            })}
          </div>
        )}
      </fieldset>

      <fieldset>
        <legend className={legend}>
          Chapitres favoris <span className="font-normal text-mute">({favorites.length} sur {TOPICS_MAX})</span>
        </legend>
        <div className="flex flex-wrap gap-1.5 text-sm">
          {chapters.map((chapter) => {
            const on = favorites.includes(chapter.slug);
            return (
              <button
                key={chapter.slug}
                type="button"
                aria-pressed={on}
                disabled={!on && favoritesFull}
                onClick={() => setFavorites(toggle(favorites, chapter.slug, TOPICS_MAX))}
                className={choiceClass}
              >
                {chapter.name}
              </button>
            );
          })}
        </div>
        <div className="mt-3 flex flex-wrap items-center gap-x-3 gap-y-2 text-sm">
          <label htmlFor="favorite-notion" className="text-mute">
            Ou une notion précise :
          </label>
          <select
            id="favorite-notion"
            value=""
            disabled={favoritesFull}
            onChange={(event) => event.target.value && setFavorites(toggle(favorites, event.target.value, TOPICS_MAX))}
            className={`${notionSelect} disabled:opacity-40`}
          >
            <option value="">{favoritesFull ? "Trois favoris déjà choisis" : "Choisir une notion…"}</option>
            {chapters.map((chapter) => (
              <optgroup key={chapter.slug} label={chapter.name}>
                {topics
                  .filter((topic) => topic.parent === chapter.slug)
                  .map((notion) => (
                    <option key={notion.slug} value={notion.slug} disabled={favorites.includes(notion.slug)}>
                      {notion.name}
                    </option>
                  ))}
              </optgroup>
            ))}
          </select>
        </div>
        {chosenNotions.length > 0 && (
          <ul className="mt-3 flex flex-wrap gap-1.5 text-sm">
            {chosenNotions.map((notion) => (
              <li key={notion.slug}>
                <button
                  type="button"
                  onClick={() => setFavorites(favorites.filter((slug) => slug !== notion.slug))}
                  aria-pressed="true"
                  className={`${choiceClass} gap-1.5`}
                >
                  {notion.name}
                  <span aria-hidden="true">×</span>
                  <span className="sr-only">: retirer des favoris</span>
                </button>
              </li>
            ))}
          </ul>
        )}
      </fieldset>

      <FormMessage error={result.error} success={result.success} />
      <SubmitButton pending={pending}>Enregistrer mon profil</SubmitButton>
    </form>
  );
}
