// Gedeelde basis voor alle cartoon-verhalen: beeld, lucht, poppetjes, effecten, ondertitels. Tekenhulp, inktlijnen, lensvaagheid en kleur: lib/ (MIT, zie lib/LICENSE)
import * as THREE from "three";
import { mergeGeometries } from "three/examples/jsm/utils/BufferGeometryUtils.js";
import { EffectComposer, RenderPass, EffectPass, BloomEffect, ToneMappingEffect, ToneMappingMode, BlendFunction } from "postprocessing";
import { InkPass, NOINK, noInkFallback } from "./lib/ink";
import { LensBlur } from "./lib/lensblur";
import { GradeEffect, GRADES } from "./lib/grade";
import { Pen, bodyFront, bodySide, fxSplash, fxBurst, fxPuff, INK, Outfit, Expr } from "./lib/toon";
import { ctex, planksHD, grassHD, cloudHD, CLOUD_DAY, CLOUD_GOLD, rng } from "./lib/paint";

type V3 = [number, number, number];
const TT = (window as any).TIJDEN as { dur: number; lines: { id: string; a: number; b: number }[]; words: { w: string; a: number; b: number; l: string }[] };
const L: Record<string, { a: number; b: number }> = {}; TT.lines.forEach((l) => (L[l.id] = l));
const at = (id: string, w: string, d = 0) => { const q = TT.words.find((x) => x.l === id && x.w.toLowerCase().startsWith(w)); if (!q) throw Error("woord " + id + " " + w); return q.a + d; };
const cl = (x: number, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const sm = (x: number) => { const u = cl(x); return u * u * u * (u * (6 * u - 15) + 10); };
const ez = (x: number) => 1 - (1 - cl(x)) ** 4;
const mix = (a: number, b: number, u: number) => a + (b - a) * u;
const mx3 = (a: V3, b: V3, u: number): V3 => [mix(a[0], b[0], u), mix(a[1], b[1], u), mix(a[2], b[2], u)];
const TAU = Math.PI * 2;

// ---------- renderer ----------
const W = 1080, H = 1920;
const gl = document.createElement("canvas"); gl.width = W; gl.height = H;
const R = new THREE.WebGLRenderer({ canvas: gl, antialias: false, preserveDrawingBuffer: true, stencil: false });
R.setPixelRatio(1); R.setSize(W, H, false); R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap;
const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(40, W / H, 0.2, 1500);
const hemi = new THREE.HemisphereLight("#dcecff", "#a08a78", 1.5), sun = new THREE.DirectionalLight("#fff0d8", 3.2);
sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -0.0006; sun.shadow.normalBias = 0.08; scene.add(hemi, sun, sun.target);
const comp = new EffectComposer(R, { frameBufferType: THREE.HalfFloatType, multisampling: 4 });
const ink = new InkPass(scene, cam), lens = new LensBlur({ maxCoC: 20 }), grade = new GradeEffect(GRADES.day, 1);
comp.addPass(new RenderPass(scene, cam)); comp.addPass(ink);
const lp1 = new EffectPass(cam, lens.pre), lp2 = new EffectPass(cam, lens.main); comp.addPass(lp1); comp.addPass(lp2);
comp.addPass(new EffectPass(cam, new BloomEffect({ blendFunction: BlendFunction.ADD, intensity: 0.45, luminanceThreshold: 1, luminanceSmoothing: 0.2, mipmapBlur: true, levels: 6, radius: 0.6 }), new ToneMappingEffect({ mode: ToneMappingMode.NEUTRAL }), grade));
comp.setSize(W, H, false);

// ---------- bouwstenen ----------
const mats = new Map<string, THREE.MeshLambertMaterial>();
const M = (col: string, map?: THREE.Texture, o: any = {}) => { const k = col + (map?.uuid ?? "") + JSON.stringify(o); let m = mats.get(k); if (!m) { m = new THREE.MeshLambertMaterial({ color: col, map: map ?? null, ...o }); mats.set(k, m); } return m; };
class Bat { // voegt vormen per kleur samen
  m = new Map<THREE.Material, THREE.BufferGeometry[]>();
  add(mat: THREE.Material, g: THREE.BufferGeometry, p: V3 = [0, 0, 0], r: V3 = [0, 0, 0], s: V3 = [1, 1, 1]) {
    const n = g.index ? g.toNonIndexed() : g.clone(); n.applyMatrix4(new THREE.Matrix4().compose(new THREE.Vector3(...p), new THREE.Quaternion().setFromEuler(new THREE.Euler(...r)), new THREE.Vector3(...s)));
    for (const k of Object.keys(n.attributes)) if (!["position", "normal", "uv"].includes(k)) n.deleteAttribute(k);
    if (!this.m.has(mat)) this.m.set(mat, []); this.m.get(mat)!.push(n); return this;
  }
  box(mat: THREE.Material, p: V3, s: V3, r: V3 = [0, 0, 0], tile = 0) {
    const g = new THREE.BoxGeometry(...s);
    if (tile) { const uv = g.attributes.uv, n = g.attributes.normal; for (let i = 0; i < uv.count; i++) { const ax = Math.abs(n.getX(i)), ay = Math.abs(n.getY(i)); const w = ax > 0.5 ? s[2] : s[0], h = ay > 0.5 ? s[2] : s[1]; uv.setXY(i, uv.getX(i) * w / tile, uv.getY(i) * h / tile); } }
    return this.add(mat, g, p, r);
  }
  beam(mat: THREE.Material, a: V3, b: V3, w: number) { const A = new THREE.Vector3(...a), B = new THREE.Vector3(...b), d = B.clone().sub(A), g = new THREE.BoxGeometry(w, d.length(), w); const q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.clone().normalize()), e = new THREE.Euler().setFromQuaternion(q), c = A.add(B).multiplyScalar(0.5); return this.add(mat, g, [c.x, c.y, c.z], [e.x, e.y, e.z]); }
  done(cast = true) { const G = new THREE.Group(); for (const [mat, gs] of this.m) { const me = new THREE.Mesh(mergeGeometries(gs)!, mat); me.castShadow = cast; me.receiveShadow = true; G.add(me); } return G; }
}
const cyl = (r0: number, r1: number, h: number, n = 14) => new THREE.CylinderGeometry(r0, r1, h, n);

// eigen texturen
const waterT = ctex("eigenWater", 1024, 1024, (g, r) => { g.fillStyle = "#2f9fcb"; g.fillRect(0, 0, 1024, 1024); for (let i = 0; i < 60; i++) { g.fillStyle = i % 2 ? "rgba(23,112,170,.16)" : "rgba(110,214,232,.16)"; const x = r() * 1024, y = r() * 1024; for (const dx of [-1024, 0, 1024]) for (const dy of [-1024, 0, 1024]) { g.beginPath(); g.ellipse(x + dx, y + dy, 60 + r() * 5 + 70 * ((i * 7 % 10) / 10), 20 + 20 * ((i * 3 % 10) / 10), 0, 0, 7); g.fill(); } } g.lineCap = "round"; for (let i = 0; i < 46; i++) { const x = r() * 1024, y = r() * 1024, w = 26 + r() * 50; for (const dx of [-1024, 0, 1024]) for (const dy of [-1024, 0, 1024]) { g.strokeStyle = "rgba(214,247,252,.95)"; g.lineWidth = 5; g.beginPath(); g.moveTo(x + dx - w, y + dy); g.quadraticCurveTo(x + dx, y + dy - w * 0.45, x + dx + w, y + dy); g.stroke(); g.strokeStyle = "rgba(16,84,140,.7)"; g.lineWidth = 4; g.beginPath(); g.moveTo(x + dx - w * 0.8, y + dy + 8); g.quadraticCurveTo(x + dx, y + dy + 8 - w * 0.4, x + dx + w * 0.8, y + dy + 8); g.stroke(); } } });

// ---------- hemel ----------
const skyG = new THREE.SphereGeometry(1100, 32, 40), skyM = new THREE.MeshBasicMaterial({ side: THREE.BackSide, vertexColors: true, fog: false, depthWrite: false });
skyG.setAttribute("color", new THREE.BufferAttribute(new Float32Array(skyG.attributes.position.count * 3), 3));
const sky = new THREE.Mesh(skyG, skyM); sky.layers.set(NOINK); scene.add(sky);
const setSky = (c: string[], e: number[]) => { const p = skyG.attributes.position, a = skyG.attributes.color as THREE.BufferAttribute, cs = c.map((x) => new THREE.Color(x)), q = new THREE.Color(); for (let i = 0; i < p.count; i++) { const el = Math.asin(p.getY(i) / 1100) * 57.3; let k = 0; while (k < e.length - 2 && el > e[k + 1]) k++; q.copy(cs[k]).lerp(cs[k + 1], cl((el - e[k]) / (e[k + 1] - e[k]))); a.setXYZ(i, q.r, q.g, q.b); } a.needsUpdate = true; };
const clouds = { day: new THREE.Group(), golden: new THREE.Group() };
for (const k of ["day", "golden"] as const) { const r = rng(5); for (let i = 0; i < 16; i++) { const a = (i / 16) * TAU + r() * 0.2, m = new THREE.Mesh(new THREE.PlaneGeometry(1, 0.5), new THREE.MeshBasicMaterial({ map: cloudHD(i % 5, k === "day" ? CLOUD_DAY : CLOUD_GOLD), transparent: true, depthWrite: false, fog: false })); const s = 170 + r() * 150; m.scale.set(s, s, 1); m.position.set(700 * Math.sin(a), 95 + r() * 190, 700 * Math.cos(a)); m.lookAt(0, m.position.y, 0); m.layers.set(NOINK); clouds[k].add(m); } scene.add(clouds[k]); }

// ---------- kaarten (poppetjes en effecten) ----------
const tint = new THREE.Color(1, 1, 1);
class Card { cv = document.createElement("canvas"); t: THREE.CanvasTexture; me: THREE.Mesh; key = ""; used = false;
  constructor(public w: number, public h: number, public k: number, solid: boolean) { this.cv.width = w * k; this.cv.height = h * k; this.t = new THREE.CanvasTexture(this.cv); this.t.colorSpace = THREE.SRGBColorSpace; this.t.anisotropy = 4;
    this.me = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: this.t, transparent: !solid, alphaTest: solid ? 0.5 : 0.02, depthWrite: solid, side: THREE.DoubleSide })); this.me.layers.set(NOINK); scene.add(this.me); }
  draw(key: string, fn: (p: Pen) => void) { if (key === this.key) return; this.key = key; const g = this.cv.getContext("2d")!; g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, this.cv.width, this.cv.height); g.scale(this.k, this.k); g.translate((this.w - (this.w >= 900 ? 600 : this.w)) / 2, 0); fn(new Pen(g)); this.t.needsUpdate = true; } }
const pools = new Map<string, Card[]>();
const card = (w: number, h: number, k: number, solid: boolean, key: string) => { const id = [w, h, k, solid].join(); if (!pools.has(id)) pools.set(id, []); const P = pools.get(id)!; let c = P.find((x) => !x.used && x.key === key) ?? P.find((x) => !x.used); if (!c) { c = new Card(w, h, k, solid); P.push(c); } c.used = true; c.me.visible = true; return c; };
const blobT = ctex("schaduw", 128, 128, (g) => { const q = g.createRadialGradient(64, 64, 4, 64, 64, 62); q.addColorStop(0, "rgba(30,20,45,.62)"); q.addColorStop(0.55, "rgba(30,20,45,.4)"); q.addColorStop(1, "rgba(30,20,45,0)"); g.fillStyle = q; g.fillRect(0, 0, 128, 128); });
const blobs: THREE.Mesh[] = []; let blobN = 0;
const blob = (x: number, y: number, z: number, s: number) => { let b = blobs[blobN++]; if (!b) { b = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: blobT, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4 })); b.rotation.x = -Math.PI / 2; b.layers.set(NOINK); scene.add(b); blobs.push(b); } b.visible = true; b.position.set(x, y + 0.04, z); b.scale.set(s, s * 0.6, 1); };
const SU = 0.00235;
type Man = { o: Outfit; p: V3; e?: Expr; side?: 0 | 1 | -1; mode?: any; ph?: number; s?: number; seed?: number; tilt?: number; look?: number; wave?: number; face?: -1 | 0 | 1; big?: boolean; roll?: number; noBlob?: boolean; pose?: number };
const man = (t: number, m: Man) => { const sd = m.seed ?? 1, per = 2.1 + (sd % 5) * 0.37, bl = (t + sd * 0.71) % per < 0.13 ? 1 : 0, k = m.big ? 1.5 : 0.62, ph = m.ph ?? 0, q = (n: number) => Math.round(n * 200) / 200;
  const key = [JSON.stringify(m.o), m.e, m.side, m.mode, q(ph), bl, m.tilt && Math.round(m.tilt * 2) / 2, m.look, m.wave !== undefined && q(m.wave), m.face, sd, m.pose].join("|"), c = card(900, 1000, k, true, key), s = (m.s ?? 1) * SU;
  c.draw(key, (p) => { m.side ? bodySide(p, m.o, { phase: ph, expr: m.e, mode: m.mode ?? "stand", blink: bl, seed: sd, light: -2.1, pose: m.pose }) : bodyFront(p, m.o, { phase: ph, expr: m.e, mode: m.mode ?? "stand", blink: bl, seed: sd, tilt: m.tilt, look: m.look, wave: m.wave, facing: m.face ?? 0 }); });
  c.me.scale.set(900 * s * (m.side === -1 ? -1 : 1), 1000 * s, 1); c.me.position.set(m.p[0], m.p[1] + 475 * s, m.p[2]); c.me.rotation.set(0, Math.atan2(cam.position.x - m.p[0], cam.position.z - m.p[2]), 0); if (m.roll) c.me.rotateZ(m.roll); (c.me.material as THREE.MeshBasicMaterial).color.copy(tint); if (!m.noBlob) blob(m.p[0], m.p[1], m.p[2], 1.5 * (m.s ?? 1)); return c; };
const fx = (w: number, h: number, key: string, draw: (p: Pen) => void, p: V3, size: number, roll = 0, op = 1, vast = false) => { const c = card(w, h, 0.8, vast, key); c.draw(key, draw); c.me.scale.set(size, size * h / w, 1); c.me.position.set(...p); c.me.quaternion.copy(cam.quaternion); if (roll) c.me.rotateZ(roll); const m = c.me.material as THREE.MeshBasicMaterial; m.color.set("#ffffff"); m.opacity = op; m.fog = false; return c; };
const splash = (t: number, t0: number, p: V3, s: number, d = 0.9) => { const u = (t - t0) / d; if (u <= 0 || u >= 1) return; const q = Math.round(u * 24) / 24; fx(800, 800, "spl" + q, (P) => fxSplash(P, q), [p[0], p[1] + s * 0.36, p[2]], s, 0, 1 - Math.max(0, u - 0.8) * 5); };
const puff = (t: number, t0: number, p: V3, s: number) => { const u = (t - t0) / 0.6; if (u <= 0 || u >= 1) return; const q = Math.round(u * 16) / 16; fx(300, 300, "puf" + q, (P) => fxPuff(P, q), p, s); };
const burst = (t: number, t0: number, p: V3, s: number, d = 0.4) => { const u = (t - t0) / d; if (u <= 0 || u >= 1) return; const q = Math.round(u * 12) / 12; fx(500, 500, "bur" + q, (P) => fxBurst(P, q), p, s); };


// ---------- decor en camera ----------
const tree = (b: Bat, x: number, y: number, z: number, s: number, v: number) => { const G1 = M(["#4f9b43", "#3f8a4a", "#7aa83a", "#5aa05a"][v % 4]), G2 = M(["#6cb552", "#56a35b", "#97c04a", "#74b872"][v % 4]), T = M("#7a5236"); b.add(T, cyl(0.32 * s, 0.5 * s, 3 * s, 8), [x, y + 1.4 * s, z]); if (v % 3 === 0) { for (let i = 0; i < 3; i++) b.add(i % 2 ? G2 : G1, new THREE.ConeGeometry((2.4 - i * 0.6) * s, 3 * s, 9), [x, y + (3.6 + i * 1.7) * s, z], [0, i, 0]); } else { b.add(G1, new THREE.IcosahedronGeometry(2.2 * s, 1), [x, y + 4.4 * s, z], [v, v, 0], [1, 0.9, 1]); b.add(G2, new THREE.IcosahedronGeometry(1.6 * s, 1), [x + 1.2 * s, y + 5.7 * s, z + 0.4 * s], [v, 0, v]); b.add(G1, new THREE.IcosahedronGeometry(1.4 * s, 1), [x - 1.5 * s, y + 5.2 * s, z - 0.3 * s], [0, v, 0]); } };
const roofG = (() => { const s = new THREE.Shape(); s.moveTo(-0.6, 0); s.lineTo(0.6, 0); s.lineTo(0, 0.62); const e = new THREE.ExtrudeGeometry(s, { depth: 1, bevelEnabled: false }).translate(0, 0, -0.5); const n = (g: THREE.BufferGeometry) => (g.index ? g.toNonIndexed() : g); return mergeGeometries([n(e), n(new THREE.ShapeGeometry(s).translate(0, 0, 0.505)), n(new THREE.ShapeGeometry(s).rotateY(Math.PI).translate(0, 0, -0.505))])!; })();
const house = (b: Bat, x: number, y: number, z: number, ry: number, w: number, col: string, roof: string) => { const c = Math.cos(ry), s = Math.sin(ry), P = (a: number, h: number, d: number): V3 => [x + a * c + d * s, y + h, z - a * s + d * c]; b.add(M(col), new THREE.BoxGeometry(w, w * 0.7, w * 1.2), P(0, w * 0.35, 0), [0, ry, 0]); b.add(M(roof), roofG, P(0, w * 0.7, 0), [0, ry, 0], [w, w, w * 1.3]); b.add(M("#5a3b2a"), new THREE.BoxGeometry(w * 0.2, w * 0.4, 0.2), P(0, w * 0.2, w * 0.61), [0, ry, 0]); for (const a of [-0.3, 0.3]) { b.add(M("#fdf6e0"), new THREE.BoxGeometry(w * 0.22, w * 0.24, 0.16), P(a * w, w * 0.42, w * 0.6), [0, ry, 0]); b.add(M("#4d86b8"), new THREE.BoxGeometry(w * 0.15, w * 0.17, 0.2), P(a * w, w * 0.42, w * 0.61), [0, ry, 0]); } b.add(M("#a5563e"), new THREE.BoxGeometry(w * 0.14, w * 0.5, w * 0.14), P(w * 0.25, w * 1.15, -w * 0.3), [0, ry, 0]); };
const sunAt = (c: V3, d: V3, size: number) => { sun.target.position.set(...c); sun.position.set(c[0] + d[0] * 150, c[1] + d[1] * 150, c[2] + d[2] * 150); const s = sun.shadow.camera; s.left = s.bottom = -size; s.right = s.top = size; s.near = 1; s.far = 420; s.updateProjectionMatrix(); };
const look = (p: V3, l: V3, fov: number, roll = 0, blur = 0, focus?: V3) => { cam.position.set(...p); cam.up.set(0, 1, 0); cam.fov = fov; cam.near = 0.2; cam.updateProjectionMatrix(); cam.lookAt(...l); cam.rotateZ(roll); cam.updateMatrixWorld(); lens.cInf = blur; lp1.enabled = lp2.enabled = blur > 0.3; const f = new THREE.Vector3(...(focus ?? l)).sub(cam.position), d = new THREE.Vector3(); cam.getWorldDirection(d); lens.focus = Math.max(0.3, f.dot(d)); };
const DAY: V3 = [0.5, 0.68, 0.54];
type Shot = { id: string; a: number; xf?: number; cy?: number; f: (t: number, u: number) => void }; // t = videotijd, u = sinds begin
const place = (o: THREE.Object3D, p: V3, r: V3 = [0, 0, 0]) => { o.visible = true; o.position.set(...p); o.rotation.set(...r); };
const kick = (t: number, t0: number, a = 1) => { const f = (t - t0) * 30; return f < 0 || f > 9 ? 0 : a * (Math.floor(f) % 2 ? -1 : 1) * (1 - f / 9); };
type Env = "day" | "golden" | "tea" | "under"; let envNow = "";
const setEnv = (e: Env) => { const g = e === "golden"; clouds.day.visible = e === "day"; clouds.golden.visible = g; if (envNow === e) return; envNow = e;
  if (e === "under") { setSky(["#0f4f78", "#17699a", "#2288b8", "#3aa6cf", "#6fcbe4"], [-10, 0, 14, 30, 60]); hemi.color.set("#9fdcf0"); hemi.groundColor.set("#1d4a6a"); hemi.intensity = 1.7; sun.color.set("#c9f2ff"); sun.intensity = 2.0; scene.fog = new THREE.Fog("#2287b4", 25, 150); tint.set("#bfe6f2"); grade.set(GRADES.day); return; }
  if (g) { setSky(["#ffc47c", "#f9ae78", "#ea8f80", "#a9739a", "#5d5391"], [-2, 4, 12, 26, 60]); hemi.color.set("#c9a8d8"); hemi.groundColor.set("#6a5070"); hemi.intensity = 1.7; sun.color.set("#ff9f55"); sun.intensity = 5; scene.fog = new THREE.Fog("#f2ae86", 90, 520); tint.set("#ffd9bd"); }
  else { setSky(["#c4daf0", "#9cc4ee", "#5f9fe4", "#3f86dc", "#2a68c4"], [-2, 4, 14, 28, 60]); hemi.color.set("#d6e6ff"); hemi.groundColor.set("#9a8a88"); hemi.intensity = e === "tea" ? 1.9 : 1.55; sun.color.set("#fff0d8"); sun.intensity = e === "tea" ? 2.6 : 3.3; scene.fog = e === "tea" ? null : new THREE.Fog("#bcd6f0", 110, 560); tint.set("#ffffff"); }
  grade.set(GRADES[g ? "golden" : "day"]); };
/** alles wat via reg() is aangemeld staat uit, tenzij een shot het met place()/show() neerzet */
const regs: THREE.Object3D[] = [];
const reg = <T extends THREE.Object3D>(o: T) => { scene.add(o); regs.push(o); o.visible = false; return o; };
const show = (...o: THREE.Object3D[]) => o.forEach((x) => (x.visible = true));
const vraag = (p: V3, s: number, t: number, u: number, ch = "?") => fx(300, 300, "teken" + ch, (q) => { const c = q.g; c.font = "250px F"; c.textAlign = "center"; c.lineWidth = 26; c.lineJoin = "round"; c.strokeStyle = INK; c.strokeText(ch, 150, 235); c.fillStyle = "#ffd23e"; c.fillText(ch, 150, 235); }, p, s * Math.max(0.01, ez(u * 5)), 0.15 * Math.sin(t * 5));
const opnieuw: (() => void)[] = [];
const start = (SHOTS: Shot[], flits: number[] = [], info: any = {}) => {
  const r3 = (s: Shot, t: number) => { /* twee keer: de kaarten kijken naar de camera, en die staat pas na de eerste keer goed */ for (let n = 0; n < 2; n++) { opnieuw.forEach((f) => f()); for (const P of pools.values()) for (const c of P) { c.used = false; c.me.visible = false; } blobs.forEach((b) => (b.visible = false)); blobN = 0; regs.forEach((o) => { o.visible = false; }); s.f(t, t - s.a); } sky.position.copy(cam.position); clouds.day.position.set(cam.position.x, 0, cam.position.z); clouds.golden.position.copy(clouds.day.position); noInkFallback(scene); comp.render(1 / 30); };
  const out = document.createElement("canvas"); out.width = W; out.height = H; const O = out.getContext("2d", { willReadFrequently: true })!; const caps: { s: string; a: number; b: number }[] = [], ws = TT.words;
  for (let i = 0; i < ws.length; i++) { const w = ws[i], n = ws[i + 1]; let s = w.w, b = w.b, j = i; if (n && n.l === w.l && !/[.,?!]$/.test(w.w) && (w.w.length <= 3 || n.w.length <= 3) && (w.w + n.w).length <= 11) { s += " " + n.w; b = n.b; j = i + 1; } const nx = ws[j + 1]; caps.push({ s: s.replace(/[.,]$/, ""), a: w.a, b: nx && nx.a - b < 0.35 ? nx.a : b + 0.12 }); i = j; }
  (window as any).FRAME = (f: number) => { const t = f / 30, s = [...SHOTS].reverse().find((x) => t >= x.a - 1e-6)!, i = SHOTS.indexOf(s); r3(s, t); O.globalAlpha = 1; O.drawImage(gl, 0, 0);
    if (s.xf && t - s.a < s.xf && i) { r3(SHOTS[i - 1], t); O.globalAlpha = 1 - (t - s.a) / s.xf; O.drawImage(gl, 0, 0); O.globalAlpha = 1; }
    for (const ft of flits) { const fl = Math.round((t - ft) * 30); if (fl >= 0 && fl < 4) { O.fillStyle = `rgba(255,255,255,${[0.95, 0.7, 0.4, 0.15][fl]})`; O.fillRect(0, 0, W, H); } }
    const c = caps.find((x) => t >= x.a && t < x.b); if (c) { const k = 0.86 + 0.14 * ez(cl((t - c.a) / 0.1)); O.save(); O.translate(W / 2, s.cy ?? 1360); O.scale(k, k); O.font = "96px F"; const mw = O.measureText(c.s).width; if (mw > 900) O.font = `${(96 * 900) / mw}px F`; O.textAlign = "center"; O.lineJoin = "round"; O.strokeStyle = "#120a14"; O.lineWidth = 22; O.strokeText(c.s, 0, 0); O.fillStyle = "#ffffff"; O.fillText(c.s, 0, 0); O.restore(); }
    return out.toDataURL("image/jpeg", 0.95); };
  (window as any).INFO = { N: Math.round(TT.dur * 30), shots: SHOTS.map((s) => [s.id, s.a]), ...info };
};
export { THREE, mergeGeometries, NOINK, Pen, INK, ctex, planksHD, grassHD, rng, sun, hemi, TT, L, at, cl, sm, ez, mix, mx3, TAU, gl, R, scene, comp, ink, lp1, mats, M, Bat, cyl, waterT, skyG, sky, setSky, clouds, tint, Card, pools, card, blobT, blobs, blob, SU, man, fx, splash, puff, burst, tree, roofG, house, sunAt, look, DAY, place, kick, setEnv, reg, opnieuw, show, vraag, start };
export type { Env, Man, Shot, V3, Outfit, Expr };
