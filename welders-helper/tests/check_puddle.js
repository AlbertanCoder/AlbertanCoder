// The puddle is a pool of liquid steel with weight (concepts/site/play/puddle.js). Hold one heat at one place on the pipe and see what it does.
//   node tests/check_puddle.js
// Right heat holds everywhere. Too hot or too slow underneath, it sags; only very hot does a small drop let go. On top, gravity pushes it into the joint, so it never drips.
// Down the side it runs ahead of you instead. A drop is a real size, and the pool can't drip more metal than the rod put in.
global.window = {}; require('../concepts/site/play/puddle.js'); const P = window.PUDDLE; let bad = 0;
const chk = (ok, t) => { bad += !ok; console.log((ok ? 'ok    ' : 'FAIL  ') + t) }, T = (k, c, a) => P.test(k, c, a, 30);
const rows = [['right heat, top', 1, 0, 1], ['right heat, side', 1, 3, 1], ['right heat, bottom', 1, 6, 1], ['hot, top', 1.7, 0, 1], ['hot, side', 1.7, 3, 1], ['a bit hot, bottom', 1.35, 6, 1], ['hot, bottom', 1.7, 6, 1], ['very hot, bottom', 2.2, 6, 1], ['hot + amps up, bottom', 1.7, 6, 1.25], ['hot, 5 o\'clock', 1.7, 5, 1], ['hot, 4 o\'clock', 1.7, 4, 1]];
const R = {}; console.log('                         pool mm   weight/skin   hangs   first drip   drips in 30 s   runs ahead');
for (const [n, k, c, a] of rows) { const r = R[n] = T(k, c, a); console.log(n.padEnd(24) + (2 * r.r).toFixed(1).padStart(7) + r.bo.toFixed(2).padStart(13) + r.sagMax.toFixed(2).padStart(9) + (r.first == null ? '-' : r.first.toFixed(1) + ' s').padStart(12) + String(r.drops).padStart(13) + r.ahead.toFixed(2).padStart(14)) }
chk(['right heat, top', 'right heat, side', 'right heat, bottom'].every(n => R[n].drops === 0 && R[n].sagMax < .05), 'right heat holds everywhere on the pipe');
chk(R['hot, top'].drops === 0 && R['hot, side'].drops === 0, 'too hot on top or down the side never drips (the weight pushes it in, or along)');
chk(R['hot, bottom'].sagMax > .4 && R['hot, bottom'].drops === 0 && R['a bit hot, bottom'].sagMax > .05 && R['a bit hot, bottom'].sagMax < R['hot, bottom'].sagMax, 'too hot underneath sags first and holds: the hotter, the more it sags (Shad 17 Dec)');
chk(R['very hot, bottom'].sagMax > .9 && R['hot + amps up, bottom'].drops >= 1 && R['hot + amps up, bottom'].drops <= 7 && R['hot + amps up, bottom'].first > 4, 'only the very hottest pool drips, and seconds apart');
chk(R['hot, 5 o\'clock'].sagMax < R['hot, bottom'].sagMax && R['hot, 4 o\'clock'].drops === 0 && R['hot, 4 o\'clock'].sagMax < .05, 'the further from the bottom, the less it sags');
chk(R['hot, side'].ahead > R['right heat, side'].ahead + .3 && R['right heat, top'].ahead === 0, 'down the side a hot puddle runs well ahead of you; on top it does not');
chk(R['hot, bottom'].dropD > 3 && R['hot, bottom'].dropD < 6, 'a drop is ' + R['hot, bottom'].dropD.toFixed(1) + ' mm across (3 to 6)');
chk(rows.every(([n]) => R[n].drops * R[n].dropV < R[n].fed), 'it never drips more metal than the rod put in');
console.log(bad ? 'FAIL (' + bad + ')' : 'PASS'); process.exit(bad ? 1 : 0);
