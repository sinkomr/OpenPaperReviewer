# Verification log

Done in a fresh context: yes (a separate agent that had the skill folder, the paper and the review files 00 to 06, and not the reasoning that produced them).
Web access: yes

## 1. Sources

Every source of the review was opened again in this phase (arXiv full text for C-001 to C-012, abstract for C-013, the publisher page for C-014) and each quotation attributed to it was searched for in the text. Records were also checked with `scripts/verify_citations.py` (15 of 15 records match). Only sources whose result is not a plain "valid" are listed.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-015 | [48] Davydova et al., erratum notice doi:10.1126/sciadv.adk3281 | metadata (Crossref record; publisher page returned HTTP 403) | could not open | none | kept as `unverified`; no claim rests on it; the synthesis header says `partial` |
| C-012 | [20] Strambini et al. | full_text | valid, with one imprecise figure | other (the review wrote fluxon jumps "above about 3-4 mT"; the source says abrupt phase jumps for B_z of about 3 mT and above) | corrected in 03_scrutiny/group_C.md, 04_references/ref_20.md, 05_methods.md, 06_synthesis.md |
| C-003 | [44] Telkamp et al. | full_text | valid, with one imprecise figure and one false alarm | other (the review wrote diode efficiency "up to about 9%"; the source gives about 8% at the peak of Fig. 2c and 9% for the histogram of Fig. 3; the review also flagged the cited title as differing from the arXiv title, but the cited title is that of arXiv v1, opened in this phase; v2 is retitled) | corrected in group_F.md, ref_44.md, 01_checklist_and_references.md, 00_extraction.md (Q-17), 05_methods.md, 06_synthesis.md; the point is no longer reported as a citation problem |
| C-006 | [47] Seoane Souto et al. | full_text | valid; the quotation in ref_47.md omitted "can" | other | quotation fixed in ref_47.md |

Valid: C-001, C-002, C-004, C-005, C-007, C-008, C-009, C-010, C-011, C-013, C-014 (11 sources), plus the three above that are valid with the corrections stated. C-013 was relied on at abstract level only and is confirmed at that level. C-014 ([17], erratum notice) was added to the table in this phase, because the synthesis mentions it; the Phase 1 record checks of the paper's own reference list are not entered, since they are records of the paper's references and not sources the review cites for a statement.

Content checks that were made on each source, beyond the record: [14] field along x (wire axis) in Appendix C gives only 0 and pi regions for one channel, and the Fermi-velocity mechanism is stated as quoted; [41] the abrupt switch and domain flips, superconductivity only in a narrow window near the coercive field; [44] polarity not inverted by reversing the global magnetization, nonmagnetic control suppressed (3 +- 0.5 %), offset 175 pA; [21] "necessary but not sufficient", higher harmonics, density and alpha both critical, orbital mechanism not ruled out; [46] up to about 30 %; [47] up to about 40 %, junctions that are not diodes themselves; [37], [30], [33], [35] (about 230 ueV, non-overlapping device), [43], [19] as quoted in `citations.json`.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, 05 Topic 1 | loop area about 4.5 um^2 | 4.50 um^2 | 2.068e-15 Wb / 4.6e-4 T | yes |
| C-04 | 1 degree tilt gives 0.7 mT at 40 mT, 1.5 periods | 0.698 mT; 1.52 periods | 40 mT x sin 1 degree; / 0.46 mT | yes |
| C-04 | 80 mT sweep: 1.4 mT, 3 periods, 19 rad | 1.396 mT; 3.03 periods; 19.1 rad | 80 x 0.01745; / 0.46; x 2 pi | yes |
| C-04 | measured excursion about 8.5 rad | 2.46-2.64 pi = 7.7-8.3 rad | re-measured from marker positions in Fig. 2c (500 dpi render, image analysis) | agrees to within the reading error; first reading 2.5 and 2.67 pi corrected to 2.46 and 2.64 pi |
| C-04, 05 Topic 1 | 0.1 degree error gives about 0.6 pi | 0.6 pi | 0.1 x 80 mT x sin 1 degree = 0.14 mT = 0.30 periods = 1.9 rad | yes (calculation now shown) |
| C-04, 06 3.2.1 | 200 mT polarisation at 1 degree leaves 3.5 mT | 3.49 mT | 200 x sin 1 degree | yes |
| C-04 | raw shift 1.8 rad (Fig. 2a,b) against 0.84 rad (Fig. 2c) between 40 and -25 mT | 1.7 rad from the arch positions; 0.82 rad from the markers of Fig. 2c | peak shift 0.126 mT x 2 pi / 0.46 mT; (0.75 pi - (-1.51 pi)) mod 2 pi | yes (the qualitative conclusion, a correction applied to Fig. 2c only, holds) |
| E-01 and others | Fig. 2c excursion 0.4-0.5 pi above Fig. 3a | 0.32 pi (red) to 0.50 pi (blue) | 2.46 and 2.64 pi against 2.14 pi | partly: corrected to 0.3-0.5 pi everywhere |
| E-01 | cross-talk error of 0.06 degree would account for it | 0.05-0.08 degree | 0.6 pi per 0.1 degree | yes; written as 0.05-0.08 degree |
| E-01 | fall of 1.6 pi, factor about 4 | 1.62 pi; factor 4.1 | 2.14 - 0.52; 2.14 / 0.52 | yes |
| E-02 | 0.21 pi, about 10 % | 0.21 pi; 9.9 % | 2.34 - 2.13; / 2.13 | yes |
| E-03, E-04 | device 2: 0.9 and 1.1 pi; 0.8 and 1.0 pi | 0.91 and 1.13 pi (change 0.22 pi); 0.73 and 0.99 pi (change 0.26 pi) | scale of Fig. S2b,c measured on a 500 dpi render | no for the plunger panel: corrected |
| C-05, C-06 | device 2 branch separation 0.3-0.4 pi | 0.8 pi (+0.40 and -0.40 pi) | Fig. S2a, scale 0 to -pi = 418 px | no: corrected (this is as large as device 1, Fig. 2c, 0.77 pi) |
| C-02 | about 40 points per sweep, steps at most 0.5 rad | 28 points; largest step about 0.3 pi = 1.0 rad | marker positions of Fig. 2c | no: corrected |
| C-05 | Fig. 2c branch separation 0.78 pi; Fig. 5b 0.42 pi | 0.77 pi; 0.42 pi | Fig. 2c markers at H = 0: +0.39 and -0.38 pi; Fig. 5b scale pi/4 = 277 px | yes |
| F-01 | eta = -22 % and -23 % | -21.9 %; -23.1 % | (5.0 - 7.8)/12.8; (5 - 8)/13 | yes |
| B-02 | 110 against 120 ueV is about 9 % | 9.1 % | 10/110 | yes |
| B-02 | gap about half the bulk Al gap | 0.48 | 110/230, with 0.23 meV from the paper's SM Table I; the recalled 180-200 ueV was replaced | yes, now from the paper itself |
| F-01 | offset 175 pA about 3.5 % of 5 nA | 3.5 % | 0.175/5 | yes |
| G-05 | alpha changes by 45 %; factor 1.8 on the model's exponent | 45.1 %; 1.75 | 10.3/7.1; 1.451^1.5 | yes |
| G-05 | (comparison was with a back-gate-only change) | back-gate direction alone: 7.1 to 8.5 = 20 %; factor 1.31 | 8.5/7.1; 1.197^1.5 | no: the 45 % spans two gate directions; the text now gives both, which widens the mismatch |
| G-05, G-07 | exponent 1.5 in Fig. 7c | 1.54 | ln(0.12/0.01)/ln(5) | yes |
| G-07 | model phi_0 at alpha of 7-10 meV nm about 0.02-0.03 pi; mismatch 40-90 | 0.017-0.028 pi; mismatch 37-80 | 0.01 pi x (alpha/5)^1.5; twice; 2.14 and 2.64 pi divided | yes |
| G-07 | lead chemical potential changes phi_0 six-fold | 6 | 0.12/0.02 | yes |
| G-05, 06 3.2.4 | simulated gate ranges 6-10 times narrower | about 10 | 17 V / 1.6 V; 10 V / 1 V | partly: corrected to about 10 |
| E-03 | device 2 effect about one eighth of device 1 | 0.22/1.62 = 0.14 | | yes (about one seventh to one eighth) |

## 3. Quotations

All 40 claim texts were matched against `paper.txt` by `scripts/build_claims.py` (40 exact, 0 not found). The other quotations from the paper were matched by a normalised string search; three were not verbatim and were fixed: "predominantly tune the target-wire leads" (the paper has "tunes", E-07), and the Fig. 2 caption phrase "arbitrary common phase offset subtracted" (the caption has "An arbitrary common phase offset is subtracted", in 00_extraction.md and 05_methods.md). Locations of the figure and page references were checked against the PDF pages. Quotations from the cited sources were searched in the source text (see Section 1); one omission ("can" in the [47] quotation) was fixed.

## 4. Consistency

`claims.json` was built from the registry and the blocks with `scripts/build_claims.py --write` after the severity changes of Section 6, so it agrees with the blocks. The synthesis table (Appendix A) was edited by hand for E-02, E-03 and E-04 and agrees with the blocks and with `claims.json`; the counts in the synthesis (verdicts 20 Supported, 19 Partially Supported, 1 Unsupported; severities 13 Major, 7 Minor, 20 none) match the script's. The statement in Section 3.2 that "six non-headline Major verdicts" exist did not match the registry's dependencies (E-03 and E-04 are not listed as dependencies of any headline claim); this is addressed by the re-rating in Section 5.

## 5. Defence pass

The rubric tests were applied to each finding as if no severity had been given. A headline claim judged Partially Supported stays Major, because its narrower form is Major by the rubric's rule 4. For the non-headline Major findings the test is whether a headline claim or substantial conclusion depends on the finding.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 | The reference is a nonmagnetic wire with the larger critical current; the shift is hysteretic and follows the EuS magnetisation (Fig. 1b,c show hysteresis of the target junction); device 2 reproduces it; a trapped flux or tilt term cannot depend on gate voltage. | in part: the block treated the loop-flux alternatives but did not use the gate argument | answered with evidence in Phase 7 (a gate-independent loop flux cannot give the 1.6 pi gate-driven change and is bounded by the 0.52 pi excursion at -7 V; added to the block and to 3.2.1); the reference-junction response to the global back gate and axial field is still untested, so severity stays Major | none (no passage of the paper measures the reference junction) |
| C-05 | Two distinct zero-field branches are plainly present in Fig. 2c, Fig. 5b and Fig. S2a; the claim is their existence. | yes, in the block | none; Major stays: "phase bias" is narrowed to a relative interferometer phase difference, 0.8 pi in two data sets (Fig. 2c, device 2) and 0.42 pi in Fig. 5b at the same gate settings | none |
| D-01 | Fig. 5b shows the remanent difference set continuously by the excursion; "battery" is the name of that write-and-read operation. | yes | none; stays Major (retention, repeatability, a single gate setting) | none |
| E-01 | The quoted numbers are those of Fig. 3a (2.14 pi at 10 V; 0.52 pi at -7 V); a constant error does not change the 1.6 pi fall; the Fig. 2c difference is a different data set. | yes: the block says the ends match the text and that the fall is robust | none; stays Major because the back gate also acts on the unmeasured reference junction and the 0.3-0.5 pi gap to Fig. 2c is unexplained | none |
| E-02 | Five monotone points with error bars from fit and threshold in Fig. 3b. | partly | severity lowered Major to Minor | Fig. 3b, p. 3: the five-point monotone series with error bars answers the objection that the trend is noise within the run; no headline conclusion needs the size of the plunger trend: E-06 and E-07 rest on the contrast between gates, which stays whether the plunger effect is 0.2 pi or zero |
| E-03 | The sign agrees with device 1, and the SM states it only as consistent. | yes | severity lowered Major to Minor | Fig. 3a, p. 3 (device 1, eight points with error bars) carries the back-gate result; no headline claim lists E-03 as a dependency, and the weak replication is already carried by H-02 |
| E-04 | The sentence admits that the plunger responses differ. | yes | severity lowered Major to Minor | Fig. 3, p. 3, for device 1; the opposite plunger sign in device 2 is carried by E-05 and G-05, which stay Major |
| E-05 | The SM calls it a qualitative explanation. | yes | none; stays Major: a headline claim (G-05) says the simulated Rashba coupling follows the measured gate response, and the device with the opposite plunger sign is not simulated | SM p. 10 only restates that the argument is qualitative, which concedes the objection |
| E-06 | The sentence is hedged ("revealing its sensitivity") and the contrast, Fig. 4 and Fig. 7c correspond. | yes | none | none |
| E-07 | The inference is hedged ("suggest") and is backed by Fig. 4. | yes | none; stays Major: E-06 depends on it | none |
| F-02 | "Intrinsic" means intrinsic to the junction, as opposed to an interferometric effect: the diode is measured in the isolated junction and [47] excludes the interference origin. | yes: the block calls the first half sound and gives the narrower reading | none; stays Major: the paper's own gloss on p. 7 ties the effect to broken inversion symmetry of the structure and time-reversal breaking by the EuS remanence, and the controls that [44] showed are missing | none |
| G-05 | The paper says the gate scales are not meant to match quantitatively and the sign agreement is the claim. | yes | none; stays Major | p. 4 ("not intended to match experiment quantitatively") restates the limitation, so it does not lower anything |
| G-06 | The SM says the exchange trend is opposite and attributes the response to alpha. | yes | none | none |
| G-07 | The sentence says "suggest" and spin-orbit coupling is necessary for phi_0. | yes | none | none |
| H-01 | The sentence is scoped to ferromagnetic hybrid nanowire junctions; [20] has no ferromagnetic insulator. | yes | none; stays Major because it is blocked by C-04 | none |
| H-02 | The platform statement sums up the Figs. 2, 3 and 5. | yes | none | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Device 2 zero-field branch separation read as 0.3-0.4 pi | 0.8 pi (+0.40 and -0.40 pi) | group_C.md, 00_extraction.md | C-05, C-06 | no |
| 2 | Device 2 plunger values 0.8 and 1.0 pi, back-gate 0.9 and 1.1 pi, "no error bars" | 0.73 and 0.99 pi; 0.91 and 1.13 pi; small error bars | group_E.md, 00_extraction.md, 02_claims_registry.md, 05_methods.md, 06_synthesis.md | E-03, E-04 | no |
| 3 | Fig. 2c vs Fig. 3a gap given as 0.4-0.5 pi; Fig. 2c excursion 2.5 and 2.67 pi | 0.3-0.5 pi; 2.46 and 2.64 pi | group_C.md, group_E.md, group_G.md, 00_extraction.md, 05_methods.md, 06_synthesis.md | C-04, E-01, E-02 | no |
| 4 | "About 40 points per sweep", steps "at most 0.5 rad", plateaus "coincide" at |H| > 50 mT | 28 points, steps up to about 1 rad (0.3 pi), branches differ by 0.1-0.25 pi at +50 to +65 mT | group_C.md, 02_claims_registry.md | C-02 (still Supported), C-04 | no |
| 5 | The 2.14 and 2.13 pi values in Fig. 3a and 3b were treated as two readings | They are one highlighted point shared by both panels | group_E.md | E-02 | no |
| 6 | Alpha change of 45 % compared with a back-gate-only fourfold change; gate ranges "6-10 times" narrower | 20 % along the back-gate direction; about 10 times | group_G.md, 06_synthesis.md, 05_methods.md | G-05, G-06, G-07 | no |
| 7 | [20] fluxon jumps "above about 3-4 mT" | about 3 mT and above | group_C.md, 04_references/ref_20.md, 05_methods.md, 06_synthesis.md | C-04, C-05, D-01 | no |
| 8 | [44] efficiency "up to about 9%"; cited title called a mismatch | roughly 8-9 %; the cited title is that of arXiv v1 | group_F.md, ref_44.md, 01_checklist_and_references.md, 00_extraction.md, 05_methods.md, 06_synthesis.md | F-01 | no |
| 9 | "Bulk Al about 180-200 ueV" stated from recall | 0.23 meV from the paper's SM Table I, ratio 0.48 | group_B.md | B-02 | no |
| 10 | Three quotations not verbatim ("tune", caption wording, [47] "can") | fixed | group_E.md, 00_extraction.md, 05_methods.md, ref_47.md | E-07 | no |
| 11 | C-04 did not use the gate argument against the loop-flux alternatives | added to the block and to 3.2.1 | group_C.md, 06_synthesis.md | C-04 | no |
| 12 | Defence pass: E-02, E-03, E-04 first rated Major although no headline claim depends on them | severity Major to Minor, with the reason in each block | group_E.md, 06_synthesis.md (3.2, 3.2.3, 4, Appendix A) | E-02, E-03, E-04 | no (severity only) |
| 13 | Synthesis header, Appendix B and Appendix C still said Phase 7 had not been run; C-014 and C-015 missing | updated; two entries added | 06_synthesis.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the superseded values listed above and no source marked as an error still in use (no source was found to be nonexistent, misattributed or unsupported; the corrections to [20], [44] and [47] concern a figure, a title remark and a quotation).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-015 ([48], erratum notice, Crossref record only). No claim rests on it; it appears only as the note that a correction exists on a background citation.
