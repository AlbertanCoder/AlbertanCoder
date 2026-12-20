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
