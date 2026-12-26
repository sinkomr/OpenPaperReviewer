# Verification log

Done in a fresh context: yes
Web access: yes (sources were checked against the copies downloaded in this run, under the work folder; no new search was needed)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Du et al., Nature 580, 65 (2020) | full_text (arXiv:2109.14033v1) | error | unsupported | patch in place: the review had described the probe as Josephson tunnelling; the source uses single-electron SIS spectroscopy with a superconducting tip. Corrected in G-04, synthesis I-1 and ref_16; the paper's own wording added to the minor points |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-011 (8 sources). Quotations for C-002, C-003, C-004, C-005, C-006, C-007 and C-011 match the downloaded text mechanically (white space and hyphens ignored); those for C-001 and C-008, broken by page and column layout, were matched by eye.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, I-3: mask area | at least 13 % | 0.132 and 0.131 by pixel colour; about 16 % by adding the square outlines by eye | mask2.py on Fig. S2(a,d) | yes, as a lower bound |
| D-02, I-3: mask sides | about 5-16 a0 | about 6-16 a0 | field 76 a0 from the Bragg radius of the S2(d) panel; squares 53-145 px of 700 | yes |
| Figure caption: 4a0 square | 4a0 | side about 35 px of 700 against 36.8 expected | 4/76 x 700 | yes, within the stated 10 % |
| D-02: line cuts, 10 mV | 1/8 falls 18 %, 1/4 6 % | 18 %, 5 % | 2.17 to 1.78; 2.65 to 2.52 | yes |
| D-02: line cuts, 150 mV | 24 % and 17 % | 22 % and 18 % | 1.05 to 0.82; 0.77 to 0.63 | corrected to about 22 % and 18 % |
| D-02: effect of area loss | 13-26 %, "near what area loss alone gives" | about 7-25 % for f = 0.13, depending on unstated scaling | 1-sqrt(1-f) = 0.07; 1-(1-f)^2 = 0.24 | no: conclusion withdrawn (correction 1) |
| B-02: Fig. 1(g) maxima | 0.09, 0.13, 0.23, 0.28 | same | image | yes; wording of the 0.13 maximum corrected |
| B-07: Fig. 2(f) | Qx 0.10-0.12; Qy at 0.12, about half | 0.10-0.12; height ratio 0.53 | image | yes |
| B-07: field size | about 49 a0, step 0.02 | 49.2 a0 | 794/125 x 3 nm / 0.387 nm | yes |
| B-05: Fig. S3 against Ref. 20 Fig. 6 | same dark-pit pattern | same pattern, pit for pit | side-by-side images | yes |
| D-06: holes per plaquette | 1.96, 1.92 | 1.96, 1.92 | 0.10/0.051; 0.05/0.026 | yes |
| F-01: occupation S(q) near 0.10-0.12 | about 2-7, random about 1 | 1.6-7.3; random 0.6-1.2 | run.py rerun | yes |

## 3. Quotations

All 29 claim texts were matched mechanically against the plain-text extraction: 29 exact. Other paper quotations used in the findings ("A similar suppression", "universal modulation of the overall electronic states", the p. 5 sentence quoted under G-04) were checked by eye and are verbatim. Three registry entries listed references ([23]; [14], [17]; [32]) that their quoted sentences do not carry; corrected.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. D-02 changed in the block, the synthesis table and `claims.json`; no other differences were found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| G-04 (Critical) | p. 5: the same 8a0 modulation contains the modulations of superconducting properties at high doping, so the PDW is a subset of it; it also exists where there is no superconductivity | partly | answered with evidence; Critical kept. The reply rests on H and D (C-02) at one doping. The part that stands (gap-feature maps share the conductance structure) says nothing about a pair-density wave or a subharmonic of it, so it is not a narrower form of the claim; the plausible non-pairing origin is judged separately at G-05 | — |
| B-02 | the 10 mV cut has a clear maximum at 0.13, seen again in H, D and a second field | partly | wording corrected to say the maximum is visible; Major kept: no width, fit or null, and it is modest at 150 mV and in Fig. S3 | — |
| B-04 | spatial contrast at every bias is measured directly; the insulator also shows it | yes | none; without setpoints or ratio maps the persistence itself lacks evidence | — |
| B-07 | the claim is about one field, says "nearly", and 0.11 is within one q step of 1/8 | partly | severity kept Major: each direction's maximum rises about equally above its neighbouring dip, so the Fourier evidence for a unidirectional periodicity is weak | — |
| C-02 | H and D are the proxies used in refs. 14 and 17 | yes | none | — |
| D-01 | 4a0 unit plus 4a0 pit gives 8a0, seen along the linecut | yes | none | — |
| D-02 | at 10 mV (the panels the sentence cites) 1/8 falls more than the other features | no | finding softened: verdict Unsupported to Partially Supported; Major kept | SI II with Fig. S2(c): the 10 mV selectivity the sentence reports is visible; attribution to pits still lacks a random-mask control |
| D-07 | Ref. 20 gives real-space evidence and ref. 29, refereed, models it | partly | answered (block now says ref. 29 is refereed and shows possibility only); Major kept | — |
| G-01 | linecuts, two FT fields and a model agree | yes | none | — |
| G-02 | maps and model together show plaquette assembly | yes | none | — |
| G-03 | two-hole plaquettes are also known in Bi-2201 | yes | none | — |
| G-05 | it is worded as a proposal | no | Major kept: p. 5 then states "we demonstrate", so the hedge is not carried through | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-02 judged a sentence about the 10 mV panels partly on 150 mV data, and claimed the drop matched area loss although the FT scaling is unknown | verdict and text rewritten; the 150 mV behaviour (background falls) stated | group_D, synthesis (summary, I-3, App. A, limits), 05_methods, claims.json | D-02 | yes: Unsupported to Partially Supported |
| 2 | Ref. 16's probe described as Josephson tunnelling | corrected; C-005 marked corrected; paper's wording noted as a minor point | group_G, synthesis, ref_16, citations.json | G-04, G-05 | no |
| 3 | I-1 said the PDW of "the cited works" was measured near p = 0.17 (refs. 14 and 17 were not) | limited to refs. 15 and 16; answer to the authors' p. 5 reply added | synthesis, group_G | G-04 | no |
| 4 | The 0.13 maximum in Fig. 1(g) was understated | wording revised | group_B, synthesis, 05_methods | B-02 | no |
| 5 | B-04 said the paper states spectra are taken in constant-current mode | the SI says this of topography only | group_B, synthesis | B-04 | no |
| 6 | Ref. 32, not opened, named as support for an alternative | replaced by ref. 23 [C-004] | group_D, citations.json | D-07 | no |
| 7 | A-02 block pointed to D-07 for D-06; "overlapping authors" for C-008 unclear; page numbers p. 1 for p. 2; three registry reference lists | fixed | group_A, group_D, group_G, registry, ref_14, ref_15, ref_17 | A-02, D-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the erroneous description of C-005 as a statement about the source. "Josephson" remains where it quotes or describes the paper's wording and as a suggested future measurement.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Preprint versions were read for the published refs. 14-17, 23, 28, 29 and the 2012 Kohsaka paper.
