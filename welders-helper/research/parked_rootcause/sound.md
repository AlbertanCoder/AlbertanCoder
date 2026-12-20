# The arc's sound (M6): root cause (19 Dec, night)

Measured: the clip Shad got (`sound_rework_try1.mp4`), five real roots from four videos, and try 1's engine log. The measuring scripts (`more.py`, `floor.py`) are in this session's scratchpad, not the repo; the measures are described below.

## The 8 (traits)
From every real root (Weld.com's 8 inch TwvLku46I7k, two 6G roots, the far root):
1. **Dense crackle.** Medium pops (above 2 kHz, 10 dB over the 10 ms around them): 190 to 295 a second. Big ones (20 dB): 8 to 22.
2. **Crackle even in the gaps (sizzle).** The top (6 to 14 kHz) in quiet moments is tiny clicks. Its spikiness (0 means smooth hiss) is 1.1 to 2.3.
3. **Each pop has a body.** It rings 1.1 to 2 ms (300 Hz to 3 kHz).
4. **A smooth roar under it.** 600 Hz to 2 kHz between pops is steady (spikiness -0.3 to 0.2).
5. **Steady.** The gaps between pops spread 0.8 to 1.1 times their average (random but even).
6. **Follows the arc:** longer means hissier, pushed in means faster crackle, then a thud (already checked).

## The gaps (biggest named)
| trait | real | old | try 1 |
|---|---|---|---|
| sizzle | 1.1 to 2.3 | 0.6 | **0.6** |
| medium pops/s | 190 to 295 | 320, dull | 175 |
| big pops/s | 8 to 22 | 7 | 24 to 28 |
| body, ms | 1.1 to 2.0 | 0.72 | 0.72 |
| roar's spikiness | -0.3 to 0.2 | 0.05 | 2.1 to 2.9 |
| gaps' spread | 0.8 to 1.1 | 0.9 | 1.3 |

**Biggest gap: between the pops it is still hiss.** That is Shad's first complaint, and try 1 didn't touch it. It sharpened the big pops, but they sit on smooth noise. Second: the texture is upside down. Real is a smooth roar low and crackle high. Ours is ticks low and hiss high.

## Why
- Why hiss between pops? `arcvoice.js` makes the fry and each event's after-kick from smooth random noise (`gauss()`). That is hiss through any filter. Only separate clicks crackle.
- Why smooth noise? The engine sees 0.5 ms steps. Try 1's log has about 100 events a second, each under 6% of the arc's power, and no shorts. Everything finer was stated as a smooth flicker.
- Why so few, small events? The engine has no explosive transfer. A 6010's coating gas forms inside the drop and bursts it. That is the bacon: frying's crackle is steam bursting from fat, each burst its own click.
- Why did the ruler pass it? Its measures check the big pops and the colour (the spectrum, the 2.4 ms repeat). None looks between the pops or at pop sizes.
- **Category: wrong physics model** (bursts turned into smooth noise; the gas roar left out), let through by **measures measuring the wrong thing**. It isn't a synthesis limit.

## The real thing
- Arc sound follows d(V·I)/dt, and a relight is the loudest. The gas flow is audible but outside that model (Cayo and Alfaro 2009, PMC3290464).
- E6010 transfer is explosive: the smallest drops and the most spatter. Baked rods lose the gas and go stable (Xu, Liu, Bang 2004, koreascience JAKO200411922608740).
- Frying's sound is bursting steam (Kiyama et al. 2022, Physics of Fluids).
- In the reference root, Bob Moffatt says "you should see a pretty good flame going on in there". The roar from the pipe is that flame and gas jet through the keyhole, a steady rush the pipe colours. It isn't echoed clicks.
- Helmets cut nothing below about 500 Hz, then about 8 dB more per octave (Żera and Młyński 2004, shotblasting helmets). A welding hood does less, with the same shape: dulled highs and a ringing cavity, maybe part of "inside a tube".

## Are these the right questions?
- Matching a video's spectrum is the wrong target. The colour swings between videos (the 125 Hz octave over 14 dB, the centre 1.7 to 7 kHz) with the camera, the distance, YouTube's 128 kbps sound and auto gain. The texture is alike in every video, because filters don't move clicks in time. So take the texture from the videos, and the colour from Shad's ear.
- The 2.4 ms "tube" target is one video, probably shot with a camera looking into the pipe. The 6G roots show 0.07 to 0.32.
- "Too even" likely meant "no separate pops". He also said "steady", yet try 1's gas surges made it clumpier than any real root.
- A phone speaker can't play the roar (below about 400 Hz).

## Smallest change and predicted grade
In `arcvoice.js` only, replace the smooth fry and after-kick with separate micro-bursts:
- random times, at a rate riding on the drop, the gas surge and the arc's length;
- sizes spread wide, many small and a few big;
- each a power step in 20 microseconds that relaxes over about 1 ms (the body).

Tune to sizzle 1.1 to 2.3, medium pops 190 to 295 a second and a body of 1.1 to 2 ms, keeping try 1's centre and pop share. **Predicted: 6 to 7.** An 8 needs two more steps, one at a time: a steady gas roar through the keyhole coloured by the pipe (replacing the echoed ticks), then the tone set by Shad.

## How to test it
- Add the four texture measures (sizzle, pops a second by size, body, roar's spikiness) to `tests/sound_ear.py`.
- Unlabelled 5 s clips in random order, at matched loudness (the same LUFS, not peak-normalized), on earbuds.
- Hide two real roots among them (TwvLku46I7k 7:15 to 8:30, and a 6G root), and have Shad grade every clip. If a real root scores under 8, the camera isn't the target. Then let him pick from that real root played through two or three hood-like filters: that sets the tone without his welder.

## Step 9e: the micro-bursts (20 Dec)

New measures in `tests/sound_ear.py` (`texture()`), now in `tests/twin_sound.py --check`'s ranges. The scratchpad scripts of 19 Dec were lost, so the measures were rebuilt and the real roots measured again with them (5 s windows: the close 8 inch root TwvLku46I7k 7:15 to 8:30, the 6G roots yEjN7IxZQXM and z3fP8XEFHgk; medians):

| measure | 8 inch | 6G yEj | 6G z3f | try 1 (before) | 9e try 1 |
|---|---|---|---|---|---|
| pops 10 dB over their 10 ms, a second | 58 | 88 | 75 | 61 | 91 |
| pops 20 dB over, a second | 0.2 | 7.6 | 4.1 | 2 | 7.1 |
| sizzle (6 to 14 kHz in quiet moments; 0 is hiss) | 1.17 | 2.74 | 2.11 | 0.37 | 2.06 |
| roar (600 Hz to 2 kHz in quiet moments; 0 is smooth) | -0.32 | -0.10 | -0.22 | 4.47 | -0.06 |
| ring, ms (300 Hz to 3 kHz) | 1.28 | 1.20 | 1.88 | 0.75 | 1.69 |
| gaps' spread (1 is random) | 1.12 | 0.94 | 1.04 | 0.97 | 0.85 |

(These pop counts run lower than the 19 Dec note's 190 to 295: a different peak rule; the real roots were measured with the same one.) YouTube's AAC can't explain the gaps: our before through the same 128 kbps AAC measures the same.

Root causes found, in order:
1. **The engine stepped its hand once a frame.** Over half its big power changes (333 of 592) fell exactly on the 60 Hz frame edges: a tick 60 times a second, in the version Shad graded. Two causes: the holder held still for a frame then jumped (fixed in `play/weldphys.js`: the pose goes smoothly from last frame's to this one across the sub-steps, not across a jump over 5 mm; `o.handLerp: false` the old way), and, the bigger one, a landed drop's metal stands under the arc until the liquid's once-a-frame step spreads it, so the arc's length jumped back 0.1 to 0.4 mm on each frame's first sub-step. The engine now logs those (`R.pf`), and `play/arcvoice.js` follows a change there over the pool's capillary time (`settle`, 3 ms) rather than the arc's 20 microseconds.
2. **The smooth flicker (fry) was the hiss.** Replaced on the tight root by micro-bursts (`mb` 30,000 a second, the smallest 0.09% of the arc's power, Pareto 2.7, riding the drop, the gas surge and the arc's length); kept only for an arc longer than the tight root's (`fry` 7e-4 per la0 past it), where a long arc thins to hiss.
3. **A pop had no body.** A plain relaxation rings 0.3 to 0.7 ms. Each burst (and each of the engine's drop changes) now also sets the pool's surface ringing under the arc: ripples 0.6 to 2 mm long at their capillary frequency (0.4 to 2.5 kHz on liquid steel), over the time they take to cross the arc's root (`body` 1.3 ms). Ring 1.69 ms.
4. **The engine's drop changes stood 20 dB over the crackle 50 times a second** (real roots 0.2 to 10). A drop's neck pinches off over its capillary time (`erise` 0.3 ms); shorts and relights (over a quarter of the arc's power) stay electrical, 20 microseconds.
5. **A big pop was a lone tick above 2.5 kHz** (0.34 ms wide, real 0.66): the root dances for 0.5 ms after each drop change (`kick` .15, `dec` 0.5 ms): 0.50 to 0.53.
The filter (the hood and air) refitted (`ROOT.eq`). Checks: `--check` (all, with the six texture measures), `--behave` (a longer arc louder +6.7 dB at 3 mm, hissier +4.0, more uneven 0.66, 0.90, 0.94), `--keyhole`, `--stick` (now counting loud hits, over the steady root's 99th percentile: the fine crackle alone gives 150 to 210 of the old 8 dB pops a second, so the shorts couldn't raise that count; loud hits 13 a second at the root, 139 at 0.8 mm, up to 248 pushed in) all pass; `node tests/check_weldphys.js` ALL PASS.

**Try 1: predicted 6 to 7, judged 5** (a fresh judge on the three-way picture of spectrogram, 1 ms level and close look; `reports/before_after/pairs/sound_9e_try1.jpg`): "the AFTER's level swings slowly with deep dips (to -15 to -20 dB), the REAL holds a steady dense crackle; its pops thin single spikes, the real short ringing bursts in clusters". Shad's blind clip: `concepts/site/out/sound/sound_9e_blind.mp4` (A to D at -20 LUFS; KEY, don't tell him first: A the real 6G root yEjN7IxZQXM 3:35, B ours after 9e, C ours before try 1, D the real 8 inch root TwvLku46I7k 7:25).
Why the dips: the bursts ride the gas surge squared (`gx` 2, raised from 1 to lift the gaps' spread and the swell): a log-normal surge spread 0.5 squared runs the rate from about a tenth to several times its mean, so lulls go nearly silent. Next (try 2): the rate steady (the surge's square was the wrong way to get randomness), and the clusters: a big burst throws fine spray that bursts in turn over the next half millisecond (9a(2)'s finding: a drop's carbon bursts it into 8 to 24 pieces).

**Try 2 (20 Dec): the bursts ride the surge to the power 1.5 (was 2). Predicted 6, judged 6** (`reports/before_after/pairs/sound_9e_try2.jpg`): "the level wanders slowly and dips (to about -15 dB at 0.3 and 0.9 s), its 8 to 14 kHz patchy and dim; the real one stays steady with dense fine pops bright to the cutoff, and its pops are short ringing bursts, not lone spikes". The deepest 1 ms moments: try 1 -12 dB (1st percentile), try 2 -9.2, the real 8 inch -7.3, the 6G root -11.9; surge power 1 gives -6.9. `--check`: all in range but the gaps' spread (0.75, real 0.8 to 1.3) and the old ruler's hit width (0.47, real 0.5 to 0.9); `--behave`, `--keyhole`, `--stick` pass.
Tried and taken out: clusters (each burst raising the burst rate for 0.5 to 10 ms, 0.5 to 0.85 children a burst): no measure moved; 30,000 small bursts a second smooth the excitation out.
FOUND for try 3: the pops' even spacing is the engine's own drop bursts (smoothing them away, the gaps' spread goes 0.76 to 0.94). Its burst chance (`play/weldphys.js`, `lam = R.burst * dropV * ...`) grows with the drop's volume, which grows steadily, so the time between bursts is Rayleigh-spread (about 0.52 of its mean): nearly a clock. A 6010's bubbles nucleate at random as the gas is made, so a drop can burst at any size. The real close root holds a steady level and gets its unevenness from randomly timed pops, not slow lulls. Try 3: the rhythm from random drop bursts, not slow surges.

**Try 3 (20 Dec): a steady level, bounded bursts, no clipping (sound side), on the engine's old drop rule. Predicted 6 to 6.5.**
- FOUND: every render clipped (0.03 to 0.2% of samples at the 16-bit ceiling, the before included): the 90 A root sat at 0.1 of full scale and the crackle's peaks run 12 to 30 times its average. Now `lvl` 1/8 (a louder arc still louder); the lab's sound track is scaled to its own peak. Unclipped, the old ruler's spikiness showed 36 to 850 (its pass at 22 was the clipping): the biggest drop changes' pool ring (`evw` .4 to .2), the biggest micro-bursts (cap `mbc` 60 to 20), a big drop pinching off slower (`epow` 1.5: as its radius over rd0 to the power 1.5), a short forming over the bridge's wetting time (`swet` 0.3 ms; the relight stays sharp). Crest (peak over average above 400 Hz): ours 21, real 11 to 16.
- The surge to the power 1.25 (`gx`): the real close root's slow 2 to 8 Hz wobble (ours 12.2%, real windows 11.8 and 12.7) and dips (the deepest 1 ms moments -7.6 dB, real -7.3).
- The engine's drop bursts made random (`play/weldphys.js`, `burstRand`: the burst chance part size-driven, part random at the same mean rate). All random (1): the gaps spread 1.12, but some drops grow to short the tight root (relights 40 times the average) and on the 6 mm long-arc test one big burst snaps the arc out for good. 0.7: gaps 0.90, no shorts at the root, every sound measure in range, but `check_weldphys` fails three (a 6 mm arc lit 20%, its pores and toe grooves; the slag left on the joint). 0.5: a different one fails (the root pool's snapshot 12.8 mm long against 9.6). So the engine's checks sit on thin margins against any change in the drops' timing. **Left at 0 (the old rule) by default; the switch stays for try 4.**
- On the old rule: `check_weldphys` ALL PASS; `--behave`, `--keyhole`, `--stick` PASS; `--check` all in range but three, each the drops' even timing: the gaps' spread 0.74 (real 0.8 to 1.3), the 50 ms swell 1.40 (edge), the old hit width 0.48 (0.5 to 0.9).
- **Judged 5** (`reports/before_after/pairs/sound_9e_try3.jpg`; predicted 6 to 6.5): "the AFTER's close look is a steady, dense hiss with a high floor and only a few spikes poking out; the REAL a quiet floor broken by distinct clusters of sharp pops (around 120, 160 and 225 ms); the REAL spectrogram has many more broadband vertical streaks". Learned: trimming the giant spikes (to match the real's crest of 11 to 16) left the micro-bursts' floor too loud against the pops. The real has a quiet floor and many medium sharp pops in clusters; its peaks are bounded, but its floor is lower.
- **Try 4 (next):** the floor down and the pops up in clusters. (1) Fewer, sparser micro-bursts (`mb` lower, `mbp` lower) so the quiet floor shows; the sizzle and roar measures still in range. (2) The medium pops in clusters: the engine's drop bursts made random (`burstRand`), with the three engine checks it moves re-examined (a 6 mm arc's outage, its pores and toes, the slag left on the joint, the root pool's snapshot length: each one's margin, and whether one big drop snapping a 6 mm arc out is real). Measure the close look's floor against its pops (e.g. the 10th percentile of the 1 ms level against its 99th) on the real root and ours before changing.

**Try 4 (20 Dec): the drop's gas bursting heard. Predicted 6.**
- Questions asked first (the notes' plan was "the floor down, the pops up"): is the floor really louder than the real's? Measured on the close look (above 400 Hz), five 8 inch windows and four 6G against ours: the peak over the median per 0.25 s, 25 to 29 dB real, 28 ours; the band's thickness as drawn (each 8-sample column's peak, median, over the window's peak) 0.09 to 0.14 real, 0.10 ours; the 2 to 20 ms level's spread the same. **No: the floor was never the gap**, so fewer micro-bursts would not have helped.
- What does differ (new measures, scratch scripts, not in the check): (1) the big pops' sign: 87% of ours pointed down, the real 32 to 56%; (2) their body: the 8 inch root's level 12 dB down 1.8 to 2.4 ms after the peak, ours 0.9 (the 6G roots 0.75 to 0.91); (3) **how they stand over the floor by band** (4 ms from each top-5% pop over the quiet 4 ms stretches): the real 8 to 10 dB from 0.5 to 14 kHz (broadband: the judge's "vertical streaks"), ours 8.5 dB at 0.5 to 1 kHz but 1 to 3 dB from 1 to 8 kHz. The biggest gap: our big pops were thumps.
- Root cause: the engine's drops leave by bursting (about 45 a second on the tight root, every one with the drop's radius halving), and the burst was heard only as the arc's power changing as the drop went, followed over erise (0.3 ms, a low-pass near 530 Hz): a thump, and one-signed (the power falls as a drop goes). The gas rushing out of the burst drop is a sound source of its own (a pulse of flow; its pressure the rate of change of the flow: a push then a pull, either the bigger), never in the model.
- Changed (`play/arcvoice.js`): each drop leaving by a burst adds a gas pulse to the power (gb 2% of the arc's power by the drop's volume over a 0.6 mm drop's, rising and falling over two random times of 0.1 to 0.5 ms each); the filter refitted (`ROOT.eq`). Big pops now 0.5 to 14 kHz 4 to 10 dB over the floor, as often up as down (56 to 71% down on two seeds); the old ruler, the ear and the texture all in range but the gaps' spread (0.74: the engine's drops bursting nearly by the clock, unchanged). `--behave`, `--keyhole`, `--stick` PASS; the engine untouched (`node tests/check_weldphys.js` ALL PASS).
- Tried and left out: (a) ripples starting from rest (sine phase): the pops went 97% down (the sign was never the ripple's); (b) the space round the arc as early reflections (bevel, glove, hood, chest; random sign, dying over 1 ms): a few distinct ones gave the real 2 ms ring and every check passed on one draw, but a fixed set combs the spectrum into horizontal lines (fine detail 3.0 dB against 1.8), wandering ones (the hand's 0.6 to 2.6 Hz) into wavy lines, and each random set colours the tone its own way (the fine crackle 0.33 to 1.49, the ring 0.66 to 3.45 ms over four draws); dense ones (20 a millisecond) smear the fine crackle into hiss (0.48 to 0.9). Echoes ring the floor as much as the pops, where a real root's pops ring and its floor stays crisp: **the ring belongs to the pop's source**, not the room; (c) random gas-pocket sizes: the gaps' spread unmoved, spikiness 38 to 115.
- **Judged 6** (predicted 6; `reports/before_after/pairs/sound_9e_try4.jpg`, `Desktop\Before-After\Welders-Helper\2026-12-20_PARKED_sound_9e.jpg`): "in the close-up the AFTER's floor is too thick and steady (about 0.2 of full scale) with many pops spread evenly through it; the REAL a thin floor (about 0.1) and fewer pops standing out much more, grouped in a few small bursts; the AFTER's 1 ms level drifts slowly (sinking about 5 dB near 0.4 s and 0.9 to 1.0 s: dark dips in its spectrogram); closest: the spectrogram's fine vertical streaks across the full band and the 1 ms level's spike heights".

**9e PARKED at 6 (20 Dec; tries 5, 6, 5, 6).** What blocks it, and what it would take:
1. **The crackle's slow swell (the judge's new point, seen in every try).** Our micro-bursts ride the coating's gas surge (`R.pg`, to the power 1.25), so the floor's density swells and sinks over a few hundred milliseconds; the 0.25 s close look happens to sit in a swell (0.5 to 0.75 s), and the dips show at 0.4 and 0.9 s. Averaged over whole windows our floor measures like the real's (thickness 0.10 against 0.09 to 0.14), so it's the swelling, not the level. Next: the micro-bursts' rate steady (the surge to the power 0) with the real's slow 2 to 8 Hz wobble carried by the drops instead, and a measure of the floor's own swell at 100 to 500 ms against the real.
2. **The pops' timing: the engine's drops burst nearly by the clock** (the gaps' spread 0.74, real 0.8 to 1.3; the judge: "pops spread evenly", the real "grouped in small bursts"). The fix is in the engine (`burstRand`, a 6010's bubbles nucleating at random), which moves three engine checks on thin margins (a 6 mm arc's outage, its pores and toes, the slag left; the root pool's snapshot length): 9f, with the engine.
3. **The pops' ring.** A real big pop rings about 2 ms with a crisp floor between; echoes ring both (tried, left out), so the ring is the pop's source: the pool's surface or the arc's root ringing after a big burst, for the big events only. Needs the engine's pool to say how big a burst's splash is.
