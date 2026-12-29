# Verification log

Done in a fresh context: yes (the checker had the phase files and outputs, not the reasoning that produced them)
Web access: yes (some hosts refused or returned 503; see section 1)

Mechanical checks: `verify_citations.py` 14 of 14 records match; `build_claims.py --paper plain.txt --write` 44 claims, 0 problems.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Herklotz et al., Phys. Rev. B 111, 195208 (2025) | abstract | could not open (full text) | — | marked unverified: the cross sections taken from it are not in the abstract |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014 (13 sources).

Notes. C-007 (behind E-05, E-07) was opened in full. C-002 (behind A-01) was opened in full as arXiv v2. C-003 (behind A-04) is supported by its title and a search summary only; the Springer page returned 503, two other hosts were not allowed by the network settings, and OpenAlex and Semantic Scholar give no abstract or open copy. C-004 was checked as an abstract: it supports the c-channel site, the shallow-donor signatures and a barrier near 0.57 eV, not a cross section or room-temperature decay. C-009 and C-010 are cited only for what their abstracts do or do not report. OpenAlex returns a second record (10.1002/pssb.70022, same title) for reference 2; Crossref lists no correction or update link between them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-05, I-3 | hop times 2.9, 17.9 µs; ratio 6 | 2.9, 18.0 µs; 6.2 | 1/(2.73e13·exp(−0.47/0.02585)); 1/(2.06e13·exp(−0.51/0.02585)) | yes |
| E-07, I-3 | f(H)=f(D)^6: 0.5→~1 %, 0.8→25 % | 1.4 %, 25 % | 0.5^6.17, 0.8^6.17 | yes |
| D-05, methods | 5×10^9 hops per day | 4.8×10^9 | 86400/17.9e-6 | yes |
| Methods, E-07 | capture 11 and 68 ms at 10^18 cm−3 | 11, 68 ms | 1/(4π·2e-9·D·1e24) | yes |
| Methods | extra barrier 0.36 eV | 0.36 eV | 0.02585·ln 10^6 | yes |
| D-04 | 80 days | 80 days | (5e-4)^2/(π^2·3.65e-15) | yes |
| E-02 | 0.47, 0.51 eV | 0.475, 0.511 | 0.62−0.145; 0.62−0.109 | yes |
| C-02 | 1.374 | 1.3735 | sqrt(1.7888/0.9482) | yes |
| B-04 | 2×10^17 to 2.2×10^18 cm−3 | same | 20–81 cm−2 × 1–2.7e16 cm−1 | yes |
| C-06 | tilt below about 12° | 12.6° | atan(sqrt(0.05)) | yes |

Figure 1 was looked at again for B-02: the undoped (Na/K) H1 peak does not rise on hydrogenation. Digitized areas were not re-extracted.

## 3. Quotations

All 44 claim texts were matched against the paper mechanically: 32 exact, 11 as words only (symbols and superscripts), 1 not found (D-04). D-04 was checked by hand: the paper has the sentence on p. 4, with "out-diffusion" broken across a line. E-07 (Major, words-only match) was checked by hand and agrees. Other words-only matches not checked further: A-05, B-03, B-04, B-09, C-02, C-03, C-04, D-08, D-10, E-08.

## 4. Consistency

Verdicts, severities and confidences in the synthesis table follow the blocks after the changes below; `claims.json` was rebuilt from the registry and blocks. Four blocks listed "Blocked by" claims although they fail on their own grounds (correction 3).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-07 | The text is hedged ("points to", "tentatively"), two unrelated fluxes give H1, and p. 8 proposes SIMS | partly | none: a headline claim that stands only in narrower form; Sec. IV drops the hedge | — |
| B-08 | The VGe link is a proposal; reference 7 makes VGe plausible | yes, B-08 and I-1 | none | — |
| D-04 | p. 8 and the Abstract allow trapping instead of out-diffusion; no conclusion needs out-diffusion | partly | severity lowered Major → Minor | p. 8 ("instead of an actual outdiffusion"), Sec. IV (diffusion and passivation): the conclusions stand once the p. 4 sentence is corrected |
| D-05 | D2 is observed, so it survived; a SnO2 donor lasts weeks | partly | answered with evidence (no time data shown; capture estimate now caveated); verdict and severity kept | — |
| D-09 | Annealing mirrors SnO2; p. 8 asks for stress dichroism | yes | none: Sec. IV says the data "establishes" the identification | — |
| E-03 | 32 cm−1 is good agreement for harmonic PBE, and the assignment rests on other arguments | partly | severity lowered Major → Minor; confidence High → Medium (accuracy judgement) | p. 7 ("two key arguments": annealing, frequency ordering) and p. 8 (further work needed): the sentence needs a caveat, and the assignment's weakness is carried by D-09 |
| E-05 | "Qualitatively": D is six times slower; PBE barriers may be low (in reference 45 the TiO2 DFT barrier is 0.12 eV below experiment) | partly | none: 0.12 eV more would give D a hop time of about 2 ms at 300 K, still mobile | — |
| E-07 | A factor of six can remove H inside a time window | yes, E-07 and I-3 | none: the delay is not given, and Sec. IV calls the effect pronounced | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-04 rated Major though no conclusion needs the sentence | Minor; moved from I-3 to minor points | group_D, synthesis | D-04 | no |
| 2 | E-03 rated Major, duplicating D-09 | Minor, confidence Medium; moved to minor points | group_E, synthesis | E-03 | no |
| 3 | "Blocked by" on claims that do not fail only because of the named claim | removed | group_B, D, E | B-07, B-08, D-09, E-07 | no |
| 4 | Capture estimate given without the counter-example of long-lived SnO2 donors | caveat added | group_D, E, synthesis, methods | D-05, E-07 | no |
| 5 | C-005 marked confirmed for numbers its abstract does not give | unverified | citations, synthesis | B-01, B-04 | no |
| 6 | References 3 and 45 recorded at lower access than now reached; "preprint differs" was true of v1 only | full text recorded, v2 noted | citations, ref_3, ref_45, synthesis | A-01, E-05, E-07 | no |
| 7 | Summary said the hydrogen account "does not fit" the hop rates although a time window allows it | "is not established" | synthesis | E-07 | no |

Final sweep: no source was found in error, so no use of an erroneous source remains.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-005 (reference 39): the cross sections behind the concentrations in B-01 and B-04, shared with reference 38 (C-004, whose abstract gives none either). B-01 stays Supported because "substantial" survives a factor of several; B-04 is about the paper's own arithmetic. No Contradicted verdict or Critical severity rests on an unverified source. A-04 (Contradicted, Minor, Medium) rests on a source seen only as title and search summary.
