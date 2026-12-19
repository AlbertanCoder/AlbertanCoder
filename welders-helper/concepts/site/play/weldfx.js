// play/weldfx.js: draws the welding engine (play/weldphys.js) with Three.js, through the welding lens first (ROADMAP Chapter 1 job 3, Stage C).
// Nothing here is painted on: every surface glows by its own temperature (Planck's law at red, green and blue, times the emissivity of liquid or
// oxidised solid steel), the arc lights the steel round it by distance and angle, the liquid reflects the arc like a mirror, and the image is
// exposed through the lens and its glare like a camera behind a filter. The joint is the engine's own surface, column by column.
// World frame: mm. X = across the joint, Y = out of the wall (up on top of the pipe), Z = back along the joint (travel goes toward -Z), with the
// origin at the joint's centre at yRef (follows the arc).
(function () {
'use strict';
// the light model, one scale for everything (stated, tuned once against real footage):
//  - every hot surface glows by Planck's law at 610, 550 and 465 nm (the camera's red, green and blue), times its emissivity;
//  - a video camera may also see near-infrared (about 850 nm) through its red and blue filters, which turns hot steel pink on some footage;
//    uIR is how much of that each channel takes (none by default: most of the real root footage shows it orange);
//  - o.gain is the camera's exposure: one number for the whole scene. 40,000 matches the real root footage (a solid bead at 1,700 K reads
//    bright orange, the pool saturates to yellow, the arc's light whitens the groove's walls within about 5 mm);
//  - the arc is a thin plasma glowing at about 6,500 K with an emissivity of about 0.02: that puts its luminance near 10^7 to 10^8 cd/m2, a few
//    hundred times liquid steel's, as measured for welding arcs. Its bell is drawn from the engine's arc width; its light comes from its core
//    (about 1.2 mm across) as a sphere of light, and the liquid reflects it as a mirror (Fresnel from liquid iron, about 0.35 head on).
const glsl = {
  planck: `
    uniform vec3 uIR;
    vec3 planck(float T) {
      vec3 lam = vec3(.61, .55, .465);
      vec3 c = 14388. / (lam * max(T, 300.));
      vec3 vis = 1. / (lam * lam * lam * lam * lam * (exp(min(c, vec3(80.))) - 1.));
      float ir = 1. / (.4437 * (exp(min(14388. / (.85 * max(T, 300.)), 80.)) - 1.));
      return vis + uIR * ir;
    }`,
};
function planckJS(T, ir) {
  const f = l => 1 / (Math.pow(l, 5) * (Math.exp(Math.min(14388 / (l * T), 80)) - 1)), i = f(.85);
  return [f(.61) + ir[0] * i, f(.55) + ir[1] * i, f(.465) + ir[2] * i];
}
function spriteTex(soft) {
  // a Gaussian, 1/e at half the sprite's half-width, brought to zero at its edge; float data (no 8-bit steps)
  const N = 128, data = new Float32Array(N * N * 4);
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { const r = Math.hypot(x - N / 2 + .5, y - N / 2 + .5) / (N / 2), v = r >= 1 ? 0 : Math.max(0, (Math.exp(-r * r * 4) - Math.exp(-4)) / (1 - Math.exp(-4))); const q = (y * N + x) * 4; data[q] = data[q + 1] = data[q + 2] = 1; data[q + 3] = v }
  const t = new THREE.DataTexture(data, N, N, THREE.RGBAFormat, THREE.FloatType); t.magFilter = t.minFilter = THREE.LinearFilter; t.needsUpdate = true; return t;
}

// S: the engine's window, R: its rod. o: {xHalf: mm across to draw, gain (the scene's one brightness scale), Tarc, epsArc, ir (camera's near-infrared per channel)}
function create(renderer, scene, S, R, o) {
  o = Object.assign({ xHalf: 11, gain: 40000, Tarc: 6500, epsArc: .02, ir: [0, 0, 0], dropT: 2500, fume: .05, plasma: .25, liqF0: .35, liqR: .12, Tcol: 9000, arcIR: 0, emB: -6 }, o || {});
  const fx = { S, R, o, yRef: 0 };
  // ---- the steel: one vertex per column (the drawn part of the window), its top and its temperature
  const ii = []; for (let i = 0; i < S.nx; i++) if (Math.abs(S.xc[i]) <= o.xHalf) ii.push(i);
  const W = ii.length, H = S.ny, pos = new Float32Array(W * H * 3), aT = new Float32Array(W * H), aL = new Float32Array(W * H), aM = new Float32Array(W * H);
  const idx = []; for (let j = 0; j < H - 1; j++) for (let k = 0; k < W - 1; k++) { const a = j * W + k, b = a + 1, c = a + W, d = c + 1; idx.push(a, b, c, b, d, c) }   // wound to face out of the wall (+Y)
  const geo = new THREE.BufferGeometry(); geo.setIndex(idx);
  geo.setAttribute('position', new THREE.BufferAttribute(pos, 3)); geo.setAttribute('aT', new THREE.BufferAttribute(aT, 1)); geo.setAttribute('aL', new THREE.BufferAttribute(aL, 1)); geo.setAttribute('aM', new THREE.BufferAttribute(aM, 1));
  const U = { uArc: { value: new THREE.Vector3() }, uArcA: { value: new THREE.Vector3() }, uArcB: { value: new THREE.Vector3() }, uRodA: { value: new THREE.Vector3() }, uRodD: { value: new THREE.Vector3(0, 1, 0) }, uRodR: { value: 2.25 }, uPool: { value: new THREE.Vector3() }, uPoolL: { value: new THREE.Vector3() }, uPoolR: { value: 2 }, uFill: { value: new THREE.Vector3() }, uFillE: { value: new THREE.Vector3() }, uArcL: { value: new THREE.Vector3() }, uArcR: { value: 1.5 }, uGain: { value: o.gain }, uIR: { value: new THREE.Vector3().fromArray(o.ir) },
    uCam: { value: new THREE.Vector3() }, uDbg: { value: 0 }, uArcS: { value: 0 }, uPlasma: { value: o.plasma }, uLiqF0: { value: o.liqF0 }, uLiqR: { value: o.liqR }, uEmB: { value: o.emB } };
  // the arc's light at a point. The column from the tip (uArcA) to where it roots (uArcB) glows evenly; it's lit from sixteen points along and across
  // it, each a small sphere of radiance uArcL (together the area of one of radius uArcR): irradiance L pi r^2 / d^2, the mirror image widened by its size
  // (Karis). The rod and its coating's cup (a cylinder from uRodA, its rim, up along uRodD, radius uRodR) block what's behind them: the part of
  // the arc inside the cup lights only through its open end.
  const arcLight = `
      uniform vec3 uArcA; uniform vec3 uArcB; uniform vec3 uArcL; uniform float uArcR; uniform vec3 uCam; uniform vec3 uRodA; uniform vec3 uRodD; uniform float uRodR; uniform vec3 uPool; uniform vec3 uPoolL; uniform float uPoolR; uniform vec3 uFill; uniform vec3 uFillE;
      // how much of a light point C a surface point P sees past the rod: soft, with a penumbra of w (mm) at the rod's edge. If C is inside the cup,
      // the ray has to come out of its open end, so it's judged where it crosses the rim; if not, by how close it passes the rod's axis above the rim
      float rodClear(vec3 P, vec3 C) {
        const float w = .35;
        vec3 cA = C - uRodA; float ca = dot(cA, uRodD), cr = length(cA - ca * uRodD);
        vec3 pA = P - uRodA; float pa = dot(pA, uRodD);
        if (ca > 0. && cr < uRodR) {
          if (pa >= ca) return 0.;
          float t = ca / (ca - pa); vec3 X = cA + (pA - cA) * t; float xr = length(X - dot(X, uRodD) * uRodD);
          return 1. - smoothstep(uRodR - w, uRodR + w, xr);
        }
        vec3 dv = pA - cA; float dl = dot(dv, uRodD); vec3 dp = dv - dl * uRodD, cp = cA - ca * uRodD; float dd = dot(dp, dp);
        float t = dd > 1e-8 ? clamp(-dot(cp, dp) / dd, 0., 1.) : 0.; float ax = ca + dl * t;
        if (ax <= 0.) return 1.;
        float rm = length(cp + dp * t); return smoothstep(uRodR - w, uRodR + w, rm);
      }
      vec3 arcLit(vec3 P, vec3 n, float albedo, float rough, float F0) {
        vec3 v = normalize(uCam - P); float nv = max(dot(n, v), .05), r = uArcR * .25; vec3 sum = vec3(0.);
        vec3 ax = normalize(uArcB - uArcA), e1 = normalize(cross(abs(ax.x) < .9 ? vec3(1., 0., 0.) : vec3(0., 1., 0.), ax)), e2 = cross(ax, e1);
        for (int i = 0; i < 16; i++) {
          float f = (float(i) + .5) / 16., ph = float(i) * 2.39996;      // spread through the column's width (a golden-angle spiral), for soft shadows
          vec3 C = mix(uArcA, uArcB, f) + (e1 * cos(ph) + e2 * sin(ph)) * uArcR * .8 * sqrt(f);
          float vis = rodClear(P, C); if (vis <= 0.) continue;
          vec3 l = C - P; float d2 = max(dot(l, l), r * r); float d = sqrt(d2); l /= max(length(l), 1e-4);
          float nl = max(dot(n, l), 0.); vec3 E = uArcL * 3.14159 * r * r / d2;
          vec3 h = normalize(l + v); float nh = max(dot(n, h), 0.), F = F0 + (1. - F0) * pow(1. - max(dot(v, h), 0.), 5.);
          float al = min(1., rough * rough + r / (2. * d)), a2 = al * al, dd = nh * nh * (a2 - 1.) + 1., D = a2 / (3.14159 * dd * dd);
          float Vs = .5 / (nl * sqrt(nv * nv * (1. - a2) + a2) + nv * sqrt(nl * nl * (1. - a2) + a2) + 1e-5);   // Smith's shadowing of the micro-facets
          sum += vis * E * nl * (albedo / 3.14159 + F * D * Vs);
        }
        // the fume round the arc scatters a little of its light back onto everything near (stated: a soft source of irradiance uFillE at
        // uFill, about 5 mm across, fading out past about 20 mm)
        vec3 lf = uFill - P; float df2 = dot(lf, lf) + 25.; sum += uFillE * 25. / df2 * exp(-df2 / 400.) * (.5 + .5 * dot(n, normalize(lf))) * albedo / 3.14159;
        // and shiny metal mirrors that lit fume: the liquid most (that's what makes a pool read as a liquid with an edge, where the rough solid
        // round it doesn't), taken as a sphere light 5 mm across with the same GGX and widening as the arc
        { vec3 l = normalize(lf); float nl = max(dot(n, l), 0.); vec3 h = normalize(l + v); float nh = max(dot(n, h), 0.), F = F0 + (1. - F0) * pow(1. - max(dot(v, h), 0.), 5.);
          float al = min(1., rough * rough + 5. / (2. * sqrt(df2))), a2 = al * al, dd = nh * nh * (a2 - 1.) + 1., D = a2 / (3.14159 * dd * dd);
          float Vs = .5 / (nl * sqrt(nv * nv * (1. - a2) + a2) + nv * sqrt(nl * nl * (1. - a2) + a2) + 1e-5);
          sum += uFillE * 25. / df2 * exp(-df2 / 400.) * nl * F * D * Vs; }
        // the pool's own glow lights what faces it (the rod above it most): a glowing disc of radiance uPoolL, radius uPoolR, at uPool
        vec3 lp = uPool - P; float dp2 = max(dot(lp, lp), uPoolR * uPoolR); lp = normalize(lp);
        sum += uPoolL * 3.14159 * uPoolR * uPoolR / dp2 * max(dot(n, lp), 0.) * max(dot(vec3(0., 1., 0.), -lp), 0.) * albedo / 3.14159;
        return sum;
      }`;
  const steel = new THREE.ShaderMaterial({ uniforms: U, vertexShader: `
      attribute float aT; attribute float aL; attribute float aM; varying float vT; varying float vL; varying float vM; varying vec3 vP; varying vec3 vN;
      void main() { vT = aT; vL = aL; vM = aM; vP = position; vN = normal; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }`,
    fragmentShader: glsl.planck + arcLight + `
      uniform float uGain; uniform float uDbg; uniform vec3 uArc; uniform float uArcS; uniform float uPlasma; uniform float uLiqF0; uniform float uLiqR; uniform float uEmB; varying float vT; varying float vL; varying float vM; varying vec3 vP; varying vec3 vN;
      void main() {
        vec3 n = normalize(vN); float liq = clamp(vL, 0., 1.);
        // its own glow: liquid steel's emissivity about 0.35, oxidised solid about 0.8; the oxide film and slag build up over about 300 K as it freezes and cools,
        // so the glow falls off steadily from the pool rather than leaving a bright ring at its edge
        float em = mix(.8, .35, smoothstep(uEmB, 1., vL));
        vec3 col = uDbg > 3.5 || uDbg < 2.5 ? em * planck(vT) * uGain : vec3(0.);
        // lit by the arc: the bevel is machined and lightly oxidised (albedo .1, rough), once hot it's darker oxide. The liquid is a mirror (Fresnel .35, a
        // little rough from its ripples, and its thin slag film scatters a little): so the groove's walls go white round the arc while the pool
        // in the middle shows its own glow, as on real footage
        float alb = mix(mix(.1, .06, vM), .03, liq), rough = mix(mix(.7, .75, vM), uLiqR, liq), F0 = mix(mix(.08, .06, vM), uLiqF0, liq);
        if (uDbg < 3.5) col += arcLit(vP, n, alb, rough, F0);
        // the arc's plasma where it meets the work spreads over the surface as a thin glowing layer (about a quarter of the column's radiance),
        // falling off like its luminous core (Gaussian, about 0.9 mm at 90 A, 0.47 of the heat's sigma uArcS), so the rod hides its
        // middle and leaves a crescent round its end (stated)
        { vec3 dr = vP - uArcB; float sg = .47 * uArcS, q2 = dot(dr, dr) / (2. * sg * sg); if (uArcS > 0. && uDbg < 3.5) col += uPlasma * uArcL * exp(-q2); }
        if (uDbg > .5 && uDbg < 2.5) { vec3 l = mix(uArcA, uArcB, .5) - vP; float d = length(l); col = uDbg < 1.5 ? n * .5 + .5 : vec3(max(dot(n, l / d), 0.), d / 20., 0.); }   // checks: 1 normals, 2 light angle and distance, 3 the arc's light only, 4 the metal's own glow only
        gl_FragColor = vec4(col, 1.);
      }` });
  const mesh = new THREE.Mesh(geo, steel); mesh.frustumCulled = false; scene.add(mesh); fx.mesh = mesh;
  // ---- the rod: its coating (lit by the arc), the coating's glowing cup at the end, and the droplet hanging off the core
  const rodMat = new THREE.ShaderMaterial({ uniforms: U, vertexShader: `varying vec3 vP; varying vec3 vN; void main(){ vN = normalize(mat3(modelMatrix) * normal); vec4 w = modelMatrix * vec4(position, 1.); vP = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }`,
    fragmentShader: glsl.planck + arcLight + `uniform float uGain; varying vec3 vP; varying vec3 vN;
      float hs(vec3 p){ return fract(sin(dot(p, vec3(12.9898, 78.233, 37.719))) * 43758.5453); }
      float vn(vec3 p){ vec3 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f);
        return mix(mix(mix(hs(i), hs(i + vec3(1, 0, 0)), f.x), mix(hs(i + vec3(0, 1, 0)), hs(i + vec3(1, 1, 0)), f.x), f.y),
                   mix(mix(hs(i + vec3(0, 0, 1)), hs(i + vec3(1, 0, 1)), f.x), mix(hs(i + vec3(0, 1, 1)), hs(i + vec3(1, 1, 1)), f.x), f.y), f.z); }
      void main(){
        // the coating is pressed flux, not a smooth tube: its shade varies over a fraction of a millimetre
        float alb = .3 * (.55 + .35 * vn(vP * 1.7) + .3 * vn(vP * 5.3));
        // and the last couple of millimetres are red hot from the arc in the cup: about 1250 K at the rim, falling off over 1.5 mm up the rod
        float s = max(dot(vP - uRodA, uRodD), 0.), Tc = 293. + 960. * exp(-s / 1.5);
        gl_FragColor = vec4(arcLit(vP, normalize(vN), alb, .8, .04) + .9 * planck(Tc) * uGain, 1.); }` });
  const rod = new THREE.Mesh(new THREE.CylinderGeometry(1, 1, 1, 24, 1, true), rodMat); scene.add(rod);
  const glowMat = T => new THREE.ShaderMaterial({ uniforms: { uGain: U.uGain, uIR: U.uIR, uT: { value: T } }, side: THREE.DoubleSide, vertexShader: `varying vec3 vN; varying vec3 vV; void main(){ vN = normalMatrix * normal; vec4 p = modelViewMatrix * vec4(position,1.); vV = -p.xyz; gl_Position = projectionMatrix * p; }`,
    fragmentShader: glsl.planck + `uniform float uGain; uniform float uT; varying vec3 vN; varying vec3 vV; void main(){ float m = .35 + .4 * pow(1. - abs(dot(normalize(vN), normalize(vV))), 2.); gl_FragColor = vec4(m * planck(uT) * uGain, 1.); }` });
  const cupMat = glowMat(1800), cup = new THREE.Mesh(new THREE.RingGeometry(.55, 1, 24), cupMat); scene.add(cup);
  const dropMat = glowMat(o.dropT || 2500), drop = new THREE.Mesh(new THREE.SphereGeometry(1, 20, 14), dropMat); scene.add(drop);
  // ---- the arc: its plasma column as a glowing bell round the line from the tip to where it roots, as narrow as the rod's core up in the coating's
  // cup and widening toward the work (its spread over the surface is drawn on the steel itself). A thin gas glows by how much of it you look through: brightest through its middle, fading to its rim (n.v). It's a
  // real shape in the scene, so the rod and the groove's walls hide what's behind them (that's what leaves the crescent you see past the rod).
  const NS = 32, NT = 10, bellPos = new Float32Array(NS * NT * 3), bellIdx = [];
  for (let t = 0; t < NT - 1; t++) for (let k = 0; k < NS; k++) { const a = t * NS + k, b = t * NS + (k + 1) % NS, c = a + NS, d = b + NS; bellIdx.push(a, c, b, b, c, d) }
  const bellGeo = new THREE.BufferGeometry(); bellGeo.setIndex(bellIdx); bellGeo.setAttribute('position', new THREE.BufferAttribute(bellPos, 3));
  const bellU = { uL: { value: new THREE.Vector3() } };
  const bell = new THREE.Mesh(bellGeo, new THREE.ShaderMaterial({ uniforms: bellU, blending: THREE.AdditiveBlending, depthWrite: false, depthTest: true, transparent: true, side: THREE.FrontSide,
    vertexShader: `varying vec3 vN; varying vec3 vV; void main(){ vN = normalize(normalMatrix * normal); vec4 p = modelViewMatrix * vec4(position, 1.); vV = -p.xyz; gl_Position = projectionMatrix * p; }`,
    fragmentShader: `uniform vec3 uL; varying vec3 vN; varying vec3 vV; void main(){ float c = max(dot(normalize(vN), normalize(vV)), 0.); gl_FragColor = vec4(uL * exp(-4.5 * (1. - c * c)), 1.); }` }));
  bell.frustumCulled = false; scene.add(bell);
  const arcS = [];
  // the arc's radiance at this exposure: as bright as a thin plasma at Tarc (emissivity epsArc) in the green, but its colour is not a glowing
  // body's: its light is lines from the iron, hydrogen and coating vapour, mostly in the blue to green and near ultraviolet, with little in the
  // near-infrared a camera picks up (arcIR of the camera's response there, 0 by default). Its colour is taken from a Tcol body (bluish white)
  const arcL = () => { const c = planckJS(o.Tcol, o.ir.map(v => v * o.arcIR)), g = planckJS(o.Tarc, [0, 0, 0])[1] / c[1]; return c.map(v => v * g * o.epsArc * o.gain) };
  const Larc = arcL();
  fx.parts = { rod, cup, drop, bell, U };
  fx.setIR = ir => { if (ir.join() === o.ir.join()) return; o.ir = ir; U.uIR.value.fromArray(ir); const L = arcL(); for (let i = 0; i < 3; i++) Larc[i] = L[i] };
  fx.setGain = gn => { if (gn === o.gain) return; const f = gn / o.gain; o.gain = gn; U.uGain.value = gn; for (let i = 0; i < 3; i++) Larc[i] *= f };
  const W3 = (x, y, z) => new THREE.Vector3(x, z, -(y - fx.yRef));            // engine (x across, y along, z out) to world
  fx.world = W3;
  fx.update = (cam, pose) => {
    const nz = S.nz; fx.yRef = R.tip ? R.tip[1] : fx.yRef;
    for (let j = 0; j < H; j++) { const y = S.yOfRow(j); for (let k = 0; k < W; k++) { const i = ii[k], c = j * S.nx + i, q = j * W + k, th = S.zt[c] - S.zb[c];
      const z = th > .005 ? S.zt[c] : 0; pos[q * 3] = S.xc[i]; pos[q * 3 + 1] = z; pos[q * 3 + 2] = -(y - fx.yRef);
      const Tt = th > .005 ? S.T[c * nz + nz - 1] : 293; aT[q] = Tt; aL[q] = (Tt - S.mat.M.Ts) / (S.mat.M.Tl - S.mat.M.Ts); aM[q] = th > .005 ? Math.min(1, Math.max(0, (S.Tmax[c * nz + nz - 1] - 900) / 900)) : 0 } }
    { let A = 0, sx = 0, sy = 0, sz = 0, g = [0, 0, 0];
      for (let q = 0; q < W * H; q++) if (aL[q] > .5) { const pl = planckJS(aT[q], o.ir), cell = S.wx[ii[q % W]] * S.dy; A += cell; sx += pos[q * 3] * cell; sy += pos[q * 3 + 1] * cell; sz += pos[q * 3 + 2] * cell; for (let c = 0; c < 3; c++) g[c] += .35 * pl[c] * cell }
      if (A > 0) { U.uPool.value.set(sx / A, sy / A + .2, sz / A); U.uPoolL.value.set(g[0] / A * o.gain, g[1] / A * o.gain, g[2] / A * o.gain); U.uPoolR.value = Math.sqrt(A / Math.PI) } else U.uPoolL.value.set(0, 0, 0) }
    geo.attributes.position.needsUpdate = true; geo.attributes.aT.needsUpdate = true; geo.attributes.aL.needsUpdate = true; geo.attributes.aM.needsUpdate = true; geo.computeVertexNormals();
    U.uCam.value.copy(cam.position);
    // the rod, from the holder's jaws to its tip along d
    const d = pose.d, h = pose.h, tip = R.tip || [h[0] + d[0] * R.L, h[1] + d[1] * R.L, h[2] + d[2] * R.L], cupL = R.spec.cup || 1;
    const a = W3(h[0], h[1], h[2]), b = W3(tip[0] + d[0] * cupL, tip[1] + d[1] * cupL, tip[2] + d[2] * cupL), mid = a.clone().add(b).multiplyScalar(.5), len = a.distanceTo(b);
    rod.position.copy(mid); rod.scale.set(R.spec.D / 2, len, R.spec.D / 2); rod.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), b.clone().sub(a).normalize());
    U.uRodA.value.copy(b); U.uRodD.value.copy(a).sub(b).normalize(); U.uRodR.value = R.spec.D / 2;
        cup.position.copy(b); cup.scale.setScalar(R.spec.D / 2); cup.quaternion.setFromUnitVectors(new THREE.Vector3(0, 0, 1), b.clone().sub(a).normalize());
    const tw = W3(tip[0], tip[1], tip[2]), rd = Math.max(.35, Math.cbrt(3 * (R.dropV || 0) / (4 * Math.PI))); drop.position.copy(tw).add(b.clone().sub(a).normalize().multiplyScalar(rd * .6)); drop.scale.setScalar(rd);
    // the arc
    const on = R.state === 'arc' && R.root;
    if (on) {
      const r = W3(R.root[0], R.root[1], R.root[2]), P = R.V * R.I, k = Math.sqrt(P / 2250);       // brighter with more power (stated)
      const sig = .161 * Math.pow(R.La * 1e-3, .976) * 1e3 + .223 * Math.pow(R.I, .395);           // the arc's width on the steel (the engine's, S12)
      U.uArc.value.copy(tw).lerp(r, .55); U.uArcA.value.copy(tw); U.uArcB.value.copy(r); U.uArcS.value = sig;
      // the fume's fill: the arc's light output (radiance times its glowing area, pi r^2 each way) times the share the fume scatters back, o.fume
      U.uFill.value.copy(r).add(new THREE.Vector3(0, 6, 0)); { const sc = o.fume * 4 * Math.PI * U.uArcR.value * U.uArcR.value * Math.PI / (4 * Math.PI * 100); U.uFillE.value.set(Larc[0] * k * sc * 4, Larc[1] * k * sc * 4, Larc[2] * k * sc * 4) } U.uArcL.value.set(Larc[0] * k, Larc[1] * k, Larc[2] * k);
      U.uArcR.value = .6 * Math.sqrt(R.I / 90);      // the light comes from the arc's bright core, about 1.2 mm across at 90 A (stated)
      // the bell, round the axis from the tip to the root
      const ax = r.clone().sub(tw), Lb = Math.max(ax.length(), .3); ax.normalize();
      const e1 = new THREE.Vector3(1, 0, 0).cross(ax); if (e1.lengthSq() < 1e-6) e1.set(0, 1, 0).cross(ax); e1.normalize(); const e2 = ax.clone().cross(e1);
      for (let t = 0; t < NT; t++) { const f = t / (NT - 1), rr = 3 * (fx.bellR || 1) * Math.sqrt(R.I / 90) * (R.spec.d / 5 + (.9 - R.spec.d / 5) * f);
        for (let kk = 0; kk < NS; kk++) { const ph = kk / NS * 2 * Math.PI, q = (t * NS + kk) * 3, cx = Math.cos(ph) * rr, cy = Math.sin(ph) * rr;
          bellPos[q] = tw.x + ax.x * f * Lb + e1.x * cx + e2.x * cy; bellPos[q + 1] = tw.y + ax.y * f * Lb + e1.y * cx + e2.y * cy; bellPos[q + 2] = tw.z + ax.z * f * Lb + e1.z * cx + e2.z * cy } }
      bellGeo.attributes.position.needsUpdate = true; bellGeo.computeVertexNormals(); bell.visible = true; bellU.uL.value.set(Larc[0] * k, Larc[1] * k, Larc[2] * k);
    } else { bell.visible = false; U.uArcL.value.set(0, 0, 0); U.uFillE.value.set(0, 0, 0); U.uArcS.value = 0 }
  };
  return fx;
}
// the final pass: exposure, the sensor's toe (its faintest light fades smoothly to black), a film curve (ACES), sRGB, and the black level
// (compressed video sits a little above black)
const FinalShader = { uniforms: { tDiffuse: { value: null }, uExp: { value: 1 }, uLift: { value: .055 }, uBlack: { value: .01 }, uPx: { value: new THREE.Vector2() }, uSoft: { value: 1.5 }, uGrain: { value: .025 }, uSeed: { value: 0 } }, vertexShader: `varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.); }`,
  fragmentShader: `uniform sampler2D tDiffuse; uniform float uExp; uniform float uLift; uniform float uBlack; uniform vec2 uPx; uniform float uSoft; uniform float uGrain; uniform float uSeed; varying vec2 vUv;
    float hash(vec2 p){ return fract(sin(dot(p, vec2(12.9898, 78.233)) + uSeed) * 43758.5453); }
    vec3 aces(vec3 x){ x *= .6; return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14), 0., 1.); }
    void main(){
      // the lens's softness at this range: a small Gaussian (uSoft pixels)
      vec3 c = vec3(0.); float ws = 0.;
      for (int i = -2; i <= 2; i++) for (int j = -2; j <= 2; j++) { vec2 o = vec2(float(i), float(j)); float w = exp(-dot(o, o) / 2.); c += texture2D(tDiffuse, vUv + o * uPx * uSoft * .5).rgb * w; ws += w; }
      c = c / ws * uExp; c = c * c / (c + uBlack); c = aces(c); c = pow(c, vec3(1./2.2)); c += (hash(vUv * 977.) - .5) * uGrain; gl_FragColor = vec4(uLift + (1. - uLift) * c, 1.); }   // and the sensor's grain` };
// a composer: the scene in HDR, the lens's glare (bloom), then the film curve
function composer(renderer, scene, camera, w, h, o) {
  o = Object.assign({ bloom: .04, radius: .4, threshold: 1, exposure: 1, cap: 200, soft: 1.5, grain: .025 }, o || {});
  const rt = new THREE.WebGLRenderTarget(w, h, { type: THREE.HalfFloatType }), C = new THREE.EffectComposer(renderer, rt);
  C.addPass(new THREE.RenderPass(scene, camera)); const bl = new THREE.UnrealBloomPass(new THREE.Vector2(w, h), o.bloom, o.radius, o.threshold); C.addPass(bl);
  // the glare takes the bright parts at their real brightness (capped at o.cap, 200 times white); o.bloom is the share a lens scatters: past that its faint outer levels show their edges
  // the add-on cuts each blur's Gaussian off at one sigma, which leaves hard square edges round a very bright source: carry each to four sigmas
  // its buffers are 8-bit: that clips the arc to plain white before it glares (so it glares no more than a white wall would) and cuts faint
  // glare into 1/255 steps that show as rings. Floating point keeps the arc's real brightness and a smooth falloff
  [bl.renderTargetBright, ...bl.renderTargetsHorizontal, ...bl.renderTargetsVertical].forEach(rt => { rt.texture.type = THREE.HalfFloatType });
  bl.separableBlurMaterials.forEach(m => { m.defines.KERNEL_RADIUS = 4 * m.defines.SIGMA; m.needsUpdate = true });
  // the levels are stretched back up with straight-line (bilinear) blending, which leaves straight-edged steps round a bright source: blend
  // them with a cubic B-spline instead (four taps each), so the glare falls off smoothly at every level
  { const cm = bl.compositeMaterial; cm.uniforms.uRes = { value: new THREE.Vector2(w, h) };
    cm.fragmentShader = cm.fragmentShader.replace('uniform float bloomStrength;', `uniform float bloomStrength; uniform vec2 uRes;
      vec4 bsp(sampler2D t, vec2 uv, vec2 sz) {
        vec2 x = uv * sz - .5, i = floor(x), f = x - i, f2 = f * f, f3 = f2 * f;
        vec2 w0 = (1. - f) * (1. - f) * (1. - f) / 6., w1 = (4. - 6. * f2 + 3. * f3) / 6., w2 = (1. + 3. * f + 3. * f2 - 3. * f3) / 6., w3 = f3 / 6.;
        vec2 g0 = w0 + w1, g1 = w2 + w3, h0 = (i - 1. + w1 / g0 + .5) / sz, h1 = (i + 1. + w3 / g1 + .5) / sz;
        return g0.y * (g0.x * texture2D(t, h0) + g1.x * texture2D(t, vec2(h1.x, h0.y))) + g1.y * (g0.x * texture2D(t, vec2(h0.x, h1.y)) + g1.x * texture2D(t, h1));
      }`);
    for (let k = 1; k <= 5; k++) cm.fragmentShader = cm.fragmentShader.replace('texture2D(blurTexture' + k + ', vUv)', 'bsp(blurTexture' + k + ', vUv, floor(uRes / ' + Math.pow(2, k).toFixed(1) + ' + .5))');
    cm.needsUpdate = true; }
  bl.radius = 0; bl.compositeMaterial.uniforms.bloomFactors.value = [1, .8, .6, .4, .2];
  const hp = bl.materialHighPassFilter; hp.uniforms.uCap = { value: o.cap }; hp.fragmentShader = hp.fragmentShader.replace('uniform float smoothWidth;', 'uniform float smoothWidth; uniform float uCap;')
    .replace('gl_FragColor = mix( outputColor, texel, alpha );', 'gl_FragColor = mix( outputColor, min(texel, vec4(uCap)), alpha );'); hp.needsUpdate = true;
  const fin = new THREE.ShaderPass(FinalShader); fin.uniforms.uExp.value = o.exposure; fin.uniforms.uPx.value.set(1 / w, 1 / h); fin.uniforms.uSoft.value = o.soft; fin.uniforms.uGrain.value = o.grain; C.addPass(fin); C.bloom = bl; C.fin = fin; return C;
}
window.WELDFX = { create, composer };
})();
