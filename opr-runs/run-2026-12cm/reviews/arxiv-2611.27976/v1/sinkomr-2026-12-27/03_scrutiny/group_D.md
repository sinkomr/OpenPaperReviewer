# Phase 3: Group D, Bulk fluctuations and fluctuation-dissipation link

### D-01: Peak in S(k)

**Claim (verbatim).** "The structure factor is plotted in Fig. 3a and exhibits a peak at a wavevector ∼ 1/ℓz which grows monotonically with ϵdd." (p. 3; Fig. 3a)

**Internal evidence.** Maxima 8.6, 11.8, 16.8, 21.8 for ε_dd = 0.6 to 1.8, at kℓ_z ≈ 0.45, 0.45, 0.73, 0.81. The growth is monotonic. The peak position is within a factor of about two of 1/ℓ_z and moves with ε_dd.

**Literature.** Fluctuation peaks in dipolar gases were reported by Hertkorn et al. [C-008].

**Alternatives.** The fall at the lowest k can come from the top-hat window and gradient removal; this affects the position of the low-ε_dd maxima.

**Standard practice.** Window and detrending tests (P-10).

**Strongest reading.** As written, with "∼" read loosely.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Summary:** A peak that grows with ε_dd is plainly present.

### D-02: Bulk fluctuations called rotonic

**Claim (verbatim).** "This is accompanied by rotonic density fluctuations across the bulk" (Abstract, p. 1)

**Internal evidence.** The finite-k peak grows with ε_dd (D-01), which a dipolar softening would do. The absolute level is not explained. With the paper's T = 44 nK and η_dd = 4.2, Eqs. (1)–(2) give S ≤ 1.5 at ε_dd = 0.6 and ≤ 4.7 at 1.8, against measured maxima 8.6 and 22. At low k the compressibility relation S(0) = k_BT/(n ∂μ/∂n) gives about 0.6–2 for this gas, against 5–9 measured at kℓ_z ≈ 0.3–0.5 for ε_dd = 0.6. The single-mode form understates softening near the instability [C-006], so the ε_dd = 1.8 comparison is not evidence by itself. At ε_dd = 0.6, where contact repulsion dominates and no roton is expected, the gap is not explained that way.

**Literature.** Hung et al. show that in-situ S(k) contains photon shot noise and aberrations that must be calibrated out [C-007].

**Alternatives.** (1) Imaging noise: no subtraction is described. A k-independent noise cannot by itself make the finite-k peak, but it sets the floor. (2) Non-equilibrium excitations from the 50 ms ramp and 20 ms hold, or trap noise: not tested. (3) Calibration of the fluctuation amplitude under saturated imaging: not described.

**Standard practice.** Noise and response calibration with thermal clouds, and a hold-time test of equilibrium (P-16).

**Strongest reading.** Bulk density fluctuations with a finite-k excess that grows with ε_dd.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; Eqs. (1)-(2); C-006; C-007
- **Would settle it:** Measure the noise and transfer function with a thermal cloud, and S(k) versus hold time.
- **Summary:** The growth with ε_dd is shown; the level at weak dipolar strength is several times the equilibrium estimate and unexplained.

### D-03: Data above the non-dipolar curve

**Check.** True of the plotted points at all k. The excess persists (about 1.9 against 0.9) at kℓ_z = 5, where roton softening should matter little, so it does not by itself show a dipolar effect (see D-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Summary:** The points lie above the line.

### D-04: Excess attributed to roton softening

**Claim (verbatim).** "illustrating the dramatic effect that rotonic softening has upon density fluctuations" (p. 4)

**Internal evidence.** The gap to the non-dipolar curve is present for the weakly rotonic ε_dd = 0.6 data (factor about 5 at low k) and at high k (factor about 2), where softening cannot produce it. Differences between ε_dd values are a better measure of the dipolar effect than the gap to the line.

**Literature.** As D-02 [C-007].

**Alternatives.** Imaging noise, non-equilibrium excitations, amplitude calibration; none is excluded.

**Standard practice.** A measured non-rotonic or thermal reference processed in the same way (P-6, P-16).

**Defence.** Within Fig. 3a the peak grows from 8.6 to 22 with ε_dd under identical processing while all curves coincide at high k, so a large dipolar effect on the fluctuations is shown.

**Strongest reading.** Fluctuations increase strongly with dipolar strength; the size of the rotonic effect relative to a non-dipolar gas is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; C-007
- **Would settle it:** The same pipeline applied to a gas with negligible dipolar softening or to a calibrated thermal cloud.
- **Summary:** The growth with ε_dd shows a strong dipolar effect, but much of the gap to the non-dipolar line appears where rotons cannot cause it.

### D-05: Fluctuations said to be thermal

**Claim (verbatim).** "This implies that the thermal energy greatly exceeds the roton energy in our system and that the fluctuations characterized in Fig. 3a are primarily thermal." (p. 4)

**Internal evidence.** k_BT/h = 917 Hz against √(μħω_z)/h ≈ 350 Hz at most (the inset gives Δ/h ≈ 105–170 Hz), so at the quoted T thermal occupation outweighs zero-point fluctuations, as stated (p. 4). But the measured S(k) is several times what equilibrium at 44 nK gives (D-02), so equilibrium thermal excitation at this T does not account for the signal.

**Literature.** Not needed.

**Alternatives.** Excitations left by the ramp; imaging noise. Neither is tested.

**Standard practice.** Hold-time or temperature variation (P-8).

**Strongest reading.** Thermal occupation would dominate quantum fluctuations at this temperature; that the observed signal is equilibrium thermal fluctuation is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; p. 4
- **Would settle it:** S(k) at two or more controlled temperatures and hold times.
- **Summary:** Thermal occupation outweighs zero-point at the quoted temperature, but the signal exceeds the estimated equilibrium value, so it is not shown to be thermal.

### D-06: Temperature from high-k fluctuations

**Claim (verbatim).** "we therefore extract the temperature T = 44(5) nK from the high-k behaviour of S(k)" (p. 4; Fig. S1)

**Internal evidence.** The slopes of Fig. S1 reproduce about 40–45 nK. The fit runs over kℓ_z ≈ 2.1–3.4. There ħ²k²/2m is 0.4–1.1 kHz, not far above the interaction energy, so the free-particle limit is not reached. Above kℓ_z ≈ 3.5 the data of Fig. 3a stay flat at about 1.9 while 44 nK predicts a fall to 1.16 at kℓ_z = 5; no upper fit limit is stated. The MTF² divisor is 0.56–0.36 in the window and is the computed diffraction-limited one. The ±5 nK is scatter between data sets only.

**Literature.** Eq. (2) is standard.

**Alternatives.** Noise or a response error changes the slope.

**Standard practice.** Noise-subtracted, response-calibrated data and a fit-window test (P-10, P-16).

**Strongest reading.** An effective temperature of order 40 nK within the chosen window.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S1; Fig. 3a
- **Would settle it:** Fits with varied limits after noise subtraction, or an independent thermometer.
- **Summary:** The value depends on the fit window, the computed MTF and unsubtracted noise.

### D-07: How Δ is extracted

**Claim (verbatim).** "We therefore use the high-temperature relation S(k) ≈ kBTℏ2k2/(mε2(k)) to extract ∆ from the peak value of S(k)." (p. 4; Fig. 3a inset)

**Internal evidence.** (Δ/ħω_z)² = (k_BT/ħω_z)(kℓ_z)²/S, with k_BT/ħω_z = 4.75 at 193 Hz. Using each maximum of Fig. 3a at its own position gives 0.11, 0.08, 0.15, 0.14 for ε_dd = 0.6, 1.0, 1.4, 1.8; the inset shows about 0.78, 0.55, 0.38, 0.30. The inset is reproduced, to within about 10%, by S read at kℓ_z = 1, or by the maximum S with a fixed k ≈ 1.17/ℓ_z. The wavevector used is not stated, and the result scales with its square. This assumes ω_z/2π = 193 Hz for these data, which is not stated for Fig. 3.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** State the wavevector and propagate T (P-4).

**Strongest reading.** Δ² values obtained with an unstated wavevector.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a and inset
- **Would settle it:** State k, T and ω_z used for each inset point.
- **Summary:** The inset values do not follow from the peak position and value; the wavevector used is not stated.

### D-08: Linear Δ² versus 1/ε_dd

**Claim (verbatim).** "we find an approximately linear dependence of ∆2 upon 1/ϵdd as expected from the form of Eq. (1)" (p. 4; Fig. 3a inset)

**Internal evidence.** The inset points are roughly linear, with a free line. Eq. (1) at kℓ_z = 1 and η_dd = 4.2 has slope about 2.1 and value about 1.5–3.8 over the data range, several times the plotted 0.3–0.8. The points also flatten at both ends.

**Literature.** Not needed.

**Alternatives.** Any S that rises with ε_dd gives a falling 1/S; a noise floor would not be distinguished.

**Standard practice.** Compare slope and intercept with theory, not only the form.

**Strongest reading.** An effective Δ² that rises roughly linearly with 1/ε_dd; agreement with Eq. (1) is in form only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a inset; Eq. (1)
- **Would settle it:** Overlay the 3D Bogoliubov roton energy on the inset.
- **Summary:** The linear form is seen; the values are far from Eq. (1).

### D-09: Range of the classical FDT

**Claim (verbatim).** "This is satisfied by our experiment for kℓz ≲ √2kBT/(ℏωz) ≈ 3, meaning that in this range the structure factor plotted in Fig. 3a is approximately proportional to χ(k)." (p. 4)

**Internal evidence.** √(2·917/193) = 3.08 (checked). At ε ≈ k_BT the classical relation is still accurate to about 8%, so the statement holds for an equilibrium gas. It does not hold if S contains noise or non-equilibrium excitations (D-02), which the sentence does not address.

**Literature.** Bisset et al. state S(k) ≥ k_BTχ(k), with equality for k_BT ≫ ε [C-005].

**Alternatives.** Not applicable.

**Standard practice.** Show equilibrium first.

**Strongest reading.** For an equilibrium gas at 44 nK, S ∝ χ in this range.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-005
- **Would settle it:** As D-05.
- **Summary:** The arithmetic is right but the measured S is not shown to be an equilibrium S.

### D-10: Linear-response profiles

**Claim (verbatim).** "The resulting profiles, examples of which are shown in Fig. 3b, qualitatively capture the initial rise, peak position, and decay toward the bulk, but systematically underestimate the observed peak value." (p. 4; Fig. 3b)

**Internal evidence.** The formula forces n(0) = 0, so the start of the rise is built in. The model peaks are about 1.11 and 1.17, broad and near x = 2 µm, against 1.28 and 1.55 near 1.4 µm: it gets 30–40% of the excess, as the paper partly says. The integrals do not converge if S tends to a constant, as the measured S does, so the result depends on a cut-off that is not stated.

**Literature.** The method is attributed to [9], not opened [C-009].

**Alternatives.** Any response with a broad finite-k weight gives a rise and overshoot.

**Standard practice.** State cut-offs and vary them (P-10).

**Strongest reading.** A rough overshoot of the right sign and scale, smaller and broader than measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; p. 4
- **Would settle it:** State the integration limits and show their effect.
- **Summary:** The rise is imposed, the peak is broader and displaced, and the cut-off is unstated.

### D-11: Bulk–edge link through FDT

**Claim (verbatim).** "which are linked to the static edge structure via the fluctuation-dissipation theorem" (Abstract, p. 1; Fig. 3b,c)

**Internal evidence.** Fig. 3c: ten points with predicted excess 0.11–0.18 against measured 0.28–0.56, rising together. Both quantities rise with ε_dd, so a correlation is expected from any pair of monotonic measures. The line through the origin has slope about 0.33; the points suggest a flatter slope with a positive intercept. The input S is not shown to be equilibrium χ (D-09) and the cut-off is free.

**Literature.** S ∝ χ at high temperature is standard [C-005]; linear response at a hard wall is not quantitative, as the paper says on p. 2.

**Alternatives.** Common dependence on ε_dd without a causal FDT relation; not excluded.

**Standard practice.** A test with no free cut-off, or theory χ(k) pushed through the same construction (P-8).

**Strongest reading.** Bulk fluctuations and edge excess grow together, and a linear-response construction from the former gives a smaller overshoot.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c; p. 2
- **Would settle it:** Noise-free equilibrium S(k) and a stated-cut-off reconstruction, or the same construction applied to GP or Bogoliubov χ(k).
- **Summary:** A shared trend and a partial (30–40%) reconstruction; a quantitative FDT link is not shown.

## Group D summary

- Verdicts: 2 Supported, 9 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
