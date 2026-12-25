import { douce } from "./en-vue";

// Une image en retard ne fait pas sauter le trait : il reprend d'où il en est.
const PAS_MAX = 34;
// Au plus trois millions de pixels, même sur un grand écran très dense.
const PIXELS = 3_000_000;

/** Les points d'une ligne brisée écrite par scripts/figures.py : « M1 2L3 4L5 6Z ». */
export function points(d: string): [number, number][] {
  const list = d
    .slice(1)
    .replace("Z", "")
    .split("L")
    .map((pair) => pair.split(" ").map(Number) as [number, number]);
  return d.endsWith("Z") ? [...list, list[0]] : list;
}

/** Une ligne brisée qu'on suit : `jusqua(part)` rend le bout ajouté depuis le dernier appel. */
export function suivre(line: [number, number][]) {
  const lengths = [0];
  for (let i = 1; i < line.length; i++) lengths.push(lengths[i - 1] + Math.hypot(line[i][0] - line[i - 1][0], line[i][1] - line[i - 1][1]));
  const total = lengths[lengths.length - 1];
  let next = 1;
  let tip = line[0];
  return function jusqua(part: number): [number, number][] {
    const goal = total * Math.min(1, part);
    const added = [tip];
    while (next < line.length && lengths[next] <= goal) added.push(line[next++]);
    if (next < line.length) {
      const share = (goal - lengths[next - 1]) / (lengths[next] - lengths[next - 1] || 1);
      const [[x0, y0], [x1, y1]] = [line[next - 1], line[next]];
      added.push([x0 + (x1 - x0) * share, y0 + (y1 - y0) * share]);
    }
    tip = added[added.length - 1];
    return added;
  };
}

const ms = (element: SVGElement, name: string, value: number) => parseFloat(element.style.getPropertyValue(name)) || value;

/** Trace le corail de `svg` sous les yeux du lecteur, sur un canvas posé au même endroit. Chaque
 * image n'ajoute que le bout de trait qui manque : ni le dessin ni la page ne sont repeints, ce
 * qu'un téléphone ne suivrait pas. À la fin, `fini` est appelé et le canvas s'en va. */
export function tracer(svg: SVGSVGElement, { avance = 0, fini }: { avance?: number; fini: () => void }) {
  const figure = svg.parentElement!;
  const cadre = figure.getBoundingClientRect();
  const box = svg.getBoundingClientRect();
  const scale = box.width / svg.viewBox.baseVal.width;
  const left = Math.max(cadre.left, box.left);
  const top = Math.max(cadre.top, box.top);
  const width = Math.min(cadre.right, box.right) - left;
  const height = Math.min(cadre.bottom, box.bottom) - top;
  const canvas = document.createElement("canvas");
  const context = canvas.getContext("2d");
  let frame = 0;
  const arreter = () => {
    cancelAnimationFrame(frame);
    canvas.remove();
    fini();
  };
  if (!context || width < 1 || height < 1) {
    fini();
    return () => {};
  }

  const ratio = Math.min(window.devicePixelRatio, Math.sqrt(PIXELS / (width * height)));
  canvas.width = Math.round(width * ratio);
  canvas.height = Math.round(height * ratio);
  canvas.className = "corail";
  canvas.setAttribute("aria-hidden", "true");
  Object.assign(canvas.style, {
    left: `${left - cadre.left}px`,
    top: `${top - cadre.top}px`,
    width: `${width}px`,
    height: `${height}px`,
  });
  svg.after(canvas);

  context.setTransform(scale * ratio, 0, 0, scale * ratio, (box.left - left) * ratio, (box.top - top) * ratio);
  context.lineCap = context.lineJoin = "round";
  context.strokeStyle = context.fillStyle = getComputedStyle(svg).getPropertyValue("--corail");
  const traits = [...svg.querySelectorAll("path")].map((path) => ({
    jusqua: suivre(points(path.getAttribute("d")!)),
    largeur: Number(path.getAttribute("stroke-width")),
    debut: ms(path, "--debut", 0),
    // Les droites de l'accueil se tirent à vitesse constante ; une courbe seule part et arrive en douceur.
    duree: ms(path, "--duree", 1600),
    allure: path.style.getPropertyValue("--duree") ? (part: number) => part : douce,
  }));
  const ronds = [...svg.querySelectorAll("circle")].map((circle) => ({
    x: circle.cx.baseVal.value,
    y: circle.cy.baseVal.value,
    r: circle.r.baseVal.value,
    debut: ms(circle, "--debut", 0),
    duree: 260,
  }));
  const fin = Math.max(...[...traits, ...ronds].map(({ debut, duree }) => debut + duree));
  let clock = avance;
  let last = 0;

  function step(now: number) {
    clock += last ? Math.min(now - last, PAS_MAX) : 0;
    last = now;
    for (const { jusqua, largeur, debut, duree, allure } of traits) {
      if (clock <= debut) continue;
      const [first, ...rest] = jusqua(allure(Math.min(1, (clock - debut) / duree)));
      if (!rest.length) continue;
      context!.lineWidth = largeur;
      context!.beginPath();
      context!.moveTo(...first);
      for (const point of rest) context!.lineTo(...point);
      context!.stroke();
    }
    for (const { x, y, r, debut, duree } of ronds) {
      if (clock <= debut) continue;
      const part = Math.min(1, (clock - debut) / duree);
      context!.beginPath();
      context!.arc(x, y, r * (1 - (1 - part) ** 3), 0, 2 * Math.PI);
      context!.fill();
    }
    if (clock < fin) frame = requestAnimationFrame(step);
    else arreter();
  }
  frame = requestAnimationFrame(step);
  return arreter;
}
