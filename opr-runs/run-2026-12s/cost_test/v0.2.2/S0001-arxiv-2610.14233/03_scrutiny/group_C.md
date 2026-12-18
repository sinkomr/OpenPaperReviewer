# Group C: Weak antilocalization and the HLN analysis

Digitisation used below (redone in Phase 7, replacing the Phase 3 readings): the 2.5 K traces of Fig. 3a (200 °C) and Fig. 3c (100 °C) were read from panels cropped at 400 dpi (purple curve pixels; axes calibrated from the printed tick labels; the cusp centre fitted so that the left and right branches coincide; reading uncertainty about ±0.02 e²/h in ΔG). Both branches (0.05–2 T) were fitted with Eq. (1) as printed (prefactor αe²/(πh), that is −(α/π)[ψ(½ + Bφ/B) − ln(Bφ/B)] + βB² in units of e²/h; own digamma routine), by linear least squares in α and β at each trial Bφ.

### C-01: Cusp in the low-temperature magnetoresistance, WAL, HLN

**Claim (verbatim).** "The magnetoresistance of all samples at T < 10 K characterized by a cusp centered around zero-field is suggestive of weak antilocalization and interpreted in the framework of the Hikami-Larkin-Nagaoka theory in the strong spin-orbit coupling limit." (Abstract)

**Internal evidence.** Fig. 3a–c show a sharp cusp of ΔG(B) at zero field for all three films at 2.5–10 K, with negative magnetoconductance (positive MR), 0.6–0.9 e²/h in size at 2 T and 2.5 K. Converted to resistance, 0.6 e²/h on a sheet conductance of 99 e²/h (ρ = 13 × 10⁻⁴ Ω cm, t = 50 nm, e²/h = 38.7 μS) is a rise of 0.6 % in R at 2 T, in line with the 0.9 % at 2 K and 9 T that the text reports. The claim is hedged ("suggestive of", "interpreted in the framework of").

**Literature.** A cusp in the low-field magnetoconductance with this temperature dependence is the standard signature of WAL in SnTe films (Akiyama C-001, Assaf C-003) and the HLN form is the usual description.

**Alternatives.** Other contributions to a cusp (electron–electron interaction, classical effects of inhomogeneity) are small compared with the observed amplitude at these temperatures; the claim does not attribute the cusp to a particular source of WAL, and attribution is judged under C-07 and G-03.

**Standard practice.** Raw ΔG(B) with fit residuals, field range stated, a check of the fit against a model without β (P-9, P-10, P-24).

**Strongest reading.** All three films show WAL-type magnetoconductance below 10 K that is described by the HLN form.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** All three films show the WAL cusp at 2.5–10 K in Fig. 3a–c, as the claim says.

### C-02: Mean free path and the HLN validity condition

**Claim (verbatim).** "For all three films, Le is in the range of 8-9 nm, corresponding to Btr ~ 4-5 T, well above the 2T field range probed in our magnetoconductance measurements." (Sec. III, p. 10)

**Internal evidence.** B_tr = ħ/(2eL_e²) gives 5.1 T (L_e = 8 nm) and 4.1 T (9 nm): the arithmetic is right. The ratio B_tr/B_max is 2.0–2.6, not "well above" in the sense B_tr ≫ B that the validity condition of the β = 0 form requires; the fits do use β as a free parameter, which is the usual remedy. L_e is stated to be "determined independently from the measured Hall carrier density and mobility" but the formula is not given. A free-electron 3D estimate, L_e = ħ(3π²n)^{1/3}μ/e, with the Fig. 2e–f values at 2.5 K gives 2.2 nm (200 °C), 2.4 nm (150 °C) and 5.3 nm (100 °C): not equal for the three films (n and μ differ by factors 1.8 and 2) and 1.5–4 times smaller than 8–9 nm. A different formula (valley degeneracy, 2D density) would change it; with the paper's inputs and the formula missing it cannot be reproduced. If the free-electron values are the better ones, B_tr is 12–70 T and the validity condition is met more comfortably.

**Standard practice.** Give the formula for L_e, its inputs and uncertainty, and state the fit window (P-2, P-4, P-17).

**Strongest reading.** The validity condition B_tr ≳ 2 × B_max is met on the paper's own numbers, and more easily on a free-electron estimate; the value 8–9 nm (identical for three films) is not reproducible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9–10, Fig. 2e–f
- **Would settle it:** the formula and inputs for L_e, per film.
- **Summary:** B_tr follows from L_e; L_e = 8–9 nm for all films cannot be reproduced, and B_tr is only about twice B_max.

### C-03: Phase-coherence lengths

**Claim (verbatim).** "The 200 °C annealed film exhibits the shortest phase-coherence length decreasing from 123 nm at 2.5 K to 47 nm at 10 K." (Sec. III, p. 10)

**Internal evidence.** Fig. 3d, read at 400 dpi: Lφ(200 °C) = 123 ± 3 nm at 2.5 K and 43 ± 3 nm at 10 K; Fig. 4b gives 120 ± 2 and 40 ± 2 nm. The text value at 10 K (47 nm) is larger than both figures by 4–7 nm, beyond the reading uncertainty of ±3 nm in Fig. 3d (for Fig. 4b, beyond ±2 nm). At 2.5 K the 100 °C film has 134 and the 150 °C film 133 nm: the three films differ by at most 9 % (123 vs 134) at 2.5 K, and by under 5 nm (10 %) above 6 K. The Phase 7 fit of the digitised 2.5 K traces with Eq. (1), free α and β, gives Lφ = 126 nm (200 °C; 124–128 nm over six fit windows) and 146 nm (100 °C; 139–154 nm), within 2 % and 9 % of the reported 123 and 134 nm. In Fig. 3d the dashed power-law curve of the 200 °C film passes 5–7 nm above its 10 K data point, so the text's 47 nm may be the fitted value rather than the plotted one. No uncertainties are given for Lφ.

**Standard practice.** Fit uncertainties on Lφ, and an indication whether a 9 % difference between two films exceeds sample-to-sample variation (P-3, P-20, P-21).

**Strongest reading.** Lφ at 2.5 K is about 120–135 nm in all three films, reproduced by an independent refit within 2 % (200 °C) and 9 % (100 °C); the 200 °C film is the shortest by under 10 %, without error bars.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, Fig. 4b, p. 10
- **Would settle it:** Lφ with fit uncertainties for two or more samples per annealing temperature.
- **Summary:** Lφ values are reproduced by refit within 9 %; the 47 nm at 10 K disagrees with the plotted points and no uncertainties are given.

### C-04: Number of coherent channels, 2α

**Claim (verbatim).** "As shown in Fig. 4(a), the 2α values for the 150 °C and 200 °C annealed samples at 2.5 K are 2.84 and 2.74 respectively. In contrast, the 100 °C annealed sample exhibits a significantly higher 2α of approximately 3.5 at the same temperature." (Sec. III, p. 10)

**Internal evidence.** The values quoted agree with Fig. 4a (2.84, 2.74, 3.50, ±0.03). The scatter of the curves is ±0.1 (for the 100 °C film, 3.30 at 4.5 K and 3.46 at 8 K), so the difference between the 150 and 200 °C films (0.10) is within it, while the gap to the 100 °C film (0.66–0.76) is not. The absolute values are the issue. Eq. (1) as printed gives, for 2α = 2.74, Lφ = 123 nm (Bφ = 0.0109 T) and β = 0: ΔG = −0.31, −0.86, −1.14 and −1.43 e²/h at 0.1, 0.5, 1 and 2 T. The 2.5 K trace of Fig. 3a (200 °C), digitised in Phase 7 at 400 dpi (cusp centre fitted from the symmetry of the two branches), reads −0.163, −0.431, −0.550 and −0.610 e²/h (±0.02); the Phase 3 readings were low by up to 0.06 at 1 and 2 T. At 0.1 T the difference is 0.15 e²/h, where βB² (β ≈ 0.03 e²/h T⁻²) contributes 3 × 10⁻⁴; with the reported α and Lφ and the best β, the rms mismatch over 0.05–2 T is 0.26 e²/h. Fitting the digitised trace with Eq. (1), α, Lφ and β free over 0.05–2 T, gives 2α = 1.37, Lφ = 126 nm, β = 0.028 e²/h T⁻² (200 °C; 1.35–1.38 over six fit windows) and 2α = 1.66, Lφ = 146 nm, β = 0.007 (100 °C; 1.56–1.73), against the reported 2.74 and 3.5: ratios 2.0 and 2.1. A prefactor of half the printed one reproduces the curves with the reported α: −0.16, −0.43, −0.57, −0.72 e²/h (200 °C) and −0.23, −0.59, −0.77, −0.96 (100 °C) at 0.1/0.5/1/2 T, against −0.163, −0.431, −0.550, −0.610 and −0.257, −0.601, −0.774, −0.928 read (differences at 2 T: the βB² term). Whether Eq. (1) is misprinted, the fits used another convention, or α was computed otherwise cannot be told from the paper.

**Literature.** C-001 and C-002 use the same equation with α = −0.5 per channel. Literature values: 2α ≈ 2.2–3.4 in 30–60 nm MBE films (C-003), |α| = 0.51 and 0.34 (C-001), α = −1.67 to −2.13 at 2–3 K (C-002); the reported values and those from Eq. (1) (1.4–1.7) both lie within the spread.

**Strongest reading (authors' reply considered).** The authors could say that Eq. (1) is the standard HLN form and Fig. 4a its fit output. The paper cannot settle that: if the prefactor is misprinted the numbers stand and the equation needs a correction; if not, the numbers are about twice what Eq. (1) gives. The ordering 2α(100 °C) > 2α(150 °C) ≈ 2α(200 °C) (a ratio of about 1.3) stands. The absolute 2α, which the abstract names as an extracted quantity, is undetermined by a factor of about two.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Fig. 3c, Fig. 4a, Eq. (1) p. 8; C-001
- **Would settle it:** the fit code or the fitted curves with parameters, so that Eq. (1) can be checked against Fig. 3.
- **Summary:** Ordering of 2α holds; absolute values are about twice what Eq. (1) as printed gives for the plotted curves.

### C-05: Symplectic class, α = 0.5 per channel, N = 2α

**Check.** C-001 (full text): "The 2D transport of TSS belongs to the symplectic class, giving α = −0.5 per one transport channel"; C-003 (full text): "2α is also equal to the number independent carrier valleys 2α (α=1/2 per valley)". The sign convention differs (the paper's Eq. 1 has a leading minus), consistently.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** C-001 and C-003 give α = 0.5 per channel, so N = 2α.

### C-06: Lower disorder in the 100 °C film explains the larger 2α

**Claim (verbatim).** "The relatively higher value of 2α in the 100 °C film suggests that lower disorder allows a larger number of coherent transport channels to remain effectively independent, consistent with longer phase coherence length observed in this sample." (Sec. III, p. 10)

**Internal evidence.** Disorder is not measured directly, but the paper's Hall mobility (Fig. 2f: 31.5 against 16–17 cm² V⁻¹ s⁻¹ at 2.5 K) and resistivity (Fig. 2a) show weaker scattering in the 100 °C film, which the authors could cite as a measure. The mechanism is not tested: the 100 °C and 150 °C films have equal Lφ at 2.5 K (134 and 133 nm, ±3) but differ in 2α by 0.66 (2.84 against 3.50); the 150 and 200 °C films differ by 9 % in Lφ and 0.1 in 2α. In the paper's structural account the 100 °C film is the least refined (several orientations, Te-rich), at odds with "lower disorder".

**Literature.** C-003 (full text) reports, in its regime-(2) series of (001) MBE films at different Fermi levels, that "2α decreases for increasing L", reasoning that "a longer coherence length should result in stronger valley coupling". That is the opposite trend in a different system and regime: a counter-example, not a refutation.

**Severity (Phase 7).** Rated Major in Phases 3–6, lowered to Minor. The sentence is hedged ("suggests"), is a discussion remark that the abstract does not carry, and the Conclusion (p. 14) reports only the longer Lφ and larger 2α, which stand (C-03, C-04). No headline claim depends on the mechanism; the film with the highest mobility has the largest 2α.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, Fig. 4a, Fig. 2f, p. 10; C-003
- **Would settle it:** 2α against an independent measure of disorder (mobility, L_e) for several samples at each condition, with fit uncertainties.
- **Summary:** The mechanism is untested: the 100 °C and 150 °C films have equal Lφ but different 2α, and C-003 reports the opposite trend in another regime.

### C-07: Weaker valley coupling in the 100 °C film

**Claim (verbatim).** "The 100 °C annealed film exhibits the largest 2α over the measured temperature range, indicating weaker coupling between the Dirac-valley transport channels." (Fig. 4 caption, p. 11)

**Internal evidence.** The valley picture assumes WAL from four Dirac cones on each of two surfaces. The paper does not separate surface from bulk: nominally 50 nm films with n3D = 3–5.5 × 10²⁰ cm⁻³ and sheet conductance 99–359 e²/h (from ρxx and nominal thickness) conduct mostly in the bulk; there is no tilted-field test, thickness series or gating, and Lφ (47–134 nm) is comparable to or larger than the thickness. The paper notes that "a three-dimensional bulk contribution to WAL has also been reported in SnTe thin films" (p. 8). The 10 nm Bi2Te3 buffer is an uncharacterised parallel conductor, not measured alone after the same anneal.

**Literature.** C-001 reduced the bulk hole density (1.1 × 10¹⁸ and 6.5 × 10¹⁹ cm⁻³) and used tilted-field subtraction to isolate 2D surface WAL; C-007 calls probing the surface states by transport "a challenge, because of a high concentration of bulk holes". C-006 finds a 2D WAL component (α = −0.39, Lφ = 331 nm) in a 50 nm MBE Bi2Te3 film on GaAs/ZnSe after subtracting a 3D term; it did not study a 10 nm evaporated buffer on sapphire, so it shows only that Bi2Te3 can give WAL.

**Alternatives.** Bulk 2D WAL with valley multiplicity (up to 2α = 4 for four L valleys; untested), WAL from the buffer or interface, or surface states as claimed; nothing in the paper separates them.

**Strongest reading (authors' reply considered).** The paper acknowledges bulk WAL and calls the fitted quantity "channels", but p. 10 and the Fig. 4 caption read 2α as Dirac valleys. Established: the 100 °C film has the largest effective channel number, by about 25 %; valley coupling of surface states is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, p. 3 (10 nm Bi2Te3), p. 6 (n3D), p. 8; C-001; C-006; C-007
- **Would settle it:** tilted-field and thickness-series WAL, and the buffer alone after the same anneal.
- **Summary:** Surface, 2D-bulk and buffer WAL are not separated, so the valley-coupling reading is not established.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-04, C-07 (D-01, G-01, G-02, G-03)
- Registry changes made in this phase: none
