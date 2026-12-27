# Verification log

Done in a fresh context: yes (an agent that had the phase files, the rubric, the paper and the review folder, but not the reasoning that produced Phases 0 to 6)
Web access: yes (arXiv and Crossref were reached; no other host was needed)

Order followed: `verify_citations.py` on `citations.json`, then `build_claims.py --write`, then the judgement steps. After the corrections `build_claims.py --write` was run once more to rebuild `claims.json` from the registry and the blocks.

## 1. Sources

`citations.json` holds the sources that are valid. Listed here: those whose result is error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Claassen, Adrian, Soulen, IEEE TAS 9, 4189 (1999) (the paper's [19]) | metadata | could not open | none | The Crossref record (doi:10.1109/77.783948) now matches authors, title, volume, pages and date, so the identifier was added; the paper was not opened. Stays unverified. No verdict rests on it (E-01 rests on C-002 and C-003). |
| C-007 | Ustavshikov et al., J. Phys. D 53, 395301 (2020) (the paper's [21]) | metadata | could not open | none | The Crossref record (doi:10.1088/1361-6463/ab9139) matches; the paper was not opened. Stays unverified. B-07 stays Minor, Low confidence, and marked as resting on the paper's own statement of the prediction. |
| C-008 to C-011 | The paper's [1], [3], [6], [31] (records checked in Phase 1 and cited in synthesis section 6) | metadata | not opened | none | Added to `citations.json` because the synthesis mentions them; record only, no claim rests on their content. `verify_citations.py` flags C-008 on the first author only because the registry splits the family name "Ho Eom" (Nat. Phys. 8, 623 (2012); title, journal, year and pages match). |

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). C-004 was read at abstract level only, and is used only for a definition of the small-signal quantity.

What was re-read in the sources behind the Major findings (all in `/root/opr-work/S0082/refs/`):

- C-001 (Vodolazov, arXiv:2312.08296): T* shifts to lower temperature with a larger dN or a lower interface transparency; the plateau needs DN/DS ≳ 20 and dS above a minimum ("2.3ξc for dN = 1.5ξc and DN/DS = 50"); real peaks "will be smeared due to temperature/current fluctuations, local variations of thickness/width"; a Lk(I) peak was observed for MoN(40nm)/Cu(40nm), with Ic "most probably" limited by edge defects; and on Q: "Due to gapless superconductivity quality factor of a superconducting circuit should be small in comparison with ordinary KID which means broadening of the resonance but it could be compensated by extremely large change of Lk". The review had quoted only the first half of the Q statement. This is corrected (see section 6); the E-08 verdict (Unsupported, Minor) stands, since the paper's "reasonably large" Q is not what the source says.
- C-002: "reached 70% in the NbN/Mo bilayer ... only 10%" confirmed. C-003: "as high as 31% ... (WSi) and 28% ... (NbN)" confirmed; "less than 10%" for earlier work confirmed. C-005: "Just below Ic, LK(I) reaches a maximum value of 1.266LK(I=0)" confirmed.
- Every quotation in `citations.json` was matched mechanically against the text of the source (pdftotext, whitespace and case normalised): C-002, C-004 and C-005 match exactly; C-001 and C-003 match after the two-column layout is removed (one space in "DN /DS", which was copied exactly as printed). All are within 40 words (34, 31, 20, 22, 10).

## 2. Numbers

All readings were repeated on the vector data embedded in the PDF figures (the figures are vector graphics: marker centres and curve points were read with the axis ticks as calibration), which is more exact than a 300 dpi crop. Calibrations were checked against numbers printed in the text (peak 107.7 pH at 1.7071 mA against "107 pH" and "1.707 mA"; peak of the 3 K curve in Fig. 2a 36.0 nH against 33.7 nH + 2.4 nH = 36.1 nH from Fig. 3a; q axis end 0.222 against "0.22").

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, synthesis 2 (the 50-fold ratio) | 53.5 (107/2) | 53.8 | peak 107.7 pH (Fig. 3a vectors) / 2.0 pH; Lk,sq(0) from Table I and Fig. 4: 1.1 pH / (0.50 to 0.57) = 1.9 to 2.2 pH, ratio 49 to 57 | yes |
| B-01 (the stated range "35 to 110") | 35 to 110 | not reproduced | Lk(0) = L(0) − Lg is a small difference. L(0) = 3.0 ± 0.3 nH, Lg = 2.4 ± 0.1 nH gives 0.2 to 1.0 nH, 0.64 to 3.2 pH, ratio 34 to 170; Lg ± 0.2 gives about 31 upward. The lower bound holds, the upper bound (110) is not an upper bound | no: corrected to "at least about 30; 49 to 57 by the two-technique route" |
| B-01 (Lg alone) | 48 to 67; 42 to 83 | 48 to 67; 42 to 83 | (3.0 − 2.4 ± 0.1) nH / 312.5 = 1.6 to 2.24 pH; ± 0.2: 1.28 to 2.56 pH | yes |
| B-01 (total L) | 12-fold | 12.0 | 36.0 nH / 3.0 nH (peak against the plotted baseline; the first plotted point at 1.0 mA is 3.1 nH, and a quadratic extrapolation to I → 0 gives 2.6 to 2.7 nH) | yes |
| B-01, 05 Topic 5 (Lk,sq(1 K) to Λ) | 0.875 µm | 0.875 µm | 1.1e-12 H / 1.2566e-6 H/m | yes |
| B-01 (dirty-limit estimate) | 8 pH/sq NbN, 1.5 pH/sq in parallel with Al | 7.9 pH/sq; 1.4 pH/sq | λ = (ħρ/(π μ0 Δ))^½ = 500 nm for ρ = 230 µΩ cm, Δ = 1.76 kB·10 K; Lk,sq = μ0 λ²/d = 7.9 pH. Al (ρ = 4.6 µΩ cm, d = 30 nm) with an effective Δ of 0.12 of the NbN value (TcN = 0.12 Tc0): 1.7 pH; in parallel 1.4 pH | yes (the review did not say how the 1.5 was obtained) |
| B-03 | 30 to 90 pH over 0.038 mA, 1.6 pH/µA | 0.040 mA, 1.5 pH/µA | 30 pH at 1.6427 mA, 90 pH at 1.6826 mA; red line slope 1.62 pH/µA | agrees within the stated ±0.003 mA reading; the values were refined |
| A-04, C-07, E-06 (peak FWHM) | 0.074 mA (4.3%) | 0.099 mA (5.8%) | half height 53.9 pH (or 54.9 pH above a 2 pH baseline) at 1.6588 and 1.7580 mA (1.6598 and 1.7572 mA); 0.0992 / 1.7071 | no: corrected everywhere. The review's half-height points (1.668 and 1.742 mA) are at 67 and 74 pH, not 53 pH |
| A-04 (ac excitation ratio) | 0.8 | 0.6 | 60 µA peak-to-peak (Iac = 30 µA taken as the amplitude, as in the review) / 99 µA | no: corrected; the conclusion (excitation of the order of the peak width, amplitude independence untested) stands |
| C-07 (width variation) | 6% against 4.3% FWHM | 6% against 5.8% | as above | no: corrected; the plausibility argument is stronger |
| E-06, synthesis (peak width in T) | ≈ 0.25 K | 0.23 K | half height 53 pH at 2.912 and 3.148 K (Fig. 3b) | approx.: corrected to 0.23 K |
| E-04 (twofold per 0.1 K, slope) | −0.49 pH/mK, factor 1.9 | −0.504 pH/mK, factor 1.85 | green line slope from its vector endpoints; data 104 pH at 3.04 K and 56 pH at 3.14 K | yes |
| B-03/E-05 (red line, rising edge) | dLk,sq/dI ≈ 1.6 pH/µA | 1.62 pH/µA | red line, Fig. 3a | yes |
| E-05 (lock-in arithmetic) | 17.6 nV per pH; 2 mK | 17.7 nV per pH; 2.3 mK | V = 2π f L Iac = 2π (3e5 Hz) (1 pH × 312.5 = 0.3125 nH) (30 µA) = 17.7 nV; 20 nV is 1.13 pH, which at 0.5 pH/mK is 2.3 mK | yes (the paper's rounded 1 pH and 2 mK) |
| E-05 (current instability equal to 1 pH) | 0.6 µA; dI*/dT ≈ −0.45 mA/K | 0.62 µA; −0.44 mA/K | 1 pH / 1.62 pH/µA; peak currents at 2.9 and 3.1 K are 1.759 and 1.671 mA | yes |
| C-08, synthesis 2 (qmax ξc) | 0.20 (5.4e-12 Wb) | 0.22 (5.8e-12 Wb) | trapezoid of Lk dI over the 3 K curve of Fig. 2a/3a, Lg = 2.4 nH, 2e/(ħℓ) = 6.08e18 Wb⁻¹ m⁻¹, ξc = 6.2 nm; 0.21 to 0.23 for Lg = 2.6 to 2.2 nH | agrees with the paper (0.22); the review's rough value was 9% low: corrected |
| C-04 (plateau position) | derived knee 0.055 to 0.06; model 0.08; "25% difference" | knee 0.06 (I = 95% of I*); the flat point is at 0.117 (data) and 0.12 to 0.13 (model) | Fig. 2b 3 K curve: I = 1.63 mA at q ξc = 0.06, 1.707 mA at 0.117 (q of the Lk peak). Fig. 1a, T* curve: I/Idep,S = 0.249 (0.06), 0.273 (0.08), 0.279 (0.10), 0.280 (0.12), 0.282 (0.15), 0.301 (0.20); minimum of dI/dq at 0.134 | partly: the readings agree, the comparison was not like for like; verdict changed (section 6) |
| C-01 (I/I* of the derived I(q) against the model) | not computed | 0.955, 1.00, 1.077 (data) against 0.889, 1.00, 1.075 (model) at qξc = 0.06, 0.12, 0.20 | data: 1.63, 1.707, 1.838 mA over I* = 1.707 mA; model: 0.249, 0.280, 0.301 over 0.28 | new: agreement within 7% |
| C-01, E-03 (model ratio I*/Idep) | 0.47 | 0.47 | 0.28 / 0.602 (maximum of the 0.415 curve at qξc ≈ 0.69) | yes |
| C-01, I-1 (T* offset) | "28% above the observed ≈ 3 K" | 28% below the model's T* (4.15 K); the model's T* is 38% above | (4.15 − 3.0) / 4.15 = 0.277; 4.15 / 3.0 = 1.38 (0.415 × Tc0 = 4.15 K; with the film's Tc of 9.5 K it would be 3.94 K) | no: the direction of the percentage was wrong in the review (the extraction had "40% above" for 4.2 K). Corrected to "the observed T* is 28% below the model's" |
| C-01, E-03 (qmax against model) | factor 3.2 to 3.6 | 3.2 to 3.6 | 0.7 / 0.22 and 0.8 / 0.22 | yes |
| E-03 (I*/Ic) | Smed 0.87 (0.83 to 0.92), Swide 0.96, Snarr 0.82 | Smed 0.88 (1.708 / 1.941 mA, the end of the 3 K curve); Swide 0.96 (3.52 / 3.65 mA); Snarr 0.82 to 0.84 | last plotted point as a lower bound for Ic (Smed 2.9, 3.1, 3.2 K: 0.90, 0.88, 0.87); Snarr from the extraction's reading of Fig. 6 (I* 0.72 to 0.74 mA), with the inset Ic ≈ 0.88 mA checked on a 200 dpi crop; not re-read on vector data | yes |
| D-03 (Swide ratio) | 33 to 44 | 32 to 44 | peak 102.7 nH at 3.52 mA (3.1 K) less Lg 2.2 nH = 100.5 nH; baseline 5.3 nH at 2.0 mA gives Lk(0) ≤ 3.1 nH, ratio ≥ 32; with Λ = 2.1 µm, Lk(0) = μ0 Λ ℓ/w = 2.26 nH, ratio 44 | yes |
| A-04 (excitation) | 20 to 100 mV through 2 kΩ is 10 to 50 µA | 10 to 50 µA | 0.020 / 2000 and 0.100 / 2000 | yes |
| 05 Topic 1 (shunt) | (X/R)² ≈ 0.5% | 0.46% | X = 2π (3e5)(36e-9) = 0.068 Ω; (0.068/1)² | yes |

## 3. Quotations

All 32 claim texts were matched against `paper_plain.txt` by `build_claims.py`: 24 exact, 6 matched when numbers and symbols are ignored, 2 not found. The 8 that need a hand check were compared with the paper text:

- A-03, B-05, C-01, C-08, D-03, E-09: verbatim except for symbols (I∗ with a star, Lk,sq, spacing), and in A-03 and C-08 the ellipsis stands for the omitted formula or parenthesis, correctly.
- C-04 and E-07: the paper text has plot labels from Fig. 3 inserted by the extraction in the middle of the sentence ("appears 3 (pH) 100 (a) T = 3K ... at T = 3K is close"; "reduce the length (b) I = 1.707mA 80 60 ... of a travelling wave"). Read in order the words are verbatim.
- The locations (page numbers) of the claims were checked against the text of each page of the PDF, for the 25 phrases tested; all agree (D-03 is on p. 6).
- The quotations from the paper inside Critical or Major findings (C-01, E-06 and their reasoning: "T ∼ 3 K, which is lower than the expected T∗ ∼ 4.2 K", "qmax ξc ≃ 0.22 is significantly smaller than ... 0.7 − 0.8", "which lies much below the depairing current of the SN bilayer", "We believe that our results open a new route", "promising candidates") are verbatim and correctly located (pp. 1, 2, 3, 4).
- No quotation was found that is not verbatim. The quotations from the cited sources in the review (Q statement, "will be smeared", "most probably due to edge defects") match the text of [C-001], except that the Q statement was quoted only in part (section 6).

## 4. Consistency

Before the corrections: no claim differed between its scrutiny block, the synthesis table and `claims.json` (the table was built from the same blocks). After the corrections the three were made consistent again by editing the blocks and the table together and rebuilding `claims.json` with the script. Two inconsistencies inside the review were found and corrected: (1) the T* offset was given as "28% above" in the review and "40% above" in the extraction; (2) C-05's block said that the claim "holds in the sense given" but the verdict was Partially Supported (changed, section 6).

Final counts: 14 Supported, 14 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate; 0 Critical, 2 Major, 16 Minor, 0 Cosmetic, 14 none; 4 headline claims (B-01, C-01, E-02, E-06).

## 5. Defence pass

Re-rated on the rubric's tests alone, with the headline rule (a headline claim that does not stand is Critical; if a narrower form stands, Major) and the rule that a limitation the paper itself states is at most Minor unless its conclusions ignore it.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| I-1, C-01 (mechanism stated as established; headline, abstract) | (1) The derived I(q) at 3 K reproduces the model's plateau in position and shape (flat point qξc = 0.12, I/I* within 7%), with a q scale that is not fitted, so it is a quantitative check and not a replot. (2) T* ≈ 3 K against 4.2 K is stated openly, and the cited theory says a finite barrier lowers T*, which the zero-barrier model ignores; it is an input, not a failure. (3) "Well below the depairing current" is defined in the text as the model's property ("lies much below the depairing current of the SN bilayer (the latter corresponds to the maximal current on the I(q) curve)"), and the shortfall in qmax is stated and explained. (4) A single-layer NbN strip is not needed: the Introduction (p. 1) gives a few to tens of percent for single-layer materials, and the 50-fold effect is far outside that. (5) The Conclusion states the departures and attributes them to edge quality. | Partly. The review had dismissed (1) as "the same data replotted" and had no recomputation: that was wrong in emphasis and is now answered with the recomputation. (2), (3) and (5) are stated limitations (p. 2, p. 3, Conclusion) and are at most Minor on their own; (4) is a note by the rubric's rule on optional controls. Not answered by the paper: the vortex-entry alternative near Ic (the peak is 12% below Ic; the paper itself has vortex entry at q < qc; no Zre(I), sweep hysteresis or amplitude test at the peak) and the missing sensitivity of the model to NN/NS, TcN and the barrier. | answered with evidence (point (1) added to the block; the finding rewritten to the remaining parts); verdict Partially Supported, severity Major and confidence Medium kept | The remaining basis for Major is not a stated limitation: the abstract gives the cause as established while the paper shows no test of the alternative and no sensitivity of the unmeasured inputs; "well below the depairing current" appears in the abstract without the model qualifier given in the text (p. 2). Narrowed form that stands: the peak is consistent with, and quantitatively close in q to, the proximity plateau of the cited model. |
| I-1, C-03 ("we confirm this theoretical prediction experimentally"; was headline, Major) | The discrepancies (T*, qmax, no two-valued branch) are stated in the sentences that follow and in the Conclusion; "confirm" refers to the qualitative plateau-driven peak; the abstract does not use the word. | Partly (the review listed the discrepancies but treated them as grounds for Major, and as the paper's headline) | severity lowered from Major to Minor; headline flag changed from yes to no; verdict (Partially Supported) and confidence (Medium) kept | p. 2: "served at T ∼ 3 K, which is lower than the expected T∗ ∼ 4.2 K from our calculations ... the predicted two-valued behavior ... is not observed"; p. 3: "qmax ξc ≃ 0.22 is significantly smaller than the theoretical value ... 0.7 − 0.8"; Conclusion (p. 4): "We attribute the absence of predicted two-valued behavior ... to the low quality of the strip edges". The sentence is not in the title, abstract or Conclusion, and the registry's rule is that headline claims are those the title and abstract depend on (the mechanism claim, C-01, carries that role). The remaining point (no parameter sensitivity) is a caveat, the conclusion stands as written once "confirm" is read as qualitative. |
| I-2, E-06 (applications; headline, abstract and Conclusion) | The sentence says "We believe", the Conclusion says "promising candidates"; the paper shows a 50-fold tunable inductance and a thermometric slope of 0.5 pH/mK, which are the ingredients; it states the conditions for single-photon detection (Tc0 ≲ 0.5 K, p. 4) and calls Q only "plausible". | Partly: the review notes "We believe" in the block. The synthesis did not say it; it now does. | none to verdict or severity; the finding text was corrected (peak widths 0.23 K and 0.10 mA; the Q statement of [C-001] given in full) | The hedges (Abstract; Conclusion, p. 4) show that the statement is a prospect, but they do not give a device-level quantity for any of the four device classes: no noise, loss or Q at the operating frequency, an operating window of 0.23 K and 0.10 mA, a noise estimate that counts the lock-in only (E-05), and the cited theory ([C-001]) expects a small Q compared with ordinary resonators, "could be compensated". A hedged but untested statement that names four device classes in the abstract must be narrowed to "promising ingredient" (or be given a device-level measurement); by the rubric's tests that is Major for a headline claim, and a vague prospect cannot be Supported. Kept. |

Net effect of the defence pass: one severity lowered (C-03), one headline flag removed (C-03), no verdict lowered for Major findings, one finding rewritten (I-1).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Peak FWHM at 3 K read as 74 µA (4.3% of I*); the vector data give 99 µA (5.8%); the ratio to the 60 µA excitation is 0.6, not 0.8; the review's half-height points were not at half height | Replaced everywhere | 00_extraction.md (Q-3), 03_scrutiny/group_A.md, group_C.md, group_E.md, 05_methods.md, 06_synthesis.md | A-04, C-07, E-06 | no |
| 2 | Peak width in temperature given as 0.25 K | 0.23 K | group_E.md, 06_synthesis.md | E-06 | no |
| 3 | T* offset written as "the model's T* is 28% above the data" (the model's is 38% above; the data are 28% below) | "the observed T* is 28% below the model's" | group_C.md (C-01), 05_methods.md, 06_synthesis.md | C-01, C-03 | no |
| 4 | The stated range of the 50-fold ratio ("about 35 to 110") is not reproduced; the upper end is not a bound | "at least about 30; 49 to 57 by the two-technique route"; added the finding that Lk(0) is an extrapolation (the 3 K curve starts at 1.0 mA) | group_B.md (B-01), 05_methods.md, 06_synthesis.md | B-01 | no |
| 5 | B-03 reading 1.645 and 0.038 mA | 1.643 and 0.040 mA | 00_extraction.md, group_B.md, 06_synthesis.md | B-03 | no |
| 6 | qmax ξc recomputed as 0.20 (rough) | 0.22 (0.21 to 0.23) | group_C.md (C-08), 05_methods.md, 06_synthesis.md | C-08 | no |
| 7 | The statement of [C-001] on the quality factor was quoted only in part, omitting that the broadening "could be compensated by extremely large change of Lk" | Quoted in full; the E-06 and E-08 reasoning adjusted | group_E.md (E-06, E-08), 04_references/ref_20.md, 06_synthesis.md (I-2, section 6), citations.json (C-001 note) | E-06, E-08 | no (E-08 stays Unsupported, Minor) |
| 8 | I-1 argued that the derived I(q) is "not a second observation" and so gave no evidence for the plateau; the recomputation shows a non-trivial agreement of q position and shape | Block C-01 and issue I-1 rewritten (remaining grounds: model inputs, no vortex test, depairing point not reached) | group_C.md (C-01), 06_synthesis.md (Summary, I-1, section 2) | C-01 | no (stays Partially Supported, Major) |
| 9 | C-03 was rated Major and headline although the paper states its discrepancies beside the claim and the sentence is not in the abstract | Severity Minor, headline no (section 5) | group_C.md, 02_claims_registry.md, 06_synthesis.md (I-1 heading, section 4, section 9, Appendix A), claims.json | C-03 | severity yes (Major to Minor); verdict no |
| 10 | C-04 compared the onset of the plateau in the data with a model value read at another point and called 25% "close only on a coarse scale"; like for like the flat points are 0.117 and 0.12 to 0.13 | Block rewritten; verdict Supported, severity none | group_C.md, 06_synthesis.md, claims.json | C-04 | yes (Partially Supported to Supported) |
| 11 | C-05 block said the claim "holds in the sense given" but the verdict was Partially Supported because there is no overlay; a hedged qualitative claim does not need one | Verdict Supported, severity none | group_C.md, 06_synthesis.md, claims.json | C-05 | yes (Partially Supported to Supported) |
| 12 | Phase 1 and the synthesis mention records of the paper's [1], [3], [6], [31] with no entry in `citations.json`; C-006 and C-007 had no identifier | C-008 to C-011 added (metadata, unverified); DOIs added for C-006 and C-007 after Crossref lookups; the Crossref record of [21] lifted its access from none to metadata | citations.json, 06_synthesis.md (Appendix B, C) | none | no |
| 13 | C-001 quotation had "DN/DS" where the source has "DN /DS" | Spacing as printed | citations.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (there was none beyond the partial quotation in item 7, now complete), no remaining "74 µA", "4.3%", "0.25 K", "28% above/higher", "35 to 110" or "0.038 mA" outside this log and the places that name the earlier value as corrected.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:

- C-006, Claassen et al. 1999 (the paper's [19]): record confirmed by Crossref, paper not opened. Rests: the checklist benchmark for P-24 and the remark in E-01 that an earlier NbN/Al change was of the order of 2:1; no verdict rests on it.
- C-007, Ustavshikov et al. 2020 (the paper's [21]): record confirmed, paper not opened. Rests: the statement in B-07 that the Ic upturn was predicted in [21]; B-07 is Minor, Low confidence, and says so.
- C-008 to C-011: records only; no statement rests on their content.
- The paper's other references ([1] to [11], [13], [15] to [17], [22] to [32]) were not opened; E-02 rests on three opened sources (C-002, C-003, C-005) and says that the others were not read. The journal versions of [12], [14], [18], [20] were not opened (the arXiv preprints were).
- The Usadel calculation of the paper was not repeated; the model curves were read from its figures.
