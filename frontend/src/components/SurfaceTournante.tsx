"use client";

import { useEffect, useRef } from "react";

import type { Couleurs } from "@/lib/clebsch";
import { sansMouvement } from "@/lib/en-vue";

// Au plus deux millions de pixels à calculer par image.
const PIXELS = 2_000_000;
// Tant que ça bouge, une image doit tenir en 16 ms : au-delà de ceci (ms), la machine peine et on
// calcule moins de pixels ; à l'arrêt, tous. Un téléphone part d'emblée d'une image plus légère.
const LENTE = 21;
const LEGERE = 0.6;

/** Couleur CSS → trois nombres entre 0 et 1. */
function couleur(css: string): Couleurs["craie"] {
  const context = document.createElement("canvas").getContext("2d", { willReadFrequently: true })!;
  context.fillStyle = css;
  context.fillRect(0, 0, 1, 1);
  return [...context.getImageData(0, 0, 1, 1).data.slice(0, 3)].map((value) => value / 255) as Couleurs["craie"];
}

/** La surface de l'accueil dans l'espace : elle s'incline vers la souris, et on la fait tourner en
 * la tirant (au doigt aussi). Posée sur l'image de la surface, qu'elle ne remplace qu'au premier
 * geste ; le calcul n'est chargé qu'à ce moment-là, et s'arrête dès qu'elle est immobile. */
export function SurfaceTournante() {
  const ref = useRef<HTMLCanvasElement>(null);

  useEffect(() => {
    const canvas = ref.current;
    const figure = canvas?.parentElement;
    const zone = canvas?.closest("section");
    if (!canvas || !figure || !zone) return;
    const incline = !sansMouvement() && window.matchMedia("(hover: hover) and (pointer: fine)").matches;
    let draw: ((azimut: number, hauteur: number) => void) | null = null;
    let loading = false;
    let gone = false;
    let depart = { azimut: 15, hauteur: 45 };
    // L'angle choisi en tirant, l'inclinaison vers la souris, et l'angle affiché, qui les rejoint.
    const pose = { a: 0, h: 0 };
    const lean = { a: 0, h: 0 };
    const now = { a: 0, h: 0 };
    let elan = 0;
    let pulled: { id: number; x: number; y: number } | null = null;
    let frame = 0;
    let last = 0;
    // Les durées des dernières images, et ce qu'elles valaient avant d'alléger le calcul.
    let durees: number[] = [];
    let essai: { duree: number; scale: number } | null = null;
    let ajuste = true;
    let scale = window.matchMedia("(pointer: coarse)").matches ? LEGERE : 1;

    function show(share: number) {
      const { clientWidth: w, clientHeight: h } = canvas!;
      const ratio = Math.min(Math.max(window.devicePixelRatio, 1.5), Math.sqrt(PIXELS / (w * h))) * share;
      const [width, height] = [Math.round(w * ratio), Math.round(h * ratio)];
      // Changer la taille d'un canvas l'efface : seulement quand il le faut.
      if (canvas!.width !== width) canvas!.width = width;
      if (canvas!.height !== height) canvas!.height = height;
      draw?.(depart.azimut + now.a, depart.hauteur + now.h);
    }

    function alleger() {
      const duree = durees.reduce((sum, value) => sum + value) / durees.length;
      durees = [];
      if (essai && duree > essai.duree * 0.9) {
        // Moins de pixels n'y change rien : c'est l'écran qui va à ce rythme (économie d'énergie).
        scale = essai.scale;
        ajuste = false;
      } else if (duree > LENTE && scale > 0.3) {
        essai = { duree, scale };
        scale *= 0.7;
      } else essai = null;
    }

    function step(time: number) {
      frame = 0;
      const dt = last ? Math.min(time - last, 100) : 16;
      if (last && ajuste) durees.push(dt);
      if (durees.length > 5) alleger();
      last = time;
      if (!pulled && Math.abs(elan) > 0.002) {
        pose.a += elan * dt;
        elan *= Math.exp(-dt / 320);
      }
      const follow = 1 - Math.exp(-dt / (pulled ? 45 : 170));
      const da = pose.a + lean.a - now.a;
      const dh = pose.h + lean.h - now.h;
      now.a += da * follow;
      now.h += dh * follow;
      const moving = Math.abs(da) + Math.abs(dh) > 0.02 || (!pulled && Math.abs(elan) > 0.002);
      show(moving ? scale : 1);
      if (moving) wake();
      else last = 0;
    }
    function wake() {
      if (draw && !frame) frame = requestAnimationFrame(step);
    }

    /** `presse` : on la tire ; sinon, elle attend que ses droites aient fini de se tracer. */
    async function start(presse = false) {
      const trace = figure!.querySelector<SVGElement>(".trace");
      if (presse) trace?.dispatchEvent(new Event("finir"));
      if (loading) return;
      loading = true;
      const { clebsch, DEPART } = await import("@/lib/clebsch");
      const etat = trace?.dataset.etat;
      if (etat && etat !== "fini") await new Promise((resolve) => trace.addEventListener("fini", resolve, { once: true }));
      if (gone) return;
      const style = getComputedStyle(figure!);
      draw = clebsch(canvas!, {
        craie: couleur(style.getPropertyValue("--craie")),
        corail: couleur(style.getPropertyValue("--corail")),
      });
      if (!draw) return;
      depart = DEPART;
      show(1);
      figure!.dataset.tourne = "";
      wake();
    }

    /** Le point de l'écran, compté depuis le centre de la surface, en rayons. */
    function around(event: PointerEvent) {
      const box = canvas!.getBoundingClientRect();
      const radius = (box.width * 2.05) / 5.1;
      return {
        x: (event.clientX - box.left - box.width / 2) / radius,
        y: (event.clientY - box.top - box.height / 2) / radius,
      };
    }
    const grabbable = (event: PointerEvent) => {
      const { x, y } = around(event);
      return Math.hypot(x, y) < 1 && !(event.target as Element).closest("a, button, h1, p");
    };

    function onMove(event: PointerEvent) {
      if (pulled?.id === event.pointerId) {
        void start(true);
        const dx = event.clientX - pulled.x;
        const dy = event.clientY - pulled.y;
        pulled = { id: pulled.id, x: event.clientX, y: event.clientY };
        pose.a -= dx * 0.4;
        pose.h = Math.max(-120, Math.min(35, pose.h + dy * 0.4));
        elan = elan * 0.6 - dx * 0.4 * 0.4 * 0.0625;
      } else if (event.pointerType === "mouse") {
        zone!.style.cursor = grabbable(event) ? "grab" : "";
        if (!incline) return;
        void start();
        const { x, y } = around(event);
        lean.a = -Math.max(-1.6, Math.min(1.2, x)) * 9;
        lean.h = Math.max(-1.2, Math.min(1.2, y)) * 6;
      }
      wake();
    }
    function onDown(event: PointerEvent) {
      if (event.button !== 0 || !grabbable(event)) return;
      pulled = { id: event.pointerId, x: event.clientX, y: event.clientY };
      elan = 0;
      zone!.setPointerCapture(event.pointerId);
      zone!.style.cursor = "grabbing";
      zone!.style.userSelect = "none";
    }
    function onUp(event: PointerEvent) {
      if (pulled?.id !== event.pointerId) return;
      pulled = null;
      if (sansMouvement()) elan = 0;
      zone!.style.cursor = "";
      zone!.style.userSelect = "";
      wake();
    }
    /** Au clavier : un cran à la fois (TourneSurface.tsx). */
    function onTurn(event: Event) {
      const { a, h } = (event as CustomEvent<{ a: number; h: number }>).detail;
      elan = 0;
      pose.a += a;
      pose.h = Math.max(-120, Math.min(35, pose.h + h));
      void start(true);
      wake();
    }
    function onLost(event: Event) {
      event.preventDefault();
      draw = null;
      delete figure!.dataset.tourne;
    }
    const onResize = () => show(1);

    zone.addEventListener("pointermove", onMove);
    zone.addEventListener("pointerdown", onDown);
    zone.addEventListener("pointerup", onUp);
    zone.addEventListener("pointercancel", onUp);
    zone.addEventListener("tourne", onTurn);
    canvas.addEventListener("webglcontextlost", onLost);
    window.addEventListener("resize", onResize);
    return () => {
      gone = true;
      cancelAnimationFrame(frame);
      zone.style.cursor = "";
      delete figure.dataset.tourne;
      zone.removeEventListener("pointermove", onMove);
      zone.removeEventListener("pointerdown", onDown);
      zone.removeEventListener("pointerup", onUp);
      zone.removeEventListener("pointercancel", onUp);
      zone.removeEventListener("tourne", onTurn);
      canvas.removeEventListener("webglcontextlost", onLost);
      window.removeEventListener("resize", onResize);
    };
  }, []);

  return <canvas ref={ref} className="surface" />;
}
