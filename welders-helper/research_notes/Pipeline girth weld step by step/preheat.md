# Preheating a pipeline girth weld in winter (northern Alberta, 8-16" mainline, SMAW downhill)

Labels used below: **[SPEC]** = written guidance or standard (with source), **[FIELD]** = welder or trade practice and reports, **[INFER]** = my reasoning from cited facts, not found stated anywhere. Research date 2026-12-10. Several primary pages (AWS forum, WeldingWeb, The Fabricator) returned 403 errors to automated fetching; where a claim rests only on a search-result summary of those pages it is marked "(search summary)".

## Equipment: what heats the joint on an 8-16" mainline spread

### Takeaway
For 8-16" cross-country mainline the realistic hand tool is a propane-air "tiger torch" style handheld torch (roughly 400,000-500,000 BTU/h class, about 3 m of hose, fed from a propane bottle). Induction coils and propane ring burners exist and are spreading, but the documented induction cases are large-bore (36-48") or tie-in and repair work; on a small-diameter spread a hand torch is the safe default for the game.

### Cited Findings
- Handheld propane construction torches sold in Canada are typically rated 500,000 BTU/h with a 10 ft (about 3 m) LP hose and a flint or piezo lighter; several connect straight to the bottle's POL fitting without a separate regulator and are "outdoor use only". Examples: Lincoln Electric Century PRO torch (made for the Canadian market), Mr. Heater MH500LPT, Bernzomatic Outdoor Blaze, Martin HPT-E1 — [Home Depot Canada, Lincoln Century PRO](https://www.homedepot.ca/product/lincoln-electric-accessoire-au-propane-century-pro-torch/1001746954); [Cobalt Industrial, Mr. Heater MH500LPT](https://cobaltindustrial.ca/products/mr-heater-f272602-mh500lpt-hand-held-torch); [Best Buy Canada, Martin HPT-E1](https://www.bestbuy.ca/en-ca/product/martin-hpt-e1-large-propane-torch-500-000-btu-blow-torch-wand-with-piezo-ignition-and-10ft-hose-for-burning-weeds-roofing-asphalt-melting-snow-ice/16458197). [FIELD/product data]
- A Mr. Heater user review advises opening the bottle valve "slowly and minimally at first" (search summary of the retailer page) — [Home Depot Canada, Mr. Heater 500,000 BTU](https://www.homedepot.ca/product/mr-heater-500-000-btu-hand-held-propane-torch/1001853004). [FIELD]
- On a TC Energy large-bore job in Alberta, torch preheating took 20-25 minutes per joint versus 5-10 minutes with induction; the contractor valued induction's even heating — [Miller, TC Energy case study](https://www.millerwelds.com/en-us/case-studies/pipeline-welding-changes-improve-productivity-more-than-50-percent-for-tc-energy). [FIELD]
- In a Welding Journal comparison, propane preheat used 585,000 BTU against 73,000 BTU for induction; about 87.5% of the propane heat went into the surroundings — [Welding Journal, Jan 2014](https://app.aws.org/wj/2014/WJ_2014_01/pubData/SEO/Page_53.html). [FIELD/test]
- On a 48" oil pipeline repair, propane torches needed welding stopped repeatedly to put heat back in; induction cut each girth weld from 8-12 hours to 4 hours — [Miller, Swartfager case study](https://millerwelds.com/resources/article-library/induction-heating-cuts-preheat-time-provides-localizeduniform-heat-treatment-and-documents-the-process-for-swartfager-welding-inc). [FIELD]
- Propane "will likely remain the prevalent method" where preheat is only needed occasionally — [FabTech](https://www.fabtechexpo.com/news/welding-preheat-for-tube-and-pipe-on-the-jobsite). [FIELD]
- In Alberta and northeast BC, induction ceramic pads powered by a 200 kW generator and flameless hydraulic-friction heaters with blowers are used on pipe up to 36", sometimes starting the night before a tie-in. Heated pipe visibly grows in length in the ditch — [ConstructConnect (Daily Commercial News)](https://canada.constructconnect.com/?p=67383). [FIELD]
- UK oxy-propane preheating guidance (not Canadian, and a different torch type) lists "cup" nozzles on handheld propane/butane torches for pipe warming, and warns that open-flame preheating always gives off some unburned fuel gas — [HSE (UK)](https://www.hse.gov.uk/Welding/oxy-propane-preheating.htm). [SPEC, UK]
- Propane boils at about -42 °C. At about -34 °C (-30 °F) bottle pressure falls to roughly 7 psig, which may be too little to keep a big torch going. Pulling gas fast chills the bottle and frosts it at the liquid level — [Hunker](https://www.hunker.com/13418816/how-does-cold-affect-propane-tanks/); [Ferrellgas](https://www.ferrellgas.com/tank-talk/blog-articles/can-propane-freeze/); [Hunker, tank frost](https://www.hunker.com/12505316/what-causes-a-propane-tank-to-frost-up). [physics/FIELD]

### Inferences
- [INFER] Game detail: at -25 to -35 °C the torch bottle will show a white frost band at the liquid line after a few minutes of running, and the flame may weaken or "lazy" as the bottle cools. Plausible fixes (warmer bottle kept in the truck or a heated shack, swapping bottles) are inference; I found no pipeline-specific source.
- [INFER] Flame look and sound: I found no citable description of a tiger-torch flame. From general propane-air burner behaviour, it is a loud jet roar, a mostly blue-violet flame about 0.3-0.6 m long with brighter blue inner cones at the burner and faint orange flicks where dust burns. In bright snow glare the flame is hard to see. Treat this as art direction, not research.

### Gaps
- No source confirmed which method is "typical" on Canadian 8-16" mainline spreads specifically. Ring burners for small-diameter mainline were not documented in what I could reach.
- Torch moving pattern for pipeline work (sweep speed, angle) — no pipeline-specific source found; see the technique section for the UK guidance.

## Technique: how the joint is heated

### Takeaway
Heat both pipe ends evenly all the way round, top, sides and the hard-to-reach bottom, over a band either side of the bevel. Start with the torch held further back to drive off moisture, then bring it in. Keep the joint at or above minimum between passes and put heat back on if it drops.

### Cited Findings
- Early in preheating, a longer nozzle-to-work distance of about 150 mm is used to drive off surface moisture. About 50 mm gives the highest heat input. Recommended minimum distance is 150 mm, and never less than two-thirds of the flame length (UK oxy-propane guidance) — [HSE (UK)](https://www.hse.gov.uk/Welding/oxy-propane-preheating.htm). [SPEC, UK]
- Move the torch across the weld gap to heat about 25 mm either side of the joint (same UK guidance; this concerns gas getting into the gap) — [HSE (UK)](https://www.hse.gov.uk/Welding/oxy-propane-preheating.htm). [SPEC, UK]
- Various specs call for preheat over at least 75 mm each side of the weld, and the crayon mark is typically about 3 in (75 mm) from the joint (search summary; secondary sources) — [Technoweld](https://www.technoweld.com.au/2019/03/28/thermo-crayons-useful-or-outdated/); [Piping Engineer](https://www.pipingengineer.org/preheating-of-piping-systems-welded-joints/). [SPEC, secondary]
- Canadian pipeline industry guidance: check temperature at top, bottom and sides so preheat is even. The bottom matters most because it is hardest to reach and takes the highest stress during the root pass — [CEPA Foundation HIC Guidance, 2018, s.3.2.2](https://energyconnectionscanada.com/wp-content/uploads/2024/09/CEPA-Foundation-Prevention-and-Mitigation-of-Hydrogen-Induced-Cracking-Guidance-Document.pdf). [SPEC, Canadian guidance, voluntary]
- The same guidance says to keep minimum preheat and interpass temperature until welding is complete, "which may require the application of a heating source between passes". Keep the gap at no more than 10 min between root and hot pass, and 60 min between hot pass and first fill — [CEPA s.3.2.1, 3.2.3](https://energyconnectionscanada.com/wp-content/uploads/2024/09/CEPA-Foundation-Prevention-and-Mitigation-of-Hydrogen-Induced-Cracking-Guidance-Document.pdf). [SPEC, Canadian guidance]
- Preheat also "removes surface moisture from weld area". Base metal should be clean and dry before welding — [CEPA s.3.1.4, 3.2.1](https://energyconnectionscanada.com/wp-content/uploads/2024/09/CEPA-Foundation-Prevention-and-Mitigation-of-Hydrogen-Induced-Cracking-Guidance-Document.pdf). [SPEC]
- Goal is even surface heating. Uneven expansion can cause microcracks — [YesWelder winter guide](https://yeswelder.com/blogs/yeswelder/winter-welding-guide). [FIELD, low authority]
- Flame heating can be uneven, unlike induction, which holds steady without adjusting — [Miller, Swartfager](https://millerwelds.com/resources/article-library/induction-heating-cuts-preheat-time-provides-localizeduniform-heat-treatment-and-documents-the-process-for-swartfager-welding-inc). [FIELD]
- For arctic pipelines, uniform preheat is key to a good girth-weld coating, and preheat can damage the mainline factory coating next to the joint — [Oil & Gas Journal](https://www.ogj.com/pipelines-transportation/pipelines/article/17231973/two-coating-systems-pass-tests-for-arctic-use). [FIELD/test]

### Inferences
- [INFER] Playable step for the game: (1) brush snow and frost off the pipe ends. (2) Light the torch pointing down and away. (3) Sweep slowly round the joint from about 150 mm off while the steel sweats and dries. (4) Close in to about 50-100 mm, keep the flame moving, and play it across both sides of the bevel, about 75 mm back on each pipe. (5) Spend extra time on the bottom (6 o'clock), reaching under from both sides. (6) Pull the torch, wait about 15 s, then crayon-check. (7) Reheat between passes if the crayon check fails. This is assembled from the cited points above; no single source gives this exact sequence.
- [INFER] Overheating cue: holding the flame still on one spot, especially on the thin bevel edge, heats it locally far past target. A pale straw tint on bright ground bevel metal means it has passed about 200-220 °C (see the visuals section). The game can penalize a "parked" torch.

### Gaps
- No pipeline-specific sweep pattern, sweep speed or torch angle found.
- "2x wall thickness" as a heated-band rule was not found for pipelines. AWS D1.1's "thickness but not less than 75 mm" is commonly cited but I could not fetch the text (see the checking section).

## Targets: temperatures for X52-X70 in cold weather

### Takeaway
No universal number exists. CSA Z662 and API 1104 both defer to the qualified welding procedure (WPS). The best Canadian benchmark is the CEPA Foundation guidance for mainline with cellulosic SMAW root and hot pass: **93 °C (200 °F) minimum preheat and interpass for wall under 12.7 mm, 121 °C (250 °F) for 12.7 mm and up**. It may drop to 38 °C (100 °F) for pipe under NPS 12 with wall under 12.7 mm. Field practice in Alberta reports 200-300 °F (93-149 °C).

### Cited Findings
- CEPA Table 1, "Minimum Preheat and Interpass Temperatures – Mainline Welding" (for line pipe up to 483 MPa / X70):
  - All wall thicknesses, low-hydrogen all passes: 50 °C (122 °F) preheat and interpass.
  - Wall under 12.7 mm, cellulosic root/hot with low-hydrogen fill/cap: 93 °C (200 °F).
  - Wall 12.7 mm and up, same process mix: 121 °C (250 °F).
  - Note 1: may be reduced to 38 °C (100 °F) when OD is under 323.9 mm (NPS 12) and wall is under 12.7 mm, regardless of process.
  - Note 2: after cellulosic root and hot pass, interpass may drop to 50 °C (122 °F) for low-hydrogen fill and cap.
  - Repairs: 121 °C (250 °F) minimum.
  - Source: [CEPA Foundation HIC Guidance 2018, s.3.2.1](https://energyconnectionscanada.com/wp-content/uploads/2024/09/CEPA-Foundation-Prevention-and-Mitigation-of-Hydrogen-Induced-Cracking-Guidance-Document.pdf). [SPEC, Canadian voluntary guidance]
- In Alberta and BC winter work, Heilix brings pipe to 200-300 °F (93-149 °C) "depending on the welding company". Heat requirements are calculated per CSA Z662 Section 4 (as reported; clause numbering not verified). Winter lows reach -50 °C — [ConstructConnect](https://canada.constructconnect.com/?p=67383). [FIELD]
- API 1104 (US standard, also used in Canada) sets no universal temperatures. The WPS carries preheat and interpass, and lowering minimum preheat below the qualified value requires requalification (s.7.10 in the 2021 edition per a study guide; secondary) — [open-exam-prep, API 1104 preheat](https://open-exam-prep.com/study-guides/aws-cwi-endorsement-api-1104/design-and-fabrication/preheating-and-interpass). [SPEC, US, secondary]
- Some specs require preheat to at least 10 °C (50 °F) whenever ambient is below 10 °C, and one pipeline WPS lists 10 °C minimum for field butt welds with 120 °C for repairs (search summary, specs not identified) — [Ludwig & Associates / CER filing](https://docs2.cer-rec.gc.ca/ll-eng/llisapi.dll/fetch/2000/90464/90552/643663/661686/778468/859275/A2Z9F9_-_Cond_11a_-_Appendix_A7_-_DAV-16_%28pipeline%29-approved.pdf?nodeid=859221&vernum=-2). [SPEC, unverified detail]
- An unsourced troubleshooting article suggests 80-120 °C minimum for X52 at -5 °C ambient versus 50-80 °C at 20 °C (treat as unverified) — [Industrial Monitor Direct](https://industrialmonitordirect.com/blogs/knowledgebase/in-service-welding-high-pressure-gas-pipeline-cold-weather-procedures). [low confidence]
- Low ambient temperature is a recognized factor raising preheat need — [AWS Preheat Guide](https://app.aws.org/mwf/attachments//16/286016/PreheatGuide.pdf). [SPEC, US]

### Inferences
- [INFER] Sensible game numbers for a 12" X70 joint (wall under 12.7 mm, cellulosic root and hot pass) at -25 °C: target preheat 100-150 °C, minimum 93 °C at every clock position, with a 93 °C crayon (200 °F Tempilstik) as the check stick. Below 93 °C counts as "too cold, reheat". Above about 250 °C counts as "overheated". The 250 °C ceiling is inference; see Gaps.

### Gaps
- I could not access CSA Z662 text (paywalled). I can't confirm a Z662 clause that sets preheat by ambient temperature (for example "below 0 °C" or "below -20 °C"). Z662 is believed to defer to the qualified procedure, like API 1104, but that is unverified.
- No source found for a pipeline maximum interpass temperature (commonly 250-300 °C in company specs, unverified). Also no source for a "maximum before quench" value.

## Checking: crayons, contact thermometers, IR guns

### Takeaway
In Canadian guidance, check with temperature-indicating crayons or contact pyrometers, not IR guns. Check at least 50 mm from the bevel on both pipes, at top, sides and especially bottom, no sooner than 15 s after the torch is pulled away. A crayon leaves a dry chalky mark below its rating and a glossy liquid smear at or above it.

### Cited Findings
- Measure at least 50 mm from the weld bevel on both sides, no sooner than 15 s after removing the heat. Measure top, bottom and sides. Use crayons or contact pyrometers. IR pyrometers are "not recommended due to poor accuracy and extensive calibration requirements" — [CEPA s.3.2.2](https://energyconnectionscanada.com/wp-content/uploads/2024/09/CEPA-Foundation-Prevention-and-Mitigation-of-Hydrogen-Induced-Cracking-Guidance-Document.pdf). [SPEC, Canadian]
- Below its rating, a Tempilstik leaves a dry opaque chalk mark. At its rating it leaves a liquid smear and the mark "instantly liquifies". Two ways to use it: pre-mark, then heat until the mark melts; or stroke the hot work repeatedly until the stick smears instead of chalking. Two sticks can bracket a range, low stick melts and high stick doesn't (search summaries of Tempil and Omega material) — [Tempil video release](https://news.thomasnet.com/companystory/tempil-offers-video-on-temperature-indicating-crayons-572925); [Omega](https://www.omega.co.uk/temperature/Z/NETG.html). [SPEC/vendor]
- TWI: mark the side opposite the heat source where possible. Crayons only show that a temperature has been reached; they can't control temperature and give no reading of later drop or rise, so re-mark for every interpass check — [TWI FAQ](https://www.twi-global.com/technical-knowledge/faqs/faq-what-is-a-tempil-stick). [SPEC/technical body]
- Crayons come in many fixed ratings, for example 104, 125, 150, 158, 188, 350 °F — [McMaster-Carr](https://www.mcmaster.com/temperature-sticks). [product data]
- One Saudi Aramco pipeline standard (SAES-W-012) bars crayons on joints that will be coated or get a heat-shrink sleeve, because of residue (search summary) — [SAES-W-012](https://pdfyar.com/wp-content/uploads/2023/05/SAES-W-012.pdf). [SPEC, non-Canadian]
- Check preheat at least 3 in outside the joint, not on the weld face (search summary of a Fabricator Q&A), and just before striking each pass (AWS forum, search summary) — [The Fabricator](https://www.thefabricator.com/thewelder/article/arcwelding/measuring-interpass-temperatures-for-arc-welding); [AWS forum](https://app.aws.org/forum/topic_show.pl?pid=117308). [FIELD/US]
- API 1104 study material lists crayons, contact pyrometers or thermocouples, and emissivity-calibrated IR as acceptable, read near (not in) the weld zone — [open-exam-prep](https://open-exam-prep.com/study-guides/aws-cwi-endorsement-api-1104/design-and-fabrication/preheating-and-interpass). [SPEC, US, secondary]

### Inferences
- [INFER] Game mechanic: the player drags the crayon on the pipe about 2-3 in back from the bevel at 12, 3, 6 and 9 o'clock on both pipes. Too cold shows a pale chalk streak. At temperature, the stroke goes glossy and wet-looking, darker, maybe with a tiny wisp of smoke. Waiting 15 s after pulling the torch stops a hot surface skin from fooling the check.
- [INFER] Crayon colour: sticks are coloured by rating, but I didn't verify the colours. Show a generic coloured wax stick.

### Gaps
- AWS D1.1's exact rule (US structural code: measure at a distance at least equal to thickness but not less than 75 mm, opposite face where possible, and the "1 min per 25 mm" soak) could not be fetched from the primary text. Treat as unverified recollection.

## Visuals and physics: frost, sweat, steam and drying on cold steel

### Takeaway
The water that appears when a propane flame hits cold pipe is mostly **combustion water** (propane burns to CO2 and H2O) condensing on steel colder than the flue gas dew point, not water "coming out of" the steel. The pipe gets wetter before it dries. The wet zone spreads inches beyond the flame, then a drying front moves outward as the steel warms past roughly 50-60 °C. At 100-150 °C water flashes off at once and snowflakes hiss and vanish. Steel shows no colour change until about 200 °C and above.

### Cited Findings
- Burning any hydrocarbon makes H2O and CO2. The moisture seen when torch-heating cold metal is combustion water condensing on the cold surface. Steel doesn't meaningfully absorb water. As soon as the plate warms slightly, it stops condensing (AWS forum, search summary) — [AWS forum](https://app.aws.org/forum/topic_show.pl?pid=234263); [AWS forum](https://app.aws.org/forum/topic_show.pl?pid=66828). [FIELD]
- Metal does not absorb, and so cannot release, water — [Oak Ridge Bellows](https://www.oakridgebellows.com/metal-expansion-joints/expansion-joint-inspection/fact-or-myth-metal-absorbs-water/). [vendor]
- A WeldingWeb poster compares it to "dew on a cold beer can". Water forms "several inches away from the flame in all directions" when heating steel with a torch. "Heat it until it dries" depends on humidity, dew point and air temperature (search summary; page blocked) — [WeldingWeb, Cold Weather Welding: Preheating](https://weldingweb.com/vbb/threads/657551-Cold-Weather-Welding-Preheating). [FIELD]
- Preheating to about 50 °C (122 °F) with a torch should be enough to dry the surface. Not fully drying the joint can cause gross porosity (search summary) — [AWS forum, "Preheat to remove moisture"](https://app.aws.org/forum/topic_show.pl?tid=30882). [FIELD]
- UK guidance uses a long torch distance (about 150 mm) early in preheating "to remove surface moisture" — [HSE (UK)](https://www.hse.gov.uk/Welding/oxy-propane-preheating.htm). [SPEC, UK]
- Flue-gas water dew point depends on fuel and excess air. The method is water mole fraction, then partial pressure, then saturation temperature. A natural gas worked example gives about 131 °F (55 °C) — [Sample dew point calculation (Scribd)](https://www.scribd.com/doc/216144585/Sample-Dew-Point-Calculation); [Purdue combustion chapter](https://www.purdue.edu/freeform/me418/wp-content/uploads/sites/30/2024/09/Chapter_SM_9_Combustion.pdf). [engineering]
- Temper (oxide) colours on bright steel: pale yellow about 220 °C, straw about 230 °C, then brown, purple, and blue around 288-300 °C. The colours are thin-film interference and only approximate — [Navy aviation manual table](https://navyaviation.tpub.com/14315/Table-6-2-Color-Chart-For-Various-Tempering-Temperatures-Of-Carbon-Steel-251.html); [Wikipedia, Heat coloring of metals](https://en.wikipedia.org/wiki/Heat_coloring_of_metals). [engineering]
- Water on steel: just above 100 °C water boils by bubbling (nucleate boiling, the sizzle). The vapour cushion that makes drops skitter (Leidenfrost effect) needs well over 200 °C. One measurement on polished steel gives about 265 °C — [arXiv 2010.10480](https://arxiv.org/pdf/2010.10480); [Phys Rev Research 2024](https://doaj.org/article/ea2c60e8622b43658641291bbd2c7ccf). [physics]
- Preheat makes the pipe grow visibly in the ditch, and a cut heated section contracts with a loud bang — [ConstructConnect](https://canada.constructconnect.com/?p=67383). [FIELD]

### Inferences
- [INFER, calculated] Propane dew point: C3H8 + 5 O2 → 3 CO2 + 4 H2O. With air, the flue gas at the right air mix is about 15.5% water vapour, about 15.7 kPa, so the dew point is about 55 °C. With 40% excess air it is about 11% water vapour, giving about 48 °C. Steel below about 50 °C will collect water wherever flame gases touch it. This matches the forum figure of about 50 °C to dry. Mixing with -25 °C air lowers the effective dew point further out from the flame.
- [INFER] Below 0 °C, combustion water hitting steel should deposit as **frost or ice**, not liquid. On -25 °C pipe, expect a bloom of fresh white frost forming at the outer edge of the affected zone. I found no source describing this directly; it follows from the physics. It is a strong, believable visual.
- [INFER] Suggested frame-by-frame look for the game (pipe at -25 °C, from outside to inside, with the torch over one spot):
  1. **Before the flame:** dull grey-black mill scale with white hoar frost, and snow on top and on the bevel lips. The bevel's ground face is bright silver-grey.
  2. **First seconds:** a dark, glossy wet patch opens under the flame as old frost melts. Around it, a ring of fresh grey-white fog or frost forms on cold steel, several inches beyond the flame footprint.
  3. **Sweating:** between the frost ring and the flame, a wet sheen with fine droplets beading up. Drops run down the sides and gather at 6 o'clock, where they may drip or refreeze into small icicles on the cold underside.
  4. **Drying front:** at the flame centre the film thins to streaks and vanishes, leaving dry steel, often with faint water-spot rings. A thin hiss and small white wisps of steam rise at the boundary. The dry circle grows outward as the steel soaks, and the wet ring and frost ring are pushed ahead of it. The wet band lingers longest at the bottom and wherever the torch hasn't reached.
  5. **Exhaust plume:** in -25 °C air, the torch exhaust and any steam form a visible white vapour cloud drifting downwind, like breath. Over the hot pipe there is clear heat shimmer.
  6. **At 100-150 °C:** the steel looks the same colour as cold steel, maybe slightly darker or "dry-looking". No glow and no tint. Falling snowflakes melt in the air just above it or land, hiss, bead and flash off. The joint stays bone dry.
  7. **Overheated (more than about 220 °C):** bright bevel metal takes a pale straw then brown tint; at about 290-300 °C it goes blue. Visible red glow needs about 500 °C or more, far beyond preheat, so any glow means something is badly wrong.
  8. **Cooling between passes:** with wind and no wrap, the joint loses heat fastest at the bottom and on the windward side. If it drops below about 50 °C with the torch back on, a short sweat could reappear. Snow landing on it stops hissing as it cools.
- [INFER] What the welder looks for in practice: "it's dry all the way round, including the bottom" is the visual cue that comes first. The crayon then confirms the number.

### Gaps
- No direct firsthand quote (blocked pages) describing the frost ring, the sweat band's width, or how long the wet stage lasts on pipeline pipe at -20 to -35 °C. Duration depends on wall thickness, torch size and wind. The search-summary figure "several inches" is the only size cue.
- No photos or video located to calibrate colours.

## Wind shelters, blankets, and slow cooling in winter

### Takeaway
Canadian guidance expects the weld zone to be protected from wind, snow and rain, and cooling to be controlled at ambient 5 °C or below. Incomplete or post-heated welds are slow-cooled under a dry insulating blanket. On real spreads, weld shacks, tents or tarp shelters over the joint and insulating wraps are standard field practice, but I found no single citable description for 8-16" spreads.

### Cited Findings
- Critical variables include "appropriate protection of welding zone from ambient conditions (e.g. wind, rain, and snow)" and "control of cooling rates, especially in ambient temperatures ≤5°C" — [CEPA s.3.4](https://energyconnectionscanada.com/wp-content/uploads/2024/09/CEPA-Foundation-Prevention-and-Mitigation-of-Hydrogen-Induced-Cracking-Guidance-Document.pdf). [SPEC, Canadian]
- A weld needing elevated preheat should not cool to ambient until at least two-thirds of the thickness is filled. Otherwise it needs two low-hydrogen passes, or post-heating to the WPS preheat or 150 °C (300 °F), whichever is greater, then slow cooling "under a dry insulating blanket". Reheat to the minimum before restarting. Tie-ins should be finished the same day — [CEPA s.3.3.4](https://energyconnectionscanada.com/wp-content/uploads/2024/09/CEPA-Foundation-Prevention-and-Mitigation-of-Hydrogen-Induced-Cracking-Guidance-Document.pdf). [SPEC, Canadian]
- Post-heating with slow cooling under insulation is suggested in low ambient temperatures, on highly restrained tie-ins and on high-carbon-equivalent material — [CEPA s.3.2.5](https://energyconnectionscanada.com/wp-content/uploads/2024/09/CEPA-Foundation-Prevention-and-Mitigation-of-Hydrogen-Induced-Cracking-Guidance-Document.pdf). [SPEC, Canadian]
- Heat must hold steady through the whole weld, including breaks. Blowers are used to spread heat along the pipe — [ConstructConnect](https://canada.constructconnect.com/?p=67383). [FIELD]
- Alberta sub-zero winters raise the risk of cold cracking — [Energy Now](https://energynow.ca/2025/06/specialized-welding-at-edmonton-exchanger-engineered-for-excellence/). [FIELD]

### Inferences
- [INFER] For the game, a canvas or plywood shack or a tarp windbreak around the joint on the side-boom, plus a grey insulating blanket wrapped on after the cap, fits the guidance above. A windward-side cooling penalty makes the shelter mean something in play.

### Gaps
- No source found on wind speed limits, shelter construction for small-diameter mainline, or a specific Alberta contractor's winter practice. Also no API 1104 weather-protection wording (believed to say welding shall not be done when weather would impair quality; unverified).
