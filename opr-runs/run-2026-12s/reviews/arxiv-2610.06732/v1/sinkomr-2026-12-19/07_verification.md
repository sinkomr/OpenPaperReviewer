# Verification log

Done in a fresh context: yes. The checker (Claude Sonnet 5.5, claude-sonnet-5-5) had the phase files, the paper, the supplement and the two downloaded sources, and no knowledge of the reasoning that produced the review.
Web access: yes (DOI and arXiv lookups only; publisher hosts that refuse the session were not probed).

## 1. Sources

Mechanical checks: `verify_citations.py` on `citations.json` (34 entries after the additions below) returns 33 matches and one entry without an identifier ([34], a book). The 22 entries C-013 to C-034 were added in Phase 7: they are the paper's own references that phase 1 names with a role (the record check of phase 1 covered them, but they had no row in the table). They are record-level only.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Wolff et al., JMMM 223, 1 (2001) [22] | metadata | could not open | none | stays `unverified`; A-06 stays Cannot Evaluate; A-04 rests on the paper's XRD and the title of [23] |
| C-004 | Niemann, Jeitschko, JSSC 116, 131 (1995) [23] | metadata | could not open | none | stays `unverified` (A-04, A-06) |
| C-005 | Karakchieva et al., Materials 15, 8584 (2022) [26] | metadata | could not open | none | stays `unverified` (A-04); the downloaded `wolff.html` of the first run is a ScienceDirect page shell with no article text |
| C-006 to C-012 | Osborn; Aharoni; Mydosh (2015 review); Bouvier et al.; Roychowdhury et al.; Khan et al.; Tamura et al. | metadata | could not open | none | stay `unverified`; none carries a Critical or Major finding or a Contradicted verdict (A-07 is Cannot Evaluate; B-07, B-08, B-09 are Minor or Supported on the paper's own plots) |
| C-013 to C-033 | other references of the paper named in phase 1 ([3], [4], [8], [10]–[12], [18]–[20], [24], [25], [31], [32], [35]–[39], [41]–[43]) | metadata | could not open | none | added; record matches (first author, year, title) for all 21; [42] carries a correction notice (content not read); `unverified` |
| C-034 | Mydosh, Spin Glasses: An Experimental Introduction (book) [34] | none | could not open | none | added; not looked up; named in D-03 only as the source of the critical-slowing-down law, and the D-03 check is internal |

Valid: C-001, C-002 (2 sources, both opened in full text).

Checks on the two opened sources, against the downloaded text files:

- C-001 (Onoda et al.): the recorded quotation "In moderately dirty cases, the total conductivity nearly merges into the intrinsic value." is verbatim in `onoda.txt`. The statements the review attaches to it are present: skew scattering "rapidly decays" with ħ/τ; the side jump is of order (e²/h)(εSO/EF); εSO/EF ∼ 10⁻³–10⁻² and intrinsic dominance "within the usual clean metal"; the intrinsic magnitude "consistent with … σxy ≅ 10²–10³ Ω⁻¹cm⁻¹" in Fe and Ni alloys, SrRuO3 and foils; and e²/(h a) ∼ 10³ S cm⁻¹ for a ≈ 4 Å. "Supports in part" is the right verdict: the source is a model of dilute impurities and says nothing about a fit over a 10% range of ρxx.
- C-002 (Nagaosa et al.): the quotation recorded in `citations.json` was not verbatim (it had "the anomalous Hall conductivity" and "sigma_xx" in place of the source's "σAHxy" and "σxx"); it is corrected to the source's words. The three regimes (σxx > 10⁶: skew scattering; 10⁴–10⁶: intrinsic, "roughly independent of σxx"; < 10⁴: bad metal), the sentence "there is no firm understanding of the limits of this simplifying assumption" and the Zeng et al. analysis (ρAH/(M(T)ρxx) against ρxx, T as parameter, T < 0.8 TC) are all in `nag.txt`. "Supports in part" holds.
- One attribution in the review is slightly loose and was left as it is: "10²–10³ S cm⁻¹ quoted for the intrinsic regime" is Onoda's experimental range, and for a = 4 Å; for a = 11 Å, e²/(h a) is 352 S cm⁻¹, which the review also uses.

## 2. Numbers

Hall scaling values are from Fig. 8h, i (page 9, re-read at 500 dpi by locating the markers) and Fig. 8g. Axis calibration of Fig. 8i: 113.5 px per 1000 S cm⁻¹, 30.65 px per K; of Fig. 8h: 205.5 px per µΩ cm.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-04, I-1: fit A | −0.083 | −0.0830 | my least-squares line through the read points of Fig. 8h: (34.40, −0.01300), (34.43, −0.01298), (34.46, −0.01290), (34.54, −0.01277), (34.85, −0.01246), (35.62, −0.01077), (36.19, −0.00951), (38.04, −0.00563) gives A = −0.0830 | yes |
| F-04: fit B | 2036 S cm⁻¹ | 2032 S cm⁻¹ | same fit, slope 0.002032 per µΩ cm = 2032 S cm⁻¹ | yes |
| F-04: ρxx range | 34.4–38.0 µΩ cm | 34.4–38.04 | marker positions of Fig. 8h | yes |
| F-04: points | "seven points, three of them at 34.4–34.5" | eight temperatures (2–25 K), seven distinguishable markers, four temperatures at 34.4–34.5 | ρxx = \|A\|/σskew from Fig. 8i: 0.083/2414 = 34.4 (2, 3 K); 0.083/2405 = 34.5 (5, 7 K); 0.083/2383 = 34.8 (10 K); 0.083/2330 = 35.6 (15 K); 0.083/2295 = 36.2 (20 K); 0.083/2182 = 38.0 (25 K) | corrected in F-04, I-1 |
| F-04: extrapolation width | 9.5 widths | 9.45 | 34.4 / (38.04 − 34.4) = 9.45 (19 widths if the 25 K point is dropped: 34.4 / 1.8) | yes |
| F-04: cancellation | Bρxx = +0.070, sum −0.013 | +0.0700, −0.0130 | 2036.32 × 10⁻⁶ × 34.4 = 0.0700; −0.083 + 0.0700 = −0.0130 | yes |
| F-04: geometry | 20% error in ρxx gives −30% in B | −31% | ρyx fixed: y = ρyx/ρxx scales as 1/s, x as s, so B′ = B/s²: 2036/1.44 = 1414 | yes |
| F-04, I-1: AHC against ρxx | "495 to 225 S cm⁻¹ between 2 and 20 K while ρxx rises 10%"; exponent ≈ −8 | pairing wrong; exponent −15 (−9 on the fit's own points) | 20 K has ρxx = 36.2, not 38.0 (+5.2%): ln(225/495) / ln(36.2/34.4) = −0.788 / 0.0510 = −15.5. The +10% (38.0) is 25 K, where Fig. 8g gives ≈ 65: ln(65/495) / ln(38.04/34.4) = −2.03 / 0.1006 = −20. On the fit's own totals (σ = −y/ρxx: 378 at 34.4, 148 at 38.04): ln(148/378) / 0.1006 = −9.3 | corrected: the conclusion is stronger, not weaker |
| F-04: fit range and TN | "2–20 K range crosses TN" | 2–25 K; the 20 and 25 K points lie above TN = 19 K | from the mapping above | corrected |
| F-04: division by M(T) | not quantified | B changes by ≈ −10% | M(4 T) from Fig. 4c: ≈ 0.97 (18 K), ≈ 0.87 (25 K) of the 2 K value; refit of y/M(T): B = 1828 against 2032 | added |
| F-05: skew term | 2413 S cm⁻¹ | 2413 | 0.083 / 34.4 × 10⁶ = 2413 | yes |
| F-05: net | 377 (not 500) | 377 | 2413 − 2036 = 377; Fig. 8i total 380 | yes |
| F-05: Hall angle | 8% at σxx = 2.9 × 10⁴ S cm⁻¹ | 8.3% at 2.91 × 10⁴ | σxx = 1/34.4 µΩ cm = 29 070 S cm⁻¹; 2413 / 29 070 = 0.083 (= \|A\|) | yes |
| F-06: e²/(h a) and side jump | 352 S cm⁻¹; 3.5 S cm⁻¹ | 352.2; 3.52 | e²/h = 3.8740 × 10⁻⁵ S; / 11 × 10⁻⁸ cm = 352.2; × 10⁻² = 3.52 | yes |
| F-07: B in units | ≈ 5.8 e²/(h a); 9 e²/(h c) | 5.78; 9.3 | 2036 / 352.2; e²/(h c) = 3.8740 × 10⁻⁵ / 17.7 × 10⁻⁸ = 218.9, 2036 / 218.9 | yes |
| D-03: Tf values (Fig. 6g) | 17.51, 17.57, 17.64, 17.72, 17.76 K | 17.511, 17.569, 17.640, 17.720, 17.760 | 500-dpi pixel positions of the markers; axis ticks 17.6 K and 17.7 K 228 px apart; τ = 1.01, 0.33, 0.15, 0.076, 0.033 against 1/f = 1, 0.33, 0.14, 0.077, 0.034 | yes (± 0.005 K) |
| D-03: fit table | see block | reproduced | log10 f against log10(Tf/Tg − 1) for each Tg, my code. Tg = 17.0: zν 7.88, τ0 9.2 × 10⁻¹³, SSR 0.0201; 17.2: 5.33, 4.9 × 10⁻¹⁰, 0.0189; 17.26: 4.55, 4.2 × 10⁻⁹, 0.0189; 17.35: 3.36, 1.5 × 10⁻⁷, 0.0204; the least-squares Tg is 17.24 (SSR 0.0188). The intercept check on the paper's own numbers: 4.497 × 1.85 = 8.32, 10⁻⁸·³² = 4.8 × 10⁻⁹. Shifting the Tf values by ± 0.01 K in a tilt moves the best Tg to 17.11–17.35 | yes; SSR varies by ≤ 8% over 17.0–17.35 |
| F-01: leakage fraction (Fig. 8a) | even part 17% of ρxx | 17.4% | ρyx(+9 T) = −8.60, ρyx(−9 T) = −3.70 (pixel read); even part −6.15, odd part −2.45; ρxx(+9 T) = 35.3 (Fig. 7e): 6.15 / 35.3 = 0.174 (0.172 against the mean 35.75); odd part of ρxx (35.3 − 36.2)/2 = −0.45, 0.45 / 2.45 = 0.18 | yes |
| F-02: AHC from σyx | 514 against 495 | 514 | 850 − 2 × 168 | yes |
| F-02: ordinary Hall slope | ρyx slope ≈ −0.19 µΩ cm T⁻¹ | −0.22 | odd part of ρyx: −0.89 at 2 T, −1.79 at 6 T, −2.45 at 9 T, so the slope is ≈ −0.22; 0.89 / 34² × 10⁶ = 780 and 1.79 / 35² × 10⁶ = 1460 against σyx 850 and 1520 of Fig. 8d (within ≈ 10%) | corrected value in F-02; no effect on the verdict |
| B-04: µeff | 10.3 µB per Tb | 10.3 | Fig. 2b: 1/χ = 0.88 at 100 K, 3.40 at 300 K, slope 0.0126; C = 79.4; √(8C) = 25.2; / √6 = 10.3 (free ion 1.5 √42 = 9.72) | yes |
| B-03: θ | ≈ 28–29 K | 30 K | 100 − 0.88 / 0.0126 = 30.2 (reading ± 2 K) | yes within reading |
| B-07: Smag(TN) and benchmarks | 49.5–50; 6R ln 3 = 54.8 | 49.0; 54.80, 34.58, 127.95 | dashed line of Fig. 3b: (489 − 238)/5.12 = 49.0; 6 × 8.314 × ln 3 = 54.80; ln 2: 34.58; ln 13: 127.95 | yes |
| C-02/Minor: 4πM at saturation or remanence | ≈ 0.68 T | 0.675 T | V = (√3/2) × 11.03² × 17.7 = 1865 Å³, Z = 2; M = 108 µB / V = 537 emu cm⁻³; 4πM = 6750 G | yes |
| Minor: peak χ against thin-plate limit | 0.072 emu cm⁻³ Oe⁻¹, within 10% of 1/4π | 0.0717; 0.0796 | 3.6 µB/f.u. × 2 × 9.274 × 10⁻²¹ / 1.865 × 10⁻²¹ cm³ = 35.8 emu cm⁻³; / 500 Oe = 0.0717; 1/(4π) = 0.0796; ratio 0.90 | yes |

Values the Critical and Major findings rest on were re-read from the figures: Fig. 8h and 8i (markers located by pixel analysis at 500 dpi), Fig. 8g (≈ 495, 490, 445, 475, 360, 285, 225, 65 S cm⁻¹ at 2, 5, 7, 10, 15, 18, 20, 25 K), Fig. 6g (above), Fig. 8a and 7e (±9 T values), Fig. 4d (steps near 3 and 6–6.5 T at 2 K; M(7 T) ≈ 25–27 µB/f.u.).

## 3. Quotations

All 49 claim texts were matched by `build_claims.py`: 47 exact, D-03 and F-01 flagged. Both were checked by hand. D-03: the paper reads "The antilog of the curve intercept (shown in Fig. 6h) corresponds to the spin relaxation time τ 0 ∼ 4.82 × 10−9 s." with a line break after "×" and a space in "τ 0" (p. 7); the registry text is the same words. F-01: the paper reads "fieldinduced" (hyphen lost at a line break) where the registry has "field-induced"; the sentence and its location (p. 8) are right. In addition, every other quoted string of 12 or more characters in phases 1 to 6 was matched against the paper and supplement text (ignoring case, punctuation and line breaks). Strings that were not verbatim were corrected:

- C-05 block: "this crystal repeatedly rotated" is not in the paper; replaced by the paper's "it was repeatedly observed that the crystal physically rotated on the sample holder" (p. 6), and the supplement's statement that the clamped run is the same crystal.
- F-05 block: "2500 − 2000 = 500" was put in quotation marks as if it were the paper's; reworded. F-08 block: the reconstructed logic was in quotation marks; reworded.
- C-01 block: said that "around 1 T" appears in the abstract; the abstract gives no field (the text and conclusion do); reworded.
- E-05 block, registry (A-02 line) and phase 1: "A direct readout…", "similar compound" and "irreversible at 2 and 3 K" were paraphrases in quotation marks; replaced by the paper's words ("direct electrical readout of the magnetic state"; "the related compound Yb6Ta4Al43"; "irreversible spin-flop–like transitions at 2 K and 3 K").
- `citations.json`, C-002: the quotation was not verbatim; replaced.

Not matched and left: figure-label text such as "Tg = 17.26 ± 0.01 K" is from Fig. 6g, a label, not running text; "Supports in part" is the rubric's citation verdict. The quotations from C-001 and C-002 were matched against `onoda.txt` and `nag.txt` (section 1).

## 4. Consistency

Verdict, severity, confidence and tier of all 49 claims were compared between the scrutiny blocks, the Appendix A table of the synthesis and `claims.json` by script: no difference before Phase 7's own change (D-03 severity, section 6). The assessment of the 11 headline claims in section 9 of the synthesis agrees with the verdicts (C-05, G-01, G-02 "established in part"; F-07 "not established"; the rest "established"). The block word limits of the rubric were exceeded by F-04, D-03 (449 words) and B-07 (355); the three blocks were shortened to the limit without dropping a number that a finding rests on. Appendix B of the synthesis now lists all 34 sources of `citations.json`.

## 5. Defence pass

Severity re-rated on the rubric's tests alone. "Narrower form" is the rule "if a narrower form of a headline claim stands, it is Major".

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-07 (Critical) | (1) The abstract is a summary; p. 10 says only "consistent with an intrinsic mechanism" and that "the scaling relation cannot separate" the mechanisms. (2) σxx ≈ 3 × 10⁴ S cm⁻¹ is in the 10⁴–10⁶ range where the intrinsic term is taken as dominant [9], the net AHC (≈ 400–500 S cm⁻¹) is of the intrinsic scale of [40], and [40] says intrinsic dominance holds "within the usual clean metal". (3) The side jump is estimated at 3.5 S cm⁻¹, ≪ 2000. | (1) yes (F-07 point 5, I-1). (2) not before; (3) yes (F-06: survives a ten-fold change, "does not show that what remains is intrinsic"). | answered with evidence: reply (2) added to F-07 and to I-1; severity kept Critical | Reply (2) makes an intrinsic part plausible, which the rubric keeps out of a verdict (rule 8). It is not a narrower form that the evidence establishes: [9] (opened) says "there is no firm understanding of the limits of this simplifying assumption" (Sec. I, C-002); the paper's own fit puts 2400 S cm⁻¹ in skew scattering (p. 10, Fig. 8i); [40] is a model of dilute non-magnetic impurities. What survives is F-02 (a separate Supported headline claim) and F-04 as a fit result. Critical stands, as does confidence Medium |
| F-04 (Major) | Temperature as the scaling parameter is the standard analysis ([9], Zeng et al.); the points lie on a straight line; fit errors are quoted. | partly; the answer on T as the parameter was missing | answered with evidence: the review now concedes T as the parameter (follows [9]) and rests on the range, the 25 K point and TN | Fig. 8h, p. 10: ρxx spans 34.4–38.0 µΩ cm and the extrapolation is 9.5 widths; the linear fit has no test of A and B (Phase 7 refit: B changes by −4% without the 25 K point, −10% with M(T) division, −30% for a 20% geometry error). Major stands: the quoted "≈ 2000" cannot be given without those caveats |
| F-05 (Major) | The "≈" values are the round values of Fig. 8i (2400, 380); "approximately 500" is Fig. 8g; Tb 4f moments can give a large skew term. | yes (F-05 Internal evidence, "the 4f moments of Tb could produce skew scattering of unusual size, but nothing is shown for it"; F-02 two values) | none; kept Major, blocked by F-04, Confidence Medium | p. 10 gives only the fit results (A, B in Fig. 8h) as the basis of the decomposition; the 8% Hall angle is outside what the opened sources describe, not contradicted by them. Major rests on the decomposition being undetermined (F-04), not on the 8% alone |
| F-08 (Major) | The sentence says "consistent with"; the conclusion says "suggesting the presence of topological electronic band structure". | yes (F-08 block: "consistent with" weak but presents the band structure as fact) | none; kept Major, blocked by F-04 | p. 10–11 give no band-structure calculation, ARPES or other probe; the framing "topological" (abstract, conclusion "demonstrates the interplay between spin, charge, and topology") goes on to use it, so the hedge is not a stated limitation (rubric: a stated limitation is Minor unless the conclusions ignore it) |
| C-05 (Major) | The text says "spin-flop–like" and "field-induced spin reorientation"; the crystal was "firmly clamped between two small quartz rods" and the supplement says rotation was "highly difficult"; the steps are reproducible from 2 to 15 K and mirrored at −H; p. 6 says torque magnetometry "will be extremely useful". | partly (clamping and "like" stated; the T-ordered reproducibility was not used) | answered with evidence: added to the C-05 block and I-2 that a random slip is the less likely reading; the identification stays unsupported; severity kept Major | Fig. 4d (p. 5): steps move smoothly with T, mirrored at negative field, same initial slope and M(7 T) below TN, unlike Fig. S1a. This answers the motion part only. The abstract ("a spin-flop transition is observed") and the conclusion ("exhibits spin-flop behaviour") drop the "like" of p. 5, so the p. 6 caveat on torque is not a stated limit of the headline; a narrower form (hysteretic hard-axis steps) stands, so Major, not Critical |
| D-03 (was Major) | The paper words the inference as "possibly glassy" and "supports the possibility of cluster-like dynamics"; τ0 is quoted as "∼"; the ac analysis is not in the abstract or the conclusion. | no | severity lowered Major → Minor; verdict Unsupported and confidence High kept | Abstract (p. 1) and Sec. IV (p. 11) use nothing of the ac analysis; Sec. III p. 7 hedges the inference. Every headline claim and every conclusion of the paper stands without τ0. The fit is still degenerate (section 2), so the value cannot be quoted, but the finding calls for a missing uncertainty, not for a narrower conclusion of the paper: Minor on the rubric. D-04 (Minor) was already rated lower than D-03 on the same dependence |
| G-01 (Major) | "Lattice" is shown by the field-induced mechanical reorientation (conclusion), by the distorted-lattice geometry and the Debye–Einstein fit of Cp. | yes (G-01: torque on a rigid crystal, no magnetostriction or thermal-expansion data) | none; kept Major | Fig. S1 caption (supplement): "Unintended field-induced reorientation"; the rotation needs only the anisotropic susceptibility. Spin–charge coupling (E-02, F-02) stands, so a narrower form of the headline stands: Major, not Critical |
| G-02 (Major) | "Promising platform" is a prospect, hedged in the conclusion ("suggests … can provide a fertile platform for exploring"); bistability with 15% contrast is shown. | yes (G-02: what is shown against what is not: cycling, T range, torque, "spin manipulation") | none; kept Major | The abstract says "establish this … as a promising platform" for three functionalities; only low-temperature bistability is shown (Fig. 4a, 7a, e). The hedge of the conclusion is not in the abstract, which is the headline; a narrower form stands: Major |

Other severities checked and left: F-02 (Supported) and F-06 (Supported) stand on recomputed numbers. The Minor findings were not re-rated.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The AHC drop 495 → 225 S cm⁻¹ was paired with "ρxx rises 10%"; at 20 K ρxx is 36.2 (+5%); the 38.0 point is 25 K. Exponent "≈ −8". | Exponent ≈ −15 (2–20 K, Fig. 8g) and ≈ −9 (the fit's own totals, 2–25 K); the fit has eight temperatures 2–25 K, four at 34.4–34.5; the 20 and 25 K points lie above TN | 03_scrutiny/group_F.md, 06_synthesis.md, 05_methods.md | F-04, F-07 (via I-1) | no |
| 2 | "M(6 T) is no longer constant" and "the T dependence comes from M(T)": M(4 T) changes ≤ 13% over 2–25 K (H ∥ c is measured to 4 T only) | Said so; division by M(T) changes B by ≈ −10% (refit); the T dependence is attributed to the magnetic state near and above TN | same | F-04 | no |
| 3 | F-02 ordinary-Hall cross-check used a slope of −0.19 µΩ cm T⁻¹; re-read −0.22 | Reworded as a direct check against σyx at 2 and 6 T (within ≈ 10%) | group_F.md | F-02 | no |
| 4 | D-03 rated Major while the only conclusion that rests on it (D-04) is hedged and Minor, and nothing in the abstract or conclusion uses it | Severity Minor; I-3 moved to the Minor list; the Major sections renumbered (I-3 is now the significance claims); counts 7 Major to 6, 17 Minor to 18; settle-it list renumbered | group_D.md, 06_synthesis.md, 05_methods.md, claims.json | D-03 | severity Major to Minor; verdict unchanged |
| 5 | Quotation marks around words that are not the paper's (section 3) | Verbatim words, or no quotation marks | group_C.md, group_E.md, group_F.md, 02_claims_registry.md, 01_checklist_and_references.md | C-01, C-05, E-05, F-05, F-08, A-02 | no |
| 6 | The defence reply from the regime and magnitude (F-07), and the evidence against sample motion (C-05), were not in the review | Added, with the quoted sentences of the opened sources | group_F.md, group_C.md, 06_synthesis.md | F-07, C-05 | no |
| 7 | `citations.json`: 22 sources named in phases 1 to 6 had no entry; the C-002 quotation was not verbatim; F-06 was missing from C-001's `used_for` | Entries C-013 to C-034 added (unverified, metadata); quotation corrected; notes extended; Appendix B and C of the synthesis updated | citations.json, 06_synthesis.md | none | no |
| 8 | Blocks over the rubric's word limit (F-04, D-03, B-07) | Shortened to 350 words or fewer | group_F.md, group_D.md, group_B.md | F-04, D-03, B-07 | no |
| 9 | `run.json` had no model entry for phase 7 | Entry added: claude-sonnet-5-5, effort none exposed, both `reported_by_tool`; `verification_context` stays `separate`; synthesis header updated | run.json, 06_synthesis.md | none | no |

Final sweep: no source was marked as an error in this phase (both opened sources were confirmed; the other sources are unverified, not wrong), and a search of every phase file for the corrected statements ("≈ −8", "+10%" with 2–20 K, "M(6 T)", "2–20 K range", "this crystal repeatedly rotated", "2500 − 2000 = 500", "Major" against D-03) found no remaining use.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-003, C-004, C-005 (A-04 structure type, A-06 earlier metamagnetism in the family: Cannot Evaluate or Supported on the paper's own XRD); C-006, C-007 (the demagnetization benchmark of Topic 2, Minor); C-008 (ac benchmark, checklist); C-009 (the Debye–Einstein model, B-07, Minor); C-010 (A-07, Cannot Evaluate); C-011, C-012 (B-08, B-09 comparisons); C-013 to C-034 (background references, no verdict rests on them). No Critical or Major finding and no Contradicted verdict rests on an unverified source: F-07, F-04, F-05, F-08 rest on C-001 and C-002 (opened) and on the paper; C-04 (Contradicted, Minor) rests on Fig. 4d.
