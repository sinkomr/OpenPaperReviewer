# Verification log

Done in a fresh context: yes
Web access: yes (some hosts are blocked by the network policy; none was worked around)

## 1. Sources

Record lookup (`verify_citations.py` on `citations.json`): 13 of 13 records match; C-012's title differs only by subscript markup. The 60-reference record check of Phase 1 was not repeated.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Xiao et al. 2023 (ref. 46) | full_text | error | other (statement incomplete) | the source does link stoichiometry to valence, in non-layered sulfides; statement narrowed, C-02, C-04 and I-1 rewritten, deep-dive verdict now Supports in part |
| C-008 | Rao et al. 2021 (ref. 32) | abstract | error | other (quotation not verbatim) | quotation fixed; reading unchanged |
| C-009 | Wang et al. 2025 (ref. 22) | abstract | error | other (quotation not verbatim) | quotation fixed in the table and in `04_references/ref_22.md`; reading unchanged |

Valid: C-001, C-002, C-003, C-005, C-006, C-007, C-010, C-011, C-012, C-013 (10 sources). C-003 and C-005 had been read through a fetch sub-agent; both were fetched directly here, and the passages relied on were found. The C-003 quotation matches except for the mathematical symbol markup.

The erratum DOI listed for ref. 30 in Phase 1 is a notice returned by the record lookup, not a source relied on; it has no table entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03 | chalcogen:metal 1.27, 1.20, 1.32, 1.37 | same | 55.9/44.1, 54.5/45.5, 56.9/43.1, 57.8/42.2 | yes |
| B-03, I-1 | 1.46-1.67 metals per two S for x = 0.63-0.87 | 1.46-1.77 | 2/1.37 and 2/1.13 | **no, fixed** |
| B-03, Topic 4 | a = 3.42 Å, c = 5.53 Å | same | (110) 53.5°: a = 2d = 3.423; (101) 34.3°: 1/c² = 1/2.612² − 4/(3a²), c = 5.53; predicted (100) 30.1°, (102) 44.8°, (001) 16.0° | yes |
| E-07, Topic 1 | 1 µB/f.u. ≈ 8.5e-5 emu, 1-2 µg | same | 3.4e-9 × 2000 = 6.8e-6 emu at 0.08 µB; M = 94.9 g/mol gives 1.45 µg | yes (factor of about two) |
| E-07 | 0.09 µg Fe, "some 5%" of the specimen | 0.086 µg, about 6% | 0.22 × 8.5e-5 = 1.87e-5 emu; /218 emu/g; /1.45 µg | yes; percentage fixed. The Fe moment 218 emu/g is recalled |
| Topic 1, I-3 (old) | "a few mg of silicon" gives a comparable background | tens of mg | 1.1e-7 × 0.005 g × 5000 Oe = 2.8e-6 emu against 1.2e-5 emu | **no, fixed** |
| F-02 | 15.7 meV, 0.61 kBT | same | 283/18; /25.85 | yes |
| G-02 | Ms ratio 4-8 | 3.7-7.8 | 0.42/0.115, 0.35/0.085, 0.35/0.05, 0.35/0.045 | yes, "about" added |
| E-04 | M(395)/M(300) at 2000 Oe: 1.4 (4f), 0.82 (4d) | same | 0.11/0.082 (upper branch; lower 0.069/0.037); 2.75/3.35 | yes |
| B-08 | 1.53R | not recomputed | — | — |

## 3. Quotations

All 40 claim texts were matched against the paper's text: 35 exact, 3 as words only (C-01, C-03, F-01), 2 not found because of line breaks and hyphenation (A-03, C-04; both checked by hand and verbatim). Locations were checked page by page. Mislocated and fixed: B-07 (p. 9, not p. 8), D-06 (p. 12), E-06 and F-03 (p. 16). The newly quoted p. 18 and p. 3 passages were read in the text.

## 4. Consistency

`claims.json` is built from the blocks; no difference remained after rebuilding. The synthesis table is generated from the same source. Phase 0 lists TC, intrinsic origin and ferrimagnetism among headline claims, while the registry does not mark D-04, D-05 or F-03 as headline; the registry's rule (title and abstract) was kept, and their subjects are covered by E-07.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | Supplementary Figs. 1-3 show it | yes | none | — |
| B-03 | x is defined to allow MS-like ratios (p. 6); SAED is hexagonal; flakes exfoliate (p. 7) | no | answered with evidence | — |
| B-04 | Supplementary Fig. 9 shows exfoliated flakes uniform | partly | answered with p. 18 | — |
| B-05 | ratios can be tuned (p. 7) | yes | none | — |
| C-04 | ref. 46 ties stoichiometry to valence | no | statement narrowed; verdict and severity kept | — |
| C-05 | TEM, SAED, STEM-EDS agree on one phase | partly | answered with p. 18 | — |
| D-04 | a lower bound of 410 K does rank it high | no | reasoning corrected: true only if the signal is intrinsic; blocked by E-07 | — |
| D-05, E-01, E-07 | TEM, XRD, XPS show no second phase or metal; signal reproducible | partly | answered with evidence | — |
| E-02 | seen across batches (p. 12) | no | answered with evidence | — |
| E-03 | mass calculation is in the supplement (p. 13) | no | severity Major → Minor | p. 13 cites Supplementary Figs. 24-30, Tables 5, 6; abstract and conclusion state no moment value, and intrinsic origin is judged in E-07 |
| E-06 | coercivity to 395 K excludes a glass freezing there | partly | verdict Unsupported → Partially Supported | p. 15-16 and Fig. 4f: coercivity to 395 K rules out low-temperature freezing as the source; clusters blocked higher stay open |
| F-01 | the cell's composition is stated openly (p. 14) | yes | none: stating it is not acknowledging it as a limit | — |
| F-02 | real barriers are higher still | yes | reasoning tightened (per-atom value is not a barrier either) | — |
| F-03 | three methods agree | yes | none | — |
| G-01 | the two samples differ by a factor of several | yes | none | — |
| G-02 | the sentence is hedged; ZFC of the V compound rises on heating | no | verdict Contradicted → Unsupported; confidence High → Medium | Fig. 5a, p. 16: the temperature trend is partly seen, so the data do not contradict the sentence; the cancellation is still not shown |
| G-04, G-05 | composition changes the response; flakes exfoliate | yes | none | — |
| A-02 | the next paragraph says these elements "have rarely been reported" | no | severity Major → Minor | p. 3: prior reports are conceded, and B-02 stands without "exclusively" |
| B-06 | evidence is in Supplementary Figs. 10-14 | no | severity Major → Minor | pp. 8-9 cite it; the point beyond groups 4-6 is carried by Fig. 2 (B-02) |
| D-03 | method is in Supplementary Figs. 19-20 | no | severity Major → Minor | p. 11 cites it; abstract and conclusion use neither anisotropy nor domain size |

The paper's own limitation on p. 18 (monolayers and atomic-resolution spectroscopy would give "more definitive verification" of single phase, homogeneity and intrinsic properties) had been missed. It does not lower B-04, C-05 or E-07 to Minor, because the abstract and conclusion assert these properties without it.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | metals per two S given as 1.46-1.67; full anion lattice not stated as a condition | 1.46-1.77, condition stated | 03 (B), 06 | B-03, G-05 | no |
| 2 | ref. 46 described incompletely | statement narrowed | 03 (C), 04, 06, citations | C-02, C-04 | no |
| 3 | Co 2p: Auger overlap and charging offered as explanations; Co Auger lines do not fall there with Al Kα (recalled), and other lines argue against charging | rewritten around the satellite position, marked recalled | 03 (C), 06 | C-02 | no |
| 4 | silicon background overstated; its lack of remanence not said | tens of mg; affects high-field moments only | 05, 06 | E-01, E-03, E-07 | no |
| 5 | D-04 said persistence cannot rank by TC | a lower bound can, if intrinsic | 02, 03 (D), 06 | D-04 | no |
| 6 | E-06 relied partly on Fig. 5d, another composition | removed; narrower statement given | 03 (E), 06 | E-06, F-03 | yes |
| 7 | G-02 rated Contradicted | Unsupported | 03 (G), 06 | G-02 | yes |
| 8 | four findings over-rated | Major → Minor; I-3, I-9, I-10 moved to minor points, issues renumbered | 03, 06 | A-02, B-06, D-03, E-03 | severity only |
| 9 | Blocked by listed for claims that fail on their own evidence | removed (C-04, F-02, G-02, G-04); added for D-04 | 02, 03 | five claims | no |
| 10 | wrong page numbers | fixed | 02, 03 | B-07, D-06, E-06, F-03 | no |
| 11 | two source quotations not verbatim | fixed | citations, 04 | A-01, A-03 | no |
| 12 | p. 18 limitation and authors' replies missing; synthesis lacked section 5 | added | 03, 06 | B-04, C-05, E-07 | no |
| 13 | wording too strong: a D-02 feature called absent; E-03 said the 3 K drop "shows" a separate contribution | "much weaker"; "suggests" | 03 (D, E) | D-02, E-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its old form.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the citations table. C-008, C-009, C-011, C-012 and C-013 were read as abstracts only. Recalled and not checked: the silicon susceptibility, the iron saturation moment, and typical XPS satellite and line positions. Supplementary material and the Source Data file were not available.
