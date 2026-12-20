// Settings > Beta (Shad, 20 Dec): the game's puddle driven by the welding engine (play/puddle.js betaStep). Runs the pool the game's way,
// a frame at a time, and says what the game would read. Usage: node tests/check_beta_puddle.js
global.window = global; const path = require('path');
window.WELDPHYS = require(path.join(__dirname, '..', 'concepts', 'site', 'play', 'weldphys.js'));
let beta = true; window.PLAY = { beta: () => beta };
require(path.join(__dirname, '..', 'concepts', 'site', 'play', 'puddle.js'));
let bad = 0; const ok = (c, m) => { console.log((c ? 'PASS  ' : 'FAIL  ') + m); if (!c) bad++ };
function run(o, secs) { PUDDLE.reset(); PUDDLE.P.drops = 0; const t0 = Date.now(); let n = 0, sagMax = 0, aheadMax = 0, drops = 0;
  for (let t = 0; t < secs; t += 1 / 60) { if (PUDDLE.step(1 / 60, o)) drops++; sagMax = Math.max(sagMax, PUDDLE.P.sag); aheadMax = Math.max(aheadMax, PUDDLE.P.aheadT); n++ }
  const P = PUDDLE.P, b = P.beta || {}; return { ms: (Date.now() - t0) / n, r: P.r, sagMax, aheadMax, drops, b } }
const f = r => `pool r ${r.r.toFixed(2)} mm (${(r.b.wd || 0).toFixed(1)} wide, ${(r.b.len || 0).toFixed(1)} long), sag max ${r.sagMax.toFixed(2)}, ahead max ${r.aheadMax.toFixed(2)}, drops ${r.drops}, travel ${(r.b.v || 0).toFixed(1)} mm/s, arc ${r.b.state}, ${r.ms.toFixed(1)} ms a frame`;
const top = run({ k: 1, amps: 1, clock: .5 }, 6); console.log('12:30, right heat: ' + f(top));
const side = run({ k: 1, amps: 1, clock: 3 }, 6); console.log('3:00, right heat: ' + f(side));
const hot = run({ k: 2.5, amps: 1.25, clock: .5 }, 8); console.log('12:30, too hot and slow: ' + f(hot));
ok(top.b.state && top.r > 1.5 && top.r < 6, `the engine runs the pool and the game reads its size (r ${top.r.toFixed(2)} mm)`);
ok(Number.isFinite(top.sagMax) && Number.isFinite(top.aheadMax), 'sag and run-ahead are numbers');
ok(hot.drops + hot.sagMax > top.drops + top.sagMax, `too hot on top sags or drips more than the right heat (${hot.drops} drops, sag ${hot.sagMax.toFixed(2)} against ${top.drops}, ${top.sagMax.toFixed(2)})`);
beta = false; const old = run({ k: 1, amps: 1, clock: .5 }, 2); ok(!old.b.state || old.r === PUDDLE.P.r, 'switched off, the old pool runs');
console.log(bad ? `${bad} FAILED` : 'all pass'); process.exit(bad ? 1 : 0);
