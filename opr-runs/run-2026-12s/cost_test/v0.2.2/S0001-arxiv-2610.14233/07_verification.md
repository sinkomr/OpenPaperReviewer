# Verification log

Done in a fresh context: yes (a separate agent that had the phase files but not the reasoning that produced them; it opened the paper, the arXiv full texts of C-001 to C-007 and the figures itself)
Web access: yes (arXiv reachable; the MDPI host of C-008 was refused by the network policy and was not worked around; the publisher pages of C-009 and C-010 were not opened)

## 1. Sources

`verify_citations.py` on `citations.json`: all ten records matched (first author, year; for C-007 the title was compared by hand because the record carries MathML: it matches). The arXiv PDFs of C-001 to C-007 were downloaded and opened; every recorded quotation was found verbatim in its source (C-001 and C-002 in the HLN passages, C-003 Sec. on valley coupling, C-004 abstract, C-005 Sec. on laser heating, C-006 Sec. on the HLN fit, C-007 introduction). Sources found by the checks below to be wrong in the use made of them, and sources not opened:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | He et al., Bi2Te3 WAL (arXiv:1008.0141) | full_text | error | unsupported | Phases 1–6 said a 10 nm Bi2Te3 buffer "shows WAL of comparable size when grown alone". The source reports a 2D WAL component (α = −0.39, Lφ = 331 nm), after subtracting a 3D term, of a 50 nm n-type MBE film on GaAs/ZnSe; it did not study an evaporated 10 nm buffer on sapphire. Patched everywhere to: Bi2Te3 films can give WAL, so the buffer is a possible contributor of unknown size. C-07, G-03 and I-1 keep their verdicts because their main basis is the bulk hole density and the missing tilted-field/thickness tests. Status corrected. |
| C-001 | Akiyama et al., Nano Res. 9, 490 | full_text | error | misattributed | The reference text omitted the co-author R. Ishikawa (Crossref record and the paper's [18]). Reference patched; the statement it supports is as in the source. Status corrected. |
| C-008 | Li et al., Crystals 12, 773 | metadata | could not open | — | Stays unverified. B-05 rests on the paper's own quoted ranges for [18], [49], [22] and on C-007; it stays Supported at Medium. |
| C-009 | Hikami, Larkin, Nagaoka 1980 | metadata | could not open | — | Stays unverified. The form of Eq. (1) was checked in C-001 (opened: prefactor αe²/(2π²ħ) = αe²/(πh), same as the paper's). Eq. (2) was not checked against a source (D-01, Minor). |
| C-010 | Lin and Bird 2002 | metadata | could not open | — | Stays unverified; D-04 (Minor, Low) rests on recalled 3D dephasing theory and says so. |
| C-011 to C-015 | Fu 2011; Hsieh et al. 2012; JCGM 100; Wilkinson et al.; Munafò et al. | metadata | could not open | — | Added in Phase 7: they were cited in phases 1–6 without an entry (G-05; the checklist benchmarks). Records confirmed with `verify_citations.py`; not opened. G-05 is Low confidence because it rests on recall. |

Valid: C-002, C-003, C-004, C-005, C-007 (5 sources), with two precisions added to their notes. C-003: the quoted trend "2α decreases for increasing L" is from a regime-(2) series of (001) films at different Fermi levels, so it is a counter-example in another regime, not a refutation of C-06. C-005: the quoted peaks (92, 121, 140 cm⁻¹) were measured in laser-damaged As2Te3 and are said to lie at similar frequencies to bulk trigonal Te; its abstract attributes the anomalous bands of many tellurides, SnTe included, to Te precipitates.

## 2. Numbers

All inputs are read from the paper's text or figures (the figure readings were redone at 400 dpi in Phase 7) unless marked "recalled".

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 lattice mismatch | 6 % → 2 % | 6.2 % and 1.7 % | 0.631/√2 = 0.4462 nm; sapphire 0.4759 nm (recalled): (0.4759 − 0.4462)/0.4759 = 6.2 %; Bi2Te3 0.4386 nm (recalled): (0.4462 − 0.4386)/0.4386 = 1.7 % | yes, given recalled constants (confidence now Low) |
| A-04 SnTe line positions | 40.4°, 50.0° | 40.4°, 50.0° (also (111) 24.4°) | d(220) = a/√8 = 0.2231 nm, λ = 0.15406 nm: 2θ = 2 asin(λ/2d) | yes |
| A-10 holes expected for Te:Sn = 2:1 | 1.6 × 10²² cm⁻³, 29× measured | 1.59 × 10²², 28.7× | Sn sites 4/a³ = 1.592 × 10²² cm⁻³; 50 % vacant = 7.96 × 10²¹; × 2 holes = 1.59 × 10²²; ÷ 5.55 × 10²⁰ | yes |
| A-10 vacancies at measured p | 1.7 %, Te:Sn ≈ 1.02 | 1.74 %, 1.018 | 5.55 × 10²⁰/2 = 2.78 × 10²⁰; ÷ 1.592 × 10²² | yes |
| A-10, B-03 volume loss | about 35 % | 35.1 % | 62.81 Å³ per Sn (a³/4) + Te at 6.24 g cm⁻³ (recalled), 127.6 g/mol: 33.96 Å³; 33.96/96.77 | yes (conditional on the 2:1 ratio) |
| B-03 35 % thinner 200 °C film | 4.6 × 10²⁰ | 4.6 × 10²⁰ | 3.0/0.65 | yes |
| C-01, E-04 WAL size relative to G | 99 e²/h; 0.6 %, 0.2 % | 99.3 e²/h; 0.60 %, 0.20 % | R_s = ρ/t = 13.0 × 10⁻⁴ Ω cm / 5 × 10⁻⁶ cm = 260 Ω; G/(e²/h) with e²/h = 38.74 µS | yes |
| C-07, G-03 sheet conductance of the three films | 99 e²/h | 99, 124, 359 e²/h | R_s = 260, 208, 72 Ω (nominal 50 nm) | corrected to 99–359 e²/h |
| B-01 RRR | 1.47, 1.26, 1.12 from plot | 1.48, 1.26, 1.12 from the plot; 1.49, 1.26, 1.11 from ρ = 1/(neμ) (Fig. 2e–f) | 5.29/3.57; 13.05/10.36; 14.49/12.95 | yes; the stated 1.4 for 100 °C is 6 % below both (was "within 5 %") |
| B-02 n from ρxy | 2.8 × 10²⁰ | 2.81 × 10²⁰; Hall angle 1.4 % at 9 T, 0.31 % at 2 T | R_H = 2.0 × 10⁻⁷ Ω m/9 T; 20/1450 | yes |
| B-04 μ | 31.2 | 31.2 | 1/(5.55 × 10²⁰ × 1.602 × 10⁻¹⁹ × 3.6 × 10⁻⁴) | yes |
| C-02 B_tr | 5.1 T, 4.1 T; ratio 2.0–2.6 | 5.14 T, 4.06 T; 2.03–2.57 | ħ/(2eL²) | yes |
| C-02 free-electron L_e | 2.2, 2.4, 5.3 nm | 2.18, 2.42, 5.27 nm; B_tr 69, 56, 12 T | L = ħk_Fμ/e, k_F = (3π²n)^(1/3), n = 3.0, 3.6, 5.55 × 10²⁰ cm⁻³, μ = 16.0, 16.7, 31.5 cm²/Vs | yes (the paper gives no L_e formula; its 8–9 nm cannot be reproduced) |
| D-01 Eq. (2) | B_SO 0.60 T, B_e 2.28 T, Bφ 0.011 T, β_q 0.0285 e²/h T⁻² | 0.601, 2.278, 0.0109, 0.0285 | ħ/(4eL²) for 16.54, 8.5, 123 nm; −1/(24π(B_SO+B_e)²) + 3/(48π((4/3)B_SO+Bφ)²) | yes |
| D-01 β_c | "under 10⁻³ e²/h" | 1.0 × 10⁻³ e²/h | (μB)² = (1.6 × 10⁻³ × 2)² = 1.02 × 10⁻⁵ × 99 | corrected to "about 10⁻³" |
| D-01 L_so⁴ scaling | factor 1.8 | 1.79 | (16.54/14.3)⁴ | yes |
| D-03 end-point exponents | 0.76, 0.74 | 0.758, 0.741; with 47 nm: 0.694 | ln(123/43)/ln 4; ln(134/48)/ln 4; ln(123/47)/ln 4 | yes; added that the text's 47 nm gives the fitted 0.69 |
| D-04 σ distances | 0.75: 2.0, 1.7, 0.8; 0.5: 7–9; 1: 8–11 | 0.75: 1.96, 1.70, 0.82; 0.5: 7.3, 9.2, 6.8; 1: 11.2, 12.6, 8.4 | (0.75 − p)/σ etc. | "8 to 11" corrected to "8 to 13" |
| E-02 n_Hall(20 K)/n_Hall(250 K) | 1.11, 1.06, 1.06 | 1.11, 1.06, 1.06 | Fig. 2e: 3.00/2.71; 3.59/3.39; 5.51/5.19 | yes |
| E-02 n_T departure ÷ n_Hall departure | "4 to 14 times" | 4.7, 9.5, 26 | 0.5/0.107; 0.55/0.058; 1.55/0.06 | corrected; the conclusion is stronger, not weaker |
| G-01 fall of 2α | 20–25 % | 18.9 %, 21.7 % | (3.50 − 2.84)/3.50; (3.50 − 2.74)/3.50 | corrected to 19–22 % |
| G-02 changes | 3.6×, 1.8×, 2×, ≤ 9 %, ≤ 28 % | 3.61, 1.85, 1.97, 8.9 %, 27.7 % | 13.0/3.6; 5.55/3.0; 31.5/16; 134/123; 3.50/2.74 | yes |
| A-05 (222)/Al₂O₃ heights | 0.4, 0.3, 0.65 | 0.42, 0.25, 0.72 | peak heights above baseline in the embedded 200 ppi image of Fig. 1b: 28/66, 17/69, 48/67 px | yes within ±0.1; order 100 > 150 unchanged (non-monotonic) |
| A-06 width of (222) | "looks no narrower" at 200 °C | 100 °C broader: about 0.9° against 0.5° at half height (±0.2°, 0.17° per pixel) | half-height width in px × 0.1735°/px | **no**: the review's reading was wrong in direction; corrected (verdict unchanged) |
| C-03 Lφ(200 °C, 10 K) | 47 text; 43 Fig. 3d | data point 41–44 nm; the dashed fit curve passes 5–7 nm above it | Fig. 3d read against the y labels (0 and 140 nm) | text value agrees with the fit curve, not the point; noted |
| Eq. (1) prediction, reported 2α and Lφ, β = 0, at 0.1/0.5/1/2 T (e²/h) | 200 °C: −0.31, −0.86, −1.14, −1.43 | −0.309, −0.858, −1.138, −1.429; 150 °C (2α 2.84, Lφ 133): −0.366, −0.954, −1.247, −1.550; 100 °C (3.50, 134): −0.456, −1.183, −1.545, −1.919 | ΔG = −(α/π)[ψ(½ + Bφ/B) − ln(Bφ/B)], Bφ = ħ/(4eLφ²) = 0.01088, 0.00930, 0.00916 T; own digamma (checked: ψ(1) = −0.57722, ψ(½) = −1.96351) | yes |
| same with half the printed prefactor | −0.15, −0.43, −0.57, −0.72; 100 °C −0.23, −0.59, −0.77, −0.96 | −0.155, −0.429, −0.569, −0.715; −0.228, −0.591, −0.772, −0.959 | half of the row above | yes |

### Digitisation of the 2.5 K traces (Figs. 3a and 3c)

Page 9 rendered at 400 dpi; the purple (2.5 K) curve extracted pixel by pixel (largest colour run in each column; legend box masked); axes calibrated from the tick-label centres (y by a straight-line fit to the labels; x from −2 and 2 T); the cusp centre found by requiring the left and right branches to coincide (shift of −1.7 px for 3a, −7.8 px for 3c from the label-based zero; the branches then agree to 0.001 e²/h rms). ΔG(0) = 0 by definition. Scripts: `/tmp/claude-0/s/303253681878/scratchpad/p7_scripts/hln.py`, `final_fit.py`.

| Quantity | 200 °C (Fig. 3a) | 100 °C (Fig. 3c) |
|---|---|---|
| ΔG read at 0.1 / 0.5 / 1 / 2 T (e²/h, ±0.02) | −0.163 / −0.431 / −0.550 / −0.610 | −0.257 / −0.601 / −0.774 / −0.928 |
| Eq. (1) as printed, reported 2α and Lφ, β = 0 | −0.309 / −0.858 / −1.138 / −1.429 | −0.456 / −1.183 / −1.545 / −1.919 |
| Eq. (1) with reported α and Lφ and the best β | rms mismatch 0.26, max 0.36 e²/h (β = 0.29) | rms 0.36, max 0.50 (β = 0.37) |
| Free fit of Eq. (1), 0.05–2 T: 2α; Lφ; β | 1.37; 126 nm; 0.028 e²/h T⁻² | 1.66; 146 nm; 0.0066 |
| Range over left branch, right branch, B ≥ 0.1 T, B ≥ 0.2 T, B ≤ 1 T | 2α 1.35–1.38; Lφ 124–128 nm | 2α 1.56–1.73; Lφ 139–154 nm |
| Reported 2α; Lφ | 2.74; 123 nm | 3.50; 134 nm |
| Ratio reported/fitted 2α; Lφ | 2.0; 0.98 | 2.1; 0.92 |

Result: the independent refit reproduces Lφ (within 2 % for 3a, 9 % for 3c) but not the reported 2α. Eq. (1) as printed with the reported values is off by a factor of about 2 in the number of channels, and the printed equation with half the prefactor reproduces the plotted curves (differences at 2 T are the fitted βB² term). The Phase 3 readings of the 200 °C trace (−0.15, −0.40, −0.49, −0.58) were low by up to 0.06 e²/h at 1 and 2 T and the refit then gave 2α = 1.23 and Lφ = 129 nm; the numbers in C-03, C-04, I-1 and the methods file are replaced by those above. The conclusion of C-04 is unchanged.

Not reproduced: the reported 2α of 2.74 and 3.5 (I get 1.37 and 1.66 from Eq. (1) as printed); L_e = 8–9 nm for all three films (free-electron 2.2, 2.4, 5.3 nm); the RRR of 1.4 for the 100 °C film (1.48); Lφ(10 K) = 47 nm for the 200 °C film (the plotted point is 41–44 nm). Not re-read in Phase 7: Fig. 4b (L_so, Lφ), Fig. 5 and Table I values other than by arithmetic on the printed numbers.

## 3. Quotations

All 40 claim texts were compared with `paper.txt` with `build_claims.py --paper`: 36 exact, 1 as words only (B-01) and 3 not found (C-01, E-04, G-04). The four were compared by hand: the differences are a page break and page number between "increasing" and "monotonically" (B-01; p. 5–6), a line-break hyphen in "Hikami-Larkin-/Nagaoka" (C-01), a page break inside E-04 (pp. 13–14) and a line-break hyphen in "PLD-/grown" (G-04); all four are verbatim. Every location was checked against the page of the paper text. All quoted passages of the paper in the phase files were matched mechanically (whitespace, hyphenation and Unicode normalised) and the unmatched ones checked by hand. Not verbatim and corrected: the extraction's "lattice mismatch from approximately 6 % to 2 %" (words omitted without an ellipsis), the "0.9 % at 2 K and 9 T" (a rearranged phrase, now unquoted), the shortened title in the synthesis, the quotation "comparable to those reported previously [22,65]" in ref_19 and ref_65 (words omitted), a quoted paraphrase in ref_65 ("α should be −0.5 …") and in ref_69 ("the temperature dependence of carrier density can be reliably …"; the source reads "the temperature-dependent carrier density can be reliably determined"), and an invented quotation of a possible title reading in G-01 (now unquoted). The recorded quotations of C-001 to C-007 are verbatim in the sources.

## 4. Consistency

Before any change, verdict, severity and confidence agreed between the scrutiny blocks, the synthesis table and `claims.json` for all 40 claims (`build_claims.py` reported no drift). After the changes of Phase 7 `claims.json` was rebuilt with `build_claims.py --write` and the Appendix A table of the synthesis was edited to match; both were compared again by program. Block lengths: seven blocks exceeded the rubric's word limits (A-04, A-07, A-10, C-07, D-01, D-04, F-03); they were shortened without changing their content and verdicts (a few remain a little over 350 words by a whitespace count that includes the markdown fields).

## 5. Defence pass

Severity of every headline claim follows the rubric's headline rule (Partially Supported gives Major, Unsupported gives Critical), which the validator enforces; so for a headline claim only a change of verdict can lower it.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 (Major) | The extra lines of the 100 °C scan are labelled Bi2Te3 in Fig. 1b, the buffer is by design, and the paper concludes only that XRD "confirmed the formation of the cubic SnTe phase". | partly: the block did not say that the labelled lines are the buffer | severity lowered to Minor | Fig. 1b (triangle labels on (006), (101), (015), (0015)); Conclusion p. 14 ("XRD measurements confirmed the formation of the cubic SnTe phase"). Only the wording "phase-pure ... without detectable secondary phases" (p. 5) must be narrowed to the 200 °C film; no conclusion changes, and the vacancy consequences are carried by A-10. |
| A-06 (Major, headline) | "Epitaxial alignment along [111]" means out-of-plane alignment, which Fig. 1b shows (only (222) at 200 °C, sharper peak). | yes in part; the block had misread the widths | answered with evidence: widths reading corrected (the 100 °C peak is broader), the narrower statement now says what stands | the claim stands only as stronger out-of-plane (111) texture and a narrower (222) peak; epitaxy (in-plane relation) and crystallinity are not shown by a symmetric ω–2θ scan (Sec. III p. 5, Fig. 1b). Major kept by the headline rule |
| A-10 (Major, headline) | The abstract says only "suggestive of"; p-type SnTe is vacancy-doped [47]; EDS is in Fig. S2. | yes, now stated in the block | answered with evidence | The hedge does not cover the paper's own numbers: Te:Sn = 2:1 (p. 5) implies 8 × 10²¹ cm⁻³ vacancies, 29× the 5.55 × 10²⁰ cm⁻³ holes of Fig. 2e; "200 °C approaches 1:1" rests on Fig. S2, not supplied. Major kept |
| C-04 (Major, headline) | Eq. (1) is the standard HLN form and Fig. 4a is its fit output; the values lie within the literature's 2.2–3.4 [19]. | yes, answered in the block and I-1 | answered with evidence | Eq. (1) p. 8 with Fig. 3a, 3c: refit gives 2α = 1.37 and 1.66 (ratio 2.0 and 2.1); the printed equation with half the prefactor reproduces the curves; a misprint of the prefactor would turn this into a correction, which the paper cannot decide. Major kept |
| C-06 (Major) | The sentence is hedged ("suggests"); the Hall mobility of Fig. 2f is twice as high at 100 °C, a measure of lower disorder. | partly | severity lowered to Minor (verdict Unsupported kept: the mechanism is untested) | Sec. III p. 10 (the sentence is a hedged remark), Conclusion p. 14 (reports only the longer Lφ and larger 2α, which stand, C-03 and C-04), Fig. 2f (mobility 31.5 against 16–17 cm² V⁻¹ s⁻¹). No headline claim depends on the mechanism |
| C-07 (Major) | p. 8 acknowledges bulk WAL; the analysis uses "channels"; the Dirac-valley picture follows [18], [65]. | yes | none | p. 10 and the Fig. 4 caption still read 2α as Dirac-valley coupling, while Sec. III gives no tilted-field, thickness or gating test, 3–5.5 × 10²⁰ cm⁻³ holes and Lφ ≥ thickness (p. 6, Fig. 3d). The buffer sub-argument was weakened by the C-006 correction; the bulk argument carries the finding. Major kept |
| G-01 (Major, headline) | Quantum transport (WAL) is present in the annealed films, whose structure is refined (Fig. 1b); "emergence" is a figure of speech. | yes (no as-deposited film; strongest in the least-annealed film) | none | Fig. 3d (Lφ at 2.5 K 134, 133, 123 nm), Fig. 4a (2α 3.50, 2.84, 2.74), Fig. 3a–c (cusp in all three): WAL is present in all films and does not grow with annealing. Major kept |
| G-02 (Major, headline) | ρxx changes 3.6×, n 1.8×, μ 2× (Fig. 2a, e, f) and 2α by 28 %: "strongly" is fair. | yes | none | Classical transport changes strongly, coherence parameters modestly, one film per condition (Sec. II p. 3, Figs. 3d, 4a). Major kept |
| G-03 (Major, headline) | The abstract names "these states" but the analysis speaks of channels; p. 8 admits bulk WAL has been reported. | yes | none | Figs. 3–4 give Lφ and N for the film's total WAL; surface origin is not tested (see C-07). Major kept |

No finding was found that the authors could answer from their own paper, apart from the partial answers above. B-01 (the "monotonic" wording) is contradicted by the paper's own p. 6 and is a genuine wording inconsistency; the 47 nm of C-03 is probably the fitted value, now noted, and stays Minor.

Characterisation of authors: the words "honestly described" (synthesis, section 7) and "open about the empirical nature of n_T" (methods, Topic 7) were removed, and the plain-language paragraph now speaks of the paper; no other statement on anyone's competence, motives or conduct was found.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-006 cited for WAL "of comparable size when grown alone" of a 10 nm buffer | restated: Bi2Te3 films can give WAL; buffer a possible contributor of unknown size; C-006 status corrected | citations.json, 01, 03_scrutiny/group_C (C-07), group_G (G-03), 05, 06 | C-07, G-03, I-1 | no |
| 2 | Author list of C-001 lacked R. Ishikawa; C-006 author list incomplete | reference text completed; status corrected | citations.json, ref_18 | — | no |
| 3 | A-06: the 200 °C (222) peak said to be no narrower than the 100 °C peak | reversed (100 °C visibly broader); the claim narrowed accordingly | group_A, 00 | A-06 | no (Partially Supported, Major kept) |
| 4 | HLN readings of Fig. 3a and refit values low by up to 0.06 e²/h; refit 2α 1.23/1.66, Lφ 129/136 | redone: 2α 1.37/1.66, Lφ 126/146 nm, ΔG readings replaced; Lφ agreement "within 5 %" → "2 % and 9 %" | group_C (header, C-03, C-04), 05, 06, 00 | C-03, C-04 | no |
| 5 | E-02: "4 to 14 times" | 5, 9 and 26 times (film by film) | group_E | E-02 | no |
| 6 | G-01 "fall by 20–25 %"; D-04 "8 to 11" σ; D-01 "under 10⁻³ e²/h"; B-01 RRR "within about 5 %"; sheet conductance "99 e²/h" for all films; "three" non-(00l) XRD lines (two); A-05 heights | corrected to 19–22 %; 8 to 13; about 10⁻³; 6 %; 99–359 e²/h; two; 0.42/0.25/0.72 | group_G, D, B, C, A, 06, 00 | G-01, D-04, D-01, B-01, C-07, G-03, A-05 | no |
| 7 | A-04 rated Major although a caveat on one film's wording (see section 5) | severity Minor; I-3 now rests on A-10 | group_A, 06, claims.json | A-04 | severity only |
| 8 | C-06 rated Major for a hedged discussion remark | severity Minor | group_C, 06, claims.json | C-06 | severity only |
| 9 | A-02 and G-05 Supported at Medium on recalled values / unopened sources | confidence Low, stated in the blocks | group_A, group_G, 06, claims.json | A-02, G-05 | confidence only |
| 10 | Sources cited without an entry (Fu 2011, Hsieh et al. 2012, JCGM 100, Wilkinson et al., Munafò et al.) | entries C-011 to C-015 added (unverified) | citations.json, 05, 06 | G-05 | no |
| 11 | The "17 references confirmed" record check cannot be reproduced from the folder; "[5] has a correction notice on its record" imprecise | statements scoped to what was re-checked; the notice named as Crossref's separate corrigendum (doi:10.1038/ncomms2844) | 01, 06 | — | no |
| 12 | A-07 literature: C-005's peaks described as of "heated or degraded tellurides"; recalled values (Bi2Te3 modes, EDS line energies, Te XRD lines) not marked | wording made exact to the source; recalled values marked "recalled, not opened"; the claim that the Sn and Te L lines "overlap" softened | group_A, 06 | A-04, A-07, A-09 | no |
| 13 | Non-verbatim quotations (section 3); characterising words (section 5) | quotations made verbatim or unquoted; words removed | 00, group_C, group_G, 04_references, 06, 05 | — | no |
| 14 | Seven blocks above the rubric's word limit | shortened | group_A, C, D, F | A-04, A-07, A-10, C-07, D-01, D-04, F-03 | no |
| 15 | C-003 and C-005 notes lacked the regime and context of the quoted passages | notes added; C-06 wording says "another regime" | citations.json, group_C, 06 | C-06, A-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error: no phrase "comparable size" or "when grown alone", the old HLN refit values (1.2, 129 nm, 136 nm, −0.15/−0.40/−0.49/−0.58), "4 to 14", "20–25 %" or "three" non-(00l) lines remain, and every mention of C-006 and C-001 carries the corrected statement.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (Li et al. 2022, the sputtered-film ranges quoted in B-05 and the 2α and exponent comparisons: B-05 stays Supported at Medium); C-009 (HLN 1980: Eq. (1) was confirmed through C-001, Eq. (2) is unchecked, D-01 Minor); C-010 (Lin and Bird: the 3D dephasing exponent in D-04, Low); C-011 and C-012 (G-05, Low); C-013 to C-015 (checklist benchmarks only). No Critical severity and no Contradicted verdict exists, so none rests on an unverified source.
