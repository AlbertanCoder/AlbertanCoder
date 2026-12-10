# Visual inspection, defects, repairs and tool kit for a cross-country pipeline girth weld (8 to 16 inch, SMAW downhill, cellulosic)

Labels used throughout: **[SPEC]** = written requirement in a code or company spec (source given). **[FIELD]** = field practice reported by welders/vendors. **[INFERENCE]** = my reasoning or general welding knowledge not verified by a source in this run. **[US]** = US practice/regulation.

Source quality warning: the official API 1104 and CSA Z662 texts are paywalled and were not read directly. API 1104 numbers below come from a third-party CWI study guide (open-exam-prep.com, stated as API 1104 22nd edition, 2021) and Scribd/SlideShare uploads; numbers differ between editions. CSA Z662 content comes from Canadian company specs filed with the Canada Energy Regulator (CNRL 2009, Trans-Northern 2007) that quote or apply Z662. Treat all limits as "good enough for a game", not for real inspection.

---

## 1. Defects: what they look like, what causes them, and API 1104 / CSA Z662 limits

### Takeaway
API 1104 section 9 gives simple length rules a game can use directly: root-type defects (IP, IF) fail at more than 1 inch in any 12 inches; high-low penetration and cold lap fail at more than 2 inches; slag lines fail at more than 2 inches; burn-through fails at more than 1/4 inch; any crack fails except a crater crack of 5/32 inch or less; a pile-up of everything fails at more than 2 inches per 12 inches or 8% of the weld. CNRL's Alberta spec defers to CSA Z662 and is stricter in sour service (no IP, no lack of fusion, no cracks at all).

### Cited Findings

**Acceptance limits, API 1104 22nd ed. (2021), as given by a study guide [SPEC, secondary source]**
- **IP, incomplete penetration without high-low (9.3.1):** root faces left unfilled at the inside surface. Defect if one indication is over 1 in (25 mm), or if the total is over 1 in in any 12 in (300 mm), or over 8% of a weld shorter than 12 in. Causes listed: too little heat, travel too fast, land too thick or gap too narrow, wrong rod angle, rod too big for the joint. — [open-exam-prep, IP](https://open-exam-prep.com/study-guides/aws-cwi-endorsement-api-1104/acceptance-standards/incomplete-penetration)
- **IPD, inadequate penetration due to high-low (9.3.2):** one root edge unbonded because the two pipes are misaligned. Defect if one indication over 2 in (50 mm) or total over 3 in (75 mm) per 12 in. Causes listed: pipe out-of-round, wall mismatch, poor clamp practice, **clamp released too early**. — [open-exam-prep, IP](https://open-exam-prep.com/study-guides/aws-cwi-endorsement-api-1104/acceptance-standards/incomplete-penetration)
- Older-edition notes on Scribd/SlideShare give the same 1 in individual / 1 in per 12 in for IP and 2 in / 3 in per 12 in for IPD, so these numbers are stable across editions. — [SlideShare, RT acceptance](https://de.slideshare.net/mujiqc/rt-acceptance); [Scribd API 1104 deck](https://www.scribd.com/presentation/443815243/2-API-1104)
- **IF, incomplete fusion (9.3.4), open to the surface at root or cap:** defect if over 1 in, or over 1 in per 12 in, or over 8%. On film: thin dark line parallel to the weld edge, one straight side (the bevel face). — [open-exam-prep, IF and BT](https://open-exam-prep.com/study-guides/aws-cwi-endorsement-api-1104/acceptance-standards/incomplete-fusion-and-burnthrough)
- **IFD, incomplete fusion due to cold lap (9.3.5), buried, not open to surface:** defect if over 2 in, or over 2 in per 12 in, or over 8%. On film: faint wavy dark shadow along a pass boundary. — [open-exam-prep, IF and BT](https://open-exam-prep.com/study-guides/aws-cwi-endorsement-api-1104/acceptance-standards/incomplete-fusion-and-burnthrough)
- **Internal concavity / suck-back (9.3.6):** root fused to both bevels but its centre sits below the pipe ID. Any length is acceptable if its film darkness is no darker than the thinnest nearby pipe wall; darker areas are defects. Visual rule (9.8): defect if the concavity depth is greater than the cap height at that spot. — [open-exam-prep, IF and BT](https://open-exam-prep.com/study-guides/aws-cwi-endorsement-api-1104/acceptance-standards/incomplete-fusion-and-burnthrough)
- **Burn-through (9.3.7), pipe 2.375 in OD and up:** a defect when darker than the thinnest nearby pipe wall and any of: biggest dimension over 1/4 in (6 mm); biggest dimension over the wall thickness; or several burn-throughs adding to over 1/2 in (13 mm) in any 12 in. — [open-exam-prep, IF and BT](https://open-exam-prep.com/study-guides/aws-cwi-endorsement-api-1104/acceptance-standards/incomplete-fusion-and-burnthrough)
- **Slag, elongated ESI / "wagon tracks" (9.3.8):** defect if one over 2 in (50 mm), total over 2 in per 12 in, or wider than 1/16 in (1.6 mm). Two parallel lines about one root-bead width apart count as one indication unless either line is over 1/32 in (0.8 mm) wide. — [open-exam-prep, slag and HB](https://open-exam-prep.com/study-guides/aws-cwi-endorsement-api-1104/acceptance-standards/slag-inclusions-and-hollow-bead)
- **Slag, isolated ISI (9.3.8):** defect if total over 1/2 in (13 mm) per 12 in, any wider than 1/8 in (3 mm), or more than four at the 1/8 in width in 12 in. All slag together: defect if over 8% of weld length. — [open-exam-prep, slag and HB](https://open-exam-prep.com/study-guides/aws-cwi-endorsement-api-1104/acceptance-standards/slag-inclusions-and-hollow-bead)
- **Hollow bead / "wormhole" (9.3.9.3):** long porosity running down the centre of the root bead. Defect if one over 1 in (25 mm), total over 2 in per 12 in, or over 8%. The study guide says the single-indication limit was relaxed from 1/2 in in the older (21st) edition, which matches older Scribd notes showing 1/2 in. — [open-exam-prep, slag and HB](https://open-exam-prep.com/study-guides/aws-cwi-endorsement-api-1104/acceptance-standards/slag-inclusions-and-hollow-bead); [Scribd API 1104 deck](https://www.scribd.com/presentation/443815243/2-API-1104)
- **Scattered porosity (9.3.9.2):** a single pore is a defect if bigger than 1/8 in (3 mm) or 25% of wall, whichever is smaller (on 1/4 in wall that is 1/16 in). Spread of pores must not exceed the density charts (Figure 20 for wall up to 1/2 in). The 22nd edition dropped the separate cluster-porosity limit (was 1/2 in cluster diameter). Causes listed: moisture, oil, rust or paint on the bevel; **damp rods**; wind; long arc. — [open-exam-prep, porosity](https://open-exam-prep.com/study-guides/aws-cwi-endorsement-api-1104/acceptance-standards/gas-porosity)
- **Cracks (9.3.10):** any crack of any size or place is a defect, except a crater (star) crack no longer than 5/32 in (4 mm). — [open-exam-prep, undercut and crater cracks](https://open-exam-prep.com/study-guides/aws-cwi-endorsement-api-1104/acceptance-standards/undercutting-and-crater-cracks); [open-exam-prep, cracks](https://open-exam-prep.com/study-guides/aws-cwi-endorsement-api-1104/acceptance-standards/cracks-and-aoi)
- **Undercut, visual/gauge (9.7, Table):** deeper than 1/32 in (0.8 mm) or 12.5% of wall (whichever smaller) = not allowed at any length; between 1/64 in (0.4 mm) and 1/32 in = allowed up to 2 in per 12 in or 1/6 of the weld, whichever smaller; 1/64 in or less = fine at any length. External and internal undercut are added together on film (9.3.11). If a gauge reading and film disagree, the gauge wins. — [open-exam-prep, undercut](https://open-exam-prep.com/study-guides/aws-cwi-endorsement-api-1104/acceptance-standards/undercutting-and-crater-cracks); the 1/64–1/32 in, 2 in per 12 in rule is confirmed by a US regulator interpretation [US] — [PHMSA interpretation](https://www.phmsa.dot.gov/node/43716)
- **Accumulation of imperfections (9.3.12):** everything except IPD and undercut, added up: defect if over 2 in in any 12 in, or over 8% of the weld. — [open-exam-prep, cracks and AOI](https://open-exam-prep.com/study-guides/aws-cwi-endorsement-api-1104/acceptance-standards/cracks-and-aoi)
- An older Scribd/SlideShare summary lists a misalignment limit of 1/16 in (1.59 mm) and another of 3 mm, showing editions disagree on high-low. — [SlideShare, RT acceptance](https://de.slideshare.net/mujiqc/rt-acceptance)

**Alberta / CSA Z662 company practice [SPEC, company]**
- CNRL (Alberta operator) 2009 pipeline welding spec: defects found by NDT "shall not exceed the limits" of CNRL line class specs and CSA Z662, "where differences exist the more rigorous limits shall apply." Max internal high-low 2.4 mm (3/32 in) or 25% of thinner wall, whichever is less. Tack welds that crack must be removed. — [CNRL Pipeline Welding Specifications 2009, sections 3.5.4, 3.5.6, 3.9.1](https://docs2.cer-rec.gc.ca/ll-eng/llisapi.dll/fetch/2000/90464/90552/778495/778332/777802/A2K5D7_-_CNRL_Pipeline_Welding_Specifications_2009.pdf?nodeid=777845&vernum=1)
- CNRL sour service: cracks not permitted (cut out whole weld); IP and lack of fusion "not permitted" (gouge or grind and re-weld; no internal back welding); undercut next to root max 0.8 mm (1/32 in) deep and 50 mm long, separated by 155 mm (6 in) of sound weld. — [CNRL spec 3.12.2 to 3.12.4](https://docs2.cer-rec.gc.ca/ll-eng/llisapi.dll/fetch/2000/90464/90552/778495/778332/777802/A2K5D7_-_CNRL_Pipeline_Welding_Specifications_2009.pdf?nodeid=777845&vernum=1)
- CSA Z662 clause 7.10.6.1 (quoted by a company spec): unacceptable welds "shall be removed, or repaired as specified in Clause 7.12." — [Search summary of CER-filed specs; Z662:23 TOC](https://store.accuristech.com/products/preview/2568302)

**What it looks like on film [SPEC-adjacent, radiographer references]**
- Wagon tracks: parallel or single dark lines, irregular width, slightly wandering along the weld. Burn-through: a localized dark spot with fuzzy edges at the root, often wider than the root image, usually not long. Internal concavity: an elongated irregular dark band with fuzzy edges in the centre of the weld image (looks like a burn-through; check root geometry). — [GE Radiographer's Weld Interpretation Reference (SlideShare copy)](https://www.slideshare.net/slideshow/radiographersweldinterpretationreference/62735956)

### Inferences
Defect-to-cause table for the game. Causes marked with a source come from the findings above; the rest are general welding knowledge **[INFERENCE]**, not checked against a source in this run.

| Defect | Eye (cap / inside if visible) | Film | Player mistake that should trigger it |
|---|---|---|---|
| Burn-through | hole or sag with icicles inside the pipe | dark blob at root, fuzzy edge | amps too high on root, rod too slow, gap too wide [INFERENCE] |
| Internal concavity (suck-back) | root sunk below pipe ID, seen only from inside | dark band down the centre | gap too wide, root ground too thin, too hot at bottom (6 o'clock) [INFERENCE] |
| IP | not visible from outside; unfused root faces from inside | straight dark line in centre | amps low, travel fast, land too thick / gap too tight, wrong angle (sourced) |
| IPD (high-low) | step at the root | dark line on one side, with a density step | bad line-up, out-of-round pipe, **clamp pulled early** (sourced) |
| IF | groove/bevel edge visible at cap | thin dark line at weld edge, one straight side | amps low, rod angle wrong, travel fast, dirty bevel [INFERENCE] |
| IFD (cold lap) | not visible | faint wavy shadow between passes | cold pass laid over slag/convex hot pass, amps low [INFERENCE] |
| ESI / wagon tracks | none | twin dark lines either side of root | hot pass late or too cold, root not ground/"wagon tracks" left from root undercut, poor cleaning [INFERENCE; well known field cause] |
| ISI | none | short dark irregular spots | poor brushing between fill passes, stop/start not cleaned [INFERENCE] |
| Scattered porosity | pinholes on cap | small round dark dots | **wet rods**, dirty bevel, wind, long arc (sourced) |
| Hollow bead | none | long dark line down root centre | travel too fast on root, contaminated bevel, wrong amps [INFERENCE] |
| Crater crack | star crack at a stop | small star/line at a crater | stop not feathered/filled; rod snatched off [INFERENCE] |
| Hydrogen / delayed crack | may appear hours later | fine dark line, sharp ends | cold pipe (no preheat), wet rod, hot pass late, pipe moved/lowered too soon [INFERENCE] |
| External undercut | groove along cap toe, check with gauge | dark line at cap edge | amps high, weave not paused at edges, travel fast [INFERENCE] |
| Internal undercut | groove beside root inside | dark lines either side of root | root amps high [INFERENCE] |
| Excess reinforcement / underfill | cap too high / below pipe surface | lighter / darker band | too many / too few fill passes, wrong cap rod speed [INFERENCE] |
| Arc strike | small burn spot off the weld | may not show | striking rod on pipe outside the bevel [INFERENCE] |
| Spatter | beads stuck to pipe | not a radiograph item | amps high, long arc; cosmetic, brushed/ground off [INFERENCE] |

- The rules reduce nicely to three game numbers: "1 inch rule" (IP, IF), "2 inch rule" (IPD single, IFD, ESI, hollow-bead total, accumulation), and "zero" (cracks). [INFERENCE from cited limits]

### Gaps
- Official API 1104 and CSA Z662 text not read (paywalled). CSA Z662 clause 7.11 acceptance table numbers were not found; Z662 is generally understood to closely track API 1104, but that is unconfirmed here.
- No source found in this run for limits on cap reinforcement height, underfill, arc burns, or spatter (study-guide page said it did not cover them).
- The NCPWB radiograph interpretation PDF returned 403, so film descriptions for cracks, hollow bead, undercut, and porosity rely on the GE reference summary only.

---

## 2. Visual inspection by welder, helper and inspector

### Takeaway
Visual check is about the cap: even, symmetrical, no surface defects, undercut gauged against the 1/64 / 1/32 in thresholds, inside of root looked at where reachable; preheat checked with temperature crayons.

### Cited Findings
- CNRL spec: finished weld "shall present a uniform and workman-like appearance and shall be symmetrical to the centre line of the weld" and "be free from surface discontinuities." — [CNRL spec 3.8.2–3.8.3](https://docs2.cer-rec.gc.ca/ll-eng/llisapi.dll/fetch/2000/90464/90552/778495/778332/777802/A2K5D7_-_CNRL_Pipeline_Welding_Specifications_2009.pdf?nodeid=777845&vernum=1)
- CNRL: bevel plus 2 in either side must be free of dirt, grease, scale, oxide, paint, grit before welding. — [CNRL spec 3.5.1](https://docs2.cer-rec.gc.ca/ll-eng/llisapi.dll/fetch/2000/90464/90552/778495/778332/777802/A2K5D7_-_CNRL_Pipeline_Welding_Specifications_2009.pdf?nodeid=777845&vernum=1)
- Undercut depth by gauge (mechanical) overrides film reading. — [open-exam-prep, undercut](https://open-exam-prep.com/study-guides/aws-cwi-endorsement-api-1104/acceptance-standards/undercutting-and-crater-cracks)
- Internal concavity is a visual defect if deeper than the cap height at that spot (9.8). — [open-exam-prep, IF and BT](https://open-exam-prep.com/study-guides/aws-cwi-endorsement-api-1104/acceptance-standards/incomplete-fusion-and-burnthrough)
- Preheat temperature "shall be checked with temperature sensitive crayons, or by other approved methods" (i.e. Tempilstiks). — [CNRL spec 3.6.5](https://docs2.cer-rec.gc.ca/ll-eng/llisapi.dll/fetch/2000/90464/90552/778495/778332/777802/A2K5D7_-_CNRL_Pipeline_Welding_Specifications_2009.pdf?nodeid=777845&vernum=1)
- Each pass must be cleaned by power or hand tool to remove all slag before the next pass; no pass may start at the same point as the previous pass (stagger starts). — [Trans-Northern Engineering Procedures, WPS sheets](https://docs2.cer-rec.gc.ca/ll-eng/llisapi.dll/3390540/A88438-18_Engineering_Procedures_Section_9_Welding_Procedure_-_A5X9W4.pdf?func=doc.Fetch&nodeid=3390540)

### Inferences
- Typical gauge kit: a cap/undercut gauge (e.g. "Bridge Cam" or a simple undercut gauge), a hi-lo gauge for line-up offset, a flashlight and inspection mirror to look into the pipe at the root where reachable. [INFERENCE, common inspector tools; not sourced here]
- Before the X-ray crew arrives the cap is brushed clean of slag and spatter so surface marks are not mistaken for defects on film. [INFERENCE]

### Gaps
- No source found giving a cap reinforcement height limit (common practice is about 1/16 in max, but unverified here) or cap width rule.

---

## 3. NDT on the mainline and how results reach the crew; weld numbering

### Takeaway
In Alberta operator specs, 100% of field girth welds are radiographed around their full circumference (may drop to no less than 15% on low-pressure non-sour lines). Repairs are numbered as the original weld plus R1, R2; cut-outs get a C/O or CO suffix; conventions are project-specific.

### Cited Findings
- CNRL: "100% of field butt welds shall be radiographed for 100% of their circumference." For non-sour low-pressure lines the engineer may allow less, "but not less than 15%", spread over daily production and covering every welder. — [CNRL spec 3.9.2](https://docs2.cer-rec.gc.ca/ll-eng/llisapi.dll/fetch/2000/90464/90552/778495/778332/777802/A2K5D7_-_CNRL_Pipeline_Welding_Specifications_2009.pdf?nodeid=777845&vernum=1)
- Sour service: 100% radiography; repair film "will accompany the original film as proof that the repair has been made successfully." — [CNRL spec 3.12.1.1, 3.12.2.1](https://docs2.cer-rec.gc.ca/ll-eng/llisapi.dll/fetch/2000/90464/90552/778495/778332/777802/A2K5D7_-_CNRL_Pipeline_Welding_Specifications_2009.pdf?nodeid=777845&vernum=1)
- Each welder gets a unique identification symbol, applied "by the use of documented weld maps"; die-stamping is not allowed. — [CNRL spec 3.3.8](https://docs2.cer-rec.gc.ca/ll-eng/llisapi.dll/fetch/2000/90464/90552/778495/778332/777802/A2K5D7_-_CNRL_Pipeline_Welding_Specifications_2009.pdf?nodeid=777845&vernum=1)
- Repair numbering: a first repair on weld 25 is W25R1; a repaired tie-in is W25T1R1; cut-out replacement welds take the original number plus C/O 1, C/O 2. — [Pipeline weld joint/radiograph film numbering system (Scribd)](https://www.scribd.com/document/383646680/Pipeline-Weld-Joint-Ragiograph-Film-Numbering-System); same W5-R1 style — [materialwelding.com weld map guide](https://materialwelding.com/how-to-make-a-weld-map-or-weld-mapping/)
- Weld logs keep one row per weld plus a separate row per repair, tied back to the original (e.g. RT-104-R1). — [Veriweld pipeline weld log](https://veriweld.com/pipeline-weld-log)
- The numbering format is not standardised across industry; check the project spec. — [projectmaterials weld mapping](https://blog.projectmaterials.com/quick-answers/materials/what-is-weld-mapping/)
- AUT, if used, has its own screen: any single indication taller than 1/4 of wall is a defect (9.6.2.1). — [open-exam-prep, cracks and AOI](https://open-exam-prep.com/study-guides/aws-cwi-endorsement-api-1104/acceptance-standards/cracks-and-aoi)

### Inferences
- On 8–16 in mainline the usual method is an X-ray crawler run inside the pipe giving a single-wall panoramic shot of the whole weld; gamma (Ir-192) panoramic or double-wall shots are used at tie-ins where a crawler cannot reach. Film read that evening/overnight; the crew gets a repair list the next morning with weld number and location by clock position or inches from top-dead-centre ("repair at 4 o'clock", "6 in from TDC on the downstream side"). [INFERENCE / FIELD lore, not sourced in this run]
- Film location markers ("0" at top-dead-centre, numbers around the weld in the direction of flow) let the interpreter give positions in inches from zero. [INFERENCE]

### Gaps
- No source found describing crawler vs gamma use, film turnaround time, or the format of a repair sheet. No digital radiography (DR/CR) adoption info gathered.

---

## 4. Repair procedure

### Takeaway
Repairs need owner authorization; grind (or arc-gouge then grind) until the defect is fully gone, minimum repair length 50 mm (2 in) in CNRL's Alberta spec, preheat the repair to at least 120 °C (max 200 °C), re-weld, re-shoot by the same method. Cracks in sour service, or failed crack repairs under API 1104, mean a cut-out (a cylinder of pipe containing the weld is removed and two new welds are made).

### Cited Findings
- CNRL: repairs only with company authorization; "defect shall be entirely removed"; "length of repair welds shall be at least 50 mm"; re-inspected by the same method; if the repair fails, "welds shall be completely removed by cutting a cylinder containing the repaired welds" or, with CNRL authorization, further repairs. Repair preheat at least 120 °C (248 °F), nothing above 200 °C (392 °F). — [CNRL spec 3.10.1](https://docs2.cer-rec.gc.ca/ll-eng/llisapi.dll/fetch/2000/90464/90552/778495/778332/777802/A2K5D7_-_CNRL_Pipeline_Welding_Specifications_2009.pdf?nodeid=777845&vernum=1)
- CNRL sour service: slag and porosity removed "by carbon arc gouging or grinding and the area re-welded"; cracks removed by cutting out the entire weld. — [CNRL spec 3.12](https://docs2.cer-rec.gc.ca/ll-eng/llisapi.dll/fetch/2000/90464/90552/778495/778332/777802/A2K5D7_-_CNRL_Pipeline_Welding_Specifications_2009.pdf?nodeid=777845&vernum=1)
- Trans-Northern (for in-service sleeve repair welds, not new mainline): repairs per CSA Z662-03 clause 7.12; cracks cut out as cylinders; defects removed to clean metal, slag wire-brushed; repair area plus 150 mm preheated to 120–200 °C; minimum repair length 150 mm. — [Trans-Northern Engineering Procedures 9.6.3.9](https://docs2.cer-rec.gc.ca/ll-eng/llisapi.dll/3390540/A88438-18_Engineering_Procedures_Section_9_Welding_Procedure_-_A5X9W4.pdf?func=doc.Fetch&nodeid=3390540)
- CSA Z662:23 clause 7.12 has sub-clauses for authorization of repairs (7.12.2), repair procedures (7.12.3) and removal of cracks (7.12.5). — [CSA Z662:23 preview](https://store.accuristech.com/products/preview/2568302)
- API 1104 22nd ed. section 10 (study guide): crack repair needs authorization and a qualified crack-repair procedure; cut-out required if cracks total over 8% of weld length or after any failed crack repair (no double repair of a crack). Excavate by grinding, machining or air carbon arc gouging, then grind gouged cavities to bright metal; cavity walls sloped, root radius at least 1/8 in, ends tapered no steeper than 3:1. Preheat per repair procedure, at least the production preheat. Re-inspect the full repair plus at least 2 in beyond each end, by the original method. — [open-exam-prep, cracks](https://open-exam-prep.com/study-guides/aws-cwi-endorsement-api-1104/acceptance-standards/cracks-and-aoi); [open-exam-prep, defect removal](https://open-exam-prep.com/study-guides/aws-cwi-endorsement-api-1104/repair-and-documentation/defect-removal-and-reinspection)
- Caution: that study page also mentions low-hydrogen rods and a 24 hour delay before re-inspection; these appear to be general/company practices, not clause text. — [open-exam-prep, defect removal](https://open-exam-prep.com/study-guides/aws-cwi-endorsement-api-1104/repair-and-documentation/defect-removal-and-reinspection)
- [US] 49 CFR 192 says a weld must be removed if it has a crack over 2 in long or one that penetrates the root or second bead; PHMSA letters describe a general bar on double repairs (a second repair may be allowed from the opposite side if it does not touch the first). — [PHMSA PI-83-0109](https://www.phmsa.dot.gov/regulations/title49/interp/pi-83-0109); [PHMSA PI-76-053](https://www.phmsa.dot.gov/regulations/title49/interp/pi-76-053)

### Inferences
- Game flow: repair sheet says weld number + clock position + length → helper marks the spot with a paint stick → preheat with torch, check with crayon → grind with 1/8 in pipeline disc until clean metal (for root defects, grind right through to the root) → welder refills root/hot/fill/cap in that section → weld renamed e.g. "W25R1" → re-shot. Fail again → cut-out ("W25 C/O 1"), two new welds. Crack → straight to cut-out (strictest Alberta sour practice). [INFERENCE built on the cited rules]

### Gaps
- Exact CSA Z662 7.12 text (minimum repair length, repair count, whether cracks may be repaired on non-sour lines) not obtained.

---

## 5. Tool kit with sizes (rig, welder, helper) and PPE

### Takeaway
A pipeline welding rig is a 3/4 to 1 ton 4x4 diesel pickup carrying a crosswise-mounted engine-drive DC welder (Lincoln SA-200 / Pipeliner 200D / Miller Big Blue / PipePro class), about 100 ft of leads, two 4–4.5 in and two 7–9 in grinders, torches, and a flip-front pipeliner hood with a shade 10 lens.

### Cited Findings
- **Truck:** "most pipeline rigs are 1 ton trucks 4 wheel drive diesel"; others say at least 3/4 ton; welder often mounted crossways behind the cab. [FIELD] — [WeldTalk "Pipe Line Rig"](https://weldtalk.hobartwelders.com/forum/welding-projects-conversations-by-community/off-road-trucks/21011-pipe-line-rig); [Welding Tips and Tricks forum](https://www.forum.weldingtipsandtricks.com/viewtopic.php?t=6935)
- **Welder:** Lincoln Pipeliner 200D: diesel, pure DC generator, 40–300 A output, rated 200 A / 40 V at 60% duty, 1,750 W DC auxiliary power from one 120 V outlet (15 A), remote output control up to 100 ft; marketed for cross-country pipeline, maintenance and repair. Distributor note: pure DC arc preferred by pipeliners. — [Lincoln Pipeliner 200D spec sheet](https://www.gasandsupply.com/docs/LIN_e6132.pdf); [J&R Welding Supply sheet](https://jandrweldingsupply.com/store/PDF/PIPE200D.pdf)
- Welders named by a pipeliner: SA-200, PipePro, Big Blue 300, 300D, Pipeliner 200D, Classic, Vantage; prefers SA-200 ("weld the best"), but SA-200 can burn "a tank of gas a day" and DC auxiliary power can be a problem for tools. [FIELD] — [Welding Tips and Tricks forum](https://www.forum.weldingtipsandtricks.com/viewtopic.php?t=6935)
- **Leads and accessories:** 100 ft of leads and hoses, extension cord, remote cord and remote. [FIELD] — [Welding Tips and Tricks forum](https://www.forum.weldingtipsandtricks.com/viewtopic.php?t=6935)
- **Grinders:** "a couple 4-inch, a couple 7/9-inch, and a die grinder"; grinders that run on AC and DC (Milwaukee, Metabo preferred). Older advice: Black & Decker Wildcat 7 in grinders, "at least 2." [FIELD] — [Welding Tips and Tricks forum](https://www.forum.weldingtipsandtricks.com/viewtopic.php?t=6935); [WeldTalk](https://weldtalk.hobartwelders.com/forum/welding-projects-conversations-by-community/off-road-trucks/21011-pipe-line-rig)
- **Discs:** Metabo sells a "pipeline" line of thin zirconia grinding/notching wheels, e.g. 6 in x 1/8 in x 7/8 in. — [Metabo grinding discs for pipeline](https://www.metabo.com/us/enus/accessories/cutting-grinding/grinding-discs/grinding-discs-for-pipeline/)
- CNRL: grinding wheels must not have been used on other materials. — [CNRL spec 3.5.7](https://docs2.cer-rec.gc.ca/ll-eng/llisapi.dll/fetch/2000/90464/90552/778495/778332/777802/A2K5D7_-_CNRL_Pipeline_Welding_Specifications_2009.pdf?nodeid=777845&vernum=1)
- **Torches:** short barrel, long barrel and cutting torch. [FIELD] — [Welding Tips and Tricks forum](https://www.forum.weldingtipsandtricks.com/viewtopic.php?t=6935)
- **Fit-up / layout:** spacing tools, 2-hole pins, torpedo level, 2 ft and 4 ft levels, centre punch, "grasshopper", branch template, wrap-around, band saw, beveling machine, at least 4 jack stands, truck/machine repair tools. [FIELD] — [Welding Tips and Tricks forum](https://www.forum.weldingtipsandtricks.com/viewtopic.php?t=6935)
- Rig vendors also list a beveling machine, squares, levels, saddle/tee templates and a grounding "frog" (ground clamp). [FIELD] — [search summary of Miller forum rig thread](https://forum.millerwelds.com/forum/welding-discussions/8817-welding-rigs-details/page17)
- **Who supplies what [US]:** a union pipeline welder typically supplies hood, gloves, truck with welding machine, leads and hand torch; the contractor supplies the rest. — [AWS forum, breaking into pipelining](https://app.aws.org/forum/topic_show.pl?tid=14282)
- Welding school/Red Seal lists include chipping hammers, wire brushes, pipe wrap-arounds, combination squares, pipe wedges, silver-streak pencils, pipe clamps, chain tongs. — [Red Seal Welder Appendix B](https://red-seal.ca/eng/trades/weld/app-b.shtml); [Red Seal Steamfitter Appendix B](https://red-seal.ca/eng/trades/steamfitpipefit/app-b.shtml)
- **Hood and lens:** Fibre-Metal Pipeliner with shade 10 plate called "the industry standard for pipe welding"; Outlaw leather flip-front hoods use a shade 10, 2 x 4-1/4 in lens, CSA Z94.3 / ANSI Z87.1. Shade 10 suits stick welding. — [Rig Welder Supply](https://rigweldersupply.com/welding-helmet-pipeliner); [Canada Welding Supply, Outlaw](https://canadaweldingsupply.com/products/outlaw-leather-black-flip-front-black-leather-welding-hood); [McMaster-Carr shades](https://www.mcmaster.com/products/welding-shades/)
- **Site equipment:** contractor must provide wind guards, welder's platforms or bell holes when needed; an approved line-up clamp is required. — [CNRL spec 3.4.3, 3.5.3](https://docs2.cer-rec.gc.ca/ll-eng/llisapi.dll/fetch/2000/90464/90552/778495/778332/777802/A2K5D7_-_CNRL_Pipeline_Welding_Specifications_2009.pdf?nodeid=777845&vernum=1)
- **Procedure numbers useful for tool modeling (Canadian, cellulosic DC+):** root 4 mm rod 135–160 A, hot pass 4 mm 170–200 A, fill/cap 4.8 mm 160–190 A, 26–31 V, travel 4.5–5.5 mm/s; root-to-hot-pass under 5 minutes; internal clamp off after 100% of root, external clamp after 50%; preheat 21 °C if 0–21 °C ambient, 93 °C if −18 to 0 °C, 150 °C below −18 °C. CNRL preheat band at least 20 cm wide (10 cm each side), full circumference, never over 200 °C. — [Trans-Northern WPS sheets](https://docs2.cer-rec.gc.ca/ll-eng/llisapi.dll/3390540/A88438-18_Engineering_Procedures_Section_9_Welding_Procedure_-_A5X9W4.pdf?func=doc.Fetch&nodeid=3390540); [CNRL spec 3.6.3–3.6.4](https://docs2.cer-rec.gc.ca/ll-eng/llisapi.dll/fetch/2000/90464/90552/778495/778332/777802/A2K5D7_-_CNRL_Pipeline_Welding_Specifications_2009.pdf?nodeid=777845&vernum=1)

### Inferences
Full game tool list, split by who carries it. Items without a source above are **[INFERENCE]** (common trade knowledge):
- **On the rig:** engine-drive DC welder; 2 x 100 ft leads (electrode + ground) on reels; stinger/electrode holder; ground clamp; oxy-acetylene or propane torch set with short/long barrel "rosebud" heating tips and a cutting torch; 4.5 in and 7 in grinders (electric off the welder's auxiliary or a generator); die grinder; rod cans/rod oven not needed for cellulosic (kept dry in sealed cans) [INFERENCE]; rod stub bucket [INFERENCE]; fuel; jack stands; wind shield/"weld shack" or tarp [INFERENCE].
- **Discs (helper's job):** 1/8 in pipeline grinding discs (thin, used to grind the root/"stringer" clean and to open starts and stops) [Metabo product confirms 1/8 in pipeline wheels]; 1/4 in hard grinding discs for heavy removal [INFERENCE]; 4 in and 7 in knotted wire wheels/stringer-bead brushes for between passes [INFERENCE; product not sourced]; flap discs for cap dressing [INFERENCE].
- **Hand tools:** chipping hammer, wire brushes, file, paint stick/marker, temperature crayons (sourced via CNRL), hi-lo gauge and cap/undercut gauge [INFERENCE], tape, levels, wedges and pry bar for fit-up [INFERENCE], sledge [INFERENCE].
- **Pipe handling (crew, not rig):** line-up clamp (sourced), skids, pipe rollers, night caps/end caps on open pipe ends [INFERENCE].
- **PPE:** flip-front pipeliner hood with shade 10 (sourced; shade 11 also used for higher amps [INFERENCE]), leather jacket/sleeves, welding gloves (sourced as welder-supplied), FR coveralls, safety glasses under the hood, hearing protection (Pipeliner 200D sound power 97.9 dB at rated output — [Lincoln spec sheet](https://www.gasandsupply.com/docs/LIN_e6132.pdf)), steel-toe boots, hard hat for the helper [INFERENCE].

### Gaps
- No direct source for Miller Big Blue/PipePro specs, knotted "stringer" wheel sizes, flap disc grits, rod can types, lead cable gauge, or a helper-specific tool list. Forum lists are 10+ years old.

---

## 6. Weld marking with paint sticks

### Takeaway
Alberta specs tie each weld to a welder via a weld map; die-stamping is forbidden. I found no source on paint-stick colour or where on the pipe the weld/welder numbers are written.

### Cited Findings
- Welders get a unique ID symbol applied by documented weld maps; "Die-stamping shall not be permitted." — [CNRL spec 3.3.8](https://docs2.cer-rec.gc.ca/ll-eng/llisapi.dll/fetch/2000/90464/90552/778495/778332/777802/A2K5D7_-_CNRL_Pipeline_Welding_Specifications_2009.pdf?nodeid=777845&vernum=1)
- Weld numbers are "often marked on the pipe next to the weld." — [projectmaterials weld mapping](https://blog.projectmaterials.com/quick-answers/materials/what-is-weld-mapping/)

### Inferences
- Common field habit: the weld number and each welder's ID (root/hot pass on one side, fill/cap welders) are written with a paint stick (Markal-type, often white or yellow on black-coated pipe) a few inches upstream or downstream of the weld near top-dead-centre, sometimes with an arrow for flow direction; the X-ray crew uses that mark to label the film. [INFERENCE, unverified]

### Gaps
- No source found for paint-stick colour, exact placement relative to weld or flow direction, or Markal-specific pipeline guidance.
