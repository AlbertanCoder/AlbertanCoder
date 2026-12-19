# Welding physics numbers, with sources (the engine's inputs and its checks)

Gathered 19 Dec by a research pass. Labels:
- **unverified**: no source was found; it's a stand-in, used as a stated model.
- **derived**: our own arithmetic on sourced numbers.

The source list is at the end. The engine is `concepts/site/play/weldphys.js`; its checks are in `tests/check_weldphys.js`.

## Rod burn-off and deposition
- **E6010** (ESAB Sureweld 10P Plus, S1):
  - 3.2 mm: 100 A deposits 0.9 kg/h at 76.3%; 130 A deposits 1.0 kg/h at 68.8%.
  - 4.0 mm: 140 A deposits 1.3 kg/h at 73.6%; 170 A deposits 1.3 kg/h at 64.1%.
- **E7018** (ESAB Atom Arc, S2):
  - 3.2 mm: 120 A deposits 1.2 kg/h at 71.6%; 140 A deposits 1.2 kg/h at 70.9%.
  - 4.0 mm: 140 A deposits 1.4 kg/h at 75%; 170 A deposits 1.7 kg/h at 73.5%.
- **E6010 rods** (Lincoln Fleetweld 5P+, S3):
  - Mass: 3.2 × 355 mm is 26.2 g; 4.0 × 350 mm is 40.0 g. The stub is 35 mm.
  - Ranges: 65 to 130 A (3.2), 90 to 175 A (4.0).
  - Best settings: 3.2 mm, 90 A uphill and 110 A downhill; 4.0 mm, 130 A up and 150 A down.
- **Derived burn-off:** electrode consumed = deposit ÷ efficiency.
  - 3.2 mm at 100 A: 1.18 kg/h = 0.33 g/s. Over 0.074 g per mm of rod, that's **4.4 mm/s**.
  - 3.2 mm at 130 A: **5.5 mm/s**.
  - 4.0 mm at 140 A: 4.3 mm/s, so 315 mm takes about 73 s.
  - These agree with Lincoln's "about a minute per rod" on a 4.0 mm cellulosic root (S5).
  - Pistorius and Liu (S4) give about 40 s of arc for a 3.2 mm E6010 at 126 A, which is quicker; the engine fits ESAB's figures and keeps this one as an outer bound.
- **Stick melting:**
  - The rod melts from the arc's heat at its tip plus Joule heating of the whole rod. The rate per amp rises as the rod is used up and gets hot (S4).
  - Models: Waszink & Piena, Welding Journal 64(2):37s, 1985; Quinn et al., Welding Journal 76(12), 1997.
  - Lesnewich's MR = aI + bLI² is for bare MIG wire. Its constants weren't found (unverified), and it's not used.

## Arc voltage, arc length, efficiency
- **Working volts** (S9), for 1/8 in rods, ±2 V for other sizes:
  - E6010: 28 to 32 V, travel 125 to 380 mm/min.
  - E7018: 25 to 28 V, travel 150 to 510 mm/min.
- **Arc length:**
  - Cellulosic arc ≈ 1× the core diameter; basic ≈ 0.5× (S10).
  - Pipeline tests (S11): short is 1–2 mm, medium 3–4 mm, long 4–5 mm. A short arc left 0.06–0.08% more carbon in the weld.
- **V = Vc + E·L for stick: unverified.**
  - The engine fits Vc and E so the working volts above fall at the usual arc lengths.
  - For comparison, TIG in argon is U = 8 V + 0.013 V/A·I + 0.75 V/mm·L (S12).
- **Open-circuit voltage:** cellulosic rods need about 70 V (S13).
- **Arc efficiency:** stick 0.8 (EN 1011-1, as quoted by SSAB and TWI). The NPTEL range is 0.66–0.85.

## Metal transfer and spatter
- **Modes:**
  - Stick: short-circuit (basic rods or low current), explosive (cellulosic) and fine droplet (rutile); never pure spray (S4).
  - E6010 at 126 A (S4): about 10 Hz of short circuits early in the rod, fading as it burns, with activity above 100 Hz (fine droplets) as the rod is used up.
  - E7018 is mostly short-circuit.
  - Higher current or DC− gives smaller droplets and more spatter (S4).
  - E6010 makes the smallest droplets and the most spatter of E6010, E6013 and E11018 (S6).
- **Spatter** (E6013, S7):
  - 11.4% of the electrode mass consumed.
  - Mean size about 0.3 mm; 90% under 1 mm.
  - Top speed u = 1.3·d^−1.004 m/s (d in mm): 13 m/s at 0.1 mm, 0.4 m/s at 3 mm.
  - They land at 350–430 °C.

## Arc force and heat spread
TIG formulas (S12), used for stick as a stated model (unverified for stick).
- **Total force:** ≈ μ0I²/4π.
- **Pressure:**
  - p = μ0I²/(8π²σp²)·exp(−r²/2σp²).
  - σp = 7.03e-2·ℓ^0.823 + 2.04e-4·I^0.376, in metres, with ℓ the arc length.
  - Derived: about 70 Pa peak at 120 A and 3 mm.
- **Heat-flux spread:**
  - Gaussian σq = 0.161·ℓ^0.976 + 2.23e-4·I^0.395, in metres.
  - Derived: about 2.0 mm at 120 A and 3 mm.

## Steel
- **EN 1993-1-2 (2005)**, θ in °C:
  - Conductivity: k = 54 − 0.0333θ W/mK up to 800 °C, then 27.3.
  - Specific heat: 425 + 0.773θ − 1.69e-3θ² + 2.22e-6θ³ up to 600 °C; 666 + 13002/(738−θ) to 735 °C; 545 + 17820/(θ−731) to 900 °C; then 650 J/kgK.
  - Thermal elongation ΔL/L: 1.2e-5θ + 0.4e-8θ² − 2.416e-4 up to 750 °C; 1.1e-2 to 860 °C; then 2e-5θ − 6.2e-3.
  - Density: 7850 kg/m³.
  - The engine's k and cp tables follow these shapes, including the peak in cp at about 735 °C.
- **X70 line pipe** (S14): liquidus 1522 °C; solidus 1491 °C (JMatPro) or 1403 °C (measured).
- **Liquid iron** (S15):
  - Latent heat 247 kJ/kg; density about 7000 kg/m³.
  - Viscosity: log10(μ/mPa·s) = −0.7209 + 2694.95/T, which gives 5.9 mPa·s at 1811 K.
  - Surface tension 1.8 N/m, dγ/dT = −0.3 mN/mK, oxygen-free.
- **Sulphur and oxygen** (S16):
  - γ = 1.943 − 4.3e-4(T−1809) − RTΓs·ln[1 + k1·a·exp(−ΔH°/RT)] N/m.
  - Fe-S: Γs = 1.3e-8 kmol/m², k1 = 3.18e-3, ΔH° = −1.66e8 J/kmol.
  - Fe-O: Γs = 2.03e-8, k1 = 1.38e-2, ΔH° = −1.463e8.
  - A little S or O makes dγ/dT positive, so the pool flows inward and digs deeper.
- **Emissivity:** liquid 0.45 in one model (S12); oxidised solid 0.7 (EN 1993-1-2 secondary sources).
- **Iron vapour (for the fume and the pool's top temperature):**
  - Boils at 3134 K; heat of vaporisation 6.09 MJ/kg (standard tables).
  - The net rate at one atmosphere is a stated fraction of Langmuir's vacuum rate (`evapF`, see the engine).

## Gas and porosity
- **Hydrogen**, Sieverts constants in ppm per √atm (S17):
  - liquid: log K = −1900/T + 2.423;
  - δ/α iron: −1418/T + 1.628;
  - γ iron: −1182/T + 1.628.
  - So liquid holds about 25 ppm against about 7 ppm in δ-iron.
  - Measured: 27.7 cm³/100 g in liquid iron at 1600 °C (S18).
- **Nitrogen in liquid iron:** 0.044–0.046 wt% at 1600 °C and 1 atm; log[%N] = −188/T − 1.25 (S19). It drops sharply at the change to δ-iron (that value is unverified).
- **Cellulosic welds:** 30–45 ml H/100 g (S13). The shield is H2 + CO + CO2; the fractions are unverified.
- **Porosity:** pores are gas pushed out as the weld freezes, and 1% air in a gas shield is enough to cause it (S20). A long arc changes the weld's chemistry (S11).

## Slag (S21)
- Basic slag softens at 1100–1200 °C and is fully molten at 1130–1230 °C.
- Rutile slag: 1150–1200 °C and 1240–1270 °C.
- Cellulosic slag is thin and easy to remove (TWI); its melting range and density are unverified (about 3000 kg/m³ used).

## Shrinkage
- **Transverse shrinkage:** S = 0.2·Aw/t + 0.05·d (the Blodgett attribution is unverified).
- **TWI (S22):** 1.5–3 mm per 60° V butt weld.
- **Root-gap closure:** unverified. Lincoln has welders work opposite each other to stop the gap opening or closing (S5).

## The 8-inch joint
- **Wall thicknesses** for 8.625 in pipe (S23): 0.188 to 0.500 in, including 0.250 (6.35 mm) and 0.322 (8.18 mm, standard).
- **Fit-up (S5):**
  - 30° (+5/−0) bevel; 1.6 mm land and 1.6 mm gap ("penny land, penny gap").
  - Lincoln C1.100.29: land 1.0–1.6 mm, gap 1.6–2.0 mm.
- **Root (S5):**
  - 5/32 E6010 downhill at about 130 A, DC+, dragged with a keyhole showing.
  - About 1 minute per rod; weld length ≈ rod length burned (about 5 mm/s).
- **Hot pass:** 160–200 A (S5), started within 5 minutes (S3).

## Pool size
- Measured stick pool sizes: unverified.
- Derived (120 A, 25 V, η 0.8, 5 mm/s):
  - tail ≈ 8–9 mm, width ≈ 7–8 mm;
  - about 1.5–2 s to freeze along the centre line.
- **Rosenthal (1946):**
  - thin plate: T−T0 = q/(2πkd)·exp(−vξ/2α)·K0(vr/2α);
  - thick plate: T−T0 = q/(2πkR)·exp[−v(ξ+R)/2α].

## Sources
- S1 ESAB Sureweld 6010 / 10P Plus: https://cdn.shopify.com/s/files/1/2778/4524/files/ESAB_Sureweld_6010_10P_Plus_electordes.pdf
- S2 ESAB Atom Arc 7018: https://www.gasandsupply.com/docs/ESA_1317409160_cep-10027_-_atom_arc_7018.pdf
- S3 Lincoln Fleetweld 5P+ EU data sheet: https://spiderhand.rapidwelding.com/files/ED010278.pdf
- S4 Pistorius & Liu, Welding Journal 76(8):305s, 1997: https://s3.us-east-1.amazonaws.com/WJ-www.aws.org/supplement/WJ_1997_08_s305.pdf
- S5 Lincoln, Welding Pressure Pipelines: https://www.bester.rapidwelding.com/files/Lincoln%20Welding%20Pressure%20Pipelines%20Guide.pdf ; Lincoln C1.100.29: https://ch-delivery.lincolnelectric.com/api/public/content/d200c67706094cdea7b2a23afa16eb22
- S6 https://koreascience.kr/article/JAKO200411922608740.page
- S7 https://www.mdpi.com/1996-1073/13/24/6502
- S9 https://ufgscriteriadocreport.tpub.com/05090A/05090A0011.htm
- S10 Fronius MMA training document
- S11 https://primis.phmsa.dot.gov/rd/FileGet/4919/FinalReport_to__DOT_Rev1.pdf
- S12 https://arxiv.org/pdf/2104.02713
- S13 https://www.twi-global.com/technical-knowledge/job-knowledge/comparison-of-the-use-of-rutile-and-cellulosic-electrodes-142
- S14 https://www.aist.org/AIST/aist/AIST/Conferences_Exhibitions/AISTech/Transactions/32011-357.pdf
- S15 https://arxiv.org/pdf/2409.18226
- S16 https://modeling.matse.psu.edu/research_files/papers/1988MTB_Sahoo_Sur.pdf
- S17 https://www.totalmateria.com/en-us/articles/hydrogen-in-steels
- S18 https://link.springer.com/doi/10.1007/BF02644107
- S19 https://link.springer.com/doi/10.1007/s11663-022-02534-1
- S20 https://www.twi-global.com/technical-knowledge/job-knowledge/defects-imperfections-in-welds-porosity-042
- S21 https://bulletin.is.gliwice.pl/download/file/fid/572
- S22 https://www.twi-global.com/technical-knowledge/faqs/faq-how-much-shall-i-allow-for-weld-shrinkage
- S23 https://law.resource.org/pub/us/cfr/ibr/002/api.5l.2004.pdf
- EN 1993-1-2 (2005): https://www.phd.eng.br/wp-content/uploads/2015/12/en.1993.1.2.2005.pdf
