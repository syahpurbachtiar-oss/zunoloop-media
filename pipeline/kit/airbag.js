// Kantong udara pengemudi 67 L hasil simulasi kain + tekanan gas (pahat/airbag.py). Koordinat = kerangka sopir (kaki y=0, depan +z), meter*U.
// nama: 'airbag' (dengan boneka m_boneka, 0..440 ms) atau 'airbag_b' (bebas tanpa orang, 0..82 ms)
// const AB=await loadAirbag(THREE,RL,U,'kit/'); const b=AB.make(); scene.add(b.g); b.set(ms)  // 0..200 milidetik sejak penyulut menyala
export async function loadAirbag(THREE, RL, U, base, nama = 'airbag') {
  const J = await (await fetch(base + nama + '.json')).json(), B = await (await fetch(base + nama + '.bin')).arrayBuffer(), n = J.n;
  const I = new Uint16Array(B, J.i, J.ni), P = new Uint16Array(B, J.p, n * 3 * J.nf), N = new Int8Array(B, J.nr, n * 3 * J.nf), UV = new Float32Array(B, J.uv, n * 3);
  const X = J.x, Y = J.u, Z = J.n3, C = J.c, sk = J.hi.map((h, k) => (h - J.lo[k]) / 65535);
  const idx = ms => { const T = J.t; ms = Math.max(T[0], Math.min(T[T.length - 1], ms)); let i = 0; while (i < T.length - 2 && T[i + 1] <= ms) i++; return [i, (ms - T[i]) / (T[i + 1] - T[i])]; };
  const pose = ms => { const [i, w] = idx(ms); return (J.pose[i] * (1 - w) + J.pose[i + 1] * w) / 7; }; // nilai f untuk m_boneka.set
  function make(mat) {
    const G = new THREE.BufferGeometry(), p = new Float32Array(n * 3), q = new Float32Array(n * 3), uv = new Float32Array(n * 2);
    for (let i = 0; i < n; i++) { uv[2 * i] = UV[3 * i] / J.R0 * .5 + .5; uv[2 * i + 1] = UV[3 * i + 1] / J.R0 * .5 + .5; }
    G.setAttribute('position', new THREE.BufferAttribute(p, 3)); G.setAttribute('normal', new THREE.BufferAttribute(q, 3)); G.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); G.setIndex(new THREE.BufferAttribute(I, 1));
    const o = new THREE.Mesh(G, mat); o.castShadow = o.receiveShadow = true; o.frustumCulled = false; const g = new THREE.Group(); g.add(o);
    const a = { g, o, n, meta: J, ms: -1, set(ms) { if (ms === a.ms) return a; a.ms = ms; const [f, w] = idx(ms), A = f * n * 3, D = Math.min(J.nf - 1, f + 1) * n * 3;
      for (let i = 0; i < n * 3; i += 3) { const l = [0, 0, 0], m = [0, 0, 0]; for (let k = 0; k < 3; k++) { l[k] = J.lo[k] + (P[A + i + k] * (1 - w) + P[D + i + k] * w) * sk[k]; m[k] = N[A + i + k] * (1 - w) + N[D + i + k] * w; }
        for (let k = 0; k < 3; k++) { p[i + k] = (C[k] + X[k] * l[0] + Y[k] * l[1] + Z[k] * l[2]) * U; q[i + k] = X[k] * m[0] + Y[k] * m[1] + Z[k] * m[2]; } }
      G.attributes.position.needsUpdate = G.attributes.normal.needsUpdate = true; return a; } };
    return a.set(0);
  }
  return { make, pose, J };
}
