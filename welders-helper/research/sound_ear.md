# The arc's sound against real 6010 roots, by ear-like measures (19 Dec 2026, night)

Shad graded the twin's root sound 4 to 5: "All of the above" (hiss not crackle, no pipe or tube sound, too even, wrong pitch), and asked: "Research real 6010 root pass noises/sounds and compare what you have." The old ruler (`tests/twin_sound.py --check`) passed, so it was measuring the wrong thing.

## What was wrong with the ruler
Its real root (`FyM4wm0cdQM`, Austin Ross, 8 inch) was filmed from metres back. Heard that far, a root is dull (its tone centred near 1.9 kHz) and its pops barely stand out of a hiss. The twin was fitted to that, so it sounded like it. A welder's ear is about 40 cm from the arc.

## Real roots found and measured (audio in `research/ref/sound/`, gitignored; listed in `research/lens_refs.md`)
Downloaded with `yt-dlp --js-runtimes node -f bestaudio` (without the node runtime YouTube answers 403). Talking found from the captions (`--write-auto-subs`, json3 word times); `research/sound_scan.py` lines up arc and words.
- **`TwvLku46I7k` 7:15 to 8:30, Weld.com, Bob Moffatt: a 6010 downhill root on 8 inch standard wall, nobody talking. The new ruler.** The same joint's hot pass (11:30 to 13:15), fill (15:00 to 16:00) and cap (20:00 to 20:45) are also quiet of talk.
- `yEjN7IxZQXM` (3:25 to 4:10, 5:45 to 6:05, 6:30 to 7:10 and more) and `z3fP8XEFHgk` (0:40 to 1:00, 1:25 to 1:55, 3:05 to 3:35): 6G 6010 roots, no captions, used for the spread.
- `FyM4wm0cdQM` 4:15 to 4:35: the old far root.
- Downloaded, talked over the arc, not used: `4fuSXbIuuiU`, `pXDuDCLxkU4`, `r_XEsimCQ-o`, `TiYuYlKTvpY`, `uzAClnRSEeM`, `_WQpj9tuhPg`.

## The measures (`tests/sound_ear.py`) and what each of Shad's four is
Median of 5 s windows. Real close 8 inch root, the 6G roots, then the twin before and after the rework (try 1).

| Shad's word | measure | real 8 inch | 6G roots | twin before | try 1 |
|---|---|---|---|---|---|
| hiss not crackle | share of the sound in pops | 0.25 (0.17 to 0.39) | 0.18, 0.29 | 0.06 | 0.37 |
| | the pops' top over their middle, dB | -1.7 | -3.1, 5.2 | -10.2 | -1.6 |
| | pops a second (onsets over twice the middle) | 64 | 70, 86 | 38 | 82 |
| wrong pitch | the tone's centre, Hz | 5,550 | 3,980, 6,670 | 2,470 | 5,380 |
| no tube | the repeat near 2.4 ms (300 Hz to 3 kHz) | 0.41 | 0.09, 0.22 | 0.17 | 0.41 |
| too even | the 50 ms level's spread, dB | 2.2 (1.4 to 7.7) | 2.0, 1.8 | 1.15 | 1.8 |
| | wobble at 2 to 8 Hz, % | 15 | 26, 33 | 13 | 22 |
| | pops clumping (100 to 200 ms counts' variance over mean) | 1.5 to 2.7 | 1.5 to 2.7 | 0.9 to 1.0 | 1.3 to 1.8 |

Looked at as pictures (`concepts/site/out/sound/ear_compare.png`): a real close root's pops are thin bright lines from the bottom to 14 kHz over a quiet floor; the twin's were a band of noise under 5 kHz with a few dull bumps.

## What was changed (try 1)
1. **The pops' sharpness.** The arc's power followed each change over 0.3 ms, which rounds a pop off above about 500 Hz. The drop's neck breaking and the arc re-rooting take tens of microseconds: now 20 microseconds (`play/arcvoice.js`, `rise`).
2. **The filter (the hood and air) refitted to the close root** (`ROOT.eq`, `tests/twin_sound.py --fit` against the new `REAL`), and the fry trimmed (0.0035 to 0.0018) so pops carry their real share.
3. **The pipe**, both measured on the close root: its wall rings as each pop strikes it (notes about 4 dB proud at 1,133, 2,750, 3,830, 6,110 and 7,180 Hz; 1.1 kHz shows on the later passes too), and its inside sends the root's sound back 2.2 to 2.7 ms later and again near 5 ms, driven by the arc's share through the root (the root shows 0.40 to 0.42, the same joint's later passes 0.09 to 0.18). These replace the two notes (635 and 1,291 Hz) taken from the far video.
   - Open question: the repeat near 2.4 ms is an open tube about 0.4 m long ringing near 410 Hz, which may be that test coupon's own length rather than anything every pipe does. On a pipeline the joint is 12 m or more. Shad's ear decides.
4. **The rhythm: the coating's gas comes in surges** (`play/weldphys.js`, stated): the bursts' rate rides on a slow random factor (log-normal, 80 ms, spread 0.5 for a 6010, scaled by the rod's gas), and the fry rides on it (the engine logs it as `R.pg`). The crackle now clumps and lulls as a real root's does. It has its own random stream, and every engine check still passes.

Checks: `python -I tests/twin_sound.py --check` (now with the ear measures), `--behave`, `--keyhole` (now the tube's part: driven against not driven on the same run) and `--stick` (now counting pops as peaks standing 8 dB over their 20 ms floor: once the sharp shorts came fast, the old onset count read nothing) all pass; `node tests/check_weldphys.js` all pass.

Not matched yet: a real pop rings about 1.3 ms in 300 Hz to 3 kHz, the twin's 0.75.
