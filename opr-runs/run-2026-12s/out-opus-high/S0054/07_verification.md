# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, the paper and the work folder, but not the reasoning that produced them)
Web access: yes (arxiv.org, export.arxiv.org and api.crossref.org reachable; publisher and repository hosts blocked by the session's network policy)

Date: 2026-12-21 (`date -u +%F`). Model: claude-opus-5-5, effort high, the same as phases 0–6.

## 1. Sources

All ten sources cited in phases 1–6 (C-001 to C-010, found by searching every phase file for citation ids, author names, DOIs and URLs) are in `citations.json`. `verify_citations.py` on `citations.json`: 9 of 9 identifiers match their records (C-002 first returned HTTP 429 and matched on a second run); C-010 has no identifier. No corrections or retractions reported.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Fuller et al., ACS Energy Lett. 6, 3944 (2021) | metadata | could not open | — | stays unverified; used only for F-02 (Minor, Low), marked unverified in the synthesis |
| C-004 | Moradpour et al., Adv. Mater. 23, 4141 (2011) | metadata | could not open | — | as C-003 |
| C-005 | Fuller et al., Adv. Mater. 29, 1604310 (2017) | metadata | could not open | — | as C-003 |
| C-006 | Zhukovskii et al., PRL 96, 058302 (2006) | metadata | could not open | — | stays unverified; record check of paper ref. [7] only, no verdict rests on it |
| C-007 | Schäfer & Weitzel, Mater. Today Phys. 5, 12 (2018) | metadata | could not open | — | stays unverified; E-06 (Minor) does not rest on its content |
| C-008 | Nagpure et al., Electrochim. Acta 56, 4735 (2011) | metadata | could not open | — | stays unverified; checklist benchmark (P-27) already labelled "unverified judgement" |
| C-009 | Dobrovodský et al., NIM B 575, 166118 (2026) | metadata | could not open | — | as C-008 (P-26) |
| C-010 | Bard & Faulkner, Electrochemical Methods, 2nd ed. (2001) | none | could not open | — | as C-008 (P-28); no identifier |

For C-003, C-004 and C-005 an arXiv title search was also tried in this phase; no arXiv copy was found. The publisher hosts are blocked.

Valid: C-001, C-002 (2 sources).
- C-001 (Swift & Qi; full text, arXiv:1902.11158v2): re-opened. The quotation in `citations.json` and the two other quotations used in the review ("the functionality of SSBs can serve as the basis for artificial synapses in redox memory devices"; "predictions of the spatial width and microscopic structure of the interface will be left to future work") are verbatim. It supports A-05 as stated.
- C-002 (Mathayan et al.; abstract): the Crossref record was re-fetched in this phase. The abstract contains both parts of the recorded quotation (resolution 120 × 10^15 for conventional ToF-ERDA with light ions at grazing incidence; "significantly higher beam damage in batteries"). It supports the use made of it in A-04 and E-02 (Supports in part for the paper's A-04 sentence). A-04 (Major) rests partly on it at abstract level, and its confidence is already Medium.

## 2. Numbers

Recomputed from the reviewer's digitized curves (`digitized/dig.npy`, trapezoidal integration of at.%/100 over areal depth). I checked the axis calibration by eye against Fig. 2 (img-002.png) and Fig. 3 (img-004.png). The script is `/root/opr-work/S0054-opus-high/p7/recheck.py`.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03, I-1: Fig. 2 Li integral | ≈ 3.3 × 10^17 cm−2 | 3.28 × 10^17 | ∫ c_Li dx, 0–6000 × 10^15 at./cm² | yes |
| A-03, I-1: Fig. 3 "0V, 1st" Li integral | ≈ 5.1 × 10^17 | 5.09 × 10^17 | same, 0–6250 | yes |
| A-03: ratio to NDP | 15–23× | 14.8–23.0× | 3.28e17/2.21e16; 5.09e17/2.21e16 | yes |
| A-03: Co integral, LCO thickness | 3.1 × 10^17; ≈ 100 nm; NDP ≈ 7 nm | 3.14 × 10^17; 101 nm; 7.1 nm | ρ 5.05 g/cm³, M 97.87 → 3.11 × 10^22 LiCoO2/cm³; 3.14e17/3.11e22 = 1.01e-5 cm; 2.21e16/3.11e22 = 7.1e-7 cm | yes |
| A-03: 6Li hypothesis | 2.9 × 10^17 | 2.91 × 10^17 | 2.21e16/0.0759 (abundance recalled, as the review says) | yes |
| D-01 | 0.093 × 2.21e16 = 2.055 × 10^15 | 2.055 × 10^15 | — | yes |
| D-01, C-06: ERDA-based loss | ≈ 4.4 × 10^16 (8.7%) | 4.4 × 10^16 (8.7%); 4.3 × 10^16 (8.5%) smoothed | positive part of (0V1 − 1V), 0–6250 | yes |
| D-02 | 1.03 × 10^14 atoms; 1.65 × 10^−5 C; ERDA-based ≈ 2.2 × 10^15, 3.5 × 10^−4 C | same | 2.055e15 × 0.05 cm²; × 1.602e-19 C; 4.4e16 × 0.05 × 1.602e-19 | yes |
| E-03: σ | 330 µC/cm²; ≈ 7000 µC/cm² | 329; 7050 | 2.055e15 × 1.602e-19; 4.4e16 × 1.602e-19 | yes |
| E-03: limit ε0 εr V/d | 8.9 (εr 100, 10 nm); 0.44 (εr 5, 10 nm); 15 (εr 5, 0.3 nm) | 8.85; 0.44; 14.8 µC/cm² | 8.854e-14 × εr × 1 V / d | yes |
| E-03: excess over limit | 37–750×; 800–16000× | 37–745×; 800–16000× | 330/8.85, 330/0.443; 7050/8.85, 7050/0.443 | yes |
| C-06: loss vs mean of three; gain | 9.9%; 11.2–13.5% | 10.0% (9.8% smoothed); 11.2–13.5% | as above against mean(0V1, 0V2, −1V) | yes |
| C-06: same metric between equivalent states | 3.3% (0V2), 6.2% (−1V), smoothed | 3.3%, 6.2% | positive part of (0V1 − X), smoothed 250 | yes |
| C-04: integrals 0–6250 | 5.09, 5.23, 5.08, 4.97 × 10^17; +2.8%, +3.6% | 5.09, 5.23, 5.08, 4.97; +2.7%, +3.6% | — | yes |
| C-04: window 0–3250 | 1 V 12% lower | 11.6% (vs 0V1), 13.8% (vs mean) | — | yes |
| C-04: "the stated LCO+LAGP window is not where it holds" | qualitative | 1V/0V1 = 0.92 (0–4000), 0.97 (0–4600), 0.99 (0–5000) | the bottom of the LAGP is at 3850 in Fig. 2's coordinates, or ≈ 4600 if Fig. 3 is shifted by the Li-centroid offset | **partly**: depends on registration; corrected (§6, #2) |
| C-02, I-3: LAGP width | ≈ 1000 × 10^15 at./cm² | ≈ 1150 (P above half maximum 2700–3850; Ge 2600–3750) | half-maximum widths, Fig. 2 | **no**, corrected (§6, #1) |
| C-02, I-3: excess width | ≈ 2500 (≈ 270 nm), "several times" the LAGP | full extent ≈ 2700 (3300–6000); above 1.5 at.% 3450–5500 (2050); above half maximum 3750–5050 (1300, ≈ 140 nm) | smoothed 1V − mean of three | **no**: 1.1× (half maximum) to ≈ 2.4× (full extent), not "several times"; corrected (§6, #1) |
| C-02: share of excess deeper than 4000 | ≈ 78% | 76–79% | — | yes |
| C-02 (new): share of excess below the LAGP | — | 84% (bottom of the LAGP at 3850); 40% (at 4600) | — | added |
| C-02 (new): widest Fig. 2 transitions | 500 (Cu), 750 (Co) in A-04 | 500, 700 | Cu 82→25%, Co 17→5% | yes |
| E-04: total extent | ≈ 4400 (≈ 480 nm) | 4000–4500 (≈ 440–500 nm) | depletion 1450–3300, accumulation 3300–6000 | close; wording adjusted (§6, #4) |
| Random 1, A-02 | 9.1 × 10^22 at./cm³; LiCoO2 1.2 × 10^23 | 9.11 × 10^22; 1.24 × 10^23 | 4100e15/450e-7; 4 × 5.05/97.87 × 6.022e23 | yes |
| Random 2, A-04 | 120 × 10^15 ≈ 13 nm | 13.3 nm | 120e15/9e22 | yes |
| Random 3, B-03 | Li centroid 2166 vs 2883 (shift ≈ 700, ≈ 75 nm); integral +55% | 2175 vs 2908–2934 (shift ≈ 730–760, ≈ 80 nm); +55% | depends on window (0–6000 / 0–6250) | yes, within the window choice |
| Random 4, C-07 | integral −0.2% | −0.2% | 5.08/5.09 | yes |
| Random 5, B-02 | Li/Co 0.93–1.11, depth 1250–2500 | 0.93–1.11 | Fig. 2 at 250 steps | yes |
| E-03: 1 V centroid shift | ≈ 208 (≈ 23 nm) | 219–227 (≈ 24–25 nm) | window 0–6000 / 0–6250 | yes |

Figure values: the values read off at 2000, 4000, 4500 and 5000 for C-01, and at 1750 for C-08, match the digitized arrays. My own look at Fig. 3 agrees with the digitization: the 1 V curve has a lower plateau and a long tail, and the other three curves agree closely.

## 3. Quotations

All 30 claim texts were compared mechanically with paper.txt (`build_claims.py --paper`). 25 match exactly. A-03, D-01 and D-02 match only with numbers ignored, because of superscripts; I checked them by hand ("2.21 ± 0.08 × 1016 atoms cm−2", p. 4; "2.06 × 1015 Li atoms per cm−2", p. 5; "5 mm2 … 1 × 1014 … 1.7 ×10−5 C", p. 5) and all three are verbatim. C-02 is interrupted by a page break and the Fig. 2 caption (pp. 4–5), and F-01 by hyphenated line breaks ("solid-/electrolyte", "re-/versible", abstract). Both are verbatim.

Other quotations from the paper in the Major and Contradicted blocks and in the synthesis were checked by hand by searching paper.txt: "+1 V to the anode", "Upon removal of the positive bias…", "released upon reversal of the applied polarity", "may contribute to interfacial impedance, apparent capacitance", "will be required", "may play an important role", "buried amorphous LCO/LAGP interface", "Under an applied voltage of ±1 V…", "The conservation of the total lithium content, together with…", "Prior to the application of an electric voltage". All are verbatim. One location was wrong: "Prior to the application of an electric voltage" is at the foot of p. 3 (the sentence ends on p. 4), and E-01 and I-1 gave it as p. 4. Both were corrected to pp. 3–4. Not checked by hand: quotations in the Minor blocks of groups A, B and F, beyond the mechanical claim-text match.

## 4. Consistency

`build_claims.py --write` built `claims.json` from the registry and the blocks: 0 problems; 30 claims; 10 Partially Supported, 9 Unsupported, 6 Supported, 5 Contradicted; 14 Major, 10 Minor. A script compared the synthesis Appendix A with `claims.json` and found no difference in tier, verdict, severity or confidence for any claim. The headline rule holds: every headline claim that is not Supported is Major, and no headline claim is Critical, because none fails in every narrower form. The synthesis citation table (Appendix B) matches `citations.json` in access and status.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | NDP integrates over the whole cell, ERDA over a 5 mm² spot, and the ERDA absolute scale rests on stopping powers; the two need not agree exactly. | yes, in A-03 (Li/Co ≈ 1 fixes the ERDA scale; Co integral ≈ 100 nm LCO) and D-01 (a uniform sputtered film cannot differ > 10× across its area) | none | — |
| A-04 | The sentence is a general statement about the technique backed by [13–16]; heavy-ion ToF-ERDA is known for nm-class resolution. | yes, in A-04: [13] supports only ~13 nm near the surface with light ions; no value is given for this set-up at ≈ 300 nm depth; [14]–[16] not opened | none (Medium confidence kept) | — |
| C-02 | Depth resolution degrades with depth, so a sharp pile-up at the LCO/LAGP boundary appears broadened, and its position on Fig. 3's axis is uncertain. | partly. The block's own numbers were overstated ("several times" the LAGP width) | answered with evidence: the half-maximum width of the excess (≈ 1300 × 10^15 at./cm²) exceeds the whole LAGP layer and is about twice the widest transition in Fig. 2 (500–700), which bounds the broadening; under either registration 40–85% of the excess lies below the LAGP; numbers corrected, verdict kept | — |
| C-04 | In Fig. 3's own coordinates the LCO and LAGP extend deeper than in Fig. 2, so the stated window does give conservation. | no: the block said the stated window "is not where it holds" | answered with evidence: 1V/0V1 = 0.97 if the LAGP ends at ≈ 4600 and 0.92 if at 3850. Conservation within ≈ 3% needs a window to ≥ 4600–5000, and no uncertainty is stated. The block was corrected; the verdict (narrower form: full-depth agreement within 1–4%, no uncertainty) is kept | — |
| C-06 | The reviewer's own digitization reproduces 9.3% (8.5–10%); one ERDA run per condition is normal. | yes, in C-06: the same metric gives 3.3–6.2% between equivalent states, so the noise floor is a large part of the stated value; no uncertainty is given and nothing in the paper supplies one | none | — |
| C-09 | After the full sequence, which includes −1 V, the profile is completely restored, so the abstract sentence is true of the final state. | yes, in C-09: restoration is complete at the second 0 V step, before −1 V (Fig. 3; p. 6 "Upon removal of the positive bias…"), so the reversal is not attributable to the polarity | none | — |
| C-10 | "±1 V" names the voltages applied, and the abstract's "interface region" is shorthand. | yes, in C-10: only +1 V changes the profile (C-08); the body's denominator differs (p. 5 "of the total lithium content in the system") | none | — |
| D-01 | The arithmetic is correct, and NDP is the paper's absolute reference by design (p. 4). | yes, in D-01: arithmetic confirmed; the input is contradicted by the paper's own ERDA data (A-03) | none | — |
| D-02 | Same as D-01; the charge is the Li count times e, not a claimed current. | yes, in D-02: correct arithmetic on an unestablished input; the paper calls it "reversible ionic charge" and builds on it (p. 8) without electrical data | none | — |
| E-01 | NDP needs to be measured only once to calibrate the inventory; conservation comes from ERDA. | yes, in E-01: that is what the review concludes, and the one calibration value disagrees with ERDA by 15–23× | none | — |
| E-03 | "Ionic polarization" need not mean uncompensated space charge: an electron-compensated Li redistribution in mixed-conducting LCO is still a polarization, and p. 7 says the origin "remains unresolved". | partly (the review said the movement must be electron-compensated); answer added to E-03 | answered with evidence: the abstract and p. 8 still claim "direct evidence for an interfacial ionic polarization process" and insight into "space-charge formation", so the conclusions go beyond the p. 7 caveat; "interfacial" fails on the profile alone (C-02); verdict and severity kept | — |
| E-04 | "Nanometer-scale" means sub-micrometre, which a ≈ 450 nm region satisfies. | no: the block left the term's meaning open | answered with evidence: the paper uses "nanometer scale" for scales finer than NDP's "few tens of nanometers" (p. 3; pp. 7–8, "lacks the depth resolution required to resolve nanometer-scale redistribution within the approximately 450 nm-thick multilayer stack"), so a ≈ 450 nm change is inconsistent with the claim in the paper's own sense; Contradicted kept | — |
| F-01 | "Can behave" is an existence claim; one sample suffices. | yes, in F-01: granted; what fails is "interfaces" (C-02) and the space-charge insight (E-03), not the sample count | none | — |
| F-04 | The main observation, a reversible Li redistribution under bias, is real, as the review itself grants. | yes, in F-04: the narrower form is stated; localization and mechanism are what fail | none | — |

Re-rating on the rubric's tests alone. Every Major finding on a headline claim (A-04, C-04, C-06, C-09, C-10, E-03, F-01, F-04) leaves the claim standing only in a narrower form, which is Major by the rubric's headline rule. None is a limitation the paper states and then respects; the p. 7 caveat on mechanism is overridden by the abstract and p. 8. A-03, D-01, D-02 and E-01 each require the paper's absolute quantification, abstract s4 ("for the absolute quantification of lithium"), to be withdrawn or given evidence it lacks: Major. C-02 and E-04 require "interfacial" to be removed from the headline claims F-04, E-03 and F-01: Major. No severity or verdict was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The LAGP width in Fig. 2 was given as ≈ 1000 × 10^15 at./cm² (recomputed ≈ 1150), and the 1 V excess as "several times" that width. The half-maximum width is ≈ 1.1× and the full extent ≈ 2.4×. "Most of it lies at depths Fig. 2 assigns to Fe2O3…" holds only if the two axes are registered directly. | C-02 rewritten with the half-maximum and full widths, a comparison with Fig. 2's transition widths, and the share of the excess below the LAGP under both registrations (84% / 40%); basis and summary updated | 03_scrutiny/group_C.md (C-02, C-05); 06_synthesis.md (I-3, §4 C-05) | C-02, C-05, I-3 | no |
| 2 | C-04 said conservation does not hold over the stated LCO+LAGP window. That depends on where the LAGP lies on Fig. 3's axis. | Integrals for windows ending at 3250 / 4000 / 4600 / 5000 / 6250 added (0.88 / 0.92 / 0.97 / 0.99 / 1.03); strongest reading and summary restated | 03_scrutiny/group_C.md (C-04); 06_synthesis.md (I-4); 05_methods.md (Topic 5) | C-04 | no |
| 3 | E-03 described the accumulation as "≈ 270 nm deeper". | Restated as a band wider than the LAGP layer, with 40–85% of it below the LAGP; defence paragraph added | 03_scrutiny/group_E.md (E-03) | E-03 | no |
| 4 | E-04 left the meaning of "nanometer-scale" open ("if … tens to hundreds of nm, it says nothing specific"), and its extent figure was slightly high. | The paper's own usage (p. 3; pp. 7–8) added as the basis; extent restated as ≈ 4000–4500 × 10^15 at./cm² (≈ 440–500 nm); basis and summary updated | 03_scrutiny/group_E.md (E-04); 06_synthesis.md (I-3) | E-04 | no |
| 5 | The location of "Prior to the application of an electric voltage" was given as p. 4; it starts on p. 3. | Changed to pp. 3–4 | 03_scrutiny/group_E.md (E-01); 06_synthesis.md (I-1) | E-01 | no |

After the corrections, `build_claims.py --write` was run again (0 problems).

Final sweep: no source was marked as an error, so no use of one can remain in the phase files. A search of every phase file found no remaining instance of the corrected statements ("several times", "≈ 1000 × 10^15", "270 nm", "not where it holds").

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-003, C-004, C-005 (record only): the candidate prior work against the priority claim F-02 (Unsupported, Minor, Low). The F-02 verdict rests on the absence of a survey in the paper (p. 3), not on what these sources contain.
- C-006 (record only): the paper's ref. [7]; reference triage only.
- C-007 (record only): the paper's ref. [23], behind E-06 (Unsupported, Minor); the verdict rests on the absence of any test in the paper.
- C-008, C-009, C-010: checklist benchmarks for P-27, P-26 and P-28, labelled in Phase 1 as unverified judgements; no verdict rests on their content.
No Contradicted verdict and no Major finding rests on an unverified source.
