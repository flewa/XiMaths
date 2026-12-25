import droites from "./droites.json";

/* La surface de Clebsch de l'accueil, calculée par la carte graphique pour qu'on puisse la faire
 * tourner. Même équation, même coupe par une boule, mêmes lignes de niveau et même lumière que
 * scripts/figures.py (accueil) : à l'angle de départ, elle se superpose à l'image. */

/** L'angle de l'image, en degrés (CLEBSCH dans figures.py). */
export const DEPART = { azimut: 15, hauteur: 45 };
/** Rayon de la boule et largeur de l'image, dans l'unité de la surface. */
export const RAYON = 2.05;
export const LARGEUR = 5.1;

const VERTEX = `attribute vec2 p; void main() { gl_Position = vec4(p, 0., 1.); }`;

const FRAGMENT = `precision highp float;
uniform vec2 taille;
uniform vec3 droite, haut, vers, craie, corail;
uniform vec3 P[27], D[27];
const float R = ${RAYON}, PAS = .054, VIDE = -9.;
const vec3 AXE = vec3(.57735027);

float f(vec3 p) {
  float x = p.x, y = p.y, z = p.z;
  return 81. * (x*x*x + y*y*y + z*z*z) - 189. * (x*x*(y+z) + y*y*(x+z) + z*z*(x+y)) + 54. * x*y*z
    + 126. * (x*y + x*z + y*z) - 9. * (x*x + y*y + z*z) - 9. * (x + y + z) + 1.;
}
float derivee(float a, float b, float c) {
  return 243. * a*a - 378. * a*(b+c) - 189. * (b*b + c*c) + 54. * b*c + 126. * (b+c) - 18. * a - 9.;
}
/* La racine de k.x t3 + k.y t2 + k.z t + k.w entre deux points où elle change de signe. */
float racine(vec4 k, float a, float b) {
  float fa = ((k.x*a + k.y)*a + k.z)*a + k.w;
  for (int i = 0; i < 9; i++) {
    float m = .5 * (a + b), fm = ((k.x*m + k.y)*m + k.z)*m + k.w;
    if (fa * fm > 0.) a = m; else b = m;
  }
  float t = .5 * (a + b);
  for (int i = 0; i < 2; i++) {
    float d = (3.*k.x*t + 2.*k.y)*t + k.z;
    if (abs(d) > 1e-4) t = clamp(t - (((k.x*t + k.y)*t + k.z)*t + k.w) / d, min(a, b) - .01, max(a, b) + .01);
  }
  return t;
}
/* Le premier point de la surface vu depuis un point de l'écran : le long du rayon, l'équation est
 * un polynôme de degré 3, que quatre valeurs déterminent. */
float profondeur(vec2 q) {
  float s2 = R*R - dot(q, q);
  if (s2 <= 0.) return VIDE;
  float s = sqrt(s2);
  vec3 o = q.x * droite + q.y * haut, v = s * vers;
  float f1 = f(o + v), f2 = f(o + v/3.), f3 = f(o - v/3.), f4 = f(o - v);
  float pair = .5 * (f1 + f4), impair = .5 * (f1 - f4);
  float b = 1.125 * (pair - .5 * (f2 + f3)), a = 1.125 * (impair - 1.5 * (f2 - f3));
  vec4 k = vec4(a, b, impair - a, pair - b);
  float delta = b*b - 3.*a*k.z, bas = 1., sommet = 1.;
  if (delta > 0.) {
    float q0 = -(b + (b < 0. ? -1. : 1.) * sqrt(delta));
    float r1 = abs(a) > 1e-6 ? q0 / (3.*a) : 2., r2 = abs(q0) > 1e-6 ? k.z / q0 : 2.;
    sommet = clamp(max(r1, r2), -1., 1.);
    bas = clamp(min(r1, r2), -1., 1.);
  }
  float fs = ((k.x*sommet + k.y)*sommet + k.z)*sommet + k.w, fb = ((k.x*bas + k.y)*bas + k.z)*bas + k.w;
  if (f1 * fs < 0.) return s * racine(k, 1., sommet);
  if (fs * fb < 0.) return s * racine(k, sommet, bas);
  if (fb * f4 < 0.) return s * racine(k, bas, -1.);
  return VIDE;
}
void main() {
  float u = ${LARGEUR} / taille.x, k = taille.x / 4400.;
  vec2 q = (gl_FragCoord.xy - .5 * taille) * u;
  if (dot(q, q) > (R + .02) * (R + .02)) { gl_FragColor = vec4(0.); return; }
  float z = profondeur(q), c = 0.;
  if (z > VIDE) {
    vec3 p = q.x * droite + q.y * haut + z * vers;
    vec3 n = normalize(vec3(derivee(p.x, p.y, p.z), derivee(p.y, p.x, p.z), derivee(p.z, p.x, p.y)));
    if (dot(n, vers) < 0.) n = -n;
    float lumiere = clamp(dot(n, .62 * vers - .5 * droite + .6 * haut), 0., 1.), face = max(dot(n, vers), .004);
    float niveau = dot(p, AXE) / PAS;
    vec2 pente2 = vec2(dot(droite - vers * dot(n, droite) / face, AXE), dot(haut - vers * dot(n, haut) / face, AXE)) * u / PAS;
    float pente = length(pente2) + 1e-6, ecart = abs(niveau - floor(niveau + .5)) / pente;
    float trait = .5 * min((1. + 7.5 * pow(lumiere, 1.6)) * k, .66 / pente);
    float part = clamp(min(ecart + trait, .5) - max(ecart - trait, -.5), 0., 1.);
    c = mix(part, min(.66, 2. * trait), smoothstep(.45, .9, pente)) * (.42 + .5 * lumiere);
  }
  /* Le contour : là où la surface s'arrête, ou passe derrière elle-même. */
  float saut = .05 / k, z1 = profondeur(q + vec2(u, 0.)), z2 = profondeur(q + vec2(0., u));
  if (abs(z - z1) > saut || abs(z - z2) > saut) c = max(c, .8);
  float d = 0., largeur = 1.6 * taille.x / 2200.;
  for (int i = 0; i < 27; i++) {
    vec2 a = vec2(dot(P[i], droite), dot(P[i], haut)), v = vec2(dot(D[i], droite), dot(D[i], haut));
    float l = max(length(v), 1e-4);
    vec2 w = q - a;
    float loin = abs(w.x * v.y - w.y * v.x) / l / u;
    if (loin > largeur + .5) continue;
    vec3 m = P[i] + dot(w, v) / (l * l) * D[i];
    if (dot(m, m) < R*R && dot(m, vers) > z - .05) d = max(d, clamp(largeur - loin + .5, 0., 1.));
  }
  gl_FragColor = vec4(craie * c * (1. - d) + corail * d, 1. - (1. - c) * (1. - d));
}`;

type Vec = [number, number, number];
const cross = (a: Vec, b: Vec): Vec => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
const unit = (a: Vec): Vec => a.map((value) => value / Math.hypot(...a)) as Vec;

/** La vue : l'axe de symétrie (1, 1, 1) de la surface est vertical. */
export function repere(azimut: number, hauteur: number) {
  const axe = unit([1, 1, 1]);
  const e1 = unit([1, -1, 0]);
  const e2 = cross(axe, e1);
  const a = (azimut * Math.PI) / 180;
  const h = (hauteur * Math.PI) / 180;
  const vers = axe.map(
    (value, i) => (Math.cos(a) * e1[i] + Math.sin(a) * e2[i]) * Math.cos(h) + value * Math.sin(h),
  ) as Vec;
  const droite = unit(cross(axe, vers));
  return { droite, haut: cross(vers, droite), vers };
}

export type Couleurs = { craie: Vec; corail: Vec };

/** Prépare la surface sur `canvas`. Rend de quoi la dessiner sous un angle, ou null si la carte
 * graphique ne suit pas : l'image reste alors en place. */
export function clebsch(canvas: HTMLCanvasElement, { craie, corail }: Couleurs) {
  const gl = canvas.getContext("webgl", { antialias: false, premultipliedAlpha: true, powerPreference: "low-power" });
  if (!gl) return null;
  const precision = gl.getShaderPrecisionFormat(gl.FRAGMENT_SHADER, gl.HIGH_FLOAT);
  const program = gl.createProgram();
  if (!program || !precision?.precision) return null;
  for (const [type, source] of [
    [gl.VERTEX_SHADER, VERTEX],
    [gl.FRAGMENT_SHADER, FRAGMENT],
  ] as const) {
    const shader = gl.createShader(type);
    if (!shader) return null;
    gl.shaderSource(shader, source);
    gl.compileShader(shader);
    gl.attachShader(program, shader);
  }
  gl.linkProgram(program);
  if (!gl.getProgramParameter(program, gl.LINK_STATUS)) return null;
  gl.useProgram(program);
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  const point = gl.getAttribLocation(program, "p");
  gl.enableVertexAttribArray(point);
  gl.vertexAttribPointer(point, 2, gl.FLOAT, false, 0, 0);
  const at = (name: string) => gl.getUniformLocation(program, name);
  gl.uniform3fv(at("P"), droites.flatMap((droite) => droite.slice(0, 3)));
  gl.uniform3fv(at("D"), droites.flatMap((droite) => droite.slice(3)));
  gl.uniform3fv(at("craie"), craie);
  gl.uniform3fv(at("corail"), corail);
  const [taille, ...axes] = [at("taille"), at("droite"), at("haut"), at("vers")];
  return (azimut: number, hauteur: number) => {
    const { droite, haut, vers } = repere(azimut, hauteur);
    gl.viewport(0, 0, canvas.width, canvas.height);
    gl.uniform2f(taille, canvas.width, canvas.height);
    [droite, haut, vers].forEach((axis, index) => gl.uniform3fv(axes[index], axis));
    gl.drawArrays(gl.TRIANGLES, 0, 3);
  };
}
