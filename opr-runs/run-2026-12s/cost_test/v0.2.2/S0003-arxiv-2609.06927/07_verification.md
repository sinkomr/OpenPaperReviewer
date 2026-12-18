# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, the paper and the skill, and not the reasoning that produced the review; it did not see the author's work files)
Web access: yes

Opened in this phase (own downloads, from nature.com, 2026-12-18): Rivera 2015, Soubelet 2025, Jiang 2018 (full text); Luo 2018, Lin 2024, Sun 2022 (publisher page: abstract, reference list and Extended Data captions; the article body is behind a paywall). Records of all 42 entries were checked with `scripts/verify_citations.py` (42 of 42 match). Figures were re-read from the PDF vector data and from 600 dpi crops in `/root/opr-work/S0003/verify/`.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Jiang et al. 2018 | full text | error (the source is correctly used, but the review's record of its conditions was wrong) | other | corrected: the record said "low temperature, up to −3 T"; the source has T = 2.3 K and B = −7, 0, +7 T, and the ~1 µs component is attributed to dark excitons. ref_7.md and B-07 corrected; the use (components of ~10 ns and ~1 µs reported for MoSe2/WSe2 IX) stands |
| C-025 (paper ref. 11) | Jin et al., Nature 567, 76 (2019) | metadata | error in the review's Phase 1 statement | other | the Crossref record carries a correction notice (doi:10.1038/s41586-019-1206-3, 2019-05-08); Phase 1 had said no record carried one. Corrected in 01 and 06; background reference, no claim rests on it; content of the correction not read |
| C-007 | Chen et al. 2020 (ref. 14) | metadata | could not open (publisher refused) | — | stays unverified; A-04 stays Cannot Evaluate (Minor) |
| C-008 | Li et al. 2021 (ref. 37) | metadata | could not open (journal host refused) | — | stays unverified; E-10 stays Cannot Evaluate, E-11 stays Unsupported (rests on the paper's own data too, not only on this source) |
| C-009 | Holonyak et al. 1973 (ref. 31) | metadata | could not open | — | stays unverified; E-02 rests on the absence of a calculation |
| C-010 to C-013 | Amani 2015, Mohamed 2018, Ross 2017, Yu 2018 (refs. 21, 22, 8, 9) | metadata | could not open | — | stay unverified (A-02, C-02: Supported with Low confidence) |
| C-014, C-015 | Stroyuk 2024, Li 2019 (refs. 30, 34) | metadata | not opened | — | stay unverified (E-03, E-12) |
| C-016 to C-018 | Williams and Song 1990, Kowalczyk 2013, Soni 2024 (refs. 27, 32, 20) | metadata | could not open | — | stay unverified (background of P-27, P-29, P-28) |
| C-019 to C-042 | the other 24 references of the paper (1–5, 10–13, 15–18, 23–26, 28, 33, 38–42) | metadata | not opened | — | added to citations.json in Phase 7: they are listed in the Phase 1 triage and had no entry. Record check only; no statement of the review rests on their content |

Valid (opened, and the recorded quotation is in what was read and supports the statement attached to it): C-001, C-002, C-003, C-005, C-006 (5 sources); C-004 valid after the correction above.

What each opened source says, against what the review attaches to it:

- Soubelet et al. 2025 (C-002): "we obtained Huang-Rhys factors of 3.1 ± 0.4 and 1.6 ± 0.2 for the samples stacked in the 3R and 2H configurations, respectively". Confirmed, for MoSe2/WSe2 IX at 4.2 K, from a multipeak fit of phonon replicas spaced ~0.8 meV. The authors write that values above one are "indicative of strong e-p coupling", describe the IX as polarons, and note that the values "will be influenced by the local environment". It contains no S = 0.4 and no statement of weak coupling. The review's reading (different quantity and regime, but not "consistent" with 0.4 and opposite in its characterisation) is correct.
- Luo et al. 2018 (C-003): the abstract reports white emission via self-trapped excitons with "86 ± 5 per cent quantum efficiency" (alloyed, Bi-doped material, not the pure compound), and the Extended Data caption for the FWHM(T) fit says "We note that we used a relatively low-temperature region to avoid the influence of defect-assisted emission." Both confirmed at abstract/caption level; the equation itself and the temperature range were not seen.
- Lin et al. 2024 (C-005): Extended Data caption, "a Huang-Rhys factor smaller than 1 for the interlayer HX in the bilayer", for a high-lying UV interlayer exciton of natural bilayer WSe2 (not a WSe2/MoSe2 IX). Confirmed; "supports in part".
- Sun et al. 2022 (C-006): "only repulsive interactions have been reported experimentally so far" before this work, which finds a repulsive-to-attractive transition in free-standing WSe2/WS2. Confirmed; "supports in part" for a blueshift assigned to repulsion in a substrate-supported perovskite stack.
- Rivera et al. 2015 (C-001): IX enhanced under resonant excitation of the intralayer excitons, a blueshift with laser intensity, strong saturation, a lifetime of 1.8 ± 0.3 ns at 20 K, intralayer quenching, and gate tuning, all as the review states. It also uses spatial uniformity of the IX emission as an argument against a defect origin (used in the B-05 re-rating).
- Jiang et al. 2018 (C-004): see the table.

## 2. Numbers

Every number the review derived, recomputed here. "My reading" values come from the PDF vector paths (Figs. 2a, 2d, 2c, 2e, calibrated on the printed axis ticks) or from a 600 dpi crop (Fig. 3d, 3e), with ±3% on energy and ±5–10% on intensity.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-07 | 35.2/0.6 = 58.7 | 58.7 | 35.2/0.6 | yes |
| D-04 | 35.2/0.5 = 70 | 70.4 | 35.2/0.5 | yes |
| B-06 | blueshift ≈ 45 meV per 10¹² cm⁻² (d = 1 nm, ε = 4) | 45.2 meV | e n d/(ε0 ε) = 1.602×10⁻¹⁹ × 10¹⁶ m⁻² × 10⁻⁹ m / (8.854×10⁻¹² × 4) = 0.0452 V | yes |
| B-06 | 88 W cm⁻² at 1 µW in a 1.2 µm spot | 88.4 W cm⁻² (spot taken as a 1.2 µm diameter) | area π(0.6 µm)² = 1.131×10⁻⁸ cm²; 10⁻⁶ W / 1.131×10⁻⁸ cm² | yes |
| B-06 | exciton density ≈ 6×10¹⁰ to 1×10¹² cm⁻² at ~1 µW | 5.9×10¹⁰ to 1.2×10¹² cm⁻² | photon flux 88.4 W cm⁻² / (1.96 eV × 1.602×10⁻¹⁹) = 2.8×10²⁰ cm⁻² s⁻¹; × 5–10% absorbed × τ = 4.2–43 ns | yes (upper end corrected from 1.0 to 1.2×10¹²) |
| B-06 | 80 meV ↔ ≈ 2×10¹² cm⁻²; density must rise about 2–20× | 1.8×10¹² cm⁻²; 1.5–30× | 80/45.2 × 10¹²; (1.8×10¹²)/(5.9×10¹⁰ … 1.2×10¹²) | order of magnitude yes; range corrected to 1.5–30× |
| C-03 | τ_rad ≈ 110 ns and ≈ 11 ns | 113 ns and 11.1 ns | 43 ns/0.38; 4.2 ns/0.38 | yes |
| E calc. 7 | Δk = 1.26 Å⁻¹ | 1.263 Å⁻¹ | 4π/(3 × 3.317 Å) = 12.566/9.951 | yes |
| E calc. 7 | exp(−Δk²σ²/2) = 0.04, 7×10⁻⁴, 2×10⁻⁹ for σ = 2, 3, 5 Å | 0.041, 7.6×10⁻⁴, 2.2×10⁻⁹ | Δk² = 1.595 Å⁻²; exp(−3.19), exp(−7.18), exp(−19.9) | 3 Å value corrected to 8×10⁻⁴ (was 7×10⁻⁴); others yes |
| E calc. 3 | Sħω ≈ 205 meV; 2Sħω = 0.41 eV; free IX at 1.86 eV | 204.5 meV; 409 meV; 1.859 eV | 18.1 × 11.3; 2 × 204.5; 1.45 + 0.409 | yes |
| E calc. 3 | free IX at 1.45 + 0.47 ≈ 1.92 eV by the calculation | 1.92 eV | 1.45 + 0.4719 | yes |
| E calc. 1 | Stokes shift E_st + E_d = 0.47 eV | 0.472 eV (printed); 0.49 ± 0.04 eV from the plot | 70.9 + 401 meV; 1.467 − (1.382 − 0.407) | yes |
| E calc. 1 | relaxed emission 1.38 − 0.40 ≈ 0.98 eV | 0.975 eV from the plot (≈ 0.94 eV if the dotted level at ≈ 1.34 eV is used) | 600 dpi crop of Fig. 3d: 0 eV at y = 586 px, 1 eV at 267 px; excited-state minimum at 145 px, ground state at Q = 3.2 at 456 px | yes |
| E calc. 6 | ground-state ħω ≈ 18 meV from E = 0.40 eV at Q = 3.15 Å amu^½; S ≈ 22; 21.9 meV for S = 18.3 | 18.4 meV; S = 401/18.4 = 21.8; 401/18.3 = 21.9 meV; ratios to 11.3 meV: 1.62 and 1.94 | ω² = 2E/Q², E = 0.40 eV = 6.41×10⁻²⁰ J, Q = 3.15×10⁻¹⁰ m × (1.6605×10⁻²⁷ kg)^½ = 1.284×10⁻²³; ω = 2.79×10¹³ s⁻¹; ħω = 2.94×10⁻²¹ J | yes |
| E calc. 4 | ħω/2k_B ≈ 66 K | 65.6 K | 11.3 meV/(2 × 0.08617 meV/K) | yes |
| E calc. 4 | fit of Fig. 3e: S = 17.5 ± 2.4, ħω = 11.6 ± 1.4 meV, correlation −0.998 | S = 18.2 ± 2.5, ħω = 11.2 ± 1.4 meV, correlation −0.998 (my own digitization of the 11 points; paper 18.1 ± 2.6 and 11.3) | least-squares fit of 2.36√S ħω √coth(ħω/2k_BT), 80–180 K | yes |
| E calc. 4 | S for fixed ħω = 8, 11.3, 15, 20, 30 meV: 26.6, 18.1, 12.8, 8.8, 4.8 | 26.4, 18.0, 12.8, 8.7, 4.7 | same fit, ħω fixed | yes |
| E calc. 4 | acceptable fits (rms ≤ 1.3 × best): ħω = 8–15 meV, S = 13–27 | 7.5–14 meV, S = 14–28 | scan of ħω | yes within digitizing noise |
| E calc. 5 | straight line rms 2.0 meV; LO form 1.8 meV; printed model 2.3 meV | 1.95; 1.80; 2.20 meV | line 0.547 meV/K × T + 94 meV; Γ0 + Γ_LO/(e^{ħω/kT} − 1) with ħω = 17 meV; printed model | yes: the straight line and the LO form fit as well as the printed model |
| Group C, Fig. 2a | integrated IX / monolayer (X0 + X−) = 10.8 ± 1.5 | 11.7 (11.5 to 11.8 for cuts at 1.55–1.59 eV; ±1) | IX band 1.17–1.59 eV: 2.94×10⁵ meV·counts; monolayer lines 1.55–1.71 eV: 2.49×10⁴ | yes (my value is 8% higher, inside the review's interval) |
| Group C, Fig. 2c | at 4.47 µW IX ≈ 23%, X_A ≈ 0.63%, ratio 36 | 23.1%, 0.64%, ratio 36.0 | marker centres in the vector data, log axes calibrated on the ticks | yes |
| Group C | f = 36/10.8 = 3.3 (2.5–4.6) | 3.1 (2.7–3.4 with my R) | 36.0/11.7 | yes |
| Group C | PLQY_IX for f = 1, 1.8, 3.3, 6, 10 at 0.63% and R = 10.8: 6.8, 12, 22, 41, 68% | 6.8, 12.3, 22.5, 40.8, 68.0% | 0.63 × 10.8 × f; the 35–38% headline values need f ≈ 5.4 | yes |
| D-01, Fig. 2d | bilayer integrated ratio MoSe2/PEA over WSe2/MoSe2 (÷6) = 36 (28–45) | 31 (29–34 over the cuts 1.54–1.57 eV and 1.45–1.54 eV) | 2.56–2.71×10⁵ meV·counts (blue) over 8.0–8.8×10³ (red/6) | yes, within the review's interval (my central value is 14% lower) |
| D-02, Fig. 2e | 255 at 12.2 µW; maximum 298 at 4.3 µW; 116 at 140 µW | 250 at 12.5 µW; 288 at 4.5 µW; 116 at 139 µW | marker centres, log axes calibrated on the ticks | yes (text: "approximately 300") |
| D-02 | correction factor ≈ 7 (5–9) between raw and plotted ratio | 8.1 (7.4–8.6) | 250/31 | yes |
| D-02 | generation ratios 1, 3.5, 7, 14 give 36, 130, 255, 500 | 36, 126, 252, 504 | 36 × (1, 3.5, 7, 14) | yes |
| D-02 | ratio falls ≈ 2.6 times from 4 to 140 µW | 2.5 | 288/116 | yes |
| D-01, Fig. 2d | trilayer band at 1.40 eV ≈ 2.5 times the level at 1.47 eV; ≈ 4 times the WSe2/MoSe2 IX | 2.6 (1067 against 412 plot units at 1.398 and 1.46 eV); 4.0 (355 against 88 counts) | vector data, orange ÷ 3, red ÷ 6 | yes |
| C-04 | IX falls ≈ 4.7 times (38% to 8%), X_A ≈ 1.4 times | 4.7 (37.8% to 8.1%); 1.36 (0.72% to 0.53%) | Fig. 2c markers | yes |
| C-01 | IX FWHM 144 ± 10 (Fig. 2a), 121 ± 8 (Fig. 2d), 139 ± 4 meV (Fig. 3e at 80 K) | 140 (peak at 1.433 eV), 117, 138 meV | FWHM from the vector paths and the digitized point | yes |
| B-03 (group B), 05_methods, synthesis §2 | intralayer MoSe2 emission in the heterostructure weaker "roughly 7–10 times" | 4–6 times (X0 peak 824 against 140–200 counts above the IX tail); ≈ 4 in integrated area (24,300 against 6,400 meV·counts, tail by a log-linear extrapolation) | monolayer vs heterostructure lines in Fig. 2a | NO: corrected to 4–6 times (the 7–10 did not follow from the counts the review quoted, 800 and 120–150; 7–10% of the IX height was probably meant) |
| Registry header | 48 claims | 50 | 5+10+10+5+12+4+4 | NO: corrected to 50 |

Figure readings on which Major findings rest, looked at again:

- Fig. 3d (E-01, I-3): the curves share one energy axis (0, 1, 2 eV ticks); excited state ≈ 1.47 eV at Q = 0, minimum ≈ 1.38 eV at Q ≈ 3.2, ground state 0 at Q = 0 and ≈ 0.41 eV at Q ≈ 3.2. No other reference for either curve is named in the caption or the text, and the vertical gap at Q = 0 (1.47 eV) equals the observed band, so the plotted zero cannot be a different reference without making the vertical IX energy something else. Relaxed emission is therefore ≈ 0.94–0.98 eV by the printed figure. Confirmed.
- Fig. 3e (E-01, E-07): my own digitization reproduces the printed fit; a straight line, an LO-phonon form and the printed model all describe the 11 points to within 1.8–2.2 meV. Confirmed.
- Fig. 2d, trilayer region (D-01): the orange trace peaks at 1.398 eV (≈ 355 counts) and falls monotonically to a flat shoulder at 1.45–1.47 eV (≈ 135 counts, 2.6 times lower). A two-component description (scaled copies of the WSe2/MoSe2 and MoSe2/PEA traces, shifts free) is degenerate: the best fits (rms 18 plot units) give IX_T/P/IX_T/T ≈ 0.4, a poorer one 1.1; none gives IX_T/P clearly dominant. The review's reading holds, with "shoulder" correct.
- Fig. 1f circled region (B-08): at 3× zoom the circle holds a faint whitish patch of the same contrast as the diagonal stripes in the upper right of the panel, with the X_C label beside it at ≈ 2.45 eV; no resolved bleach. Confirmed.
- Fig. 4a (F-02): not re-derived beyond a visual check; the monolayer WSe2 lines are ≈ 100–200 counts and narrow against the 900-count, ≈ 200 meV wide WSe2/PEA band, so a raw integrated ratio of the order of 40 holds.

## 3. Quotations

All 50 claim texts were matched against `paper.txt` mechanically (`build_claims.py --paper`: 48 exact, 2 not found) and their locations were checked page by page with a script that splits the text at the "n / 15" labels (the label sits at the foot of each page; the abstract is on p. 2). The two misses, A-03 and E-05, are line-break hyphenation: the PDF line ends with "high-" and "lattice-" and continues with "efficiency" and "deformation"; both are real compound hyphens (the paper writes "lattice-deformation energy" in the Fig. 3 legend). Confirmed by hand. All "Location" fields were consistent with the page where the sentence stands; the exception is the extraction table, which gave the abstract as p. 1 (it is on p. 2) and ref_6.md, which put "large binding energies" on p. 1 (p. 2): both corrected.

All other quoted strings in phases 0–6 were compared (by script, then by hand for the misses) with the paper and with the opened sources. These were not verbatim and were fixed: "can only arise from hole transfer" (paper: "can only arise from the transfer of photogenerated holes"); "consistent with previous reports" (paper: "the previous reports", three places); "long-edge aligned" (paper: "long-edge alignment", two places); "indicating self-trapping" (paper: "indicating the formation of self-trapped IXs"); "clean interface" (paper: "clean heterointerface"); "diverse wavelengths", "always bright" (own phrases, quote marks removed); a heading in section 3 that put a paraphrase in quotes; the Jiang quotation in ref_7.md (now the full sentence). Source quotations in citations.json were checked against the text I downloaded (all present).

## 4. Consistency

`claims.json` was rebuilt with `build_claims.py --write` after the changes below. Verdict, severity, confidence and tier agree for all 50 claims between their scrutiny blocks, Appendix A of the synthesis (checked row by row by a script) and `claims.json`. Group summary counts agree with the blocks for all seven groups (F corrected, see section 6). Each Major claim appears in exactly one issue heading of section 3.2 (I-1: C-03, C-06, C-07, C-08, F-02; I-2: D-02, D-03; I-3: E-01, E-11, F-03; I-4: E-02; I-5: F-01); B-05 was removed from the I-3 heading when its severity was lowered. Before Phase 7 the registry header said 48 claims and Phase 7 found 50. Section 9 of the synthesis agrees with the claim blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | The sentence uses the standard uniformity criterion of the paper's ref. 6, which says a defect origin "would result in sample-dependent XI properties with non-uniform spatial dependence"; the IX assignment rests on lifetime, intralayer quenching and power shift as well, and the paper itself proposes a localized state | partly (B-03 is Supported on those tests; I-3(c) carries the trap alternative) | severity lowered Major → Minor | p. 3 (map, TRPL, power dependence, TA) with Figs. 1e, 2a, 2b; the conclusion that the band is interlayer emission stands as written, and whether it is free, trapped or trap-mediated is carried by E-01 (Major) |
| C-03 | PLQY is measured per absorbed photon with a calibrated set-up (Note 2, collection efficiency measured, p. 11); the same-device raw ratio (Fig. 2a) already shows an order of magnitude and the three Fig. 2 panels agree | yes (group C cross-check; sensitivity table) | none; Cannot Evaluate kept | method and uncertainty are not in the main text (p. 4, p. 8); the raw 11.7× needs a ×3.1 correction to reach the stated 23% at 4.47 µW |
| C-06 | The average over 34 devices is stated with its unit of replication and agrees with the single-device curve (33% at 1 µW) | yes | none; Cannot Evaluate kept (the main text holds a cross-check, not a basis for a different verdict: the claim is the absolute value, which cannot be reached without Note 2) | Fig. 2f, p. 5 |
| C-07 | A ratio of two values measured the same way is insensitive to systematic errors | yes (the absorption and collection differ between the two regions, which is what the ×3 correction is) | none; Cannot Evaluate kept. A narrower statement (about 12× in raw integrated PL in one device) exists but is a different quantity from the PLQY ratio the claim states | Fig. 2a, p. 4 |
| C-08 | The best device is shown in Fig. S11; 13 of 34 above 40% is a count from Fig. 2f | yes | none | Fig. 2f; Fig. S11 not supplied |
| D-02 | A second device gives ≈ 160; the effective ratio accounts for absorption and charge-transfer competition, which any comparison of stacks needs | yes (group D sensitivity) | none; Cannot Evaluate kept | p. 4–5 text; raw ratio 31–36 (Fig. 2d); the plotted values are ≈ 8 times larger by a model in Note 3 |
| D-03 | The comparison is within one device; p. 2 itself says TMD/TMD IX needs encapsulation, annealing and alignment, so unprepared stacks are the norm | yes (I-2) | none | the same p. 2 sentence is the review's point: the contrast measures preparation as well as momentum character; the conclusion survives only for the authors' own stacks |
| E-01 | Fig. 3d is a calculated ROKS diagram whose absolute energies are not expected to match; the width, S ≈ 18 and the calculated localization are three independent signs | partly: the review states the paper does not compare emission energies; Phase 7 added the check of the energy zero | none; Major kept | p. 6: the paper itself reports E_st + E_d = 0.47 eV, a calculated Stokes shift for which no absorption/emission pair is shown, while the observed band (1.43–1.47 eV, Figs. 1d, 2a) sits at the calculated free-IX energy; "We suggest" hedges the abstract but p. 6 concludes "consistently support the self-trapped IX picture" |
| E-02 | Real-space localization implies momentum-space delocalization (an uncertainty-principle statement), and the p. 6 text calls it a "plausible explanation" | yes | none; Major kept | p. 6, "Taken together … enables efficient broadband radiative emission from otherwise momentum-indirect IXs" goes beyond "plausible" |
| E-11 | ħω = 11.3 meV matches the Pb–I mode of ref. 37 and 29.4 meV matches TMD optical phonons, in one device | yes (E-10, E-09) | none | ħω is 99.8% correlated with S (acceptable range 7.5–14 meV, my fit); a straight line fits as well (Fig. 3e) |
| F-01 | The caption says "representative"; "universal" is hedged by "suggest" | yes | none; Major kept | p. 7 text ("consistently observed across all", "is universal") goes beyond the caption's "representative" device |
| F-02 | Fig. 4a shows the bands and Fig. 4b the values | yes in part | verdict changed Cannot Evaluate → Partially Supported (confidence Low → Medium); severity Major kept | Fig. 4a, 4b, p. 7: the ordering IX > monolayer is shown in the main text (counts and PLQY), so a narrower statement can be judged; "consistently" (one device each) and the absolute values cannot; the conclusion about generality is F-01's |
| F-03 | The bands are broad (≥ 100 meV) like the MoSe2/PEA band | yes | none | Fig. 4a: broadness alone does not distinguish self-trapping (E-01) |

Whether Cannot Evaluate with a stated severity is the right use of the rubric for C-03, C-06, C-07, C-08 and D-02: yes. The rubric names missing supplementary material as the case for Cannot Evaluate, and these claims are numerical values whose derivation is stated only in Supplementary Notes 2 and 3. The main text offers consistency checks (which pass) and a narrower comparison (raw ratios of 11.7 and 31), but not a basis to confirm, narrow or contradict the stated values; Major is correct because, if the finding is right, a headline claim (C-06, C-07, D-03) has to be narrowed. F-02 is different, because its content is an ordering that Fig. 4a and 4b show in the main text, so its verdict was changed. No Critical severity, and no Contradicted verdict, exists, so no unverified source carries one.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-05 rated Major although the paper's sentence is the uniformity criterion of ref. 6 and no conclusion changes when it is narrowed | severity Minor, with the reasoning in the block; removed from the I-3 heading, added to section 4 | 03_scrutiny/group_B.md, 06_synthesis.md, claims.json | B-05 | severity Major → Minor |
| 2 | F-02 judged Cannot Evaluate although Fig. 4a/4b show the ordering | Partially Supported, Medium; group F summary recounted | 03_scrutiny/group_F.md, 06_synthesis.md, claims.json | F-02 | yes (Cannot Evaluate → Partially Supported) |
| 3 | Intralayer quenching "7–10 times" does not follow from the counts quoted (800 and 120–150) or from my reading | 4–6 times | 03_scrutiny/group_B.md (B-03), 05_methods.md, 06_synthesis.md | B-03 (still Supported) | no |
| 4 | Phase 1 said no Crossref record carries a notice; ref. 11 carries a correction notice | stated in 01 and 06, entry C-025 notes it | 01_checklist_and_references.md, 06_synthesis.md, citations.json | none | no |
| 5 | Jiang et al.: conditions recorded as "up to −3 T"; µs component is a dark-exciton signature at 2.3 K and ±7 T | corrected in ref_7.md and B-07; C-004 status corrected | 04_references/ref_7.md, 03_scrutiny/group_B.md, 06_synthesis.md, citations.json | B-07, A-01 (still Supported) | no |
| 6 | Registry header said 48 claims | 50 | 02_claims_registry.md | — | no |
| 7 | 3 Å Gaussian weight 7×10⁻⁴ (is 7.6×10⁻⁴) | 8×10⁻⁴ | 03_scrutiny/group_E.md, 06_synthesis.md | E-02 | no |
| 8 | B-06: density must rise "2–20×" (is 1.5–30×), upper density 1×10¹² (is 1.2×10¹²) | corrected | 03_scrutiny/group_B.md | B-06 | no |
| 9 | Page labels: abstract given as p. 1 (extraction), "large binding energies" as p. 1 (ref_6.md) | p. 2 | 00_extraction.md, 04_references/ref_6.md | — | no |
| 10 | Quotation marks around paraphrases (section 3) | exact words or no quotes | 01, 00, group_A, C, E, F, ref_7, 06 | — | no |
| 11 | E-01: energy zero of Fig. 3d not discussed; E-06: 2Sħω ≈ E_d not mentioned | notes added (Phase 7 check) | 03_scrutiny/group_E.md, 06_synthesis.md | E-01, E-06 | no |
| 12 | ref_6.md "sublinear power dependence" (Rivera reports saturation) | "saturating power dependence" | 04_references/ref_6.md | — | no |
| 13 | Sources cited only in the Phase 1 triage had no entry in the citations table | C-019 to C-042 added, Appendix B extended | citations.json, 06_synthesis.md | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error: "−3 T" and "7–10 times" no longer occur, and the Phase 1 statements that no record carries a notice were replaced.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (A-04, and part of the support for B-03, not needed for it); C-008 (E-10, E-11); C-009 (E-02, E-01); C-010, C-011 (C-02 "consistent with the previous reports"); C-012, C-013 (A-02); C-014, C-015 (E-03, E-12); C-016 to C-018 (checklist items P-27 to P-29, B-10); and the 24 background references C-019 to C-042 (record check only). No Critical severity or Contradicted verdict exists, so none rests on an unverified source. Five sources are confirmed (C-001, C-002, C-003, C-005, C-006) and one corrected (C-004).
