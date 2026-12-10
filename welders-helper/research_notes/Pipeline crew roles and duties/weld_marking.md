# Pipeline girth weld numbering, marking and tracking (Canada / CSA Z662 focus, with API 1104 / US notes)

NOTE ON SOURCE TYPES. Three tiers are kept separate throughout:
- STANDARD = code or regulation text (CSA Z662, API 1104, 49 CFR).
- COMPANY SPEC = an owner's or contractor's written specification or procedure. These are binding on that job but differ from job to job. Most of the Canadian specs below were filed with the Canada Energy Regulator (CER).
- FIELD PRACTICE = trade articles, vendor blogs and forums.

The CSA Z662 text itself could not be retrieved (paywalled). Canadian findings come from company specs that say they implement Z662.

## 1. Weld numbering conventions (sequence, prefixes, tie-ins, repairs, cut-outs) and who assigns them

### Takeaway
No code fixes a numbering format. API 1104, Z662 and the US rules only require each weld to be uniquely identified and traceable, and the owner chooses the scheme. Real specs use a few common patterns:
- Numbers run in sequence and go up in the direction of flow or construction.
- Tie-ins get a "T", repairs get "R"/"R1"/"R2", and cut-out replacements get "CO".
- A delayed re-shot gets "D" and a verification shot gets "V".
- Inserted welds get letter suffixes (19A, 19B).
- The contractor's production crew writes the number on the pipe, and the owner's inspector and X-ray crew check it.

### Cited Findings
- COMPANY SPEC (Canada, 2011, "Specification for Pipeline Construction (Canada) – Pipeline Welding", CPCS-SPEC-PLW-002 Rev 1, filed with the CER):
  - Cl. 11.17.6: "The Contractor shall provide a system for assigning a unique weld number to each completed weld, and for tracing the identity of base metals to mill test certificates, WPS, welders or welding operators, NDT results, and pressure test results… The methods used shall be acceptable to and approved by the Company." The contractor creates the system and the owner approves it.
  - Weld parameter checks must "Identify all parameter locations by weld number, weld pass and weld procedure used" (Cl. 11.3).
  - [CER filing](https://docs2.cer-rec.gc.ca/ll-eng/llisapi.dll/fetch/2000/90464/90552/643663/661686/778468/833196/A2V2D0_-_Condition_17_-_Field_Joining_Program_-_Appendix_B1_Specifications_for_Pipeline_Construction_Pipeline_Welding_Rev.1.pdf?nodeid=833197&vernum=-2)
- COMPANY/NDT CONTRACTOR PROCEDURE (Acuren "AGI RT 03 Rev 3, Radiographic Inspection for CSA Z662 Pipeline Welds", July 2012, filed with the CER as Appendix B4 of the same Field Joining Program), Cl. 6.3:
  - "In the absence of specific client requirements, welds shall be identified with the prefix X (e.g. X1, X2 etc.)"
  - "Repairs are identified using the original identification with R1, R2 added as applicable."
  - "Replacement welds that have been removed or 'cut out' shall be marked with the suffix CO. Where two new welds are required due to a cut out, they shall be identified as CO-A (upstream side) and CO-B (downstream side)."
  - A re-shot taken 24 to 48 hours later "shall be identified with a 'D' for delay radiograph."
  - "Verification radiographs are identified using the original identification followed by the letter V."
  - [CER filing, Acuren AGI RT 03](https://docs2.cer-rec.gc.ca/ll-eng/llisapi.dll/fetch/2000/90464/90552/643663/661686/778468/833196/A2V2D8_-_Condition_17_-_Field_Joining_Program_-_Appendix_B4_-_Radiographic_Inspection_for_CSA_Z662_Pipeline.pdf?nodeid=833432&vernum=-2)
- COMPANY SPEC (TransCanada TES-NDT-RT Rev 2, effective 2004-02-28, written to CSA Z662-03; filed as a Keystone XL exhibit with the South Dakota PUC), Cl. 10.2:
  - Pipeline welds are numbered "using the sequence specified by the Company". Station and assembly welds use "the number specified on the piping drawings".
  - Cut-outs: "Replacement welds (cutouts) shall be identified by adding the suffix 'CO' to the original weld number."
  - Repairs: "adding the suffix 'R' for the first repair, or 'R2' for a second repair, to the original weld number."
  - Film of a replacement weld goes "in the same slot or envelop as the original (cutout) weld" (Cl. 11).
  - [SD PUC exhibit](https://puc.sd.gov/commission/dockets/HydrocarbonPipeline/2014/HP14-001/draexhibits/85.pdf)
- COMPANY SPEC (Techint for TGP Camisea, Peru, 2794-L-ME-00004 Rev 1, 2002). This is the most detailed public numbering scheme found:
  - "Numbers corresponding to welded joints shall always increase in the flow direction." "Production shall be in charge of recording the welded joint number on the pipe."
  - Format is PK (kilometre point) plus number, e.g. PK19.
  - Cut-out replaced by one weld: "PK19 CO". Cut-out replaced by a nipple (pup): the first weld in the flow direction is "PK19 CO" and the second is "PK19 NCO".
  - Pup with a wall-thickness change: "PK 19 NT / PK 19 NTI".
  - Inserted welds: "PK19 - PK19A - PK19B - PK19C - PK20".
  - Deleted numbers are listed so the record stays traceable ("joints 20 21 and 22 do not exist").
  - Tie-ins: "A 'T' shall be written before the corresponding welding joint. Example: PKT21".
  - Final tie-ins between hydrotest sections use the prefix "FT".
  - Valve station welds: "BV13/21". Scraper trap welds: "PKTS 2/12". Crossings use the suffix "CR", e.g. "PK 6/8 CR".
  - Repair radiographs carry "the weld number followed by R. and welder repair ID."
  - [Techint/TGP spec](https://etechinternational.org/wp-content/uploads/appendix_7a_TGP_Techint_identification_of_welds_for_radiagraphic_inspection_English.pdf)
- COMPANY SPEC (Enbridge Design Standard D03-104 Weld Inspection, Rev 3.1, June 2010, filed with the CER), Cl. 4.5.2: "All film shall be clearly marked with weld numbers, which shall be recorded on as-built drawings… The Pipelines or Facilities Construction Services Manager shall determine the film identification system". The owner's construction manager picks the system. [CER filing, Enbridge D03-104](https://docs2.cer-rec.gc.ca/ll-eng/llisapi.dll/fetch/2000/90464/90552/643663/661686/778468/872713/A3C1J4_-_04_Cond_11a_-_Appendix_A2_-_Design_Standard_D03-104_2009_Weld_Inspection.pdf?nodeid=872549&vernum=-2)
- FIELD PRACTICE (vendor blog): a repair gets "its own row, numbered from the original", with the example "RT-104-R1". [Veriweld](https://veriweld.com/pipeline-weld-log)
- STANDARD (US, 49 CFR 195.266, liquid lines): operators must keep for the life of the facility a record of "The total number of girth welds and the number nondestructively tested", plus the number rejected and how each was disposed of. [LII 49 CFR 195.266](https://www.law.cornell.edu/cfr/text/49/195.266)
- STANDARD (US, PHMSA interpretation, gas, seen in search snippet only): the record may show "by milepost, engineering station, or by geographic feature, the number of girth welds made", and "any method of recording the location of welds may be used." [PHMSA PI-71-052](https://www.phmsa.dot.gov/regulations/title49/interp/pi-71-052)

### Inferences
- A realistic Canadian mainline weld number for a game:
  - A plain sequential number, often with a spread or section prefix set by the owner, such as "X1047" (Acuren default) or "PK19" (Techint).
  - Tie-ins get a "T" (e.g. "T1047" or "PKT21").
  - Repairs add "R1" or "R2" (e.g. "1047R1"); TransCanada's form is "1047R" then "1047R2".
  - A cut-out replacement becomes "1047CO". If a pup goes in, the two new welds are "1047CO-A" (upstream) and "1047CO-B" (downstream) under Acuren, or "CO"/"NCO" under Techint.
- Three-repairs-then-cut-out logic was not checked against Z662 in this research. Treat it as unverified.

### Gaps
- The actual CSA Z662 clause text on weld identification and records was not retrieved. Search snippets show Z662 requires defect reports to include "weld identification; description, position, and length of defects; date", but this was not verified from the standard.
- No public source was found naming who physically writes the weld number on a Canadian spread: welder, helper, foreman or inspector. Techint says "Production" (the contractor's crew). CPCS says the contractor provides the system.

## 2. Welder identification (numbers, stencils, per pass or per weld; who marks)

### Takeaway
Welders get a unique ID number. In the CPCS Canadian spec, each welder marks his own number next to the weld with an indelible crayon, and a number is never reused. API 1104 leaves the method (stencil, stamp or weld map) to the company. CNRL records the ID only on weld maps. Per-pass IDs (root, hot pass, fill, cap) are normal practice in weld logs, because different welders run different passes on a spread.

### Cited Findings
- COMPANY SPEC (CPCS-SPEC-PLW-002, Canada 2011):
  - Cl. 10.2.20: "Each welder shall be assigned a unique number to identify their welding. No other welder shall receive the same number and if a welder is terminated or leaves the project the number shall not be reassigned. The Contractor shall provide a list of qualified welders with corresponding numbers to the Company."
  - Cl. 11.10.13: "Each welder shall identify his Work by marking the pipe next to the weld with his unique identification number using an indelible permanent marking crayon."
  - Cl. 11.10.9 sets a minimum of two root-pass and two second-pass welders for pipe over 323.9 mm OD. So several welders' numbers end up on one weld.
  - [CER filing](https://docs2.cer-rec.gc.ca/ll-eng/llisapi.dll/fetch/2000/90464/90552/643663/661686/778468/833196/A2V2D0_-_Condition_17_-_Field_Joining_Program_-_Appendix_B1_Specifications_for_Pipeline_Construction_Pipeline_Welding_Rev.1.pdf?nodeid=833197&vernum=-2)
- COMPANY SPEC (CNRL Pipeline Welding Specifications 2009, Alberta operator, filed with the CER): "All qualified welders will be issued with a unique identification symbol to identify their welds. This identification shall be applied by the use of documented weld maps." Here the ID lives on paper, not the pipe. [CER filing, CNRL](https://docs2.cer-rec.gc.ca/ll-eng/llisapi.dll/fetch/2000/90464/90552/778495/778332/777802/A2K5D7_-_CNRL_Pipeline_Welding_Specifications_2009.pdf?nodeid=777845&vernum=1)
- COMPANY SPEC (Enbridge D03-104), Cl. 4.8 record list:
  - Includes "Welder Identification Numbers" and "Weld Map Identifying Welders and Radiographed Welds".
  - Weld maps "shall show… the identification of the welders for each weld joint" (tankage clause).
  - The welding or site inspector must ensure contractors are "accumulating daily the required record files".
  - [CER filing, Enbridge](https://docs2.cer-rec.gc.ca/ll-eng/llisapi.dll/fetch/2000/90464/90552/643663/661686/778468/872713/A3C1J4_-_04_Cond_11a_-_Appendix_A2_-_Design_Standard_D03-104_2009_Weld_Inspection.pdf?nodeid=872549&vernum=-2)
- STANDARD (API 1104, per a secondary study guide, not verified against the standard): each welder must identify his work in the manner the company prescribes or agrees to, such as a stencil, stamp or weld map. The guide also says typical practice is a unique stencil or ID code applied next to each completed weld, by die stamp or paint marker per company rules. Where stamping is banned, weld maps tied to the joint tally carry the traceability. [open-exam-prep API 1104 guide](https://open-exam-prep.com/study-guides/aws-cwi-endorsement-api-1104/repair-and-documentation/welding-records-and-traceability)
- FIELD PRACTICE (Miller Electric trade article on Welded Construction L.P.'s crew, Clearbrook MN to Kerrobert SK line):
  - The superintendent "assigns each of them a number. These numbers are then written on the pipe next to the joint." This "aids in troubleshooting welding flaws."
  - Crew sequence: stringer (root) welders, then "two 'firing line' welders make the hot pass and one of the fill passes," then "two 'back end' welders add the second fill and cover passes."
  - [welding.com / Miller](https://welding.com/articles/precision-counts-on-pipeline-welds-but-speed-pays-the-bill/)
- FIELD PRACTICE (vendor blog): a weld log should record a welder stencil for root, hot pass, fill and cap, written in every pass column even when one welder ran both fill and cap. [Veriweld](https://veriweld.com/pipeline-weld-log)
- FIELD PRACTICE (Techint/TGP): film identification includes "the welder's number" with the weld number, date, diameter and section. [Techint/TGP spec](https://etechinternational.org/wp-content/uploads/appendix_7a_TGP_Techint_identification_of_welds_for_radiagraphic_inspection_English.pdf) Note: this detail comes from a search summary of the companion Techint appendix 7b and was not read directly.
- FIELD PRACTICE (AWS forum, shop context, not pipeline): "most use a paint stick and initials or a stencil of some kind." [AWS forum "welder stencils"](https://app.aws.org/forum/topic_show.pl?tid=33080). This comes from a search summary and was not fetched.

### Inferences
- On a realistic Alberta spread, the welder or his helper writes the welder's number on the pipe beside the weld in crayon or paint stick.
- With several welders per weld, the pipe ends up carrying a string of numbers, one per welder or pass: root welders (two, one per side on big pipe), hot pass, fill and cap. The inspector copies them onto the weld tally or map.
- A per-side or per-pass layout such as "R 07/12  H 21  F 33  C 33" is plausible for a game. No source shows an exact written format, so treat it as invented.

### Gaps
- No source gave an exact on-pipe welder-ID format (e.g. "G-07") or the order the numbers are written in.
- No source confirmed whether the helper or the welder writes it in practice; the CPCS spec says "each welder".
- Hard stamping on pipeline pipe: the CPCS spec bans cold die stamping for pipe identification (Cl. 11.17.8). No source found on stamping girth welds themselves.

## 3. Marking materials and location on the pipe (welders, NDT crews, coaters)

### Takeaway
Specs call for "indelible permanent marking crayon", meaning a paint stick or crayon such as Markal, for welder numbers and transferred pipe numbers. Some foreign specs call for yellow or contrasting indelible paint. The X-ray crew lays lead location markers starting from zero at 12 o'clock (top dead centre) and running clockwise. An arrow drawn on the downstream side of the weld shows which way they run, and the "0" and weld number are painted on the pipe. Pipe joint numbers, heat numbers and pup lengths are transferred with crayon to every cut piece, inside and out.

### Cited Findings
- COMPANY SPEC (CPCS, Canada):
  - Welders mark "next to the weld… using an indelible permanent marking crayon" (Cl. 11.10.13).
  - "Manufacturer's pipe joint numbers, pup length and heat numbers shall be transferred to each length of pipe (pup), on both the ID and OD, cut from any full joint of pipe… using indelible permanent marking crayons" (Cl. 11.1.7).
  - Remaining pipe is marked "using an indelible marker, the pipe number, heat number and length of each piece. Identification of pipe by cold die stamping is not permitted" (Cl. 11.17.8).
  - Temperature-indicating crayons are used for preheat and interpass checks (Cl. 11.9.4).
  - [CER filing](https://docs2.cer-rec.gc.ca/ll-eng/llisapi.dll/fetch/2000/90464/90552/643663/661686/778468/833196/A2V2D0_-_Condition_17_-_Field_Joining_Program_-_Appendix_B1_Specifications_for_Pipeline_Construction_Pipeline_Welding_Rev.1.pdf?nodeid=833197&vernum=-2)
- NDT PROCEDURE (Acuren AGI RT 03, for Z662 welds):
  - Cl. 6.4.1: "An arrow with a permanent marker will be marked on the downstream side of the weld joint indicating the direction of location markers. Location markers will be placed following the direction of the arrow."
  - Cl. 6.4.2: location markers "must be placed on the part not on the film cassette". They are lead numbers in metric centimetre steps: 0, 2, 4… for NPS 2; 0, 3, 6… for NPS 4; 0, 5, 10, 15, 20… for NPS 3, 6 to 18 and NPS 20 and over (table partly garbled in extraction). "There must be a 5 cm marker at the overlap of successive films e.g. 0-35, 35-70, 70-105".
  - The weld ID (X1, X2…) "shall use lead characters that will appear as a radiographic image". An indelible marker is allowed only to fix errors or omissions.
  - [CER filing, Acuren](https://docs2.cer-rec.gc.ca/ll-eng/llisapi.dll/fetch/2000/90464/90552/643663/661686/778468/833196/A2V2D8_-_Condition_17_-_Field_Joining_Program_-_Appendix_B4_-_Radiographic_Inspection_for_CSA_Z662_Pipeline.pdf?nodeid=833432&vernum=-2)
- COMPANY SPEC (TransCanada TES-NDT-RT), Cl. 10.2(c): "the location markers shall be placed in a clockwise direction on the down-stream side of the weld and the zero marker (clearly marked by an arrow) shall correspond to the 12 o'clock position (top dead center)." [SD PUC exhibit](https://puc.sd.gov/commission/dockets/HydrocarbonPipeline/2014/HP14-001/draexhibits/85.pdf)
- COMPANY SPEC (Enbridge D03-104), Cl. 4.5.2:
  - Markers are oriented "with the zero point at the top dead center on horizontal pipe runs and… at the point where the weld first starts (button) on vertical pipe runs."
  - They "shall run clockwise from the zero point, when viewed from upstream or facing the direction of construction progress."
  - Before tie-ins to existing pipe, "The inspector shall mark the position of the thinnest measurements and the average thickness on the pipe surface" (UT wall check).
  - [CER filing, Enbridge](https://docs2.cer-rec.gc.ca/ll-eng/llisapi.dll/fetch/2000/90464/90552/643663/661686/778468/872713/A3C1J4_-_04_Cond_11a_-_Appendix_A2_-_Design_Standard_D03-104_2009_Weld_Inspection.pdf?nodeid=872549&vernum=-2)
- COMPANY SPEC (Techint/TGP): "Positioning of tapes (with hoop distance marks every to 10 cm), will be done starting from the 12 o'clock position (zero point). Marking shall increase clockwise." [Techint/TGP spec](https://etechinternational.org/wp-content/uploads/appendix_7a_TGP_Techint_identification_of_welds_for_radiagraphic_inspection_English.pdf)
- COMPANY SPEC (search summary of a Techint companion appendix and other foreign method statements, not fetched): the radiographer marks "0" and the weld number on the pipe with indelible paint. Another spec says "all numbers will be written on the joints using yellow paint approved by the third party inspection agency". A Betara spec says the weld number and welder code are marked "on the pipe coating with contrasting indelible paint". These came only through search summaries and should be treated as lower confidence. [Techint appendix 7b](https://etechinternational.org/wp-content/uploads/appendix_7b_TGP_Techint_weld_radiographs_qualificatons_taking_interpreting_English.pdf)
- PRODUCT INFO: Markal M-10 Paintstik (white) is sold for marking "welds, ingots, castings, forgings" and is rated to 1800°F, so it can be written on hot metal. [Airgas Markal listing](https://www.airgas.com/product/Welding-Products/Welding-Support-Equipment/Markers-Soapstone-%26-Scribes/p/MKL82020)
- STANDARD (API 1104, via Techint's reference list): Techint cites "API 1104/99 19th Ed. Par. 11.1.8" as the basis for radiographic identification. [Techint/TGP spec](https://etechinternational.org/wp-content/uploads/appendix_7a_TGP_Techint_identification_of_welds_for_radiagraphic_inspection_English.pdf)
  - A search snippet of an OCR copy says 11.1.8 requires images to be identified with lead numbers, letters or markers so that the weld and any imperfection can be located. Where several images cover one weld, markers must appear on each image and overlap adjacent ones. Not verified against the official text.
  - TransCanada Cl. 10.2(a)-(b) says the same thing in its own words: "lead numbers, letters or flash cards… to ensure that the location of the weld and any discontinuity in the weld can be quickly and accurately located". When more than one film is used, "the weld marker location shall be common to two successive films". [SD PUC exhibit](https://puc.sd.gov/commission/dockets/HydrocarbonPipeline/2014/HP14-001/draexhibits/85.pdf)
- COATING (INGAA/CEPA Practical Guide for Pipeline Construction Inspectors, 2016):
  - Inspectors "Ensure that all required x-rays are completed before applying protective coatings" and "Check all weld joints for holidays after being coated".
  - Pipe received is checked "against the pipe tally sheet (number and length of each pipe joint the pipe mill has sent)".
  - [INGAA/CEPA guide](https://ingaa.org/wp-content/uploads/2016/06/29692.pdf)

### Inferences
- A realistic sequence of marks on one weld:
  1. The welders' numbers in crayon or paint stick next to the weld.
  2. The weld number, written by the production crew.
  3. The X-ray crew's downstream arrow and "0" at 12 o'clock, with lead numbers laid on the pipe while shooting, not left behind.
  4. After coating, the numbers probably have to be re-marked on the coating.
- White and yellow paint sticks are the obvious colours on black or grey steel and on green or tan FBE coating. No Canadian source fixes a colour.

### Gaps
- No source gave a set distance from the weld (e.g. "within 6 in") or an o'clock position for the weld number or welder numbers. "Next to the weld" is the only wording found. Which joint gets the marks (upstream or downstream) was not specified for welder numbers; only the X-ray arrow goes on the downstream side.
- No Canadian source names paint stick colours, or soapstone for weld IDs.
- No source on what coating crews write: coating batch, coater ID or holiday-repair marks. INGAA's coating forms list pipe and joint number, product, and batch or lot, but say nothing about marks on the pipe.

## 4. How X-ray/NDT uses the markings (film ID, reports, repair marking, cut-outs)

### Takeaway
Each radiograph shows the weld number in lead, plus clock-referenced lead location markers (cm from zero at top dead centre, running clockwise), so a defect can be found on the pipe again. Reports go to the owner daily. The report lists defect type, location and accept/reject for each weld. Repairs are re-shot under the original number plus R/R1/R2. Cut-out replacements are filed with the original weld's film under "CO".

### Cited Findings
- NDT PROCEDURE (Acuren AGI RT 03):
  - Film must be long enough "that two reference marker locations are common to two successive images."
  - Report fields include: Date, Identification, Pipe Diameter, Material Thickness, Technique, Number of Exposures, "Discontinuity Types", "Discontinuity Location", "Accept/Reject", Client Signature, and Technician signature/certification.
  - "An RT Level II or III technician shall carry out final interpretation and sign the report."
  - Acceptance per "Section 7.11 in CSA Z662".
  - [CER filing, Acuren](https://docs2.cer-rec.gc.ca/ll-eng/llisapi.dll/fetch/2000/90464/90552/643663/661686/778468/833196/A2V2D8_-_Condition_17_-_Field_Joining_Program_-_Appendix_B4_-_Radiographic_Inspection_for_CSA_Z662_Pipeline.pdf?nodeid=833432&vernum=-2)
- COMPANY SPEC (TransCanada TES-NDT-RT):
  - Reports "shall be made available to the Company on a daily basis, at the time designated by the Company."
  - Film boxes are labelled with "Project name and number, Range of weld numbers, Dates exposed, Box number, RT Contractor and Radiographer names", and "Each box shall contain a copy of the interpretation sheet for every film."
  - Film interpretation is by a Level II radiographer, on "a high intensity viewer".
  - Tie-ins and repairs are shot DWSI with gamma ray, not by crawler X-ray (technique table).
  - [SD PUC exhibit](https://puc.sd.gov/commission/dockets/HydrocarbonPipeline/2014/HP14-001/draexhibits/85.pdf)
- COMPANY SPEC (Enbridge D03-104):
  - Clock-referenced markers are there "To ensure positive identification of repair areas".
  - "All regulated mainline piping welds and tie-in welds including repairs shall be 100 per cent radiographically or ultrasonically inspected".
  - "A higher than acceptable rate of weld repairs from a particular welder will be reason to perform additional checks."
  - [CER filing, Enbridge](https://docs2.cer-rec.gc.ca/ll-eng/llisapi.dll/fetch/2000/90464/90552/643663/661686/778468/872713/A3C1J4_-_04_Cond_11a_-_Appendix_A2_-_Design_Standard_D03-104_2009_Weld_Inspection.pdf?nodeid=872549&vernum=-2)
- COMPANY SPEC (CNRL 2009): "100% of field butt welds shall be radiographed for 100% of their circumference." Seen in search summary only. [CER filing, CNRL](https://docs2.cer-rec.gc.ca/ll-eng/llisapi.dll/fetch/2000/90464/90552/778495/778332/777802/A2K5D7_-_CNRL_Pipeline_Welding_Specifications_2009.pdf?nodeid=777845&vernum=1)
- COMPANY SPEC (CPCS, Canada):
  - "Tie-in welds shall not be NDT inspected until they are cool to touch" (11.1.5).
  - The owner may hold production welds "for 1 additional day for post weld inspection" (11.1.4).
  - If more than 15% of a day's welds fail, the owner may suspend welding (11.4.1). It may "unilaterally remove a welder from production" for too many defects (11.4.2).
  - Repair-welder qualification simulates through-wall repairs at about 12 to 2 o'clock and 4 to 6 o'clock, and back-weld repairs at about 10 to 12 o'clock and 6 to 8 o'clock. Minimum repair segment is 150 mm for OD over 323.9 mm (10.2.15 to 10.2.17).
  - Arc-burn repair forms must record "weld number; pipe number containing the arc burn, circumferential location of the arc burn, remaining wall thickness" (11.14.5(j)).
  - [CER filing](https://docs2.cer-rec.gc.ca/ll-eng/llisapi.dll/fetch/2000/90464/90552/643663/661686/778468/833196/A2V2D0_-_Condition_17_-_Field_Joining_Program_-_Appendix_B1_Specifications_for_Pipeline_Construction_Pipeline_Welding_Rev.1.pdf?nodeid=833197&vernum=-2)
- FIELD PRACTICE (foreign radiography SOPs on Scribd, search summary only): "all defect locations shall be marked for repairing". Repaired areas use "the original identification number plus the letter R" and are re-shot with an extra 6 in of weld on each side. [Scribd RT SOP](https://www.scribd.com/document/467449736/SOP-OF-RADIOGRAPHY). Lower confidence.
- FIELD PRACTICE (Miller article): a rejected weld is removed "with an acetylene and oxygen cutting torch and redo the weld", and "A project this long [52 miles] typically has 10 to 15 welds cut out." [welding.com / Miller](https://welding.com/articles/precision-counts-on-pipeline-welds-but-speed-pays-the-bill/)

### Inferences
- For a game, the X-ray result for a weld reads like: "Weld 1047: reject. Incomplete penetration at 112–131 cm" (cm from the 12 o'clock zero, clockwise looking downstream).
- On 914 mm (36 in) pipe the circumference is about 287 cm, so 3 o'clock is about 72 cm. This is arithmetic, not sourced.
- The repair crew finds the spot from the downstream arrow and zero mark, marks the excavation length on the pipe, repairs it, and the weld is re-shot as "1047R1".

### Gaps
- No source describes a "morning meeting" where X-ray results are read out. TransCanada only says reports are due daily at a time the owner sets.
- No source shows exactly how the defect is drawn on the pipe (circle, bracket, paint colour). It is only "marked for repairing".
- The Z662 repair limits (number of repair attempts allowed before cut-out) were not retrieved.

## 5. Records: weld map, weld tally, as-built, inspector's daily reports

### Takeaway
Every weld number ties into one chain of records:
- The mill pipe tally (joint numbers, heats, lengths).
- The weld map or tally: weld number, joints on each side, welders per pass, WPS, station or chainage.
- RT or UT reports and film.
- Repair and cut-out records.
- As-built drawings and alignment sheets.

The welding inspector writes daily progress reports and makes sure the contractor builds these records every day.

### Cited Findings
- COMPANY SPEC (CPCS, Canada): the contractor keeps "a permanent written record of pipe used that, as a minimum, includes the pipe number and heat number". Records use "weld maps, as-built drawings and isometric spool drawings… These records shall be transferred to the Company in the turnover package" (11.17.8 to 11.17.9). [CER filing](https://docs2.cer-rec.gc.ca/ll-eng/llisapi.dll/fetch/2000/90464/90552/643663/661686/778468/833196/A2V2D0_-_Condition_17_-_Field_Joining_Program_-_Appendix_B1_Specifications_for_Pipeline_Construction_Pipeline_Welding_Rev.1.pdf?nodeid=833197&vernum=-2)
- INDUSTRY GUIDE (INGAA Foundation and CEPA Foundation, Canada's pipeline association, 2016), Table 89:
  - Welding inspection outputs include: Radiographic Records; Visual Inspection Report(s); NDE Results (e.g., radiographic film); Welding Parameter Form; Mainline Welding Report; List of Qualified Welders' Reports; "Tie-in and Poorboy (i.e., short section) Welding Report(s)"; Weld Mapping; Damaged Pipe Report.
  - Daily: "Number of front end / back end welds completed and the number of welds rejected on a daily basis" and "Start and end locations for the Welding crews".
  - Stringing reports record "chainages / station numbers of strung pipe and the pipe wall thickness".
  - [INGAA/CEPA guide](https://ingaa.org/wp-content/uploads/2016/06/29692.pdf)
- COMPANY SPEC (Enbridge D03-104), Cl. 4.8.3: "The welding or site inspector shall be responsible to ensure that all contractors are accumulating daily the required record files as work progresses". Weld numbers on film "shall be recorded on as-built drawings". [CER filing, Enbridge](https://docs2.cer-rec.gc.ca/ll-eng/llisapi.dll/fetch/2000/90464/90552/643663/661686/778468/872713/A3C1J4_-_04_Cond_11a_-_Appendix_A2_-_Design_Standard_D03-104_2009_Weld_Inspection.pdf?nodeid=872549&vernum=-2)
- FIELD PRACTICE (vendor blog), weld log columns: weld number, date, station or milepost, weld type, tie-in flag, joint or heat number each side, size, wall thickness, grade, WPS, preheat, root, hot, fill and cap stencils, visual, NDE method, report number, NDT result, and disposition (repair or cut-out). [Veriweld](https://veriweld.com/pipeline-weld-log)
- STANDARD (US): 49 CFR 195.266 lifetime record of girth weld counts, the number tested and rejected, and disposition. [LII 49 CFR 195.266](https://www.law.cornell.edu/cfr/text/49/195.266)
- STANDARD/BOK (API 1169 Pipeline Construction Inspector body of knowledge, via search summary): as-built records include "weld maps/logs, NDE maps/logs". [API 1169 BOK](https://www.api.org/~/media/files/certification/icp/icp-certification-programs/1169/1169_bok_20200107.pdf)

### Inferences
- A game "weld tally" screen could carry: weld no., KP/chainage, upstream joint no./heat, downstream joint no./heat, WPS, welder numbers per pass, date, visual OK, RT report no., result (Accept / Repair / Cut-out), and repair no.
- The inspector's daily report could carry: welds today front end and back end, repairs, cut-outs, crew start and end chainage.

### Gaps
- No public example of a filled-in Canadian weld tally or weld map sheet was retrieved.
- The CSA Z662 record-keeping clause text was not retrieved.
