# Verification log

Done in a fresh context: yes. Phase 7 ran as a sub-agent of the session that wrote the review: it had the phase files and the paper, not the reasoning behind them (verification context: separate).
Web access: yes (Crossref and OpenAlex records, arXiv abstract page, cached Sci. Rep. full texts for Refs. 6 and 14; publisher pages for the other references returned HTTP 403, so those were read at abstract level only).

Mechanical steps run: `verify_citations.py` on `citations.json` (10 matches, 0 mismatches), `build_claims.py --paper --write` (0 problems; 19 warnings, all checked below), `validate_review.py` at the end.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Douvris et al., Sci. Total Environ. 905, 167242 (2023) (paper's Ref. 47), added in Phase 7 | metadata | could not open (record only, no abstract) | n/a | stays unverified; the one remark resting on it (A-03, "a general ICP-OES review, no data on these crystals") is marked unverified in group A and Appendix B |

Valid: C-001 to C-009 (9 sources). C-001 and C-002 (full text, re-read from the cached Sci. Rep. texts) support the quoted statements: "the MREI model represents a limit PM case for well-matched (L,k,Rc) disordered semiconductor alloys", Al1-xGaxAs with ΔL/L ~0.8%, Δk/k ~6%, ΔRc/Rc ~1.6%; "The PM seems to apply universally among zb-SCA"; "The O-duo is best resolved for the short bond that involves the small-Rc substituent". C-003 to C-008 and C-009 were re-opened as OpenAlex abstracts; each recorded quotation is in the abstract and supports only the narrow statement the review attaches to it (C-003 and C-006: intermediate between one- and two-mode; C-004: three-mode fine structure up to second neighbours; C-005: distances almost unchanged; C-007: refractive index below the gap only, not the lattice mismatch; C-008: doublet survives nearly unchanged to the zone edge, not shown to grow; C-009: Vegard's law holds for substitutional N). Check (c): no source marked confirmed is used for more than its abstract says. The erratum on Ref. 29 (doi:10.1063/5.0150353) was read via OpenAlex: affiliation completed and the x value at the bottom of Fig. 2(a) corrected from 1 to 0; it does not bear on the τ comparison. New context found: Ref. 14 gives ΔL/L ~4.0% for Zn1-xMgxS (added to B-01).

Refs. 36, 41 and 50 are cited only inside the paper's own methods; the review relies on what the paper says about them, not on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, I-5 | Δa/a ≈ 4.1 ± 0.3% from Fig. S1b | 4.1% (end members); 2.8% to x = 0.67 | line 6.107 → 6.361 Å (300-dpi crop): 0.254/6.107; at x = 0.67 a ≈ 6.277: 0.170/6.107 | yes; added that 2.75% matches the explored range, so the "three disagreeing values" framing was softened |
| B-01 | 0.8% from the bond lengths (Fig. 2b) | 2.619 vs 2.641 Å = 0.8% | peaks read at 600 dpi (review: 2.639) | agrees (0.002 Å), but it is a relaxed impurity bond, not a parent mismatch: it is no longer presented as a rival value (corrected) |
| B-01 | 3 to 5 times in length, 7 times in Rc | 3.4 to 5.1; 7.5 | 2.75/0.8, 4.1/0.8; 12/1.6 | yes |
| D-02, I-1 (c) | model LO^-, LO^int ≈ 168, ≈ 173 cm-1 at x = 0.67 (Fig. 1) | ≈ 169, ≈ 176 cm-1 | 600-dpi crop, axis 160 cm-1 at y = 640 px, 28.4 px/cm-1; LO^int bump at y = 195, LO^- at y = 382 | no: corrected. They lie ≈ 1.5 cm-1 above the main component and inside the 173-178 cm-1 shoulder span read in Fig. 2c (arrows at ≈ 173.5 and ≈ 178), so the LO-leakage alternative still stands |
| D-04 | f ratios 68, 6.3, 2.8, 1.2 : 1 at x = 0.12, 0.37, 0.51, 0.67; 0.66:1 and 0.32:1 for the alternative class | 68.4, 6.30, 2.84, 1.23; 0.658, 0.316 | f_homo = (1-x)³+2x(1-x)², f_hetero = x²(1-x); alternative hetero = 2x(1-x)²+x²(1-x) | yes |
| F-06 | hetero share 14% at x = 0.37 | 13.7% | 0.0862/0.6300 | yes |
| E-01, I-2 | peaks 20.3, 22.1, 23.9 meV; spacing 1.8 meV (14.5 cm-1); FWHM 2.7 meV | 20.1, 22.1, 24.0 meV; 2.0 meV (≈ 16 cm-1); FWHM ≈ 2 meV | 600-dpi crop, axis 16 meV at 395 px, 120.8 px/meV; top axis gives 162.5 and 178.3 cm-1 | no: corrected in E-01, E-03, I-2, 05_methods, 00_extraction. Spacing/resolution is 1.2, not 1; conclusion unchanged (about the resolution) |
| E-01 | resolution ≈ 1.7 meV at 20 meV | 1.67 | 1 + 20/30 (linear; the paper says slight negative bowing) | yes, approximate |
| E-01 | RS trace offset 3 to 4 cm-1 between Figs. 2e and 2c | 20.2 meV = 162.9 cm-1 vs 167; 23.0 → 185.5 vs 190 | 8.066 cm-1/meV | yes (≈ 4) |
| G-02, F-02 | two-oscillator LO at x = 0.37: 181/211.6; x = 0.67: 172.2/212.1, against ≈ 183.5/213 and ≈ 174/213 (Fig. 1) | 180.8/211.7; 172.2/212.1 | zeros of ε(ω) = ε∞ + Σ f_p S_p ω_T²/(ω_T² - ω²), S = ε∞(ω_L²-ω_T²)/ω_T², parameters p. 11-12, ω_T from Fig. 1 | yes, differences 0.4 to 2.7 cm-1 |
| F-02 | Mn-Te mTO ≈ 193 at x = 0.37 | ≈ 194 | Fig. 1 filled circle at 194.2 | corrected to ≈ 194 |
| F-04 | cone-averaging shift 3 to 5 cm-1, "y ≈ 3.8 at the PP^- frequency", slope 10 to 15 cm-1 per y, ±2 cm-1 for ±0.2 in n_g | not reproduced | y at 138 cm-1 is n_g·138/177.5 ≈ 3.0; two-oscillator toy model (ε∞ 7.2, ω_T 170.3/194.2, n = 3.0, ω_i = 15 800 cm-1): PP^- = 127, 143, 148 cm-1 for n_g = 3.5, 3.8, 4.0 at θ = 0; +1.4, +6.9, +15 cm-1 at θ = 0.1°, 0.25°, 0.5° (n_g 3.8) | the stated intermediate values were wrong; the conclusion (input and angular-spread effects of the size of the 4.5 cm-1 disagreement) is, if anything, stronger. Paragraph rewritten, flagged as a sensitivity estimate (Minor claim unchanged) |
| F-07 | red PP^- 4.5 cm-1 low at x = 0.37; "same pattern" at x = 0.67 | 133.9 vs 138.6; 127.8 vs 137.6 | Fig. 4b and S3b, axis 100 cm-1 at 125 px (5.1 px/cm-1) and 566 px (3.38 px/cm-1) | yes; offset at x = 0.67 is ≈ 10 cm-1 (added) |

## 3. Quotations

All 35 claim texts were compared with `paper.txt`, by `build_claims.py` (16 exact, 6 words-only, 13 not found) and by a second script that strips symbols, sub/superscripts and reference markers. The second script matches 26 of 35 whole; the 9 that still differ are A-03, B-01, B-02, B-03, D-04 and D-05 (a reference-number superscript such as the "15" after "cf. infra)" or "9,29" after "second-neighbors" sits inside the sentence) and C-02, F-06 and G-02 (label sub/superscripts split across lines). I read each of them against the text: no word differs from the paper. All Major claim texts (B-01, D-02, D-04, F-01, F-02, F-06, F-07, H-01, H-03) and the lowered E-01, E-03, F-05, H-02 are verbatim and correctly located. Quotations inside the blocks and synthesis were matched by script: all those from the paper were found except wording that was paraphrased inside quotation marks, corrected here: "visible by RS thanks to ~0.3 cm-1 resolution" (synthesis; C-02 summary; claims.json) now reads the gap being "a priori visible by RS (~0.3 cm-1)"; checklist "hardly disperses" now "hardly disperse". Not matched and not checked beyond this: none among Major findings.

## 4. Consistency

claims.json was rebuilt from the registry and blocks after the changes (0 problems). Verdict, severity and confidence agree between blocks, synthesis Appendix A and claims.json for all 35 claims after the corrections below. The synthesis headline table (section 9) was updated (H-02 removed). The script's headline rule is satisfied (5 headline claims, all Major).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 (Major) | "Minimum" is relative to the alloys the percolation model was tested on; 2.75% is the mismatch over the explored range (Fig. S1b gives 2.8% to x = 0.67) and the abstract says "nearly lattice-matched". | partly (Alternatives named it); now answered with evidence | answered with evidence: the range point is added, the 0.8% value withdrawn as a rival, and the premise is tested against Ref. 14 (Al1-xGaxAs 0.8%; Zn1-xMgxS 4.0%, as large as the 4.1% end-member value). Major stays: the narrower "comparatively well matched" stands and the abstract's "(even small) distortions" is narrowed | p. 3: "the lattice mismatch hits minimum (Δa/a~2.75% ...)" cannot be checked as minimum against the paper's own taxonomy (Ref. 14) |
| D-02 (Major) | LO is forbidden in the (110) pure-TO geometry; the Greek-cross law was verified at x = 0.12 and 0.37, and p. 4 itself says the analysis is "not so positive at maximum alloying", so no overstatement. | yes (block: only the main peak analysed, upper component and x = 0.67 not shown, LO leakage visible) | none; LO numbers corrected | none lowers it: the claim says "at any x" and the caveat covers only x = 0.51; the TO character of the upper component is not shown (SI p. 24, Fig. S2h labelled x = 0.37) |
| D-04 (Major) | The classes come from the group's validated scheme (Ref. 29), the text says "assuming a random Zn/Mn substitution", and the ~2:1, ~1:1 ratios are read from Fig. 2c. | yes | none; wording "fixed to match" removed (not demonstrable) | none: shoulder at x = 0.67 is visibly weaker than the main peak in Fig. 2c, so ~1:1 is a formula value; the one-Mn cell implies a different split (recomputed 0.66:1 at x = 0.37) |
| E-01 (was Major) | The next sentence says the INS data "should be regarded as indicative only" (p. 5) and the Conclusion says the duo "can hardly be resolved ... experimentally, whether probing ... maximum q by INS" (p. 8). | yes (the block cited "indicative only") but not applied to the severity | severity lowered to Minor | p. 5 ("indicative only", lower crystal quality); p. 8 conclusion: no conclusion rests on INS resolving the duo, so all stand with INS as a hint |
| E-03 (was Major) | Same limitation stated by the paper (p. 5); contamination only matters if INS carries a conclusion, and it does not. | partly | severity lowered to Minor | p. 5 and p. 8 as above |
| F-01 (Major) | Three features disperse and change intensity with θ; PP^int- lies outside the mTO band at θ_min (p. 6, anomaly 3), so it cannot be the reflected mTO signal. | yes (block: within about 3 cm-1 of the mTO peak whose width is about 12 cm-1; no component analysis; two compositions only) | none | none lowers it: the paper itself says reflected mTO is "visible on top of the PP modes" (p. 12) |
| F-02 (Major, headline) | The three PPs are counted against the percolation count of four branches; the model's 3-mode PP^- fails and the observed PP^int- is reproduced. | yes (two oscillators give three branches by p. 11; no MREI fit; extra branch at the mTO position) | none; Mn-Te mTO ≈ 194 corrected | p. 11 ("multiple intermediary PP^int branches") |
| F-05 (was Major) | It is offered as an illustration: "To our view", "presupposes some fine structuring", "arbitrarily ... sufficient to fix ideas". | no | severity lowered to Minor (verdict stays Unsupported) | p. 6: the paper states the structure is an assumption; no headline claim rests on PP^int+ sharpness |
| F-06 (Major, headline per registry) | The data choose between the coupled and the decoupled model: observed PP^- at ≈ 138 cm-1 matches the decoupled one, and the text calls this "a positive surprise" and "To our view". | yes (one-parameter adjustment; E_L treated as strong) | wording "an input, not a result" corrected to "imposed model variant ... with no uncertainty budget" | none lowers it: the 4.5 cm-1 margin is of the size of the n_g and angular-spread effects (Section 2); the abstract does not mention decoupling, but it supports F-02, so the headline flag is left to the registry |
| F-07 (Major) | The truncated curves are the full model minus one oscillator, not tuned; the data are nearer them at both compositions. | partly (the review called the test circular) | verdict lowered Unsupported → Partially Supported (circularity claim removed); Major stays because the margin is unbudgeted | Fig. 4b, S3b (offsets ≈ 4.5 and ≈ 10 cm-1) |
| H-01 (Major, headline) | Four independent lines (ab initio, RS, INS, forward RS) point the same way and the abstract says "found ... as explained". | yes (each line weak, none discriminates from a single broadened mode) | none | none: p. 4 "positive signs ... can hardly emerge", p. 8 "can hardly be resolved" show the abstract's "found" overstates |
| H-02 (was Major, headline) | The next clause of the same sentence says the duo can hardly be resolved. | no | headline flag removed (the abstract's version is H-01), severity Minor | p. 4 and p. 8: caveat in the sentence itself; abstract is H-01 |
| H-03 (Major, headline) | The test asked whether any duo appears at minimal distortion; evidence is positive in four techniques. | yes | none | none: no competing fit; abstract "(even small)" is narrowed by B-01 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Model LO^-/LO^int at x = 0.67 read as ≈ 168/≈ 173; at 600 dpi ≈ 169/≈ 176 | numbers and the "within 1 to 3 cm-1" wording replaced | D block, 00_extraction, synthesis I-1 | D-02, H-01 context | no |
| 2 | INS peak positions and spacing (20.3/22.1/23.9; 1.8 meV, 14.5 cm-1; FWHM 2.7 meV) | 20.1/22.1/24.0; 2.0 meV (≈ 16 cm-1); FWHM ≈ 2 meV | E block, 00_extraction, 05_methods, synthesis I-2 | E-01, E-03 | no |
| 3 | 0.8% ab initio bond contrast presented as a rival mismatch value; 2.75% possibly the explored-range value | reframed as a different quantity; range value and Zn1-xMgxS 4.0% (Ref. 14) added | B, C blocks, 00_extraction, 05_methods, synthesis I-5 and minor points | B-01, C-01 | no |
| 4 | F-04 estimate used y ≈ 3.8 at the PP^- frequency and a wrong slope | rewritten with a computed toy-model sensitivity; summary lines of F-04, I-4 changed | F block, synthesis | F-04, F-06 | no |
| 5 | F-07 called circular | reframed; margin without uncertainty budget (≈ 4.5 and ≈ 10 cm-1) | F block, synthesis | F-07 | yes: Unsupported → Partially Supported |
| 6 | Severity too high by the rubric's test (limitation stated by the paper) | E-01, E-03, F-05, H-02 lowered Major → Minor; H-02 headline flag removed | E, F, H blocks, registry, synthesis (I-1 to I-4 headers, Appendix A, section 9) | E-01, E-03, F-05, H-02 | severity only |
| 7 | Paraphrase inside quotation marks ("visible by RS thanks to ~0.3 cm-1 resolution"); "hardly disperses" | verbatim fragments | C block, synthesis, checklist | C-02 | no |
| 8 | Erratum on Ref. 29 said "content not accessible" | content read (affiliation; Fig. 2(a) x label), irrelevant to τ | G block, ref_29, checklist, synthesis | G-03 | no |
| 9 | F-02: Mn-Te mTO ≈ 193 | ≈ 194 | F block | F-02 | no |
| 10 | Refs. 47/48 not in citations table | added C-009 (abstract, confirmed), C-010 (metadata, unverified) | citations.json, group A, synthesis Appendix B | A-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (Douvris et al., ICP-OES review; only the remark in A-03 that it supports no statement about these crystals). Sources C-003 to C-008 are confirmed at abstract level only; their full texts (and the lineshape at x = 0.19 in C-003, the τ values in C-004, the angle statement in C-005, the 2.75% source in C-007) were not reached, which the claim blocks state. Not checked at all: the Ref. 31 SIESTA settings, the Fig. 2d scatter by eye, and the reading of the Fig. 3 slope.
