# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, the paper and the sources, but not the reasoning that produced them)
Web access: yes (one host, www.bipm.org, was refused by the network policy)

## 1. Sources

Every source cited in phases 1 to 6 was collected. Records were re-checked with `scripts/verify_citations.py`: all ten identifiers resolve, first author, year and (for C-001 to C-006) title agree, and C-001 to C-006 carry no correction or retraction notice. The full texts of C-001 to C-006 (arXiv versions, with the supplement for C-001) were read for each statement the review attaches to them: [15] Table I values and bounds, "four (three) layers of overlapping aluminum gates", "0 (1) electron in dot 3 (4)", "approximately 200 µV", the heating-model caveat, the rate-model lever arms (S = 1.2, T1 = −0.8 µeV/mV, outside the Table I bounds) and the absence of any alpha_P value; [18] the 0.5 to 16 D range, the means and the 0.208 eÅ per debye conversion; [3] the "elusive" statement and the vertical-dipole model; [14] the triangulation and the 68%/95% regions; [16] the 0.2 nm tunnelling statement and the mirror-charge scaling; [17] the 2p/q statement.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | JCGM 100:2008 (GUM) | none | could not open (host refused by network policy) | none | stays unverified; named only as the benchmark for P-26 and already marked an unverified judgement; no verdict rests on it |
| C-008 | [9] record (Author Correction) | metadata | could not open the notice | none | stays unverified; no claim rests on [9] |
| C-009 | [31] record (Publisher Correction) | metadata | could not open the notice | none | stays unverified; no claim rests on [31] |
| C-010 | [33] record (correction notice) | metadata | could not open the notice | none | stays unverified; no claim rests on [33] |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). No source was misattributed, unsupported or nonexistent.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-01, 05 Topic 8 | 2.4 mV is 12 times 0.2 mV | 12 | 2.4 / 0.2 | yes |
| C-02, D-07 | 200 µV is 10.6 µeV | 10.6 µeV | 200 µV × 0.053 eV/V | yes |
| D-04, M-1 | 26% chance of failing one of six 95% tests | 26.5% | 1 − 0.95^6 = 0.265 | yes (order of magnitude, tests correlated) |
| D-07, Topic 8 | unscreened shift of a 0.35 e·nm dipole 63 nm away: about 13 µeV | 12.7 µeV | 1.44 eV·nm × 0.35 nm / (10 × 63² nm²) | yes, but see the correction in section 6 (#3) |
| D-07, B-07 | 3 to 4 eÅ is 14 to 19 D; 10 eÅ is 48 D; 10 eÅ is three times 3.3 eÅ | 14.4 to 19.2 D; 48 D; 3.0 | e·Å / 0.208 | yes |
| C-02 | 10.6 µeV agrees with "few to about 10 µeV" in [15] | yes | read in [15], Sec. II | yes |
| F-01 | trap at 0.1 nm: about 0.1 mV; at 1 nm: about 1 mV | 0.11 mV; 1.1 mV | 10.6 µeV × (0.2/0.35), × (2/0.35), divided by 0.053 | yes; refined in section 6 (#2) |
| ref_16 | 50 µeV/nm × 0.1 nm = 5 µeV = about 0.1 mV; × 1 nm = 50 µeV = about 1 mV | 94 µV; 943 µV | µeV / 0.053 | yes |
| Topic 8 | lever-arm coupling 13% of the parallel-plate value | 12.8% | 5.6 µeV/mV / 0.35 e·nm = 16 µV/nm per mV; 1 mV / 8 nm = 125 µV/nm | yes |
| E-05 | grid about 18.6 × 10^6 configurations per orientation | 18.58 × 10^6 | 191 × 141 × 69 × 10 | yes (z count of 69 follows from 80 points less the well and interface planes; approximate) |
| E-05 | 94%, 75%, 69% pass; ratio 1.3; vertical share 39% | 94.1%, 74.7%, 69.3%; 1.3; 39.5% | 1 − (1.1, 4.7, 5.7)/18.6; 0.941/(0.941 + 0.747 + 0.693) | yes, given the bar heights read from Fig. 4(d) (checked on a rendering at 130 dpi: about 1.1, 4.7, 5.7 × 10^6; 1 eÅ segment about 40% of the z bar) |
| D-04, E-01, E-03 | region sizes 1, 31, 4 nm; Fig. 3(c) z span 22 nm | 1, 31, 4; 22 | -156 − (−157); 261 − 230; 10 − 6; 38 − 16 | yes |
| 05 Topic 8 (added in Phase 7) | sim shift rises about 1.7 times from shallow depth to 60 nm; unscreened 1/r² would rise about 30 times | 1.6 to 1.75; 33 | Fig. 6(a) read by eye (about 40 to 65 to 70 µeV); (63/11)² | yes |

## 3. Quotations

All 29 claim texts were matched mechanically against `paper.txt` (`build_claims.py --paper`): 29 exact, 0 as words only, 0 not found. Locations (page, figure, section) of every claim were compared with the PDF pages: all correct. Every other double-quoted passage in files 00 to 06 was matched mechanically against the paper text and the six source texts after normalising case, punctuation, hyphenation and line breaks. Passages the match could not place were checked by hand: they were line breaks or page furniture splitting a quotation, or an unmatched pair of quotation marks in the match itself, except for three that were not verbatim and were fixed (section 6, #6): a coverage-table fragment ("was located" for the paper's "is located"), a spliced quotation in `04_references/ref_3.md` (ellipsis added) and a shortened quotation in `04_references/ref_15.md` (restored to "0 electrons under P4"); one condensed paraphrase in quotation marks in the synthesis (M-1) lost its quotation marks. Figure readings were checked on renderings of pages 2, 3, 4, 7 and 9: Fig. 8 cell patterns (all eight rows), Fig. 3(a) (five synthetic fluctuators, two vertical and three horizontal), Fig. 4(d) bar heights, Fig. 5 colour scales and Fig. 6(a). All agree with 00_extraction.

## 4. Consistency

Verdict, severity and confidence of all 29 claims were compared between the scrutiny blocks, the synthesis table (Appendix A) and `claims.json`: no differences (`claims.json` was built from the registry and the blocks). Totals in the synthesis (11 Supported, 15 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate; 9 Major, 9 Minor, 0 Critical) match. Eleven Supported blocks had no Basis line, so their `claims.json` basis was empty; Basis lines were added (section 6, #7).

## 5. Defence pass

Each Critical or Major finding was re-rated on the rubric's tests alone, after the reply below.

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-01 (lever-arm scale rests on a heating model) | The 95% bounds are those of [15], whose fit includes the heating parameters jointly with the lever arms; lever-arm ratios, which fix the lateral position, do not depend on the scale. | no | answered with evidence: the C-01 block now says that the bounds already include the fitted heating parameters, that ratios do not rescale, and that the open point is the form of the heating model ([15], supplement: "other sources of heating ... may contribute"). Re-rated: the dipole magnitude and, through the sensor constraint, the depth would change, so a headline claim (D-07) is narrowed: Major stands. |
| C-02 (sensor-shift value and tolerance not stated) | Appendix A states 200 µV from [15]; the synthetic tests show the tolerances considered. | in part | none needed. Re-rated: the sensor constraint is what moves the region from "oxide and top of the spacer" (Fig. 2(b)) to z = 6 to 10 nm (Fig. 2(c)) and removes 6 eÅ (Fig. 8), and [15] gives only "approximately 200 µV" with an amplitude that varies with sensor slope, temperature and aliasing, while Fig. 3(b) shows depth discrimination lost at a 50 µV tolerance. If the tolerance is wide, D-04 and D-07 must be narrowed: Major stands. |
| D-01 (method demonstrated) | The claim is that a method is demonstrated, and Figs. 3, 7 and 8 do that; accuracy under model error is not claimed. | yes, in the Standard practice paragraph (a demonstration of a localization method normally includes a mismatched-model test and coverage) | none. Headline claim, narrower form stands: Major (rubric headline rule). |
| D-04 (1 × 31 × 4 nm) | The region is the extent of the consistent set under stated 95% intervals and numerical uncertainties (p.3, App. B), and the Conclusion says further validation would help. | yes (Strongest reading; Alternatives; Literature) | none. The paper's own caveat (Conclusion p.5, "could provide further validation of the inferred locations") is not carried into the abstract, so the "stated limitation" cap does not apply: Major (headline rule). |
| D-05 (bulk of the ALD oxide) | The region is 5 to 6 nm from either interface; the uncertainties of App. B are in the overlap test; the oxide is where Fig. 2(b) and (c) put it; the inter-gate oxide cannot be the host. | no, and two of the review's own statements were wrong | corrected (section 6, #1): the claim that an inter-gate thermal oxide might be the host, and the claim that the permittivity check was not carried into the region, were removed. Verdict and severity stand: the 5 nm margin is not shown to exceed the unquantified systematic errors (geometry, C-01, C-02), and the oxide-versus-spacer discrimination rests on the sensor constraint. Major (headline rule). |
| D-07 (3 to 4 eÅ) | Integer steps 3 and 4 pass and 2 and 5 do not; the range is consistent with [18] up to 3.3 eÅ. | yes (Internal evidence; Literature) | none. Headline claim, narrower form stands: Major. |
| E-01 (synthetic validation) | Fig. 3 is captioned "sensitivity to measurement uncertainty" and the true configuration lies inside the recovered set in Fig. 7; the test is of robustness to measurement error, which is what the paper says. | yes (Alternatives; Standard practice) | none. Re-rated: the gap (no mismatched-model test, no coverage, true position of Fig. 3 not given) is the evidence a careful paper would show for D-04's precision, so D-04 would be narrowed if it matters: Major stands. |
| F-01 (charge traps ruled out) | The shifts are simulated for a full electron exchanged with the gate; the trap at 66 nm gives 10 to 50 mV; [15] independently argues the TLF is not a simple trap. | in part ([15] is noted) | strengthened (section 6, #2): the scale-free point (a shift nearly independent of depth between 0.1 and 1 nm, where an image dipole scales with depth) was added, the estimate was refined by the image of the TLF itself, and [3] (trapped charge screened by a metal is "equivalent to a dipole oriented perpendicular to the 2DEG") was added as context. Verdict Unsupported stands (the doubt rests on an estimate and a cited simulation, not on an opened contradicting source, so not Contradicted). Re-rated: the trap exclusion is the paper's only support for choosing the bistable-dipole model on which D-04, D-05 and D-07 rest, so if it fails a substantial conclusion is weakened: Major stands. |
| G-01 (a route to materials and interfaces) | Points 1 nm either side of each interface are searched, so an interface host would be seen. | no, and the review overstated | corrected (section 6, #4): "cannot return an interface host" became "the exact interface planes are skipped, points either side are searched, and the paper does not show how an interface host would be told from a nearby bulk one". Verdict and severity stand (applied once, unvalidated). Major (headline rule). |

No verdict or severity was changed.

Note on the severity test applied: the skill folder's `references/rubric.json`, `references/rules.md` and `references/phases/07-verification.md` were applied as written. Under them a limitation the paper states is at most Minor unless its conclusions ignore it, and Phase 7 downgrades need only a reason. They contain no rule that a finding a headline conclusion depends on is at least Major even when the paper admits the limitation, and no rule that a downgrade must name the passage that answers the objection. No downgrade was made, so the second point did not arise.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-05 said a thermally formed inter-gate oxide might be the host, and that the permittivity check was "not carried to the region". The inter-gate oxide lies between gate layers above the ALD surface (Fig. 1(a); [15] supplement), so it cannot be at z = 6 to 10 nm; and Appendix B states the variations are propagated into the simulation intervals used in the overlap test (p.3, p.7). | Both statements replaced with what the paper and [15] show; the remaining limit is geometry, the lever-arm scale, the sensor tolerance and the 5 nm margin. | `03_scrutiny/group_D.md` | D-05 | no |
| 2 | F-01's comparison of the trap shift with the paper's TLF numbers ignored the image of the TLF itself, and rested only on an estimate. | Refined estimate (about 0.06 and 0.6 mV; gap a factor of about 40 and 4 to 5) added; the scale-free argument (no depth dependence from 0.1 to 1 nm) added as the main point; [3] added as context. | `03_scrutiny/group_F.md` | F-01 | no |
| 3 | The order-of-magnitude check of the dipole (13 µeV against 10.6 µeV) was called "Sound" though unscreened; the paper's own Fig. 6(a) shows screening dominates at depth. | Described as a check of scale only, not a test of the simulation. | `05_methods.md` (Topic 8), `06_synthesis.md` (section 2) | none | no |
| 4 | G-01, M-6 and Topic 3 said the search "excludes interface positions", so an interface host "could not be returned". Only the exact interface planes are skipped; points 1 nm either side are searched (p.2). | Reworded in G-01 (text, Would settle it, Summary), Topic 3, M-6, section 8 item 3 and the limits list. | `03_scrutiny/group_G.md`, `05_methods.md`, `06_synthesis.md` | G-01 | no |
| 5 | C-01 omitted that the 95% bounds of [15] already include the fitted heating parameters and that lever-arm ratios do not rescale. | Added. | `03_scrutiny/group_C.md` | C-01 | no |
| 6 | Quotation slips: "was located" (paper: "is located"), a spliced quotation in `ref_3.md`, a shortened quotation in `ref_15.md`, quotation marks around a condensed paraphrase in the synthesis (M-1). | Fixed. | `02_claims_registry.md`, `04_references/ref_3.md`, `04_references/ref_15.md`, `06_synthesis.md` | none | no |
| 7 | Eleven Supported blocks had no Basis line. | Basis lines added (paper location and citation ids); `claims.json` rebuilt from the blocks. | `03_scrutiny/group_A.md` to `group_F.md` | A-01, A-02, A-03, B-03, B-04, C-03, D-02, D-03, E-02, E-03, F-02 | no |
| 8 | Synthesis header said citation verification was pending; the sources table said "pending Phase 7". JCGM and the three record notices were not in the sources table. | Header set to partial; sources C-001 to C-006 marked confirmed; C-007 to C-010 added as unverified; model line extended for Phase 7; limits list updated. | `06_synthesis.md` | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was found), no remaining statement that the inter-gate oxide could be the host, none that the search cannot return an interface host, and none that the permittivity check was not carried into the region.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 JCGM 100:2008 (named as the benchmark for checklist item P-26 and the Topic 5 methods assessment; marked as an unverified judgement there; no verdict rests on it); C-008, C-009, C-010 (records of [9], [31], [33] carry correction notices; only the records were checked; no claim rests on them). The six sources on which statements about claims rest (C-001 to C-006) were opened in full text and are confirmed.
