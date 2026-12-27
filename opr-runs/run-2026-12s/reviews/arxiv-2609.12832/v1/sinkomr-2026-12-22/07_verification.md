# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or could not be opened.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014, C-015, C-017 (16 sources). Quotations were matched mechanically against the downloaded full text (C-001, C-003 to C-006) or against the abstract fetched from OpenAlex (the others). Record lookup: 13 match; 3 flagged differences are not errors (C-001: preprint year 2024 against journal year 2026; C-003: the reference text lacked a year, now added; C-004: form of the first author's name). C-011 carries a published correction, already noted.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-09 | separations 124, 129, 140, 140 ps | 123.5, 129.0, 140.0, 139.5 | digitizer rerun; axis calibration checked against the tick positions in the figures | yes |
| B-09 (added) | second peak broader, relative height 0.058 to 0.024 | 29 vs 18.5 ps (504.6); 32 vs 28.5 (168.2); 32 vs 23.5 (spot blue) | half-maximum widths on lightly smoothed traces | new |
| C-04 | exponent 0.38 | 0.38 | ln(19.7/12.3)/ln(42.3/12.4) = 0.471/1.227 | yes |
| C-05 | 2.0; factor 2.7; 1.40 | 2.02; 2.7; 1.40 | ln(52000/780)/ln(42.3/5.3); 4270/1600; ln(12.2)/ln(6) | yes |
| C-06 | t_D faster than 1/N | exponent -0.80 over the full range | ln(31/4.2)/ln(42.6/3.5) | no: the statement used a sub-range with an outlying end point; replaced |
| D-07 | exponent 1.5; 7-fold | 1.53; 7.3 to 8.0 | ln(1.08e7/2.01e6)/ln 3; 2.21e6/3.01e5, 2.01e6/2.52e5 | yes |
| D-11 | no more than about 23-fold | 23.1 | 3.5e3/151.4 | yes |
| B-02 | 2e4 and 80 photons per particle | 1.9e4; 78 | 42e-3/4.97e-19 × 2.3e-13; 168e-6 likewise | yes |
| C-02 | exponent about 1.7; 1.04 | 1.68; 1.04 | ln(5.2e4×12.3/(4100×19.7))/ln(42.3/12.3); digitizer integrals | yes |
| D-03 | ratio about 27 | 27.6 | 1.75e7/6.35e5 | yes |
| 05 Topic 3 | 11, 14, 16 points | 11, 14, 16 | counted on Fig. 2 images | yes |
| B-04 | 290; 2900 | 289; 2890 | 5.2e4/180; × 10 | yes |

## 3. Quotations

`build_claims.py --paper` matched 38 of 41 claim texts exactly. The other three (A-06, C-02, D-04) differ only by symbols, superscripts or hyphenation and were checked by hand against the extracted text: verbatim. Short quotations in the blocks on Critical and Major claims ("near 1/N", "may facilitate", "indicates") are verbatim.

## 4. Consistency

No claim differed in verdict, severity or confidence between its block, the synthesis table and `claims.json`. `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-09 Critical | delayed peaks appear only under strong pumping in both geometries; a reflection replica is excluded by their own traces | partly | replica alternative withdrawn and answered; reply added. Verdict and severity kept: the identification, not the observation (B-08), is the claim | — |
| D-08 Critical | distinct delayed peak and advancing peak at 2.1 mm only | partly; Kobiyama's length pattern was misdescribed | corrected and answered (fluences differ 2- to 17-fold) | — |
| D-11 Critical | 5.3e3/168 gives about 32 | no | answered (buildup time already reported at 3.5e3) | — |
| D-12 Critical | offered as "may facilitate" | yes | none; its premise is unestablished | — |
| E-01 Critical | several SF signatures appear together | yes | none (replicas dropped from the alternatives) | — |
| A-07 Major | observing SF shows the conditions hold | no | answered (circular) | — |
| B-02 Major | only relative fluence matters for scalings | yes (severity rests on absolute values for D-11) | none | — |
| B-05 Major | peaks are later than the onset of the low-fluence signal | yes | none | — |
| C-04 Major | excited number is not proportional to fluence | yes | none | — |
| C-05 Major | Fig. 2c fit is quadratic | yes | none | — |
| C-06 Major | full-range trend follows ln N / N | no | answered; argument replaced (time origin, misfit) | — |
| C-08 Major | scalings agree qualitatively with SF | yes | wording on delay revised | — |
| D-05 Major | peak advances by 15 ps as stated | yes | none | — |
| D-07 Major | 1.5 is nearly linear beside the 3.0 mm case | yes (7-fold jump) | none | — |
| D-09 Major | higher onset means ASE cannot be sustained | yes | none | — |
| E-02 Major | implications are stated as prospects | yes (the "understanding" rests on E-01) | none | — |

No severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Reflection replica offered as a live explanation although width, relative height and geometry dependence argue against it | withdrawn as a likely explanation; evidence given | group_B, group_E, 05_methods, 06_synthesis | B-09, E-01 | no |
| 2 | Kobiyama's stripe results said to match these data sets; they report ringing only for long stripes | described correctly | group_D, group_B, 06_synthesis | B-09, D-08 | no |
| 3 | "t_D falls faster than 1/N" relied on a sub-range | replaced with full-range exponent, point misfit and unstated time origin | group_C, group_E, 06_synthesis | C-06, C-08, E-01 | no |
| 4 | Cross-section attributed to a shell "of their size"; the paper gives no size | wording corrected | group_B, 06_synthesis | B-02 | no |
| 5 | T2 "of order 10 ps or more" | "above about 7–25 ps" | group_A | A-07 | no |
| 6 | Ringing-period expectation flagged as recollection only | tied to C-001 and C-005 as the reviewer's inference | group_B, citations | B-09 | no |
| 7 | Unopened Refs. 2, 3 cited for the sech² shape | restated as the paper's citation and recollection | group_C, 06_synthesis | C-01 | no |
| 8 | Citation verification marked partial with all sources confirmed | set to all | 06_synthesis, run.json | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Statements flagged as recollection (the sech² shape in C-01; delay exceeding burst duration in ideal SF in C-06; room-temperature dephasing times in A-07) remain so.
