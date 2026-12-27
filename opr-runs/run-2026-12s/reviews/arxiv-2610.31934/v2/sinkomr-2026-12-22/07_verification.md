# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Rahaman et al., growth study (preprint) | full_text | error | unsupported | quotation fixed; "crystalline" removed from the description of T-25 islands; lamella-position inference dropped (C-01, I-1) |
| C-004 | Rahaman et al., TEM study (preprint) | full_text | error | unsupported | "maps at similar scale" replaced: its maps are far coarser (C-05) |
| C-009 | Firment 1982 | metadata | could not open | — | stays unverified; no finding rests on it |
| C-011 | Hÿtch et al. 1998 | metadata | could not open | — | stays unverified; named only as a benchmark method |

Valid: C-001, C-002, C-005, C-006, C-007, C-008, C-012 (7 sources). C-012 (ref. 22) was added here. The C-008 quotation was replaced with one that bears on the statement it supports. Record lookups: no mismatch beyond preprint years absent from the reference texts, now added; published versions of refs. 36, 37, 39 and 41 were not read.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, methods Topic 2 | ratios 1.030–1.039; 70–90 % relaxed | 1.030–1.039; 68–88 % | FFT script rerun; (1 − 1/r)/0.0427 | yes |
| D-01, synthesis §2 | X-ray maps: about 1.040, 90 % | 4.533/4.355 = 1.041; 92 % | read from the growth study's Fig. 3d | yes |
| Topic 4 | bars 18.5, 27.6, 51.8, 16.2 px/nm | same | bars 185, 138, 259, 323 px over 10, 5, 5, 20 nm; 4a re-measured (the script's 4a line picks up a white panel separator) | yes |
| Topic 4 | lattice 22.4, 35.7, 59.8, 19.3 px/nm; overstated 15–30 % | 22.3, 35.7, 59.8, 19.3; 15–29 % | 1/(f × 0.2297 nm); 5a from the (101) spot would give 23 % | yes (22.4 → 22.3; 16.8 → 16.7 nm) |
| Topic 4 | Fig. 3a within about 7 % | 6 % (opposite sense) | 21.6 against 20.3 px/nm | yes |
| C-01, former I-1 | film about 0.5 µm; rate 76 nm/h; 0.11 µm in 90 min | 0.6 µm; 76; 0.114 µm | thickness re-measured against the 500 nm bar; rate read from the growth study's Fig. 2f | thickness corrected |
| E-01 | 114.4°; guides about 109° | 114.4°; 109° | 180 − 2 atan(2.959/4.594); guide end points in Fig. 5b | yes |
| A-04 | 4.3 % and 3.4 % | 4.27 % and 3.35 % | lattice constants | yes |
| A-02 | factor 1.9 | 1.89 | 51/27 | yes |

Sample T-23 in the growth study (arXiv:2407.02682) was checked in the text, Fig. 2a, Table III and Fig. 4b: weak broad r-GeO2 (002) peak, c = 2.8552 Å, width 0.54°, "crystalline properties ... albeit of lower quality". The review's reading holds.

## 3. Quotations

All 28 claim texts were matched by script: 24 exact, 4 as words only (A-02, A-03, C-03, E-03; page breaks and symbols, checked by hand and verbatim). Short quotations from the paper in the blocks and synthesis were matched and found. One source quotation was not verbatim (C-003, fixed).

## 4. Consistency

No claim differed in tier, verdict, severity or confidence between its block, the synthesis table and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | Only TEGe and O2 were supplied, so the overlayer is GeOx; "abrupt" means morphologically sharp | yes, B-03 | none; composition still unmeasured, Major | — |
| B-05 | The statement reports the lamella; a weak XRD peak fits a mostly amorphous film | yes, B-05 narrowed form | none; Sec. IV states it for the growth temperature with no caveat | — |
| C-01 | The sentence on Fig. 1d describes only what is imaged, and the images show it | partly | claim text changed to the Sec. IV statement, which the finding is about; verdict and Major kept | — |
| C-05 | Sec. III limits the statement to the maps' resolution | yes, C-05 | none; the Abstract drops the condition | — |
| D-02 | Sec. III reports Burgers circuit analysis and Fig. 4b,c show half-planes | yes, D-02, D-03 | none; no circuit, vector or count is shown | — |
| E-03 | Faceting under both overlayers excludes epitaxy, and the wording is only "support" | yes, E-03 | none; reaction or etching untested | — |
| F-01 | The growth study's XRD series supports a temperature trend in crystallinity | yes, F-01 narrowed form | none | — |

No severity or verdict changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | I-1 inferred a raised island from film thickness against the XRR growth rate; the cited TEM study shows films of about 1.5 µm in smooth and patterned areas after 180 min, against about 0.14 µm from the rate | inference removed; mismatch reported as unexplained, as a minor point | synthesis, group_C, extraction, ref_36 | C-01, B-05, F-01 | no |
| 2 | Film thickness given as about 0.5 µm | 0.6 µm | group_C, synthesis, extraction | C-01 | no |
| 3 | C-01 claim text was a local image description while the finding concerns the sample-wide conclusion | claim text now the Sec. IV statement | registry, group_C, claims.json | C-01 | no |
| 4 | T-25 islands called crystalline, attributed to the growth study | "square-patterned" | synthesis, group_C | C-01 | no |
| 5 | TEM study maps said to be at a similar scale | coarser, 2 µm bar | group_C, citations | C-05 | no |
| 6 | Misquotation of the growth study | fixed | ref_37, citations | B-05 | no |
| 7 | A source's hedge ("possibly reflecting") was dropped | restored | group_E | E-03 | no |
| 8 | Ref. 22 not opened; a/c conductivities are calculated, 51 W/m·K measured on polycrystals | added as C-012 and noted | group_A, synthesis, citations | A-02 | no |
| 9 | Small rounding in Topic 4 | 22.3 px/nm, 16.7 nm | 05_methods | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the withdrawn statements.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (ref. 40; mentioned as not read, under E-01 and References), C-011 (geometric phase analysis as the usual tool; methods Topic 2, checklist P-18).
Not rechecked: the phase-residue analysis behind D-01's 4–9 nm spacing and D-03 (neither is Critical or Major; D-01's verdict also rests on the lattice spacings and X-ray maps); published versions of the preprints read.
