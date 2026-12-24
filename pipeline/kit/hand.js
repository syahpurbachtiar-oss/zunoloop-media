// ZunoLoop tangan anatomis (R36, 25 Des 2026: "tangan sama jari aneh, bikin serealistis mungkin").
// Bentuk: MakeHuman (CC0) lewat hand_data.js. Sudut sendi & cara menggenggam: acuan seri horor "Lantai Tiga" yang disetujui Ari.
// Bingkai lokal tangan: pergelangan di origin, jari ke -y, telapak ke -z. sd=+1 tangan kiri tokoh (jempol -x), sd=-1 tangan kanan (jempol +x).
// Bentuk tangan S = {f:[[mcp,pip,dip,renggang] telunjuk..kelingking], t:[opp,abd,mcp,ip]} derajat; + = menekuk ke telapak / merapat ke jempol / membuka.
import { HAND } from './hand_data.js';
const dec = (b, T) => { const s = atob(b), u = new Uint8Array(s.length); for (let i = 0; i < s.length; i++) u[i] = s.charCodeAt(i); return new T(u.buffer); };
const RAD = Math.PI / 180, cl = (v, a, b) => v < a ? a : v > b ? b : v;
export const LEN = 8.4; // panjang tangan (satuan k). Kepala maskot lebih besar dari manusia, jadi tangan diikutkan ke muka: ±62% tinggi muka (aturan 62–82%)
export const SHAPES = {
  relax: { f: [[14, 20, 11, -3], [18, 24, 13, 0], [22, 28, 15, 2], [26, 30, 16, 5]], t: [-8, -10, 10, 12] },
  open: { f: [[-3, 6, 4, 3], [-3, 5, 3, 0], [-2, 7, 4, -3], [0, 9, 5, -8]], t: [2, 14, 2, 4] },
  flat: { f: [[5, 9, 5, 0], [6, 10, 6, 0], [8, 12, 7, 0], [10, 14, 8, 0]], t: [0, 4, 6, 8] },
  point: { f: [[0, 6, 4, 0], [66, 88, 48, 0], [70, 90, 48, 0], [72, 88, 46, 2]], t: 'fist' },
  tray: { f: [[-2, 3, 2, 3], [-1, 3, 2, 0], [0, 4, 2, -3], [2, 5, 3, -7]], t: [26, 14, 4, 4] }, // telapak rata: menumpu / menempel benda bersisi datar
  chin: { f: [[30, 52, 26, 0], [52, 74, 36, 0], [58, 78, 38, 0], [62, 78, 38, 2]], t: [-22, -2, 14, 20] },
  claw: { f: [[4, 26, 16, 5], [4, 26, 16, 1], [6, 28, 17, -4], [8, 30, 18, -9]], t: [-6, 14, 8, 16] },
};
const mix = (A, B, e) => ({ f: A.f.map((r, i) => r.map((v, j) => v + (B.f[i][j] - v) * e)), t: A.t.map((v, i) => v + (B.t[i] - v) * e) });
const aa = (x, y, z, d) => { const l = Math.hypot(x, y, z) || 1, a = d * RAD, c = Math.cos(a), s = Math.sin(a), t = 1 - c; x /= l; y /= l; z /= l; return [t * x * x + c, t * x * y - s * z, t * x * z + s * y, t * x * y + s * z, t * y * y + c, t * y * z - s * x, t * x * z - s * y, t * y * z + s * x, t * z * z + c]; };
const mm = (a, b) => { const o = new Array(9); for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) o[i * 3 + j] = a[i * 3] * b[j] + a[i * 3 + 1] * b[3 + j] + a[i * 3 + 2] * b[6 + j]; return o; };
const mv = (a, v) => [a[0] * v[0] + a[1] * v[1] + a[2] * v[2], a[3] * v[0] + a[4] * v[1] + a[5] * v[2], a[6] * v[0] + a[7] * v[1] + a[8] * v[2]];
const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], add = (a, b) => [a[0] + b[0], a[1] + b[1], a[2] + b[2]], dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], len = a => Math.hypot(...a);
const EYE = [1, 0, 0, 0, 1, 0, 0, 0, 1];
const segd = (p1, q1, p2, q2) => { const d1 = sub(q1, p1), d2 = sub(q2, p2), r = sub(p1, p2), a = dot(d1, d1), e = dot(d2, d2), f = dot(d2, r), c = dot(d1, r), b = dot(d1, d2), den = a * e - b * b; let s = den > 1e-9 ? cl((b * f - c * e) / den, 0, 1) : 0, t = (b * s + f) / e; if (t < 0) { t = 0; s = cl(-c / a, 0, 1); } else if (t > 1) { t = 1; s = cl((b - c) / a, 0, 1); } return len(sub(add(p1, d1.map(v => v * s)), add(p2, d2.map(v => v * t)))); };

export function makeHands(THREE) {
  const VAR = {}, GEO = new Map();
  function data(v) { if (VAR[v]) return VAR[v]; const d = HAND[v], q = dec(d.p, Int16Array), n = d.n, P = new Float32Array(n * 3); for (let i = 0; i < n * 3; i++) P[i] = q[i] * d.s;
    const J = d.J, E = d.E, tail = []; for (let a = 0; a < 5; a++) for (let k = 0; k < 3; k++) tail.push(k < 2 ? J[2 + a * 3 + k] : E[a]);
    // sumbu tekuk tiap ruas (rest)
    const pn = [0, 0, -1], ax = []; for (let a = 0; a < 5; a++) for (let k = 0; k < 3; k++) { const j = a * 3 + k, dr = sub(tail[j], J[j + 1]); ax.push(a ? cross(dr, pn) : cross(dr, [.75, 0, -.55])); }
    let s = 0, m = 0; const my = (J[4][1] + J[7][1] + J[10][1] + J[13][1]) / 4, z = []; for (let i = 0; i < n; i++) if (Math.abs(P[i * 3 + 1] - my) < .05 && P[i * 3] > J[4][0] && P[i * 3] < J[13][0] && P[i * 3 + 2] < 0) z.push(P[i * 3 + 2]); z.sort((a, b) => a - b);
    return VAR[v] = { P, n, I: dec(d.i, Uint16Array), WI: dec(d.wi, Uint8Array), WV: dec(d.wv, Uint8Array), C: dec(d.c, Uint8Array), K: dec(d.k, Uint8Array), J, tail, ax, r: d.r, my, pz: z[Math.floor(z.length * .25)] }; }
  function fk(D, S) { const R = [EYE], Q = [[0, 0, 0]], T = [];
    for (let a = 0; a < 5; a++) for (let k = 0; k < 3; k++) { const j = 1 + a * 3 + k, p = k ? j - 1 : 0, x = D.ax[j - 1]; let L;
      if (a) { const f = S.f[a - 1]; L = aa(...x, f[k]); if (!k) L = mm(L, aa(0, 0, -1, f[3])); }
      else L = k === 0 ? mm(aa(0, -1, 0, -S.t[0]), aa(0, 0, -1, S.t[1])) : aa(...x, S.t[k + 1]);
      R[j] = mm(R[p], L); Q[j] = add(Q[p], mv(R[p], sub(D.J[j], D.J[p]))); T[j] = add(Q[j], mv(R[j], sub(D.tail[j - 1], D.J[j]))); }
    return { R, Q, T }; }
  // lengan bawah ikut siku, bukan ikut telapak: tekukan pergelangan & putaran disebar sepanjang 8 cm di atas pergelangan (kulit tidak patah/tembus manset)
  const _e = new THREE.Euler(), _y = new THREE.Vector3(0, 1, 0);
  function wristBend(o, D, sd, q) { const n = D.n, tw = _e.setFromQuaternion(q, 'YXZ').y, inv = q.clone().invert(), qt = new THREE.Quaternion().setFromAxisAngle(_y, tw), sw = qt.clone().invert().multiply(q), NB = 24, B = [], id = new THREE.Quaternion(), m4 = new THREE.Matrix4();
    for (let b = 0; b <= NB; b++) { const y = -.05 + b / NB * .47, s = cl((y + .05) / .17, 0, 1), w = s * s * (3 - 2 * s), t = cl((y + .02) / .34, 0, 1); B.push(m4.makeRotationFromQuaternion(inv.clone().multiply(new THREE.Quaternion().setFromAxisAngle(_y, tw * (1 - .6 * t))).multiply(sw.clone().slerp(id, w))).elements.slice()); }
    for (let i = 0; i < n; i++) { const y = D.P[i * 3 + 1]; if (y <= -.05) continue; const a = cl((y + .05) / .47 * NB, 0, NB - 1e-4), j = Math.floor(a), f = a - j, E = B[j], G = B[j + 1], X = o[i * 3], Y = o[i * 3 + 1], Z = o[i * 3 + 2]; for (let c = 0; c < 3; c++) o[i * 3 + c] = (E[c] * X + E[4 + c] * Y + E[8 + c] * Z) * (1 - f) + (G[c] * X + G[4 + c] * Y + G[8 + c] * Z) * f; } }
  const key = S => [...S.f.flat(), ...S.t].map(v => Math.round(v * 2)).join();
  function geometry(v, sd, S, q) { const id = v + sd + key(S) + (q ? [q.x, q.y, q.z, q.w].map(a => a.toFixed(2)).join() : ''); let g = GEO.get(id); if (g) return g; const D = data(v), { R, Q } = fk(D, S), n = D.n, o = new Float32Array(n * 3);
    for (let i = 0; i < n; i++) { const x = D.P[i * 3], y = D.P[i * 3 + 1], z = D.P[i * 3 + 2]; let X = 0, Y = 0, Z = 0, W = 0;
      for (let q = 0; q < 4; q++) { const w = D.WV[i * 4 + q]; if (!w) continue; const j = D.WI[i * 4 + q], r = R[j], c = D.J[j], p = Q[j], a = x - c[0], b = y - c[1], d = z - c[2]; X += w * (r[0] * a + r[1] * b + r[2] * d + p[0]); Y += w * (r[3] * a + r[4] * b + r[5] * d + p[1]); Z += w * (r[6] * a + r[7] * b + r[8] * d + p[2]); W += w; }
      o[i * 3] = sd * X / W; o[i * 3 + 1] = Y / W; o[i * 3 + 2] = Z / W; }
    if (q) wristBend(o, D, sd, q);
    g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(o, 3)); let I = D.I; if (sd < 0) { I = D.I.slice(); for (let i = 0; i < I.length; i += 3) { const t = I[i]; I[i] = I[i + 1]; I[i + 1] = t; } }
    g.setIndex(new THREE.BufferAttribute(I, 1)); g.computeVertexNormals(); const c = new Float32Array(n * 3); for (let i = 0; i < n; i++) { const k = D.K[i] / 255; for (let q = 0; q < 3; q++) c[i * 3 + q] = D.C[i * 3 + q] / 180 * (1 + k * [.16, .20, .24][q]); } g.setAttribute('color', new THREE.BufferAttribute(c, 3));
    if (GEO.size > 160) { const f = GEO.keys().next().value; GEO.get(f).dispose(); GEO.delete(f); } GEO.set(id, g); return g; }

  /* ---------- menutup jari sampai menyentuh benda ---------- */
  // profil benda di sekitar sumbu X: jari-jari permukaan per arah, per jalur jari (satuan = panjang tangan)
  function profile(obj, sc, lanes, sd) { const NB = 32, bin = lanes.map(() => Array.from({ length: NB }, () => [])), v = [new THREE.Vector3(), new THREE.Vector3(), new THREE.Vector3()], inv = new THREE.Matrix4(), M = new THREE.Matrix4(); obj.updateMatrixWorld(true);
    const local = new THREE.Matrix4().compose(new THREE.Vector3(), obj.quaternion, obj.scale); inv.copy(obj.matrixWorld).invert();
    const put = (x, y, z) => { x *= sd; const r = Math.hypot(y, z); if (r > .55) return; const b = Math.floor((Math.atan2(y, z) / (2 * Math.PI) + 1) * NB) % NB; lanes.forEach((l, i) => { if (Math.abs(x - l) < .062) bin[i][b].push(r); }); };
    obj.traverse(o => { if (!o.isMesh || !o.geometry.attributes.position) return; let p = o; while (p && p !== obj.parent) { if (!p.visible) return; p = p.parent; } M.multiplyMatrices(local, inv).multiply(o.matrixWorld); const A = o.geometry.attributes.position, I = o.geometry.index, n = I ? I.count : A.count;
      for (let i = 0; i < n; i += 3) { for (let q = 0; q < 3; q++) v[q].fromBufferAttribute(A, I ? I.getX(i + q) : i + q).applyMatrix4(M).multiplyScalar(1 / sc); const mn = Math.min(v[0].x, v[1].x, v[2].x), mx = Math.max(v[0].x, v[1].x, v[2].x); if (mn > .45 || mx < -.45) continue;
        const m = Math.min(60, Math.max(1, Math.ceil(Math.max(v[0].distanceTo(v[1]), v[1].distanceTo(v[2]), v[2].distanceTo(v[0])) / .03))); for (let a = 0; a <= m; a++) for (let b = 0; b <= m - a; b++) { const c = m - a - b; put((v[0].x * a + v[1].x * b + v[2].x * c) / m, (v[0].y * a + v[1].y * b + v[2].y * c) / m, (v[0].z * a + v[1].z * b + v[2].z * c) / m); } } });
    // permukaan gagang = lapisan pertama sebelum celah >4 cm·(1/18) — badan jerigen yang menggantung jauh dari gagang tidak ikut
    const pr = bin.map(l => l.map(a => { if (!a.length) return 0; a.sort((x, y) => x - y); let r = a[0]; for (const x of a) { if (x - r > .05) break; r = x; } return r; }));
    return pr.map(l => l.map((r, i) => r || Math.max(l[(i + 1) % NB], l[(i + NB - 1) % NB]))); }
  const at = (l, y, z) => { const n = l.length, a = (Math.atan2(y, z) / (2 * Math.PI) + 1) * n - .5, i = Math.floor(a), f = a - i; return l[((i % n) + n) % n] * (1 - f) + l[(((i + 1) % n) + n) % n] * f; };
  function close(v, sd, obj, sc) { const D = data(v), lanes = [4, 7, 10, 13].map(j => D.J[j][0]), S = { f: [[0, 6, 4, -2], [0, 6, 4, 0], [0, 6, 4, 2], [0, 6, 4, 4]], t: [20, 0, 10, 10] };
    let pr = null, c = [0, D.my, D.pz]; if (obj) { pr = profile(obj, sc, lanes, sd); let s = 0; pr.forEach(l => l.forEach((r, i) => { const a = (i + .5) / l.length * 2 * Math.PI; s = Math.max(s, r * Math.cos(a)); })); c = [0, D.my - .065 + Math.min(.10, s * .55), D.pz - s + .010]; }
    const dist = (p, a, rad, k) => { let d = 9; if (pr) { const y = p[1] - c[1], z = p[2] - c[2]; d = Math.hypot(y, z) - at(pr[cl(a, 0, 3)], y, z) - rad; } if (k > 0 && p[1] > D.J[4 + a * 3][1] - .02) d = Math.min(d, D.pz * .80 - p[2] - rad); return d; };
    const link = (K, j, a, rad, k) => { let m = 9; for (const t of [.25, .5, .75, 1]) m = Math.min(m, dist([0, 1, 2].map(i => K.Q[j][i] + (K.T[j][i] - K.Q[j][i]) * t), a, rad, k)); return m; };
    const MX = [84, 102, 62], RT = [2, 2.5, 1.5];
    for (let a = 0; a < 4; a++) { const f = S.f[a], stop = [0, 0, 0]; const pen = k0 => { const K = fk(D, S); let m = 9; for (let k = k0; k < 3; k++) m = Math.min(m, link(K, 4 + a * 3 + k, a, D.r[3 + a * 3 + k] * .93, k)); return m; };
      while (pen(0) < 0 && f[0] > -26) f[0] -= 2; // buka dulu bila bendanya sudah menyentuh pangkal jari
      for (let n = 0; n < 80 && !stop.every(Boolean); n++) for (let k = 0; k < 3; k++) { if (stop[k]) continue; const old = f[k]; f[k] = Math.min(MX[k], old + RT[k]); if (pen(k) < 0) { f[k] = old; for (let q = 0; q <= k; q++) stop[q] = 1; } else if (f[k] >= MX[k]) stop[k] = 1; } }
    // jempol: menyeberang di depan benda, bertumpu di atas telunjuk/jari tengah atau di permukaan benda, tidak menembus apa pun
    const K0 = fk(D, S), mid = j => K0.Q[j].map((q, i) => (q + K0.T[j][i]) / 2), r = pr ? Math.max(...pr[0], ...pr[1]) : 0, i2 = mid(5), m2 = mid(8), wide = r > .17;
    const goal = wide ? [lanes[0] - .10, c[1] + .10, c[2] - r * .55] : [i2[0] * .55 + m2[0] * .45, i2[1] + .02, Math.min(i2[2], m2[2]) - D.r[1] - D.r[4] + .015]; let best = [1e9];
    const cost = t => { S.t = t; const K = fk(D, S); let pen = 0, near = 9; for (const k of [1, 2]) { const j = 1 + k, rad = D.r[k]; const q = pr ? (() => { let m = 9; for (const u of [.3, .6, 1]) { const p = [0, 1, 2].map(i => K.Q[j][i] + (K.T[j][i] - K.Q[j][i]) * u), y = p[1] - c[1], z = p[2] - c[2]; m = Math.min(m, Math.hypot(y, z) - at(pr[0], y, z) - rad * .93); } return m; })() : 9; if (Math.abs(K.T[j][0]) < 1) { pen = Math.max(pen, -q); near = Math.min(near, Math.abs(q)); }
        for (let a = 0; a < 2; a++) for (let q2 = 0; q2 < 3; q2++) { const h = 4 + a * 3 + q2, d = segd(K.Q[j], K.T[j], K0.Q[h], K0.T[h]) - rad - D.r[h - 1]; pen = Math.max(pen, -d - .012); near = Math.min(near, Math.abs(d)); } }
      return Math.max(0, pen) * 60 + near * 4 + len(sub(K.T[3], goal)) * 5 + Math.abs(t[1]) * .001 + Math.abs(t[0]) * .001; };
    for (let o = -62; o <= 24; o += 14) for (let b = -30; b <= 40; b += 14) for (const m of [0, 25, 50]) for (const i of [0, 30, 60]) { const x = cost([o, b, m, i]); if (x < best[0]) best = [x, o, b, m, i]; }
    for (const st of [8, 4, 2]) for (let go = 1; go;) { go = 0; for (let q = 1; q < 5; q++) for (const s of [st, -st]) { const t = best.slice(1), lim = [[-68, 30], [-35, 45], [-10, 60], [-10, 78]][q - 1]; t[q - 1] = cl(t[q - 1] + s, ...lim); const x = cost(t); if (x < best[0] - 1e-5) { best = [x, ...t]; go = 1; } } }
    S.t = best.slice(1); return { S, c: [0, c[1], c[2]] }; }

  /* pegangan presisi (pena, alat suntik): batang bersandar di pangkal telunjuk, dijepit ujung jempol lawan telunjuk + jari tengah */
  function pen(v, rad) { const D = data(v), S = { f: [[34, 30, 12, 0], [42, 34, 16, 2], [58, 62, 34, 2], [66, 66, 36, 4]], t: [-30, 0, 10, 10] }, K = fk(D, S), n = a => { const l = len(a); return a.map(x => x / l); };
    const t1 = K.T[6], t2 = K.T[9], pad = [0, 1, 2].map(i => (t1[i] + t2[i]) / 2 * .8 + (K.Q[6][i] + K.Q[9][i]) / 2 * .2), web = [K.Q[4][0] - .055, K.Q[4][1] + .05, K.Q[4][2] - .02]; let d = n(sub(pad, web)); let s_ = n(cross(cross(d, sub(K.Q[1], pad)), d)); // s_ = arah dari jari ke jempol, tegak lurus batang
    const C = pad.map((x, i) => x + s_[i] * (rad + D.r[5] * 1.1)), goal = C.map((x, i) => x + s_[i] * (rad + D.r[2] * 1.05) - d[i] * .02); d = n(sub(C, web)); let best = [1e9]; const cost = t => { const k = fk(D, { f: S.f, t }), p = k.T[3].map((x, i) => x * .75 + k.Q[3][i] * .25); return len(sub(p, goal)) + Math.max(0, t[2] - 40) * .002; };
    for (let o = -66; o <= 20; o += 12) for (let b = -30; b <= 40; b += 12) for (const m of [-10, 15, 40]) for (const i of [-10, 20, 50]) { const x = cost([o, b, m, i]); if (x < best[0]) best = [x, o, b, m, i]; }
    for (const st of [6, 3, 1]) for (let go = 1; go;) { go = 0; for (let q = 1; q < 5; q++) for (const s of [st, -st]) { const t = best.slice(1), lim = [[-70, 30], [-35, 45], [-15, 60], [-20, 70]][q - 1]; t[q - 1] = cl(t[q - 1] + s, ...lim); const x = cost(t); if (x < best[0] - 1e-5) { best = [x, ...t]; go = 1; } } }
    S.t = best.slice(1); return { S, C, d, s: s_, sisa: best[0] }; }
  const PEN = {}, FIST = {}, HOLD = new WeakMap();
  const fist = v => FIST[v] || (FIST[v] = close(v, 1, null, 1).S);
  function build(v, skin, k, parent, sd) { const g = new THREE.Group(); parent.add(g); const mat = skin.clone(); mat.vertexColors = true; const o = new THREE.Mesh(geometry(v, sd, SHAPES.relax), mat); o.castShadow = o.receiveShadow = true; o.scale.setScalar(LEN * k); g.add(o); const D = data(v), sc = LEN * k;
    const set = S => { g.userData.S = S; st.S = null; }, st = { S: null, q: new THREE.Quaternion() };
    const upd = o.updateMatrixWorld; o.updateMatrixWorld = function (f) { const w = parent.quaternion; if (st.S !== g.userData.S || Math.abs(st.q.dot(w)) < .99999) { st.S = g.userData.S; st.q.copy(w); o.geometry = geometry(v, sd, st.S, w); } upd.call(o, f); }; // bentuk akhir dihitung saat pose sudah final
    g.userData = { sd, k, mesh: o, points: () => { const K = fk(D, g.userData.S); return [...K.Q.slice(1), ...K.T.slice(1)].map(p => new THREE.Vector3(p[0] * sd * sc, p[1] * sc, p[2] * sc)); }, S: SHAPES.relax, len: sc, set, shape: (a, b, e = 1) => { const get = n => typeof n === 'string' ? (n === 'fist' ? fist(v) : SHAPES[n].t === 'fist' ? { f: SHAPES[n].f, t: fist(v).t } : SHAPES[n]) : n; set(b === undefined || e >= 1 ? get(b === undefined ? a : b) : mix(get(a), get(b), e)); },
      // benda bertumpu di telapak terbuka: +Y benda menjauhi telapak, +X benda ke ujung jari
      palm(obj, along = .38) { set(SHAPES.flat); obj.position.set(0, -along * sc, D.pz * sc); obj.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(new THREE.Vector3(0, -1, 0), new THREE.Vector3(0, 0, -1), new THREE.Vector3(1, 0, 0))); },
      // tinggi permukaan telapak rata (satuan dunia) diukur dari kulit yang sudah jadi → benda datar pas menempel, jari tidak menembus
      flush() { set(SHAPES.tray); const p = geometry(v, sd, SHAPES.tray).attributes.position; let z = 0; for (let i = 0; i < p.count; i++) if (p.getY(i) < -.06) z = Math.min(z, p.getZ(i)); return -z * sc; },
      tray(obj, along = .5) { this.palm(obj, along); obj.position.z = -this.flush(); },
      // pegang seperti pena: sumbu +X benda = ujung kerja, dijepit di titik origin benda; radM = jari-jari batang (satuan dunia)
      pen(obj, rad) { const id = v + (rad / sc).toFixed(3), h = PEN[id] || (PEN[id] = pen(v, rad / sc)); set(h.S); obj.position.set(h.C[0] * sd * sc, h.C[1] * sc, h.C[2] * sc); obj.quaternion.setFromUnitVectors(new THREE.Vector3(1, 0, 0), new THREE.Vector3(h.d[0] * sd, h.d[1], h.d[2])); obj.userData.jepit = new THREE.Vector3(h.s[0] * sd, h.s[1], h.s[2]).applyQuaternion(obj.quaternion.clone().invert()).normalize(); return h.sisa; }, // jepit = arah jari→jempol (lokal benda): normal lembaran tipis
      // genggam benda: posisi benda & bentuk jari dihitung dari permukaannya (sekali per benda, disimpan)
      hold(obj) { const q = obj.quaternion, id = [v, sd, k, ...[q.x, q.y, q.z, q.w, obj.scale.x].map(a => a.toFixed(3))].join(); let m = HOLD.get(obj); if (!m) HOLD.set(obj, m = {}); if (!m[id]) m[id] = close(v, sd, obj, sc); const h = m[id]; set(h.S); return [0, h.c[1] * sc, h.c[2] * sc]; } }; return g; }
  return { build, SHAPES, fk: (v, S) => fk(data(v), S), data, close, geometry };
}
