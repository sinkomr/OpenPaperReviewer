# Verification log

Done in a fresh context: yes. The verifier is a separate agent that had the skill files and the output folder of the review, but not the reasoning behind it; it read the phase files, the paper (PDF, text and 300 dpi plots) and the sources, and it did not ask anyone.
Web access: yes (Crossref and arXiv reachable, nature.com reachable; the Wiley host of [25] and the other publisher hosts for [18], [19], [31] were not used; no workaround was tried).

What the verifier opened itself, and how:

- Records of all 30 reference-list entries with a DOI and of every entry of `citations.json`, with `verify_citations.py` (30 and 20 matches; [29] and the two recalled-value entries have no identifier). The Crossref JSON of 20 works was read for abstracts, notices and authors. The only notice found is the correction of [4] (doi:10.1063/5.0231577), as the review says.
- Full text: the arXiv preprint of [8] (arXiv:1810.00380, text in `scratch/guo_raw.txt`) and of [16] (arXiv:2304.01930, `scratch/zhang.txt`), searched and read at the places the review quotes; and, new in this phase, the Scientific Reports page of [28] (https://www.nature.com/articles/srep20827), read for the lattice mismatch.
- Abstract: [25], [17], [23], [24], [28] (Crossref abstracts, as the review says) and, new in this phase, [5] (arXiv abstract 1801.06617), [10] and [22] (Crossref abstracts).
- Record only (no abstract exists in the record, publisher not opened): [18], [19], [31], and in this phase [7], [9], [20], [21], [26], [27], [30].
- Plots viewed at 300 dpi: Fig. 1 (panel c, enlarged), Fig. 3a, 3c and 3d, Fig. 6a, Fig. 6b, Fig. S4. Pixel positions of axis ticks were used for calibration.

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest (22 entries: 8 confirmed, 2 corrected, 12 unverified).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | [16] Zhang, Han, PRB 108, 104421 | full_text (preprint) | error in the review's statement, source valid | unsupported | E-02 said [16] models a junction "where the top layer has no source of its own". The source does not say it (its layers carry their own temperatures, preprint p. 5). Statement replaced by one the source supports; status corrected |
| C-009 | [24] Aldosary et al., APL 108, 242401 | abstract | error in the review's statement, source valid | other | A-03 called its result "the same kind of observation". It is a continuous 5 nm Pt film under PLD YIG on GGG(110). Statement narrowed; status corrected |
| C-003 | [25] Zhu et al., Adv. Phys. Res. 3, 2300073 | abstract | valid, but over-read | (none) | "up to 7 nm" is a maximum distance, not a decay length. The argument in D-05 and I-1 that the flat MJR contradicts GGG transmission was softened and no longer rests on it. Full text could not be reached (publisher host blocked, no preprint found); the Major findings that cite it use only the abstract's statement |
| C-016 | [20] Wu et al., PRB 93, 060403 | metadata | could not open | other (in the review's wording) | F-02 grouped [20]-[22] as "damping and annealing in YIG films"; by its title [20] is on magnon-mediated current drag. Wording corrected |
| C-005, C-006, C-007 | [18], [19], [31] | metadata | could not open | - | unverified, as the review says; statements resting on them stay marked |
| C-013, C-014, C-015, C-017, C-019, C-021 | [7], [26], [27], [21], [9], [30] | metadata | could not open | - | added; unverified |
| C-011, C-022 | recalled lattice parameters; recalled general physical values | none | not a source that can be opened | - | added; unverified. The 0.057% itself is confirmed by [28] (C-010) |

Valid (record matches, recorded quotation found in the source and supporting the statement as now written): C-001 (corrected), C-002, C-003, C-004, C-008, C-009 (corrected), C-010, C-012, C-018, C-020 (10 entries confirmed or corrected; 12 unverified).

Quotations in `citations.json` were matched mechanically against the opened text (the two preprints, the Crossref abstracts, the arXiv abstract, the nature.com page after stripping markup): all 10 are present and none is longer than 40 words.

Checks on what the review says the opened sources contain (all agree): [8] has J_P/AP = J_T ± a_NiO a_YIG J_B (Eq. 1), η_mv = V_AP/V_P, Hc ≈ 3 Oe (bottom) and ≈ 16 Oe (top) for 8 nm NiO, YIG(100)/NiO(t)/YIG(60) with t = 4 to 60 nm, both YIG layers single-crystalline with different orientations ("probably because the polycrystalline NiO spacer broke epitaxial relation"), cancellation η_mv = 0 at a critical temperature, decay length 3.5-4.5 nm, the MgO control, the credit to Cheng et al. for the earlier proposal, and no damping or FMR data. [16] has MJR = (J↑↑ − J↑↓)/(J↑↑ + J↑↓), J↑↑ = 6.53e-4 eV, J↑↓ = 4.79e-7 eV (MJR = 0.9985), 20 sites per layer, α = 0.01 and 0.001. [17], [23], [24], [25], [28] abstracts say what the review reports.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, I-2 | damping ratio 22.5 | 22.5 | 5.4e-2 / 2.4e-3 | yes |
| C-04, I-2 | 22.5 ± 6.8, "15-30" | 22.5 ± 6.8 (15.7-29.3) | √((0.7/2.4)² + (0.4/5.4)²) = √(0.0851 + 0.0055) = 0.301; × 22.5 = 6.8 | yes ("15-30" is the range rounded outward) |
| C-06 | ΔH0 ratio 10.9 ± 1.5 | 10.9 ± 1.55 | 5.8/0.53 = 10.94; √((0.3/5.8)² + (0.07/0.53)²) = 0.142 | yes |
| C-06 | Ms − Ha = 132 and 92 mT (10 GHz, 295.4 and 316.4 mT, γ = 28.13 and 27.81) | 132.4 and 93.6 (own reading of Fig. 3a) | Ms − Ha = (f/γ)²/Hr − Hr; (10000/28.13)² = 126 380; /295.5 − 295.5 = 132.2; (10000/27.81)² = 129 300; /315.8 − 315.8 = 93.6. Own readings of the zero crossings on the 300 dpi crop (ticks at 10.77 px/mT): 295.5 ± 0.5 and 315.8 ± 1 mT. d(Ms − Ha)/dHr = −2.5 per mT, so ±1 mT is ±2.5 mT | yes, within the stated ±5 and ±6 |
| E-01, I-2 (section 4) | 43% from the V_AP markers of Fig. 6a (14 and 5.5 µV, "43.6%") | upper marker 43% (42.9-43.6); lower marker 40%; mean 41% | own reading: V_P = ±14.0 ± 0.2, V_AP = +5.6 ± 0.2 µV at −0.71 mT and −6.05 ± 0.2 µV at +0.78 mT; (14 − 5.6)/19.6 = 0.429; (14 − 6.05)/20.05 = 0.396 | the 43% agrees for the upper marker only; the lower gives 40%. Added to E-01 |
| E-01 | dη/dV_AP = −0.074 per µV | −0.073 | −2·14/19.6² = −0.0729 | yes |
| E-01 | about 20 points per 0.3 mT; slope 9-10 µV/mT | 20-26 points; slope 9.1 µV/mT between 0 and −0.71 mT | V(0 mT) = 12.07 µV, V(−0.71) = 5.6 µV: 6.5/0.71 = 9.1; 0.3 × 9.1 × 0.073 = 0.20 (0.26 at the local steeper slope of 12) | yes |
| E-01 | V_P at 12 µV instead of 14 moves η by about 4 points | about 6-7 points | (12 − 5.5)/17.5 = 0.371 against 0.436 | no; corrected to 6-7 points (η = 37%) |
| E-01 | dip depth about 0.3 a.u. against peaks of 1.5 a.u. | 0.3 and 1.46 | right axis calibrated on its ticks: dip at 0.88, neighbouring inner peak 1.19, main peak 1.46 | yes |
| E-01 (new) | placement uncertainty of V_AP | ±0.1 mT is about ±7 points | the derivative dip is about 0.25 mT wide; 0.1 × 9.1 × 0.073 = 0.07 | added as the verifier's estimate; the review's "±20 points" for the extraction was an overstatement and was replaced |
| E-01, D-05, I-1 | MJR at 300 K: 21%, 29%, 26% for 5, 6, 7 nm (±1) | 21.5, 28.9, 25.9 (±0.7) | right axis calibrated on ticks (10 at y = 1075, 50 at y = 147 px, 23.2 px/%); markers at y = 808, 636, 707 | yes |
| D-05 | 7 nm / 5 nm = 1.2 ± 0.1 | 1.20 | 25.9/21.5 | yes |
| Fig. 6b values in E-04, E-07 to E-10 | 5 nm: 23% at 250 K, 43% at 225 K; 6 nm: 21.5% at 175 K, 34% at 150 K; 7 nm: 29% at 325 K, 12% at 50 K, 17.6 and 15.5% at 225 and 150 K | 23.6, 43.2; 21.6, 34.1; 28.9, 12.6; about 17.8 and 14.7 | same calibration | yes within ±1 point (7 nm at 150 K reads 14.7, stated 15.5; no effect: the ratio 34/15 is still about 2) |
| E-09 | 7 nm falls 2.4×; 5 and 6 nm about 2× the 7 nm value | 2.3× (28.9/12.6); 2.4 and 2.2 | 43/17.8, 34/15 | yes |
| E-05, I-3 | Hc of devices / Hc of Fig. S4d at 300 K: 0.56, 0.42, 0.64; at 50 K (7 nm) 0.66; "1.6-2.4 times" | 0.56, 0.42, 0.64, 0.66; 1.56-2.4 | Fig. 6b: 1.84, 1.37, 2.07 mT at 300 K, 4.5 mT at 50 K for 7 nm (axis 0-5 mT, 185 px/mT); Fig. S4d: 3.3 and 6.8 mT; 1.84/3.3 = 0.56 etc. | yes |
| E-10 | Hc(50 K)/Hc(300 K) = 2.1 for 7 nm and for the film | 2.1 and 2.06 | 4.5/2.1, 6.8/3.3 | yes |
| C-03, methods | α recomputed from the plotted fit lines 2.6e-3 and 2.0e-3 | 2.4e-3 and 2.1e-3 (own reading), 2.6 and 2.0 (review) | own reading of Fig. 3c (65 px/mT, 35.9 px/GHz): 5.94 → 7.17 mT over 14 GHz, slope 0.088 mT/GHz, × 27.81 = 2.44e-3; 0.63 → 1.66 mT, 0.074 mT/GHz, × 28.13 = 2.07e-3; the review's endpoints 7.2 and 5.9 mT give 0.093 | yes: both readings reproduce the quoted 2.4e-3 and 2.0e-3 within the reading error of about 10% |
| C-04 | NiO line gives 5.4e-2; data at 39 mT (16 GHz) and 9.5 mT (2 GHz) against a fit of 34 and 7 | line 7 → 34.5 mT over 14 GHz = 1.96 mT/GHz; × 27.7 = 5.4e-2; data 39 and 9.5 | Fig. 3d | yes |
| C-02 | g about 1.99-2.01 | 1.987, 2.010, 1.979; range 1.98-2.01 | g = |γ|/13.996 MHz/mT (13.996 = μB/h) | no (lower limit 1.98); corrected |
| C-02 | within 1.2% of free electron, 27.81 vs 28.13 differ by 1.1%, 7 standard errors | 27.7/28.025 = 0.988 (1.2%); 0.32/27.97 = 1.14%; 0.32/√(0.04² + 0.02²) = 7.2 | | yes |
| C-03, C-06, methods | paper's α "about ten times" the best published values | 9× the 2.2e-4 of [23], 33× the 6.15e-5 of [28] | 2.0e-3/2.2e-4 = 9.1; 2.0e-3/6.15e-5 = 32.5 | no for [28]; corrected to 9-30× |
| F-04 | 0.057% | 0.0566% | (12.383 − 12.376)/12.376 = 5.66e-4 | yes; the value is also stated in the full text of [28] (new) |
| C-06, I-2 | Hc 3.3 mT against 0.01 mT, "a factor of about 300" | 330 | Fig. S4c, d | yes |
| F-06 | J↑↓ = 4.79e-7, J↑↑ = 6.53e-4 eV, near 100% | 99.85% | (6.53e-4 − 4.79e-7)/(6.53e-4 + 4.79e-7) | yes |
| F-05, E-02 | η = 100% at η_mv = 0 | 100% | η = (1 − η_mv)/(1 + η_mv) | yes |
| E-02, E-01 | η = a·J_B/J_T | same | (J_T + aJ_B − J_T + aJ_B)/(2J_T) | yes |
| D-05 (Fig. 1c, extraction) | particles "5-10 nm wide, a few nm thick"; lamella extent "about 60 nm" | particles about 13-30 nm wide and 6-9 nm thick (±1 nm); extent about 100 nm | scale bar 20 nm = 93 px (283 px in the 3× enlargement, 14.1 px/nm); panel width 469 px / 4.65 px/nm = 101 nm; particle heights 90-130 px = 6.4-9.2 nm; widths 180, 270 and more than 390 px | no; corrected in `00_extraction.md`, D-05 and I-1 (the finding is strengthened, not weakened: the particles are as thick as the nominal 5 nm spacer; in this lamella they touch the T-YIG and lie about 3 nm above the B-YIG) |

## 3. Quotations

- All 39 claim texts in `02_claims_registry.md` were compared with `paper_raw.txt` with `build_claims.py`: 36 exact. The 3 not found by the script (A-04, A-06, C-04) differ only by the hyphen at a line break ("TYIG", "Ptnanoparticles" in the raw text, "T-YIG" and "Pt-nanoparticles" in the PDF, page-checked with `pdftotext` of the PDF page and visually): verbatim.
- Every double-quoted string of 25 or more characters in all other review files (phases 0 to 6) was matched mechanically against the paper, [8] and [16]; the strings from [17], [24] and [25] were matched against their abstracts. Not verbatim, corrected: `01_checklist_and_references.md` (a paraphrase of the sentence of p. 3-4 put in quotation marks), `group_A.md` ("embedded within the GGG matrix" is a splice of "embedded nanoparticles within the GGG matrix"), `group_F.md` ("most previously reported magnon valves" for "most of the previously reported magnon valves and magnon junctions"), `06_synthesis.md` ("weak coupling at room temperature" for "At room temperature, the coupling is weak"). The remaining hits of the search were pairing artefacts of the search or text in quotation marks that was not meant as a quotation of the paper (prompt.md, the synthesis header).
- Locations. The page numbers of the text locations were wrong for most claims (the figure pages were right). Each claim text was searched page by page in the PDF: the abstract is on p. 2 (not p. 1), the Introduction on pp. 3-4, A-01 to A-04 on p. 5, B-01 p. 6, B-02 p. 7, C-01 to C-03 p. 8, C-04 to C-06 p. 9, D-01 and D-05 p. 10, D-02 to D-04 p. 11, E-03 p. 12, E-04 to E-06 p. 13, E-02 p. 14, E-01 and E-07 to E-10 p. 15, the Conclusion p. 16, methods pp. 16-17, the ChatGPT statement p. 18. about 100 page references in the registry, the phase files and the reference files were corrected; the source references to [16] (p. 5 of the preprint, not p. 4) and the claim of the extraction that the main text ends on p. 17 were also corrected.
- Statements about what the paper says, without quotation, were checked where they matter: the paper does state its V_AP and V_P rules (p. 14) and the "maximum among all fabricated samples" (p. 15); "magnon junction ... spin current is only delivered by pure magnons" (p. 3) is a description of Guo et al.'s junctions; the Fig. S2 caption and the main text differ as A-04 says; the paper does describe a coupling mechanism (p. 13: the B-YIG switches first and exerts a coupling field on the T-YIG), which the review had not mentioned, and it was added to I-3.

## 4. Consistency

Before this phase's edits: the verdict, severity and confidence of each claim agreed between its block, the registry and `claims.json` (rebuilt: 0 problems), and Appendix A agreed with the blocks. After the edits `claims.json` was rebuilt with `build_claims.py --write` (39 claims: 19 Supported, 15 Partially Supported, 5 Unsupported; severities 19 none, 14 Minor, 6 Major) and Appendix A of the synthesis was compared with it row by row: 39 of 39 agree (verdict, severity, confidence, tier, headline). The two changes of this phase (E-01 and the confidence of F-04) are reflected in the block, the synthesis (Appendix A, section 9, section 3.2) and `claims.json`. The group E summary line was updated. Each Major claim (D-05, C-06, C-07, E-05, E-09, F-05) appears in the heading of an issue in section 3.2.

## 5. Defence pass

Issue numbers are those after this phase (the former I-2 was withdrawn and the later two were renumbered I-2 and I-3).

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| I-1 (D-05, Major) | The P/AP dependence has exactly the signature of the NiO junction of [8] (I², angle, Fig. 4c, d); no Pt-free stack shows it because without Pt no AP state exists (Fig. S3); the film is insulating (Fig. S1); the particles are "embedded nanoparticles within the GGG matrix" with "gaps between Pt nanoparticles" (pp. 4-5), so garnet-garnet contact exists in the gaps and the Pt does not bridge the spacer | partly: the review accepted that the bottom layer contributes and named the missing controls, but had not met the reply | answered with evidence; the thickness argument softened; severity kept | p. 5 and Fig. 1c: the particles are drawn as embedded, but at 300 dpi they are 6-9 nm thick (nominal GGG 5 nm), touch the T-YIG and lie about 3 nm above the B-YIG in the one lamella; Fig. S1 is a macroscopic resistance and says nothing on spin transport through particles; the spin-carrier identity needs the controls (12-16 nm with Pt, no B-YIG) that the paper lacks. The headline claim is narrowed (a bottom-layer contribution is established, the carrier is not): Major under the rubric (headline, Partially Supported) |
| former I-2 (E-01, Major) | The paper states the rule (V_AP at the differential minimum, V_P at saturation, p. 14), says that 43% is the maximum "among all fabricated samples" at 225 K (p. 15), and plots every device and temperature in Fig. 6b; the number reproduces | no | verdict lowered (Partially Supported → Supported) and severity lowered (Major → none); caveats moved to the minor points | p. 14: "V_AP represents the SSE voltage measured at the magnetic field corresponding to the differential minimum between the two differential peaks ... V_P denotes the SSE voltage at the saturation field"; p. 15 and Fig. 6b: the selection and all values are disclosed. By the rubric tests: the remaining findings are a missing uncertainty, a stated limitation and one device, "a caveat ... after which every conclusion stands as written" (Minor), and 43% (40-44% from the two markers) is within the error that a placement of ±0.1 mT gives (about ±7 points). The review's "uncertain by about ±20 points" was a sensitivity per 0.3 mT, not an error. The residual weakness (no plateau, no AP state reached) is carried by D-05 and E-02 |
| I-2 (C-06, C-07, F-05, Major) | Gilbert damping, the quantity that sets magnon loss, is the same as plain YIG and 22 times lower than on NiO under identical annealing (p. 9); TEM shows epitaxy through the spacer (Fig. 1d, e); inhomogeneous broadening, Ms − Ha and Hc are not Gilbert damping | yes (C-06 alternatives) | answered with evidence (wording of the Ms − Ha inference softened); severity kept | p. 8 defines μ0ΔH0 as "inhomogeneous broadening ... arising from film nonuniformity", and Fig. 3c gives 5.8 mT against 0.53 mT (11×) and 3.2 mT for the NiO film (Fig. 3d), so "superior crystalline quality" against NiO is not what the paper's own data show; p. 11 ascribes the larger coercivity of devices to "induced pinning centers"; no junction and no top layer was measured (Fig. 3 is single films), and no loss was measured (p. 16). The abstract's headline is narrowed to damping only: Major. C-06 stays Major because it is the sentence from which the abstract's "superior crystalline quality" is drawn |
| I-3 (E-05, E-09, Major) | Two observations in the same temperature range support a growing coupling: the T-YIG Hc anomaly and the closing of the AP window (p. 13); the MJR rise occurs at different temperatures in the two devices (225 K, 150 K), each at that device's own Hc fall, which a common J_B/J_T(T) would not give; the 7 nm device shows neither | partly | answered with evidence (reply and answer added to I-3 and E-09); severity kept | p. 13 describes the mechanism but gives no measurement; the coupling field is not measured; the baseline of Fig. S4d is 1.6-2.4 times the device Hc at 300 K; the AP-window closing also sets where V_AP is read, and device differences are not excluded; the abstract's "is found to enhance" is a causal statement, while the paper's text says "can enhance" (pp. 15-16). A correlation of three points in two devices stands: Major (headline narrowed to a correlation) |

Severity or verdict changes: E-01 only (Partially Supported/Major → Supported/none, medium confidence). F-04 confidence Medium → High (the 0.057% is confirmed in the full text of [28] and recomputed).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Page numbers of text locations wrong for most claims (abstract on p. 2, results text pp. 4-16, methods pp. 16-18) | about 100 page references corrected to PDF pages | 00, 01, 02, 03_scrutiny (A-F), 04 (ref_8, 17, 18, 19, 25, 31), 05 | all | no |
| 2 | Four quotation marks around text that is not verbatim | quotation fixed or marks removed | 01, group_A, group_F, 06 | A-02, F-03 | no |
| 3 | E-02 said [16] models a top layer with no source of its own | replaced by what [16] says (output current of a simulated junction); C-001 status corrected | group_E, citations | E-02 | no |
| 4 | E-01: V_P = 12 µV moves η by "about 4 points" (it is 6-7); the lower marker (40%) was not given; "uncertain by about ±20 points" confused sensitivity with uncertainty | numbers corrected; rule, selection and a placement uncertainty (±7 points) stated; defence reply added | group_E | E-01 | yes: Partially Supported/Major → Supported/none |
| 5 | Synthesis I-2 (the 43% reading) rated Major | removed from section 3.2, moved to section 4, summary and sections 2, 8, 9 and Appendix A updated, issues renumbered | 06 | E-01 | yes (as 4) |
| 6 | Fig. 1c particles described as 5-10 nm wide and "a few nm thick", lamella 60 nm | 13-30 nm wide, 6-9 nm thick, extent 100 nm; contact with the T-YIG, 3 nm GGG band below; D-05 and I-1 text revised; defence reply added | 00, group_D, 06 | D-05 | no |
| 7 | D-05 and I-1 argued from "up to 7 nm" as if it were a decay length | softened; not the basis of the verdict | group_D, 06 | D-05 | no |
| 8 | C-06: lower Ms − Ha called a sign of disorder | ΔH0 and Hc (by the paper's own definitions) are signs of nonuniformity; Ms − Ha may reflect strain or composition; verifier's own readings added | group_C, 06 | C-06, C-07 | no |
| 9 | g range 1.99-2.01 (1.98-2.01); α "ten times above the best YIG" (9× and 30×); α readings added | corrected | group_C, 05 | C-02, C-03, C-06 | no |
| 10 | A-03 called [24] "the same kind of observation" | narrowed (continuous Pt, PLD YIG on top); C-009 status corrected | group_A, citations | A-03 | no |
| 11 | F-02 grouped [20] with [21], [22] as damping and annealing papers | corrected by titles; abstract of [22] read | group_F | F-02 | no |
| 12 | F-04: lattice parameters recalled and the 0.057% unverified | the 0.057% found in the full text of [28]; parameters kept as recalled (C-011); confidence High | group_F, citations | F-04 | confidence only |
| 13 | Sources used but absent from the citations table: [5], [7], [9], [10], [20]-[22], [26], [27], [30], recalled values | C-011 to C-022 added; basis lines of the affected blocks extended | group_A, C, D, E, F; citations; 06 | A-02, C-02, D-05, E-03, F-01, F-02, F-03, F-04 | no |
| 14 | I-3 (coupling) did not mention the paper's own mechanism and the device-specific temperatures of the MJR rise | reply and answer added | 06, group_E | E-09 | no |
| 15 | Appendix B and sections 6 and Appendix C did not agree with the citations after this phase | rewritten from `citations.json` | 06 | - | no |

Final sweep: after corrections, a search of every phase file for the retracted statements (a top layer with "no source of its own", "about 4 points", "5-10 nm wide", "about 60 nm", "±20 points" for the extraction, "g ≈ 1.99", "ten times", the old page numbers, the old quoted strings) found no remaining use; the only occurrences of the old particle sizes are the note in `00_extraction.md` that records the correction.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them:

- [18], [19] (C-005, C-006): F-03, the statement that the sources cited for it concern polycrystalline YIG (by title); F-03 rests on [8] and on the abstract of [17].
- [31] (C-007): E-03, expected monotonic increase of coercivity on cooling in YIG films; judged on the paper's own Fig. S4.
- [7], [26], [27], [21], [9], [30] (C-013 to C-015, C-017, C-019, C-021) and [20] (C-016): minor remarks in D-05, A-02, F-01, F-02 and C-02, all by title.
- Recalled values (C-011, C-022): the lattice parameters of F-04 (the 0.057% itself is confirmed by [28]); the free-electron γ of C-02; bulk YIG Ms and the GGG susceptibility used as context in C-06, A-05 and E-05.
- [25] (C-003) is confirmed on its abstract only; B-02, D-05 and F-05 use only the 7 nm figure of the abstract, and none of the Major findings depends on it.

Not checked at all: the journal versions of [8] and [16] (the preprints were read); the full text of [25]; any author-supplied data (none exists); the numbers in the Fig. 4b readings of D-01 and D-04 (no Major finding rests on them); the layout of Fig. 5 beyond the Hc values of Fig. 6b.
