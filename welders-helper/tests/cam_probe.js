// for tests/lab_still.py --eval: the metered picture's luminance (1 = white) in a coarse grid and by share of the frame, after two frames at the view
// window.CAMQ already holds (so the white has settled). Usage: --eval="(()=>{ ...this file... })()" is long, so lab_still reads it by --evalfile=
(() => {
  const out = []; const one = tag => { LAB.frame(); LAB.C.metering = true; LAB.C.render(); LAB.C.metering = false;
    const { cb, CW, CH } = LAB.C.camBuf(), g = LAB.C.fin.uniforms.uWBc.value, Y = []; for (let q = 0; q < CW * CH; q++) Y.push((.2126 * cb[q * 4] * g.x + .7152 * cb[q * 4 + 1] * g.y + .0722 * cb[q * 4 + 2] * g.z));
    const s = Y.slice().sort((a, b) => a - b), Q = f => s[Math.min(s.length - 1, Math.floor(f * s.length))];
    out.push(`${tag}: white ${LAB.FX.lw().toFixed(1)} cd/m2, puddle ${LAB.FX.La.toFixed(1)} cd/m2 (${(LAB.FX.La / LAB.FX.lw()).toFixed(2)} of white); frame quantiles 50% ${Q(.5).toFixed(3)} 75% ${Q(.75).toFixed(3)} 90% ${Q(.9).toFixed(3)} 97% ${Q(.97).toFixed(2)} 99% ${Q(.99).toFixed(1)} 99.9% ${Q(.999).toFixed(0)}; over white ${(Y.filter(v => v >= 1).length / Y.length * 100).toFixed(1)}%`);
    const gx = 8, gy = 6, rows = []; for (let j = gy - 1; j >= 0; j--) { const r = []; for (let i = 0; i < gx; i++) { let m = 0, c = 0;
      for (let y = Math.floor(j * CH / gy); y < Math.floor((j + 1) * CH / gy); y++) for (let x = Math.floor(i * CW / gx); x < Math.floor((i + 1) * CW / gx); x++) { m += Y[y * CW + x]; c++ } r.push((m / c).toFixed(3).padStart(7)) } rows.push(r.join('')) }
    out.push(rows.join('\n')) };
  one('as drawn'); LAB.C.bloom.enabled = false; one('no glare'); LAB.C.bloom.enabled = true;
  return out.join('\n') })()
