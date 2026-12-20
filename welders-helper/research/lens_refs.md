# Real welding footage used as reference (ROADMAP Chapter 1 job 3)

Found online by us (Shad, 19 Dec: never wait on footage from him). The stills and clips themselves are other people's footage, so they're saved only on this PC, in `research/ref/lens/<pass>/` (gitignored), and never published; the review page links the videos instead.

How they're found and grabbed:
- `research/yt_search.py` finds the videos.
- `research/lens_find.py` scores every frame of a video's timeline preview for the look through a lens (mostly black, a small bright core) and lays out the hits with their times, in `research/ref/lens/find/<id>_cands.jpg`.
- `research/yt_watch.py <id> --at=<seconds> --clip=<start>:<seconds> --out=research/ref/lens/<pass>` saves full-size stills (`<id>_<sec>.jpg`) and clips (`<id>_<start>_clip.mp4`, its frames in `<id>_<start>_clip/`).

## The videos
| id | channel | what | link |
|---|---|---|---|
| 4fuSXbIuuiU | weldingtipsandtricks | 6G weld test, 6010 root: the classic root through the lens, a bright crescent at the keyhole with the orange puddle behind it | https://www.youtube.com/watch?v=4fuSXbIuuiU |
| SgLNm3KNdJI | WeldTube | Stick welding 6 in pipe: 6010 root and hot pass, 7018 fill and cap, filmed through a filter | https://www.youtube.com/watch?v=SgLNm3KNdJI |
| -3vcGBhvxYQ | Taylor Welding | Secrets for perfect bottom welds: through the lens at the bottom of the pipe, the coating's flame curling off the arc | https://www.youtube.com/watch?v=-3vcGBhvxYQ |
| -GsZD-qadjc | Weld.com | 10 in heavy wall pipe, 5/32 7018 cap: the rod, the puddle and the bead behind it through the lens | https://www.youtube.com/watch?v=-GsZD-qadjc |
| ygLbldJF_dc | TimWelds (with a Kron Technologies high-speed camera) | Welding in super slow motion: the stick puddle up close, ripples freezing, slag islands floating on it | https://www.youtube.com/watch?v=ygLbldJF_dc |
| qMQc4ZIM-oY | WeldTube | Downhill stick on a 24 in pipeline pipe: two welders on one joint, sparks and smoke | https://www.youtube.com/watch?v=qMQc4ZIM-oY |
| r_XEsimCQ-o | weldingtipsandtricks | A 6010 downhill root (used for the bottom of the pipe) | https://www.youtube.com/watch?v=r_XEsimCQ-o |
| fyMmDWJekBs | Waldo's World | What does a welder see through a welding helmet? (for Shad's "under a welding hood") | https://www.youtube.com/watch?v=fyMmDWJekBs |
| i7lxXL1ydFA | weldingtipsandtricks | 6010 5/32 open root practice on plate, then a 7010 3/16 hot pass and fill (145 to 150 A), all through the lens: the bead behind the arc glowing red under its slag | https://www.youtube.com/watch?v=i7lxXL1ydFA |
| 7mFr-OKZcYs | SewingWithFireWelding | How to run an E6010 open root, flat, step by step: through the lens | https://www.youtube.com/watch?v=7mFr-OKZcYs |
| j3J2zZUZ180 | WeldTube | 3G open root pass with 6010: through the lens | https://www.youtube.com/watch?v=j3J2zZUZ180 |
| wUQmylYpzNI | TimWelds | Stick welding: how to read the puddle (weld camera; lens moments found, not grabbed yet) | https://www.youtube.com/watch?v=wUQmylYpzNI |
| ygKWbgWvzHo | TheWeldProfessor | Amps on the machine against the remote (used for the voice job) | https://www.youtube.com/watch?v=ygKWbgWvzHo |

Also searched, with lens moments found (`find/`) but nothing grabbed yet:
- pXDuDCLxkU4, 3sUltaivfiY, T8ZGl5iK-JA (weldingtipsandtricks, 6G tests);
- qco6tvFScF4, MM3CBFVfRwQ, TuVB9RJGlL8, oASmYj2jxXw, TyweJfPrC6Y (Weld.com, open root, hot pass, weaving);
- 7Q3MDgSZWyc (WeldTube 6G);
- _zYZolccmn0 (Austin Ross, hot pass);
- wUQmylYpzNI (TimWelds, reading the puddle);
- T7K5nuiucBE (Cavitar, high-speed view of the stick coating melting);
- 9MkmJKveghU (puddle with arc shots);
- J-x4UckCneM and BSAu8uKIWUY (pipeline);
- BA_I2H5zUHg and E5iupI9-Ucs (blowout and burn-through repairs: no lens shots in their previews).

## Saved moments, by pass
- **root:**
  - 4fuSXbIuuiU at 115, 120, 155, 160 and 295 s, plus a clip from 115 s (3 s);
  - SgLNm3KNdJI at 65, 70 and 75 s (keyhole), plus a clip from 68 s;
  - -3vcGBhvxYQ at 1258 s, plus a clip from 1252 s (2 s, bottom of the pipe);
  - ygLbldJF_dc at 70, 120 and 180 s (the arc through the lens, slow motion).
- **hot:** SgLNm3KNdJI at 125, 130, 175 and 180 s.
- **fill:** SgLNm3KNdJI at 245, 250 and 255 s (7018 fill, with smoke).
- **cap:** -GsZD-qadjc at 200, 205, 215, 275, 290, 295 and 370 s, plus a clip from 290 s.
- **puddle:** ygLbldJF_dc at 315, 320, 370, 380, 390, 445 and 455 s, plus a clip from 370 s (high-speed, the puddle and the slag).
- **pipeline:** qMQc4ZIM-oY at 115, 120, 590 and 595 s.
- **hood** (Shad, 19 Dec: "what the puddle looks like under a welding hood"): fyMmDWJekBs at 30, 40 and 50 s; 7mFr-OKZcYs at 275, 285 and 310 s; j3J2zZUZ180 at 125, 135 and 285 s. In `research/ref/lens/hood/`.
- Light from heat (Shad's step 1, 19 Dec) is graded against 4fuSXbIuuiU at 115 s (the rod, the crescent and the orange pool behind).

## Sound: real 6010 roots heard close (19 Dec, night; audio in `research/ref/sound/<id>.m4a`, measured in `research/sound_ear.md`)
| file | link | time | channel | what it gives |
|---|---|---|---|---|
| TwvLku46I7k.m4a | https://www.youtube.com/watch?v=TwvLku46I7k | 7:15 to 8:30 (root), 11:30 to 13:15 (hot), 15:00 to 16:00 (fill), 20:00 to 20:45 (cap) | Weld.com | 6010 downhill root on 8 inch standard wall, nobody talking: the sound ruler |
| yEjN7IxZQXM.m4a | https://www.youtube.com/watch?v=yEjN7IxZQXM | 3:25 to 4:10, 5:45 to 6:05, 6:30 to 7:10 | حديد iron | 6G 6010 root, no talking: the spread |
| z3fP8XEFHgk.m4a | https://www.youtube.com/watch?v=z3fP8XEFHgk | 0:40 to 1:00, 1:25 to 1:55, 3:05 to 3:35 | حديد iron | 6G 6010 root test, no talking: the spread |
| FyM4wm0cdQM.m4a | https://www.youtube.com/watch?v=FyM4wm0cdQM | 4:15 to 4:35 | Austin Ross | 8 inch 6010 root from metres back: the old ruler (dull, far) |

## The bead behind the arc, cooling under its slag (M8, 19 Dec, night; stills in `research/ref/lens/cool/`, sheet `cool_sheet.jpg`)
- i7lxXL1ydFA (weldingtipsandtricks, 6010 5/32 root on plate, through the lens):
  - 95 s: the root. The bead behind the arc is a narrow red stripe in the groove, trailing two to three rod widths before it fades; white glints at the pool's tail; the bevel walls grey, lit by the arc. The M8 ruler.
  - 80 s: the root at the start, the crescent and the red tail.
  - 165 and 170 s: the 7010 hot pass. The bead behind glows orange under glittering slag; the root bead ahead is dark grey, lit by the arc.
  - 225, 270 and 310 s: fill passes, the orange glow and the slag's glitter behind the arc.
- Found with `research/lens_find.py` (runs listed in `research/ref/lens/find/i7lxXL1ydFA_cands.txt`). Also searched: wUQmylYpzNI (TimWelds, how to read the puddle, through the lens, mostly flat 7018 and 6013), TuVB9RJGlL8 and VUP08in2LAE (Weld.com, few lens moments).

## The finished root, hood up (M8 job 3, 19 Dec, night; stills in research/ref/finished/, sheet finished_sheet.jpg)
| file | link, time | channel | what it shows |
|---|---|---|---|
| SgLNm3KNdJI_0088.jpg, _0091.jpg | https://www.youtube.com/watch?v=SgLNm3KNdJI at 1:28 and 1:31 | WeldTube | 6 inch sch 40 pipe (3/32 land and gap), the 6010 root's underside seen from inside the pipe: a narrow, even, dark blue-grey ring, smooth, the pipe's inside rusty tan with scattered dark spatter. THE RULER for the root's inside. |
| 7mFr-OKZcYs_0348.jpg to _0350.jpg | https://www.youtube.com/watch?v=7mFr-OKZcYs at 5:48 to 5:50 | SewingWithFireWelding | a 6010 open root on plate (flat) right after welding, the slag still on: thin, flaky, grey-black, broken, the silvery bead showing through, a red tint along one edge; the heat tint beside it blue-black at the toes, then brown and straw bands; grey mill scale with spatter specks. THE RULER for M8 job 4 (the outside after the weld). |
| BA_I2H5zUHg_0412.jpg to _0414.jpg | https://www.youtube.com/watch?v=BA_I2H5zUHg at 6:52 to 6:54 | Taylor Welding | a 6010 root in a pipe-to-flange groove outdoors in sun, slag on: black glassy lumps with silver glints sunk in the groove, the flange bevel ground bright with an orange-brown heat band, the pipe painted green. Spare ruler for the groove's shape (the root in the bottom of an open V). |
| MM3CBFVfRwQ_0247.jpg, _0254.jpg | https://www.youtube.com/watch?v=MM3CBFVfRwQ at 4:07 and 4:14 | Weld.com | a 6010 open root on small pipe, hood up, seen straight on: a narrow ropy bead nearly flush in a shallow groove, the slag partly chipped (dark glassy patches, the silvery rippled bead showing), ground bands bright beside it, brown-black heat tint and scale. The shallow end of the root's outside ruler (step 9a). |
| MM3CBFVfRwQ_0222.jpg, _0229.jpg, _0370.jpg | same at 3:42, 3:49 and 6:10 | Weld.com | the root being run (the welder and the pipe from outside), and the pipe after |
| two_roots_BA_MM3.jpg | made from BA_I2H5zUHg_0413 and MM3CBFVfRwQ_0254 side by side | (ours) | the root's outside ruler from step 9a try 4: a deep groove (pipe to flange) and a shallow one (small pipe); our 6.35 mm wall's groove lies between |
| 7mFr-OKZcYs_0358.jpg, _0207.jpg | same at 5:58 and 3:27 | SewingWithFireWelding | a cleaned 6010 root's ripples with blue heat tint on scale; the plate held up showing the root |
| SgLNm3KNdJI_0091_crop.jpg, _0091_close.jpg | same at 1:31, cropped (380 to 1100 by 560 to 1080; and 640 to 1210 by 740 to 1060) | WeldTube | the root's inside close: a round bead with a silvery-blue crown and a dark crease at one toe, a blue-black scorch about as wide as the bead each side, the pipe's inside tan with dark pits, scale flakes and tiny bright spatter balls. `_close` is THE RULER for M8 job 3 (the lab's flat plate can show a short straight stretch, not the pipe's bore). |
| SgLNm3KNdJI_0084.jpg | same at 1:24 | WeldTube | the root being run, seen from inside (the arc's light through the gap) |
| SgLNm3KNdJI_0094.jpg | same at 1:34 | WeldTube | grinding the root down after (hood up, shop light) |
| 7Q3MDgSZWyc_0228.jpg | https://www.youtube.com/watch?v=7Q3MDgSZWyc at 3:48 | WeldTube | outside of a 6G coupon after the root and hot pass, cleaned: a bright ripply bead with a crater lump, ground faces |
| 7Q3MDgSZWyc_0248.jpg | same at 4:08 | WeldTube | the bevelled groove with the root in its bottom, heat tint and rust beside it |
| 7Q3MDgSZWyc_0257.jpg | same at 4:17 | WeldTube | the coupon at arm's length after the hot pass |

## Smoke (M7, 19 Dec, night)
- The ruler is the haze round the arc in 4fuSXbIuuiU at 155 s (`research/ref/lens/root/4fuSXbIuuiU_0155.jpg`, weldingtipsandtricks, 6G 6010 root through the lens).
  - Measure: median brightness (0 to 255) in rings round the arc's white centre, at 0.1, 0.15, 0.2, 0.3, 0.4, 0.5 and 0.7 frame heights out: 109, 66, 44, 27, 20, 17, 16.
  - The inner two are mostly the camera's own glare. From 0.2 out, ours (try 4) reads 42, 29, 20, 18, 15.
- The flame's look (later): -3vcGBhvxYQ at 1258 s (Taylor Welding), a torn orange plume, most likely sodium's glow.

## Wire wheel on a pipe weld (step 9b, 20 Dec; files in `research/ref/brush/`, contact sheets `sheet1.jpg` to `sheet4.jpg`)
- `duGtsZ8ScaY_0020.jpg` (crop `_0020_crop.jpg`): https://www.youtube.com/watch?v=duGtsZ8ScaY at 0:20, Osborn (maker's clip, 29 s). A 7 in knotted stringer-bead wheel at speed on a pipe butt weld in a shop: the wheel a dark grey disc, one thin spark streak, no flakes or dust cloud in view.
- `duGtsZ8ScaY_0022.jpg`: same clip at 0:22. A brushed weld bead close up beside the wheel: dull satin grey, deep rounded ripples, brush scratches, a lighter brushed band beside it on rusty plate.
- `real_wheel_and_brushed_bead.jpg`: the two above stacked (the real panel for the 9b pairs).
- `real_wheel_and_hotpass_groove.jpg` (from try 2): `duGtsZ8ScaY_0020_crop.jpg` over `research/ref/finished/7Q3MDgSZWyc_0228.jpg` cropped 330 to 1920 by 300 to 760 (https://www.youtube.com/watch?v=7Q3MDgSZWyc at 3:48, WeldTube: a cleaned root and hot pass in its groove, silver, irregular ripples, ground faces). The real panel for the 9b pairs from try 2: a hot pass sits in its groove, where Osborn's bead is a stringer on flat plate.
- Looked at, not used: TwvLku46I7k at 9:05 (Weld.com, a disc grinding the root, sparks), J-x4UckCneM at 5:51 to 6:18 (xAZAZELx13, a winter pipeline hot pass, welding only), KYhGC7WauVs (CALDEIREIRO, a wire brush on a grinder over plywood), 0cx2uJxqaik (Make Everything, wire wheels in a shop), _zYZolccmn0 (Austin Ross, hot pass, wide), MM3CBFVfRwQ and 07flDYQs1uU (Weld.com, no brushing in the frames grabbed).
