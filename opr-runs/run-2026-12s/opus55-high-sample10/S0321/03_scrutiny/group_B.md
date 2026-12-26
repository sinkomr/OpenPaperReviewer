# Group B: Transverse observations (Sec. III A)

Values read from Figs. 1 and 2 cropped at 400 dpi (00_extraction.md §3). Reading uncertainty ±0.1 meV for energies, ±0.05k for intensities, ±0.1 meV for widths. Geometry check (calculation, assuming ErFeO3 Pbnm lattice parameters a ≈ 5.26 Å, c ≈ 7.59 Å, which the paper does not give): |Q(2,0,4)| = 2π·[(2/a)² + (4/c)²]^½ = 4.08 Å⁻¹; along (2+q, 0, 4−q), |Q| = 4.09, 4.10, 4.12, 4.14, 4.16 Å⁻¹ for q = 0.1…0.5. The direction (1,0,−1) makes an angle of 89° with Q (cos = 0.019), so the scan is truly transverse and |Q| changes by less than 2%. The Er3+ magnetic form factor and any |Q|² phonon prefactor are therefore essentially constant along this path, so they cannot cause the q dependences discussed below.

### B-01: TA phonon assignment

**Check.** The strongest peak disperses from ≈3.25 meV (q = 0.1) to ≈9.75 meV (q = 0.5) at 300 K (Fig. 2a), and its intensity falls with q (Fig. 1). For q ⊥ Q the neutron cross-section selects modes polarized along Q and propagating ⊥ Q, i.e. transverse modes, so the geometry allows the assignment. An initial slope of 3.25 meV over |q| = 0.145 Å⁻¹ gives v ≈ 3.4 km/s (calculation, v = E/(ħ|q|)), which is a typical oxide TA velocity.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1, 2a
- **Summary:** Dispersing, intense mode in a q ⊥ Q scan with v ≈ 3.4 km/s is a TA phonon.

### B-02: Two weakly dispersing CF peaks at 300 K

**Check.** At 300 K Fig. 2a gives the first CF at ≈5.0–5.35 meV and the second at ≈12.0–12.7 meV, with little q dependence. This matches the cited scheme (5.79 and 13.43 meV calculated, [C-001]) and A-04. "5.5 meV" is ≈0.2–0.5 meV above the fitted values; this is within what "approximately" allows.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1a, Fig. 2a; C-001
- **Summary:** Fitted 300 K energies ≈5.2 and ≈12.0–12.7 meV match the known first two Er3+ CF levels.

### B-03: Softening and narrowing of the second CF at 300 K

**Claim (verbatim).** "the second CF excitation undergoes a noticeable softening for q ≥ 0.3, shifting from approximately 12.5 meV to 11.8 meV at q = 0.5. Simultaneously, its linewidth becomes narrower." (p. 4–5)

**Internal evidence.** Fig. 2a (300 K, blue triangles): 12.7, 12.7, 12.7 meV at q = 0.1–0.3, then 12.0 (q = 0.4) and 12.1 (q = 0.5). The softening is ≈0.6 ± 0.15 meV. It begins at q = 0.4, not 0.3, and ends at 12.1, not 11.8 meV: a 0.3 meV mismatch, larger than the reading uncertainty. The width (Fig. 2c) falls from 4.7 (q = 0.3) to 3.2 meV (q = 0.5), but the error bars span ≈3.9–5.5 and ≈2.7–3.8 meV, so the narrowing is about 1–2σ. The text gives no uncertainty.

**Literature.** Not applicable.

**Alternatives.** A fit artefact from the TA peak approaching (8.85–9.75 meV at q = 0.4–0.5) and overlapping the low-energy side of a 3–4 meV-wide CF line could pull the fitted centre down. The fit model is not described (P-2, P-10).

**Standard practice.** Uncertainties on the fitted energies in the text (P-3), and a check that the shift survives a change of fit model (P-10).

**Strongest reading.** At 300 K the fitted second-CF energy is ≈0.6 meV lower at q = 0.4–0.5 than at q ≤ 0.3. The linewidth reduction is within about 2σ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 2c (300 K)
- **Would settle it:** Fitted energies with uncertainties at finer q steps (0.3–0.5), and the shift's stability when the TA peak width or position is constrained.
- **Summary:** The shift is ≈0.6 meV, starting at q = 0.4 and ending at 12.1 meV (not 11.8); the narrowing is within ≈2σ.

### B-04: Second CF interacts with the TA branch at 300 K

**Claim (verbatim).** "These observations suggest an interaction between the second CF excitation and the TA phonon branch in this momentum range." (p. 5)

**Internal evidence.** Rests on B-03. At q = 0.4–0.5 the TA (8.85–9.75 meV) lies 2.3–3.2 meV below the CF (12.0–12.1 meV).

**Literature.** The theoretical basis cited [2] could not be read beyond its record [C-006]. The benchmark CeAuAl3 study fits a coupled Hamiltonian to the anticrossing branches [C-003].

**Alternatives.** Calculation: for two coupled modes with E_CF > E_ph, second-order perturbation theory shifts the upper level by +g²/(E_CF − E_ph). A TA branch approaching from below therefore pushes the CF level up, but the observed shift is down. A downward shift needs a partner above 12 meV. Fig. 5a shows weak calculated branches near 10–13 meV at |q| ≈ 0.3–0.5, which could be one; the TA branch cannot be. A fit artefact (B-03) is also open.

**Standard practice.** A coupled-mode fit (P-25) would decide which branch couples and with what g.

**Strongest reading.** A q-dependent shift of the second CF at q = 0.4–0.5 is consistent with coupling to some lattice mode. Its sign does not fit simple repulsion from the TA branch below it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; Fig. 5a
- **Would settle it:** A coupled-mode fit including all calculated branches within ±5 meV, giving the partner mode and the coupling constant.
- **Summary:** Some interaction is possible, but the downward shift is opposite to the repulsion expected from the TA branch lying below.

### B-05: Thermal population strongly suppresses CF transitions at 650/750 K

**Claim (verbatim).** "At 650 K and 750 K, thermal population effects strongly suppress the intrinsic CF transitions, while the TA phonon intensity increases substantially." (p. 5)

**Internal evidence.** No thermal factor is computed in the paper (P-24).

Calculation, ground-doublet population: p₀(T) = 1/Σᵢ exp(−Eᵢ/k_BT). I take the five Er3+ doublets listed in [C-001] (0, 5.79, 13.43, 20.47, 25.64 meV) and put the remaining three doublets, which that table does not list, between 30 and 200 meV. With k_BT = 25.9, 56.0 and 64.6 meV at 300, 650 and 750 K, p₀(650)/p₀(300) = 0.70–0.79 and p₀(750)/p₀(300) = 0.66–0.76. If the upper three doublets are removed altogether, the ratios are 0.80 and 0.78. The ground-state transitions should therefore weaken by only ≈20–34%, which is not "strongly suppress". Calculation, TA phonon: the Bose factor n+1 for 8–10 meV phonons rises by 1.97–2.00× (650 K) and 2.25–2.29× (750 K) over 300 K, so "increases substantially" is right.

**Literature.** CF scheme from [C-001]. Detailed-balance and thermal-occupation weighting of CF intensities, as in the benchmark study [C-003].

**Alternatives.** Thermal broadening of CF lines, which reduces peak height without removing weight, could make lines look suppressed. That is a different effect from population.

**Standard practice.** Compute the expected intensity from the CF scheme at each temperature (P-24).

**Strongest reading.** Thermal population lowers the ground-state CF intensity by ≈20–34% between 300 and 650/750 K, and the phonon intensity roughly doubles.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III A p. 5; C-001
- **Would settle it:** The calculated CF intensities at 300, 650 and 750 K from the full CF scheme of [14], compared with Fig. 2b.
- **Summary:** The expected reduction from thermal population is only ≈20–34%, so the "strong suppression" premise behind E-04 is overstated; the phonon doubling is right.

### B-06: First CF disappears at high T due to thermal effects

**Claim (verbatim).** "The main thermal impact causes the disappearance of the first CF excitation peak at 5.5 meV at these two temperatures." (p. 5)

**Internal evidence.** No first-CF peak is visible near 5 meV in Fig. 1b,c at q ≥ 0.3, and Fig. 2a has no first-CF points at 650/750 K, so the disappearance holds along the transverse path. Along the longitudinal path at the same temperatures, however, the first CF is fitted at ≈5.3–5.5 meV at q = 0.2 (Fig. 4a). Population is a single-ion effect and does not depend on q, so it cannot make the line vanish along one path and not the other. The population reduction is also only ≈20–34% (B-05).

**Literature.** C-001 (level scheme).

**Alternatives.** Broadening (thermal or exchange-related), overlap with the TA peak (5.75 meV at q = 0.2), or a fit choice not to include the peak (P-21).

**Standard practice.** P-24: thermal factors computed. P-21: disclose which peaks were included in the fits.

**Strongest reading.** Along the transverse path the first CF is not resolved at 650/750 K. The cause is not shown, and population alone does not account for it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, 1c; Fig. 2a; Fig. 4a (q = 0.2)
- **Would settle it:** Fits with a first-CF component of fixed energy at 650/750 K, giving an upper bound on its intensity, compared with the expected thermal factor.
- **Summary:** The first CF vanishes along the transverse path but is still seen along the longitudinal path at the same temperature, so thermal population is not the main cause.

### B-07: Second CF hardly seen at q = 0.1–0.2 at high T

**Claim (verbatim).** "For the second CF excitation, the peak is hardly to be seen at the low q range (q = 0.1 and 0.2)." (p. 5)

**Internal evidence.** In Fig. 1b,c no distinct peak stands out near 11–12 meV at q = 0.1 (and q = 0.2 at 750 K). Yet the fits return a second-CF component there whose fitted intensity equals or exceeds the 300 K value: 2.66k (650 K, q = 0.1), 2.11k and 2.61k (750 K, q = 0.1 and 0.2), against 1.56k and 2.42k at 300 K (Fig. 2b). Its width is 5.6–6.2 meV (Fig. 2c). At 650 K no q = 0.2 scan is shown, although the Fig. 1b legend lists one. So the low-q line is broad, not missing.

**Alternatives.** Not applicable.

**Standard practice.** P-17 (figures match text), P-21 (which scans are shown).

**Strongest reading.** At q = 0.1–0.2 and high T the second CF forms no distinct peak; the fits assign it a broad component of comparable or greater weight than at 300 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, 1c; Fig. 2b, 2c (q = 0.1, 0.2)
- **Would settle it:** The q = 0.2, 650 K scan, and fitted intensities with the fit model stated.
- **Summary:** No sharp peak is seen at low q, but the fits find a broad component of undiminished weight; the 650 K q = 0.2 scan is not shown.

### B-08: Well-defined excitation near 11.8 meV at q = 0.3–0.5

**Claim (verbatim).** "a well-defined excitation remains visible near 11.8 meV for q = 0.3 ~ 0.5 at 650 K and for q = 0.4 and 0.5 at 750 K." (p. 5)

**Internal evidence.** Peaks are visible at q = 0.4–0.5 at both temperatures (Fig. 1b,c). At q = 0.3, 650 K, only a weak hump of ≈0.2k above background appears near 11 meV. The fitted energies are 11.1, 11.1 and 11.55 meV (650 K, q = 0.3–0.5) and 10.9 and 11.3 meV (750 K, q = 0.4–0.5) (Fig. 2a), i.e. 0.25–0.9 meV below "11.8".

**Strongest reading.** A peak at ≈10.9–11.6 meV is clearly visible at q = 0.4–0.5 at 650 and 750 K, and weakly at q = 0.3, 650 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1b, 1c; Fig. 2a
- **Would settle it:** Text values taken from the fits, with uncertainties.
- **Summary:** The peak is visible, but at 10.9–11.6 meV rather than 11.8, and only weakly at q = 0.3.

### B-09: High-T peak sharper and more intense than at 300 K

**Claim (verbatim).** "Remarkably, this peak becomes sharper and more intense than that observed at 300 K." (p. 5)

**Internal evidence.** Sharper: fitted widths at q = 0.3–0.5 are 2.1, 1.4 and 1.5 meV (650 K) and 2.15, 1.9 and 1.5 meV (750 K), against 4.7, 4.4 and 3.2 meV at 300 K (Fig. 2c), a factor of 2–3. More intense: in the raw scans at q = 0.5 the peak rises ≈0.6k above background at 650 K against ≈0.3k at 300 K (Fig. 1), so it is taller. The fitted "intensities" (Fig. 2b) are lower. Calculation of ratios to 300 K at q = 0.3, 0.4, 0.5: 650 K gives 1.16/2.35 = 0.49, 1.45/2.51 = 0.58, 1.61/2.38 = 0.68; 750 K gives 0.60/2.35 = 0.26, 1.27/2.51 = 0.51, 1.54/2.38 = 0.65. Intensity ÷ width (a height proxy) gives 650/300 ratios of 1.1–1.8, matching the raw scans, so Fig. 2b most likely plots integrated intensity; if it plots amplitude, the claim fails outright (Q-2).

**Literature.** C-001: the ratios are at or below the 0.66–0.80 that population predicts (B-05).

**Alternatives.** Narrowing alone accounts for the greater height. Narrowing can come from losing the internal-field splitting of the Er levels as Fe order weakens near the stated 670 K (650 K is at T/T_N ≈ 0.97; [C-001] reports that internal fields shift and split the Er3+ peaks). Widths near 1.5 meV may be resolution-limited (P-26).

**Standard practice.** P-24 (thermal factors), P-26 (resolution), and a definition of "intensity" in Fig. 2b.

**Strongest reading.** At q = 0.3–0.5 the high-T peak is 2–3× narrower and taller than at 300 K, but carries 30–75% less fitted intensity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1; Fig. 2b; Fig. 2c; C-001
- **Would settle it:** Integrated intensities (with definition and resolution) at all three temperatures, compared with the calculated thermal factor.
- **Summary:** Sharper and taller, yes, but its fitted intensity is 0.26–0.68 of the 300 K value, so it is not more intense in spectral weight.

### B-10: Momentum dependence beyond thermal effects, consistent with coupling

**Claim (verbatim).** "Such momentum-dependent behaviour cannot be explained by thermal effects alone and is consistent with enhanced CF-phonon coupling when the phonon and CF excitation energies become comparable." (p. 5)

**Internal evidence.** At 650/750 K the second-CF component is broad (5.6–6.2 meV) at q = 0.1–0.2 and narrow (1.4–2.2 meV) at q ≥ 0.3 (Fig. 2c). Population and form factor are q-independent on this path (header), so the first half of the claim holds. On "energies comparable": the TA–CF gap at the narrow points is 2.2–4.1 meV, similar to the 2.3–3.2 meV gap at 300 K, q = 0.4–0.5, where no such narrowing occurred.

**Literature.** Benchmark practice compares several Brillouin zones and temperatures to separate nuclear from magnetic contributions [C-003].

**Alternatives.** (i) A phonon: Fig. 5a shows weak calculated branches near 10–13 meV at |q| ≈ 0.3–0.5, with q-dependent structure factor and a Bose factor that doubles at high T; ≈1.5 meV is a typical resolution-limited phonon width. Nothing tests whether the narrow peak is magnetic or nuclear. (ii) The q-independent part (≈11.4–11.5 meV already at q = 0.1, TA at ≈4 meV) is a temperature effect, plausibly from the Fe-order change near 670 K acting through internal fields [C-001].

**Standard practice.** P-23 (magnetic vs nuclear origin from Q dependence across zones), P-30 (internal field), P-25 (model).

**Strongest reading.** The q dependence of the ≈11 meV line shape at high T is not a population or form-factor effect. Whether it is a CF-phonon hybrid or a separate phonon branch is untested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 2c; Fig. 5a; C-003; C-001
- **Would settle it:** The same scans in a second Brillouin zone at a different |Q| (e.g. (4,0,2) or (1,0,1)), or with polarization analysis, to show whether the narrow ≈11 meV peak follows the Er3+ form factor or |Q|² phonon scaling.
- **Summary:** The q dependence is real and not thermal, but a phonon origin of the narrow ≈11 meV peak is not excluded and the "energies comparable" condition does not discriminate.

### B-11: Weak positive dispersion of the second CF at high T

**Claim (verbatim).** "In this range, the CF excitation develops a weak but distinct dispersion that follows the trend of the TA phonon dispersion (Fig. 2(a)). In particular, the CF peak centre at q = 0.5 slightly higher in energy than that at q = 0.4" (p. 5)

**Internal evidence.** Fig. 2a second-CF energies at 650 K are 11.07 (q = 0.3), 11.12 (0.4) and 11.55 meV (0.5); at 750 K they are 11.2, 10.86 and 11.34 meV. Error bars ≈±0.1–0.2 meV. From q = 0.4 to 0.5 the CF rises +0.43 (650 K) and +0.48 meV (750 K), against ≈+0.9 meV for the TA; from q = 0.3 to 0.4 it is flat (650 K) or falls 0.34 meV (750 K) while the TA rises ≈1.4 meV. The q = 0.5 value equals the q = 0.1 value (11.48, 11.43 meV), where the TA is far away.

**Alternatives.** A fit interaction with the TA peak 2 meV below at q = 0.5. Scatter of ≈0.3 meV among points (the 750 K series is non-monotonic).

**Standard practice.** P-3 and P-20: uncertainties and effect size relative to them.

**Strongest reading.** At 650 and 750 K the fitted energy at q = 0.5 is ≈0.45 meV above that at q = 0.4, a ≈2σ step between two points; the paper's "q > 0.3" region contains only this step. Including q = 0.3 there is no monotonic dispersion following the TA, and the q = 0.5 value equals the low-q value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a (650, 750 K)
- **Would settle it:** Finer q steps from 0.3 to 0.5 with stated energy uncertainties.
- **Summary:** Only the single q = 0.4→0.5 step rises (≈0.45 meV); over q = 0.3–0.5 the energy does not follow the TA, and at q = 0.5 it equals its q = 0.1 value.

## Group B summary

- Verdicts: 3 Supported, 8 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05, B-09, B-10, B-11 (C, E)
- Registry changes made in this phase: none
