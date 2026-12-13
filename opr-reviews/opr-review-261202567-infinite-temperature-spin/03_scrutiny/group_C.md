# Group C: Dimensionality of the interacting ensemble

Re-read: main p. 3-4, Eq. (1), Table I, Fig. 2(c-e) (rendered at 250 dpi), SM IV and SM Fig. 8 (rendered), SM Fig. 2(b), SM Eq. (11). Reference [19] read in full (04_references/ref_19.md).

Recomputed from SM Eq. (11) (T2^-1 = T_int^-1 + 1/850 ns): H3 (210 ns) gives T_int ≈ 280 ns, so interactions carry ~75% of the decay rate; H2 (470 ns) gives T_int ≈ 1.05 µs, ~45% of the rate; M3 (390 ns) gives T_int ≈ 720 ns. SM Fig. 8(b) gives, for H2, an interaction-only DTWA decay with T2 = 1.31 µs, β = 0.53, and a total (DTWA × nuclear) decay with T2 = 0.41 µs, β = 0.83; SM Fig. 8(c), for M2, interaction-only β = 0.67 and total T2 = 0.61 µs, β = 0.94.

### C-01: Dense samples below the nuclear limit

**Check.** Table I: H3 210 ± 10 ns and H2 470 ± 30 ns, both below ~850 ns, and both from the highest fluence; worded as "suggesting". The paper names the alternative (irradiation damage, Refs. [55], [56]) and tests it in the next step (C-05). SM Fig. 16 later shows extra dynamic noise in H3 that the paper attributes possibly to "other paramagnetic impurities", so the shorter T2 is not purely dipolar; the hedged claim survives.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-02: Eq. (1), β = D/3 for interaction-dominated decay

**Claim (verbatim).** "For long-range dipolar interactions in a positionally disordered ensemble, the interaction-dominated decay takes the form [19] C(t) ≈ exp[−cρ_D (J0 t)^{D/3}]" (main p. 3, Eq. 1)

**Internal evidence.** No derivation is given for XY-8. The paper's own DTWA for the 3 nm, 68 ppm geometry gives an interaction-only stretch of 0.53, not 2/3 (SM Fig. 8b); for M2 it gives 0.67.

**Literature.** Ref. [19] [C-001] derives β = D/α for a probe dephased by Ising-coupled bath spins in the early-time (static) regime of DEER/Ramsey; for spin echo the early-time power is 3D/2α, and all powers fall to D/2α after the bath correlation time. In its own 2D NV ensemble, the NV-NV-limited XY-8 decay was fitted with a different form. So the source supports β = D/3 for a narrower protocol and regime than XY-8 self-decoherence of the driven spins.

**Alternatives.** Not applicable (theoretical statement).

**Standard practice.** P-46: a careful use states the regime of validity of the stretch-power law and the expected value for the actual sequence.

**Strongest reading.** For dephasing by disordered dipoles in the static, early-time regime, β = D/3; for XY-8 decay of the interacting spins themselves the expected value depends on time regime and sequence, and the paper's own simulation gives values between 0.53 and 0.67 for 2D.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; paper: SM Fig. 8(b,c)
- **Would settle it:** a DTWA (or analytic) calculation of the XY-8 stretch exponent versus dimension and time window, shown alongside Eq. (1).

### C-03: H3 decays nearly exponentially

**Check.** Fig. 2(e): purple points from ~60 ns to ~700 ns follow the slope-1 guide; points after ~1 µs have large error bars and fall below the line (C near the noise floor). The fit spans less than a decade of usable data. A slope of 1 is also what the nuclear-limited decay gives (L2, L3), so the value does not by itself discriminate mechanism, but the claim is the observation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-04: H2 stretch exponent 0.69 ± 0.06

**Claim (verbatim).** "By reducing the thickness to ∼ 3 nm (approximately 9 hBN layers), we observe a qualitatively different decoherence profile with a stretch exponent β = 0.69 ± 0.06" (main p. 3-4)

**Internal evidence.** Fig. 2(e) (cyan) shows −log C rising with a visibly smaller slope than H3 between ~200 ns and ~2 µs; SM Fig. 8(a) repeats it. The first two points are excluded from fits (SM III.A). At t ≳ 1 µs, C ≈ 0.05-0.1 and the points flatten, which would lower a fitted slope; the fit window, the weighting, how the ± 0.06 was obtained, and the T2-β correlation are not given (P-11, P-37, P-40). One flake appears to underlie the value (P-18).

**Literature.** Not applicable (observation).

**Alternatives.** A noise-floor or baseline offset at late times would flatten −log C and reduce β; nothing in the paper tests fit-window sensitivity.

**Standard practice.** Fits of stretch exponents usually report the fit range, residuals and the uncertainty method; these are missing but the difference from H3 is visible by eye over about a decade.

**Strongest reading.** The 3 nm, highest-fluence flake shows a clearly less-than-exponential XY-8 decay, with a fitted β of about 0.7.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(e), Table I, SM Fig. 8(a)

### C-05: β = 0.69 identifies a 2D, dipolar-governed ensemble

**Claim (verbatim).** "consistent with the spin dynamics being effectively two-dimensional. This provides direct evidence that the dynamics are governed by inter-defect dipolar interactions and identifies sample H2 as a strongly-interacting, two-dimensional ensemble." (main p. 4)

**Internal evidence.** In favour: at 3 nm, the lower-fluence flakes L2 (β = 0.97) and M2 (1.04) decay exponentially, so thinness alone (surface or substrate proximity) does not produce β < 1; the 70 nm flake at the same fluence gives β ≈ 1; a 10 nm flake is intermediate (SM Fig. 8a). This pattern is what dimensional crossover of a dipolar contribution predicts. Against the wording: (i) the paper's own model for H2 (DTWA × nuclear, SM Fig. 8b) predicts β = 0.83, not 2/3, and its interaction-only part gives 0.53; the measured 0.69 ± 0.06 is about 2.3 standard deviations from the model's 0.83 (model uncertainty not given), so agreement with 2/3 is not what the paper's own analysis expects; (ii) by SM Eq. (11), interactions carry only ~45% of H2's decay rate, and SM IV states that nuclear and dipolar processes "are both important in our two-dimensional interacting ensemble", which does not match "governed by inter-defect dipolar interactions". The main text does not mention SM Fig. 8(b).

**Literature.** Eq. (1) is supported only for a narrower regime [C-001] (C-02).

**Alternatives.** A stretched exponential also arises from a distribution of exponential rates across the ~1 µm spot (density, thickness or drive inhomogeneity) or from a sum of a fast and a slow channel; the L2/M2 controls argue against a purely geometric (surface) origin but do not exclude density inhomogeneity in the high-fluence thin flake. No second H2-type flake is reported.

**Standard practice.** P-8, P-12, P-16, P-36: a careful demonstration fits the model that the paper itself believes (product of nuclear and dipolar decays) and compares β with that model's prediction, with uncertainty, on more than one flake.

**Strongest reading.** In the densest 3 nm flake, XY-8 decay becomes stretched (β ≈ 0.7) while thick flakes and thinner-density thin flakes stay exponential; this is qualitatively consistent with a reduced-dimensional dipolar contribution that is comparable in size to the nuclear-induced decay. Quantitative agreement with the 2D value 2/3, and dominance of dipolar interactions, are not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(e), Table I, SM Fig. 8(b), SM IV, SM Eq. (11); C-001
- **Would settle it:** fit H2 with the product of the measured nuclear-limited decay and a free-β dipolar decay (as in SM Fig. 8b), with fit-window tests, on at least one more 3 nm high-fluence flake.

### C-06: M2 nuclear-limited because of fewer neighbours

**Claim (verbatim).** "T2XY8 saturates below the nuclear-spin-induced limit in sample M3 (30 nm thickness), but not in sample M2 (3 nm thickness). This reflects the reduced number of nearby interacting defects in thinner ensembles." (main p. 4)

**Internal evidence.** The observation holds (M3 390 ± 30 ns, DROID gain; M2 830 ± 40 ns, no DROID gain). The paper's own model for M2 (SM Fig. 8c) predicts a total T2 of 0.61 µs, shorter than the measured 0.83 µs, so the model, run at the M3-derived density, predicts more dipolar decay than M2 shows.

**Literature.** None cited.

**Alternatives.** Flake-to-flake density variation at the same fluence would also lengthen M2's T2; not tested.

**Standard practice.** P-44: relate variation between samples to measured properties of each.

**Strongest reading.** The direction (longer T2 in the thin flake) is consistent with reduced coordination, but the measured M2 coherence is longer than the paper's own model predicts for a 3 nm flake at 27 ppm.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I, SM Fig. 2(b,c), SM Fig. 8(c)
- **Would settle it:** an independent density measurement on M2 itself, or the same comparison on several M-fluence thin flakes.

### C-07: Dipolar-interaction-dominated 2D spin dynamics (abstract)

**Claim (verbatim).** "Here, we demonstrate dipolar-interaction dominated two-dimensional spin dynamics in ensembles of negatively charged boron vacancy (V_B^−) defects in few-layer hexagonal boron nitride (hBN), where the flake thickness is smaller than the average inter-defect spacing." (Abstract)

**Internal evidence.** Few-layer (A-01) and a shorter, stretched decay in H2 (C-04) are shown. "Dominated" is not: by SM Eq. (11), dipolar interactions account for ~45% of H2's XY-8 decay rate, and the paper's DTWA interaction-only T2 for H2 (1.31 µs) is longer than the nuclear limit (0.85 µs), i.e. the nuclear channel is the faster one at the 1/e scale (SM Fig. 8b); SM IV says both are important. "Thickness smaller than spacing" (3 nm vs ~5 nm) rests on the model-derived density (D-01, D-02); at the densities the conventional ODMR model gives for the same crystals (320 ppm, SM Fig. 7) the spacing would be ~3 nm.

**Literature.** C-001 as in C-02.

**Alternatives.** As in C-05.

**Standard practice.** P-12, P-13: the abstract claim should carry the qualification of the SM (comparable nuclear and dipolar contributions).

**Strongest reading.** Few-layer V_B^− ensembles at the highest fluence show XY-8 dynamics in which dipolar interactions contribute substantially, comparably to nuclear-spin-induced decay, with a decay shape that changes with thickness as expected for reduced dimension.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SM Fig. 8(b), SM IV, SM Eq. (11), Table I, SM Fig. 7
- **Would settle it:** a decomposition of H2's decay into nuclear and dipolar parts with uncertainties, together with a density measured independently of XY-8.

### C-08: 10 nm flake intermediate behaviour

**Check.** SM Fig. 8(a) shows the mustard points close to the 70 nm data at early times and flatter at late times, with large scatter; the caption is hedged ("appears more consistent"). No β is quoted. Supports the qualitative crossover picture.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group C summary

- Verdicts: 4 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05, C-07 (E-07, F-01)
- Registry changes made in this phase: none
