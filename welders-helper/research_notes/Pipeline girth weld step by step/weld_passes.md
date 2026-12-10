# Welding passes of a downhill (stovepipe) SMAW pipeline girth weld, and the helper's work between passes

Scope: 8 to 16 inch cross-country mainline, vertical-down SMAW with cellulosic rods (E6010 root, E8010 hot pass, fill and cap). Labels used below:
- **SPEC**: comes from a code, a manufacturer procedure or a data sheet.
- **FIELD**: reported field practice, from trade press or a forum.
- **INFERENCE**: my reasoning or general trade knowledge that I could not tie to a source in this session. Treat it as a scripting assumption, not a fact.

Source caveat: the main technical source is Lincoln Electric's *Welding Pressure Pipelines & Piping Systems: Procedures and Techniques* (C2.420), read here through a pdfcoffee mirror. The pressbooks pipe-welding textbook, the AWS forum, the Weiler jobsite page and the MSC article all blocked fetching (403, 404 or site down). I could not get the text of the API 1104 1999 scan (image-only PDF) or CSA Z662, so the code clauses below are second-hand.

## Roles: welders and helper during welding

### Takeaway
On a mainline spread the weld is done by a team. Several root ("stringer") welders work on each joint at the same time, on opposite sides of the pipe. Then "firing line" welders run the hot pass and fills, and "back end" welders run the last fill and the cap. Each welder has a helper, who preheats the joint, grinds the root, wire-brushes every later pass and is often the first person to spot defects.

### Cited Findings
- **FIELD (US, X70 mainline, 0.345 to 0.354 in wall).** Three welders lay the stringer bead, then move to the next joint. Two "firing line" welders make the hot pass and one fill. Two "back end" welders make the second fill and the cover pass. That is seven welders per joint and five passes. Tie-ins use two welders and their helpers, who run stringer through cover. — [welding.com, "Precision counts on pipeline welds but speed pays the bill"](https://welding.com/articles/precision-counts-on-pipeline-welds-but-speed-pays-the-bill/)
- **FIELD.** Helpers preheat the pipe with propane torches to 250 to 400 °F and check it with a temp stick. — [welding.com](https://welding.com/articles/precision-counts-on-pipeline-welds-but-speed-pays-the-bill/)
- **FIELD.** "The welder's helper will clean the root bead with a power grinder" and then use a power or hand brush for the remaining passes. — [welding.com](https://welding.com/articles/precision-counts-on-pipeline-welds-but-speed-pays-the-bill/)
- **FIELD.** One source says amperage is often raised on the fly by a welder's helper using a remote amperage control. After brushing and grinding, the helper is often the first to find surface porosity, poor fusion, poor tie-in or a groove that needs more filler before capping. — search summary of a Lincoln-derived pipeline guide, [slideshare "Welding of pipelines"](https://de.slideshare.net/kannanrajagopal/welding-of-pipelines). Not read in full; treat as secondary.
- **SPEC (manufacturer).** Welders should work opposite one another, or evenly spaced, to limit distortion and keep the gap from opening or closing. — [Lincoln C2.420 via pdfcoffee](https://pdfcoffee.com/welding-pressure-pipelines-amp-piping-systems-procedures-and-techniques-pdf-free.html)
- **SPEC (UK description).** Welding downward lets two pairs of welders work on both sides of the pipe at once, against one pair when welding upward. Each welder usually runs the same pass on every joint. — [TWI, "What is stove pipe welding?"](https://www.twi-global.com/technical-knowledge/faqs/faq-what-is-stove-pipe-welding)
- **Equipment.** Lincoln and Miller sell wired and wireless pipeline remotes, Lincoln's with a range of about 400 ft (122 m). One user reports that a Miller ArcReach remote "will not adjust amps while welding" on a 2018 PipePro 400. — [World Pipelines (Lincoln remotes)](https://www.worldpipelines.com/product-news/08042016/Lincoln-Electric-new-remotes-for-pipeline-welders/amp/); [Cyberweld, ArcReach remote](https://store.cyberweld.com/miller-arcreach-stick-tig-remote-301325.html)
- **FIELD.** The PipePro 304 machine has "dig", which boosts amps when arc voltage drops below about 19 to 19.5 V, and "droop", which cuts current above about 30 V to help cellulosic caps. — [welding.com](https://welding.com/articles/precision-counts-on-pipeline-welds-but-speed-pays-the-bill/)

### Inferences
- INFERENCE: For 8 to 16 inch pipe, two root welders (one each side, 12 to 6) is the natural game setup. Three per joint was reported on larger pipe.
- INFERENCE (common trade practice, unsourced here): the helper hands fresh rods, takes stubs, calls or turns amps "up 2" or "down 2" at the machine or remote on the welder's word or hand signal, grinds starts and stops between rods, wire-brushes after each pass, and moves tools and the welding blanket.
- INFERENCE, needs checking against API 1104: the line-up clamp comes off only after enough root is in. My understanding of API 1104 is that an internal clamp stays until the root is complete, and an external clamp may come off after at least 50% of the root is laid in evenly spaced segments. I could not read the clause text (the scan was image-only), so verify before using it in game rules.

### Gaps
- No source confirmed "up 2 / down 2" crew slang or the hand signals for amp changes.
- No source described the helper catching stubs or handing rods. Those come from general knowledge only.

## Root pass (E6010)

### Takeaway
Lincoln's mainline root is a 5/32 in E6010 run with a "drag" technique. The rod tip rests on both bevels and is dragged downhill. The starting point is about 130 A and roughly one rod per minute, about 12 in/min. A small keyhole trailing the rod shows full penetration. Starts and stops should not fall exactly at 12 or 6.

### Cited Findings
- **SPEC (Lincoln).** Root electrode is 5/32 in (4.0 mm) EXX10 cellulosic. Fleetweld 5P or 5P+ (E6010) is recommended for stringer and hot pass where root hardness is a concern. — [Lincoln C2.420](https://pdfcoffee.com/welding-pressure-pipelines-amp-piping-systems-procedures-and-techniques-pdf-free.html)
- **SPEC (Lincoln), polarity.** DC+ is common in the US. DC- is faster and makes internal undercut and hollow bead "less likely". DC- is also advised on thin wall to avoid burn-through. — [Lincoln C2.420](https://pdfcoffee.com/welding-pressure-pipelines-amp-piping-systems-procedures-and-techniques-pdf-free.html). The welding.com crew ran DC reverse polarity (DC+) — [welding.com](https://welding.com/articles/precision-counts-on-pipeline-welds-but-speed-pays-the-bill/)
- **SPEC (Lincoln), amps.** About 130 A for 5/32 in with good fit-up, as a starting point only. Current goes down as the gap goes up. — [Lincoln C2.420](https://pdfcoffee.com/welding-pressure-pipelines-amp-piping-systems-procedures-and-techniques-pdf-free.html)
- **SPEC (Lincoln/API table), DC- stringer ranges.** Wall up to 1/4 in: 1/8 in rod at 80 to 115 A. Wall over 1/4 in: 5/32 in at 90 to 140 A, or 3/16 in at 140 to 165 A. Thin wall on DC+: 1/8 in EXX10 at 90 to 120 A. — [Lincoln C2.420](https://pdfcoffee.com/welding-pressure-pipelines-amp-piping-systems-procedures-and-techniques-pdf-free.html)
- **FIELD (US crew).** Root was 5/32 in E6010. Bead 1 was logged at 139 to 178 A and 22 to 28 V. — [welding.com](https://welding.com/articles/precision-counts-on-pipeline-welds-but-speed-pays-the-bill/)
- **SPEC (Lincoln), technique.** "Drag" technique: the electrode tip touches both pipes and is dragged around the joint, moving vertically down. Start roughly perpendicular to the pipe. In a narrow gap, pushing hard enough can bend a 5/32 in rod. — [Lincoln C2.420](https://pdfcoffee.com/welding-pressure-pipelines-amp-piping-systems-procedures-and-techniques-pdf-free.html)
- **SPEC (Lincoln), speed.** Rule of thumb: about one minute per electrode, with weld length about equal to rod length burned, or roughly 12 in/min. This is "extremely sensitive to joint preparation". — [Lincoln C2.420](https://pdfcoffee.com/welding-pressure-pipelines-amp-piping-systems-procedures-and-techniques-pdf-free.html)
- **SPEC (TWI, UK).** Stringer beads go in at 250 to 300 mm/min (about 10 to 12 in/min). The joint is a 60 to 70° included bevel, 1 to 2 mm root face and 2 to 3 mm gap. — [TWI](https://www.twi-global.com/technical-knowledge/faqs/faq-what-is-stove-pipe-welding)
- **FIELD (US mainline joint).** 30° bevel (±5°) and 1/16 in land. — [welding.com](https://welding.com/articles/precision-counts-on-pipeline-welds-but-speed-pays-the-bill/)
- **SPEC (Lincoln), keyhole control.** A small keyhole following the rod means full penetration. No keyhole means no penetration to the inside.
  - No keyhole: raise current, press harder on the rod, use a push angle (not always advisable) or slow down.
  - Keyhole too big: lower current, travel faster, use more drag angle or press less.
  - [Lincoln C2.420](https://pdfcoffee.com/welding-pressure-pipelines-amp-piping-systems-procedures-and-techniques-pdf-free.html)
- **Training/forum.** A pipe-welding training text suggests keeping the keyhole at about 5/32 to 3/16 in for the whole root. One forum poster says to tip the rod back into a push angle if penetration is going through too easily and looks like it will blow through. — search summaries of [LWTech pipe welding text (pressbooks)](https://openwa.pressbooks.pub/lwtechweldingpipe/?p=57) and AWS forum threads such as [AWS forum](https://app.aws.org/forum/topic_show.pl?pid=41359). Both blocked fetching; snippets only.
- **SPEC (Lincoln), stops and starts.** Don't start or finish exactly at 12 or 6 o'clock. Stopping at 6 "can contribute to burnthrough, tie-in or suck-back problems". Flicking the rod out at the finish makes the leftover keyhole smaller. — [Lincoln C2.420](https://pdfcoffee.com/welding-pressure-pipelines-amp-piping-systems-procedures-and-techniques-pdf-free.html)
- **Tie-ins (uphill test context).** "As you tie into a previous tack, push the keyhole well into the tack until it fills." Feather tacks with a grinder so tie-ins are good. Fit-up changes the amps needed by "as much as 25 amps". 1/8 in 6010 on the plate/pipe test ran about 75 to 100 A. — [weldingtipsandtricks, "Pipe welding 6010"](https://www.weldingtipsandtricks.com/pipe-welding-6010.html)
- **FIELD (sound).** Experienced welders call sound a main cue ("the sound is everything to me"; "you can hear when it's going in nice"). No source described the sound in more detail. — search summary of [tractorbynet forum posts](https://www.tractorbynet.com/forums/goto/post?id=3281897)

### Inferences
- INFERENCE, consistent with the 12 in/min and one-rod-per-minute figures: a 14 in rod with about a 2 in stub covers roughly 10 to 12 in of root. An 8 in pipe has 27 in of circumference, about 13.5 in per side, so about 1 to 1.5 rods per side. A 12 in pipe has about 20 in per side, so about 2 rods. A 16 in pipe has about 25 in per side, so about 2 to 2.5 rods. Each rod burns for about 40 to 70 s.
- INFERENCE (trade knowledge, unsourced): scratch-start the rod in the groove just past 12, or on the tack. Hold a slight drag angle, roughly 10 to 30° off square, steepening near 6 o'clock. A good root sounds like a steady, harsh crackle or hiss. A sudden hollow pop or roar and a "window" (a hole that won't close) means burn-through. Through a shade 10 to 11 lens, the keyhole looks like a dark notch just ahead of a bright orange-white puddle, with slag running back.
- INFERENCE: at a stop the helper, or the welder, grinds the crater to a taper ("feathering") so the next rod ties in without a cold lap. The 6 and 12 o'clock tie-ins are ground the same way before the other welder's bead meets them.

### Gaps
- No primary source quoted a rod angle in degrees for the root, a rod-change time, or a lens shade.
- Nothing citable on the terms "window" or "suck-back" beyond Lincoln's mention of suck-back at 6 o'clock.
- I found no Canadian (CSA Z662 or Alberta contractor) root procedure numbers.

## Root grinding ("cleaning the root")

### Takeaway
Before the hot pass, the helper power-grinds the root with a thin disc, usually 1/8 in. The goal is to open up the slag-filled "wagon tracks" along each toe and flatten the humped bead into a shallow U, without grinding the whole bead away.

### Cited Findings
- **SPEC (Lincoln).** Grind only enough to expose the "wagon tracks", the slag lines on each side of the convex bead. Don't grind the whole weld. The disc grinder cleans out slag and flattens the bead contour, and skipping it raises the risk of trapped wagon-track slag. — [Lincoln C2.420](https://pdfcoffee.com/welding-pressure-pipelines-amp-piping-systems-procedures-and-techniques-pdf-free.html)
- **Industry press.** A 1/8 in grinding wheel is used to make a "U" ready for the hot pass. Running a standard wheel over a hot root can make the wheel load up and glaze. — search summaries of [World Pipelines, "A clean sweep for welding"](https://www.worldpipelines.com/special-reports/22022024/a-clean-sweep-for-welding/amp/) and [Weiler multi-pass page](https://www.weilerabrasives.com/catalog/industry/Multi-Pass). These are abrasive-vendor content; the pages were not fetched.
- **FIELD (forum).** Some experienced welders skip the grinder by turning the hot-pass amps up to dig the wagon tracks out. — search summary of [AWS forum thread](https://app.aws.org/forum/topic_show.pl?tid=15769) (2008 to 2009 posts, anecdotal)
- **Hot pass risk after grinding.** Going too slowly on the hot pass can burn through the root where grinding thinned it. — search summary of [industrialmonitordirect article](https://industrialmonitordirect.com/blogs/knowledgebase/6010-open-root-3g-welding-fixing-sunk-spots-and-hot-pass-issues) (low-quality source)

### Inferences
- INFERENCE: grinding through the root (a see-through spot or a shiny thin area) means repair or a burn-through risk on the hot pass. In the game this is a fail state for the helper.
- INFERENCE: done right, the root looks like a bright, even, shallow U groove with both toes clean metal and no grey slag lines.
- INFERENCE: grinding must fit inside the hot-pass time limit (see the next section), so the helper has only a few minutes.

### Gaps
- No primary source gave how deep to grind in mm or a pass/fail look for grind-through.

## Hot pass (E8010)

### Takeaway
The hot pass starts within about 5 minutes of finishing the root (Lincoln's figure). API 1104 requires the procedure to set a maximum time. It runs hotter and faster than the root, 160 to 200 A, with 5/32 or 3/16 in rod, to float out wagon-track slag and to temper the root against hydrogen cracking.

### Cited Findings
- **SPEC (Lincoln).** Start the hot pass "as soon as possible after completely finishing the root pass, always within five minutes". — [Lincoln C2.420](https://pdfcoffee.com/welding-pressure-pipelines-amp-piping-systems-procedures-and-techniques-pdf-free.html)
- **SPEC (API 1104, second-hand).** When EXX10 or EXX11 rods are used, the procedure must state the maximum time between finishing the root bead and starting the second bead (clause 5.3.2.10 in the edition cited). Exceeding it breaks the procedure. The study guide links the rule to hydrogen in cellulosic roots. — [open-exam-prep API 1104 study guide](https://open-exam-prep.com/study-guides/aws-cwi-endorsement-api-1104/welding-procedure-qualification/wps-requirements)
- **SPEC (Lincoln).** Typical hot pass is 160 to 200 A with 5/32 or 3/16 in rod. The current must be high enough to burn out the wagon-track slag but not so high that it burns through the root. Higher current gives faster travel and better wagon-track cleaning, but more burn-through risk, especially at the top and bottom. Adjust with the fine control, not the tap. A 3/16 in rod at about 180 A tends to fill rather than dig. If a rod overheats and catches fire, stop and throw it away. — [Lincoln C2.420](https://pdfcoffee.com/welding-pressure-pipelines-amp-piping-systems-procedures-and-techniques-pdf-free.html)
- **SPEC (TWI).** The hot pass follows the root immediately. It refines the root and lowers the hydrogen cracking risk of cellulosic rods. — [TWI](https://www.twi-global.com/technical-knowledge/faqs/faq-what-is-stove-pipe-welding)
- **SPEC (data sheet).** Lincoln Pipeliner 8P+ (AWS E8010-P1, CSA W48 E55010-P1) runs on DC+ at 75 to 130 A (1/8 in), 100 to 185 A (5/32 in) and 140 to 225 A (3/16 in). It is designed for vertical-down out-of-position work. — search summary of [Lincoln Pipeliner 8P+ data](https://prodcd.lincolnelectric.com/en/products/fleetweld5p_smaw) (data sheet not opened directly)
- **FIELD (US crew).** Hot, fill and cover were all 3/16 in E8010. Bead 2 (hot pass) was logged at 148 to 185 A and 23 to 30 V. — [welding.com](https://welding.com/articles/precision-counts-on-pipeline-welds-but-speed-pays-the-bill/)

### Inferences
- INFERENCE: the hot pass is a fast, nearly straight drag with little or no weave, run at roughly 1.5 times root travel speed. On 12 in pipe that is perhaps 1 to 1.5 rods per side.
- INFERENCE: the Canadian rule (CSA Z662) is almost certainly also a "procedure sets the max time" rule. Five minutes is a common procedure value. Not confirmed.

### Gaps
- I could not reach CSA Z662 text for its root-to-hot-pass time rule.
- No source gave a hot-pass rod angle or travel speed in in/min.

## Fill and stripper passes

### Takeaway
Fills use 3/16 in E8010 at 160 to 200 A with a slight side-to-side weave so the bead wets into both walls. Strippers are short partial beads where the groove sits low, usually on the sides of the pipe (Lincoln says 2 to 5 o'clock). They bring the groove up level before the cap.

### Cited Findings
- **SPEC (Lincoln).** Fill is usually 3/16 in rod at 160 to 200 A, with a slight side-to-side weave so the bead wets into the side walls. Fill to flush or slightly below flush. — [Lincoln C2.420](https://pdfcoffee.com/welding-pressure-pipelines-amp-piping-systems-procedures-and-techniques-pdf-free.html)
- **SPEC (Lincoln), strippers.** Usually needed only from 2 to 5 o'clock, to fill hollow areas up to flush before the cap. Use 5/32 or 3/16 in rod, and lower current may be used instead of high travel speed. — [Lincoln C2.420](https://pdfcoffee.com/welding-pressure-pipelines-amp-piping-systems-procedures-and-techniques-pdf-free.html)
- **SPEC (Lincoln), pass counts.** 5/16 in wall takes 4 passes, 3/8 in takes 5 and 1/2 in takes 7. — [Lincoln C2.420](https://pdfcoffee.com/welding-pressure-pipelines-amp-piping-systems-procedures-and-techniques-pdf-free.html)
- **FIELD.** On about 0.35 in wall there were 5 beads: root, hot, fill 1, fill 2 and cover. Beads 3 and 4 were logged at 175 to 186 A and 148 to 192 A. — [welding.com](https://welding.com/articles/precision-counts-on-pipeline-welds-but-speed-pays-the-bill/)
- **SPEC (TWI).** The sequence is root, hot pass, filler runs, stripper runs, cap. — [TWI](https://www.twi-global.com/technical-knowledge/faqs/faq-what-is-stove-pipe-welding)

### Inferences
- INFERENCE: the side areas run low because metal sags and travel is fastest on the vertical part of the pipe. The task's "4 to 5 and 7 to 8 o'clock" for strippers fits Lincoln's 2 to 5 o'clock on one side, mirrored at 7 to 10 on the other.
- INFERENCE: for a game on 8 to 16 in pipe with about 0.25 to 0.375 in wall, use root, hot, 1 or 2 fills, strippers only where needed, then the cap.

### Gaps
- No source gave fill weave width or travel speed in numbers.

## Cap pass

### Takeaway
The cap uses 3/16 in E8010 at lower current than the fills, about 140 to 150 A per Lincoln, with a weave that overlaps each bevel edge. API 1104 says the finished face should be about 1/8 in wider than the original groove and no more than 1/16 in above the pipe surface, and never below it. Whether those two figures are hard limits is debated.

### Cited Findings
- **SPEC (Lincoln).** The cap is run at lower current than the fills, "as low as 140 amps with a 3/16 in (5.0 mm) electrode". 150 A with 3/16 in can lay "a uniform bead all the way around the pipe". — [Lincoln C2.420](https://pdfcoffee.com/welding-pressure-pipelines-amp-piping-systems-procedures-and-techniques-pdf-free.html)
- **FIELD.** Bead 5 (cover) was logged at 140 to 175 A and 23 to 28 V. — [welding.com](https://welding.com/articles/precision-counts-on-pipeline-welds-but-speed-pays-the-bill/)
- **SPEC (API 1104, second-hand quote).** "At no point shall the crown surface fall below the outside surface of the pipe, nor should it be raised above the parent metal by more than 1/16 in. (1.6 mm)." Posters disagree whether the 1/16 in is a requirement or a recommendation. Some company specs cap height at 0.100 or 0.125 in. — [Eng-Tips thread](https://www.eng-tips.com/threads/api-1104-minimum-weld-reinforcement-cap-height.343676)
- **SPEC (API 1104, second-hand).** The face "should be approximately 1/8 in. wider than the width of the original groove" ("should", not "shall"). — [AWS forum](https://app.aws.org/forum/topic_show.pl?pid=274872) (search summary)
- **FIELD (forum).** Caps are often weaved, and many use 3/16 in rod. — search summary of [AWS forum](https://app.aws.org/forum/topic_show.pl?pid=25759)

### Inferences
- INFERENCE: 1/8 in wider overall means about 1/16 in of overlap onto each bevel edge, which matches the brief.
- INFERENCE: a good cap shows even, closely spaced ripples ("stacked dimes"), flat to slightly crowned, with both toes wetted in. Undercut, a groove melted into the pipe at the toe, comes from too much current, dwelling in the middle, or a weave that doesn't pause at the edges.

### Gaps
- No source gave an API 1104 undercut depth or length limit. These exist in the code's visual and radiographic acceptance sections, but I couldn't read the scanned text.

## Interpass cleaning (wire wheels, chipping, slag)

### Takeaway
Root: grind with a disc. Every later pass: power wire brush, or a hand brush, to remove slag, plus spot grinding of high starts or stops. The finished cap gets a brush pass. Cellulosic slag is thin and fast-freezing, so it comes off easily.

### Cited Findings
- **FIELD.** The helper grinds the root, then power- or hand-brushes all later passes. Dirty bevels are ground clean before welding. — [welding.com](https://welding.com/articles/precision-counts-on-pipeline-welds-but-speed-pays-the-bill/)
- **SPEC (TWI).** Cellulosic coating gives a high burn-off rate and a fast-freezing slag. — [TWI](https://www.twi-global.com/technical-knowledge/faqs/faq-what-is-stove-pipe-welding)
- **Vendor.** Abrasive makers (Weiler) sell pipeline-specific thin grinding wheels and stringer-bead (knotted) wire wheels for multi-pass cleaning. — [Weiler multi-pass](https://www.weilerabrasives.com/catalog/industry/Multi-Pass) (search listing only; marketing source)

### Inferences
- INFERENCE (trade knowledge): a 4.5 in grinder with a narrow knotted stringer-bead wheel cleans between passes. Cellulosic slag flakes and pops off in thin glassy grey-black chips, often with a tink sound, and sometimes peels off by itself as it cools. "Slag islands" left in low spots or along the toes have to be picked out with the wheel edge or a chipping hammer.

### Gaps
- No primary source on wheel diameter, or on the sound or look of slag release.

## Sounds, smells, sparks, stub handling, rod storage, arc blow

### Takeaway
Cellulosic rods are not oven-baked. They need their coating moisture to run properly, and drying can damage them. Lincoln's arc-blow remedy is side pressure on the rod against the blow. Sensory detail (sound, smell) is almost entirely undocumented in citable sources.

### Cited Findings
- **SPEC (TWI).** Cellulosic electrodes "do not require drying". — [TWI](https://www.twi-global.com/technical-knowledge/faqs/faq-what-is-stove-pipe-welding)
- **Manufacturer (ESAB).** Cellulosic rods usually aren't kept in a holding oven, because moisture pick-up generally has no effect on how they run. — [ESAB, storing and redrying stick electrodes](https://esab.com/us/nam_en/esab-university/blogs/storing-and-redrying-stick-electrodes-the-right-way/)
- **Research (Lincoln paper).** Cellulosic coverings "require much higher covering moisture levels for proper operation" than low-hydrogen rods. The study stored E8010 rods at -40 to 66 °C for up to 196 h. A forum discussion adds that heated rod ovens can cause coating breakdown, spalling and blistering, and arc stability issues. — [Weaver, cellulosic storage paper (AWS attachment)](https://app.aws.org/mwf/attachments/97/261697/Cellulosicstorageweldproperties-WeaverOg.pdf); [materials-welding group](https://groups.google.com/d/msgid/materials-welding/672D2E56-43BC-4AE9-8B4B-ED48562CB124%40gmail.com) (search summaries)
- **SPEC (Lincoln), arc blow.** Preferred: put side pressure on the electrode against the blow. Less desirable: point the electrode against it, which can cause internal undercut. — [Lincoln C2.420](https://pdfcoffee.com/welding-pressure-pipelines-amp-piping-systems-procedures-and-techniques-pdf-free.html)
- **SPEC (Lincoln), stubs.** Electrode-consumption tables assume 4 in stubs. Slow root or hot-pass travel can raise 5/32 in rod use by up to 50%. — [Lincoln C2.420](https://pdfcoffee.com/welding-pressure-pipelines-amp-piping-systems-procedures-and-techniques-pdf-free.html)
- **FIELD.** Arc strikes outside the bevel are cut out with a torch and the joint redone. About 10 to 15 welds were cut out on that spread. — [welding.com](https://welding.com/articles/precision-counts-on-pipeline-welds-but-speed-pays-the-bill/)

### Inferences
- INFERENCE: the cellulosic arc is loud, forceful and smoky, with a sharp crackle. The burning coating smells of burnt wood or paper. Sparks and spatter are heavy compared with 7018.
- INFERENCE: the rod can is kept closed and out of the rain, not heated. Stubs (about 2 to 4 in) go into a stub can or bucket, and the helper keeps them off the right-of-way.
- INFERENCE: other common arc-blow fixes are moving the ground clamp, wrapping the ground cable around the pipe, or degaussing. Not sourced here.

### Gaps
- No citable description of arc sound, smell, or what the puddle looks like through the lens.

## Typical timings, rods per side

### Takeaway
The only sourced timing numbers are root travel of about 12 in/min (one rod per minute), hot pass within 5 minutes of root completion, and over 100 joints per good day for a whole spread. Per-pass minutes for 8 to 16 in pipe must be inferred.

### Cited Findings
- **SPEC (Lincoln).** Root takes about 1 min per rod, about 12 in/min. — [Lincoln C2.420](https://pdfcoffee.com/welding-pressure-pipelines-amp-piping-systems-procedures-and-techniques-pdf-free.html)
- **SPEC (TWI).** Root runs at 250 to 300 mm/min. — [TWI](https://www.twi-global.com/technical-knowledge/faqs/faq-what-is-stove-pipe-welding)
- **SPEC (Lincoln).** The hot pass starts within 5 minutes of the root. — [Lincoln C2.420](https://pdfcoffee.com/welding-pressure-pipelines-amp-piping-systems-procedures-and-techniques-pdf-free.html)
- **FIELD.** "A good day" is more than 100 joints for the spread. — [welding.com](https://welding.com/articles/precision-counts-on-pipeline-welds-but-speed-pays-the-bill/)

### Inferences
- INFERENCE: on 12 in pipe (about 20 in per side) with two welders, the root takes about 2 to 3 minutes including rod changes. Grinding takes about 2 to 3 minutes. The hot pass takes about 1.5 to 2 minutes. Each fill takes about 2 to 3 minutes plus 1 to 2 minutes of brushing. The cap takes about 3 to 4 minutes. A ten-hour day at 100 joints works out to about 6 minutes per joint per station, which fits each crew doing one or two passes per joint.

### Gaps
- No source gave measured per-pass minutes for 8 to 16 in mainline.

## Welder marking (welder ID, weld number)

### Takeaway
Each welder has a number, and it is written on the pipe beside the joint so flaws found by X-ray can be traced to that welder.

### Cited Findings
- **FIELD.** Every joint must pass visual and X-ray inspection under API 1104. Each welder is given a number, which is written on the pipe beside the joint. A bad weld can cost $10,000 to $15,000 in crew and machine time. — [welding.com](https://welding.com/articles/precision-counts-on-pipeline-welds-but-speed-pays-the-bill/)

### Inferences
- INFERENCE: numbers are written with a paint stick or paint marker, with one ID per pass or per crew position, next to the weld number in the tally sheet. Not confirmed.

### Gaps
- No source on the marking tool or the exact format (pass-by-pass welder IDs, weld or joint number, Alberta practice).
