# Phase 3: Group B, Specific heat

### B-01: Consistency with a nodeless gap

**Claim (verbatim).** "The data are generally consistent with a nodeless superconducting gap" (Sec. III.A, p. 2; Abstract; IV)

**Internal evidence.** Fig. 1c zero field (digitized): C_e/T = 5.7 at 1.5 K, 2.4 at 1.0 K, 1.0 at 0.6 K (mJ/K² mol). A clean line-node gap gives C_e/T proportional to T well below Tc, which from the 1.5 K value would be about 2.3 at 0.6 K. The reviewer's single-gap weak-coupling-shape (alpha-model) curve with Δ = 0.45 meV follows the data within about 0.5 mJ/K² mol from 1 to 2.5 K.

**Literature.** Zhou et al. find exponential behaviour in penetration depth and specific heat [C-002]; Ribak et al. fit a full gap [C-003].

**Alternatives.** A small gap on part of the Fermi surface, or deep minima, cannot be excluded: the data below about 0.6 K are dominated by the upturn.

**Standard practice.** Specific heat alone cannot exclude small gaps; the word used is 'consistent', which is appropriate.

**Strongest reading.** The data are compatible with a fully gapped state and disfavour a dominant line-node gap.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c; C-002; C-003
- **Summary:** Zero-field C_e/T collapses far faster than line nodes would allow; consistent with other work.

### B-02: Finite residual linear term

**Claim (verbatim).** "retain a finite residual linear contribution at the lowest temperatures, corresponding to a residual Sommerfeld coefficient of γr/γ ≈ 0.1." (Sec. III.A, p. 2; Abstract)

**Internal evidence.** No fit or uncertainty is shown; the procedure is in the missing supplement. The zero-field minimum is C_e/T ≈ 1.0 mJ/K² mol at 0.55-0.6 K, which caps γ_r at about 0.17γ. Part of that value is gapped-quasiparticle heat (about 0.2 for Δ = 0.45 meV) and part is the tail of the upturn. Reviewer refit of the digitized zero-field curve (single-gap alpha model, free Δ and γ_r, with or without a T⁻³ term in C/T): γ_r runs from below zero (ranges including the lowest points) through 0.2-0.5 (from 0.3 K) to 0.4-0.9 mJ/K² mol (from 0.45 K), that is γ_r/γ from none to about 0.16.

**Literature.** Zhou et al. report γ_res = 0.3 mJ/mol K² (about 0.05 γ_n) and attribute it likely to a non-superconducting fraction [C-002]; Wang et al. report 1.80 ± 0.07, about 26 % [C-001]. The paper compares with neither.

**Alternatives.** Tail of the low-temperature anomaly; non-superconducting fraction; sample-to-sample difference.

**Standard practice.** The number needs its fit range, the anomaly model and an uncertainty (P-3, P-9).

**Strongest reading.** γ_r is at most about 0.17 γ in this crystal; a positive value of order 0.05-0.1 γ is plausible but not pinned down.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c; reviewer refit of digitized data
- **Would settle it:** Show the fit of γ_r together with the upturn term over stated ranges, with uncertainty; measure below 0.1 K or in a way that separates the tail.
- **Summary:** γ_r is extracted underneath an unmodelled upturn; reasonable fits give anything from none to about 0.16 of γ.

### B-03: Single-gap BCS description

**Claim (verbatim).** "After subtracting the residual linear contribution, the electronic specific heat is well described by a single-gap BCS expression with a zero-temperature gap of ∆(0) = 0.45 meV" (Sec. III.A, p. 2)

**Internal evidence.** No curve, residual or uncertainty. Reviewer test with Tc = 2.8 K: with γ_r = 0.57 (0.1γ) and Δ = 0.45 meV the model matches at 1.0 and 1.5 K but falls about 9 % short at 2.5 K (12.0 against 13.2); with γ_r ≈ 0.26 and Δ = 0.47 meV the rms residual is 0.31 mJ/K² mol. The quoted 2Δ/k_BTc ≈ 3.8 follows from Δ and Tc ≈ 2.75 K. Entropy balance holds within about 3 %.

**Literature.** Zhou et al. find that a single s-wave gap does not describe their superfluid density and use two gaps (weight 10 % small gap) [C-002].

**Alternatives.** A two-gap description would likely fit as well or better; the paper's own transport discussion invokes multiple gaps.

**Standard practice.** A fit claim needs the fit shown (P-2).

**Strongest reading.** A single gap near 0.45 meV gives a fair account of Fig. 1c above about 1 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c; C-002
- **Would settle it:** Plot the fit and residuals against the data and give the range and uncertainty.
- **Summary:** No fit is shown; a single gap roughly follows the data above 1 K, but the quality depends on γ_r.

### B-04: Gap agrees with earlier report

**Check.** Ribak et al. report a minimum gap of 0.4 ± 0.05 meV from a BCS fit to specific heat [C-003], consistent with 0.45 meV within about one stated uncertainty.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-003
- **Summary:** Ribak et al. give 0.4 ± 0.05 meV.

### B-05: Normal-state coefficients

**Check.** At 4 K, γ + βT² = 11.9 mJ/K² mol, matching C ≈ 50 mJ/K mol in Fig. 1b. β agrees with 0.386 [C-002] and 0.378 [C-001]; γ is between 5.7 and 6.9 in those works. No uncertainty is printed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1; C-001; C-002
- **Summary:** Consistent with the plotted data and with two independent reports; no uncertainties given.

### B-06: Residual density of states in the superconducting state

**Claim (verbatim).** "indicating a small residual low-energy density of states in the superconducting state." (Abstract; Sec. III.A)

**Internal evidence.** The inference runs from γ_r > 0 (B-02) to states 'in the superconducting state'. A linear term of 0.1γ is also what a 10 % normal volume fraction gives. Sec. II.A says Se substitution was used to raise the superconducting volume fraction, but no shielding or Meissner fraction is reported for these crystals.

**Literature.** Zhou et al. attribute their residual term to a likely non-superconducting fraction [C-002]; Wang et al. interpret theirs as gapless Fermi surfaces [C-001].

**Alternatives.** Normal inclusions, stacking faults or other polytype regions: not excluded by anything in the paper.

**Standard practice.** Attribution of a residual term normally considers volume fraction (P-7).

**Strongest reading.** The crystal has at most a small ungapped electronic weight at low temperature; its location is undetermined.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: Fig. 1c; C-002
- **Would settle it:** Measure the superconducting volume fraction, or compare γ_r across crystals of different quality.
- **Summary:** Residual states are not shown to belong to the superconducting condensate; the superconducting volume fraction is not measured.

### B-07: Low-temperature upturn

**Check.** Visible in all of Fig. 1. In zero field it sets in near 0.3 K; in field, C_e/T in Fig. 1c already rises below about 0.5 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1
- **Summary:** Plainly visible; in applied field it sets in nearer 0.5 K.

### B-08: Weak field dependence of the anomaly

**Claim (verbatim).** "the low-temperature anomaly in 4Hb-TaS2 evolves only weakly with magnetic field." (Sec. III.A, p. 2; Abstract)

**Internal evidence.** Fig. 1c at 0.30 K (digitized, ±0.3): C_e/T = 3.1, 12.4, 16.7, 19.3, 21.7 mJ/K² mol at 0, 2, 4, 6, 8 T. Subtracting the flat part seen at 0.6-0.7 K (1.0, 4.2, 5.4, 6.4, 7.0) and multiplying by T gives an anomaly of 0.6, 2.5, 3.4, 3.9, 4.4 mJ/K mol: a factor of about 4 from 0 to 2 T and 7 from 0 to 8 T. The raw total C of Fig. 1b at about 0.2 K, with no subtraction, rises from about 2.4 (0 T) to 12.7 (6 T). For H∥c (Fig. 1a, one marker per field, interpolated) C at 0.10 K goes from about 32 (0 T) to 45 (3 T), 50 (6 T) and 80 (14 T). At 0.15 K it is about 6, 12, 15 and 32, and at 0.2 K about 2.3 (0 T), 8.6 (6 T) and 15 (14 T).

**Literature.** Zhou et al. report an upturn that is suppressed in high field [C-002], the opposite sense; their measurement is a different crystal.

**Strongest reply.** At 0.10 K for H∥c the change is modest and compatible with quadrupole plus Zeeman splitting of Ta (B-09). This rests on the lowest point of each curve and does not extend to 0.15-0.2 K or to in-plane fields.

**Alternatives.** Field-dependent nuclear relaxation in the calorimeter (long T1 in zero field), a Zeeman contribution, or electronic two-level systems would each give a field dependence; none is examined.

**Standard practice.** A field-dependence statement should rest on a plot at fixed temperature (P-12).

**Strongest reading.** Only near 0.1 K, for H∥c up to about 6 T, is the change under a factor of two. At 0.15-0.2 K it is two- to six-fold, and in-plane it is large. 'Only weakly' does not hold.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 1b, 1c, 1a
- **Would settle it:** Plot the anomaly amplitude against field at fixed temperature for both crystals.
- **Summary:** The paper's own figures show the anomaly growing several-fold with field.

### B-09: Assignment to localized degrees of freedom and nuclear Schottky

**Claim (verbatim).** "supports an interpretation in terms of localized degrees of freedom, most likely a nuclear Schottky contribution." (Abstract; Sec. III.A; IV)

**Internal evidence.** The absence of an upturn in κ (B-12) argues against itinerant carriers. The field dependence (B-08) and the temperature dependence (B-11) do not match the description given. Zeeman heat capacity of ¹⁸¹Ta at 0.3 K is R(21/4)(hγH/k_BT)² = 0.12 mJ/K mol at 2 T and 1.9 at 8 T (γ = 5.16 MHz/T); the observed increase from 0 T is about 1.9 at 2 T and 3.8 at 8 T.

**Strongest reply.** With the quadrupole spread estimated in B-10, adding Zeeman splitting predicts C(14 T)/C(0) ≈ 2.7 at fixed T, close to the H∥c ratio of about 2.6 at 0.10 K. This supports a nuclear part; it does not explain the in-plane growth at 0.2-0.3 K.

**Literature.** Wang et al. and Zhou et al. also call their upturns possibly or likely nuclear [C-001, C-002]; Zhou et al. nevertheless fit theirs with a two-level term for paramagnetic impurities [C-002].

**Alternatives.** Paramagnetic impurities or local moments of the 1T layer (two-level systems, as fitted in 1T-TaS2 [C-004]); calorimetric relaxation artefacts. Neither is excluded.

**Standard practice.** A Schottky assignment is normally shown by a fit with physical parameters (P-12, P-13).

**Strongest reading.** Part of the anomaly is plausibly nuclear; other contributions are not excluded.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1; III.A
- **Would settle it:** Fit C(T,H) with stated nuclear parameters and show what is left over; check thermal relaxation times in the calorimetry.
- **Summary:** A Ta nuclear contribution must exist, but the field and temperature dependence leave open that other sources contribute to the anomaly.

### B-10: Quadrupole splitting dominates the Zeeman energy

**Claim (verbatim).** "resulting in a substantial quadrupolar splitting that dominates over the Zeeman energy in the magnetic-field range explored here." (Sec. III.A, p. 2)

**Internal evidence.** No NQR value or reference is printed. Reviewer estimate: if all of the zero-field C ≈ 31 mJ/K mol at 0.10 K (Fig. 1a) is nuclear, the rms level spread is σ = k_B T √(C/R) ≈ h × 127 MHz. The Zeeman rms spread for I = 7/2 is √5.25 × h × 5.16 MHz/T × H = h × 95 MHz at 8 T and 166 MHz at 14 T. So the Zeeman term is comparable or larger at the upper fields.

**Literature.** No outside NQR value was opened in this run.

Since the nuclear part cannot exceed the total, σ is an upper estimate if the nuclei are in equilibrium.

**Alternatives.** If nuclei were thermally decoupled in zero field (long T1), the zero-field C understates the quadrupole term and the estimate would change.

**Standard practice.** The comparison needs numbers (P-13).

**Strongest reading.** The quadrupole splitting is probably not negligible at low field; dominance up to 14 T is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: III.A; Fig. 1a
- **Would settle it:** State e²qQ/h and η with their source and compare the two splittings over 0-14 T.
- **Summary:** No quadrupole coupling is given, and the paper's own zero-field heat capacity suggests Zeeman is comparable or larger at high field.

### B-11: Calculation reproduces the temperature dependence

**Claim (verbatim).** "A calculation based on the measured NQR parameters reproduces the observed temperature dependence of the anomaly" (Sec. III.A, p. 2)

**Internal evidence.** The calculation is in supplementary material that was not supplied. A check that the main text does allow: the high-temperature tail of a nuclear Schottky anomaly has C ∝ T⁻² (the next term for any plausible Ta coupling is a few per cent). The zero-field points fall faster: Fig. 1a from about 31.5 at 0.10 K to about 14 at 0.127 K (local exponent about -3.3; the second marker is partly hidden); Fig. 1b from about 4.1 at 0.175 K to 2.4-2.6 at 0.20 K, a local exponent of about -3 or steeper. Only a few points carry this, at the edge of the measurement range.

**Literature.** None opened.

**Alternatives.** Instrumental error at the lowest temperatures; a non-nuclear term with a steeper law.

**Standard practice.** Parameters and overlay are normally shown (P-13).

**Strongest reading.** Nothing can be concluded about the calculation itself; the data give reason to check it.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: III.A; Fig. 1a, 1b
- **Would settle it:** Supply the calculation and overlay it on the data on log-log axes, with mole basis and parameters.
- **Summary:** The calculation is not available, and the plotted zero-field points fall faster than a nuclear Schottky tail can.

### B-12: No feature in thermal transport

**Check.** κ/T in Fig. 2 is smooth and monotonic down to 0.09-0.16 K. This argues that the excess heat capacity is not carried by mobile excitations. It does not tell nuclear from other localized or instrumental sources.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Summary:** κ/T falls smoothly through the upturn region down to 0.09-0.16 K.

### B-13: Contrast with 1T-TaS2

**Claim (verbatim).** "In contrast to the corresponding anomaly reported in 1T-TaS2 [16], which displays a strong magnetic-field dependence consistent with an electronic origin" (Sec. III.A, p. 2)

**Internal evidence.** See B-08 for the 4Hb field dependence.

**Literature.** Ribak et al. model the 1T-TaS2 low-temperature anomaly as a Schottky term from two-level impurity spins whose gap and number change with field, plus a field-dependent linear term [C-004].

**Alternatives.** Not applicable.

**Standard practice.** Cited statements should be given as the source gives them.

**Strongest reading.** The description of 1T-TaS2 is fair (the spins are electronic); the contrast with 4Hb is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** B-08
- **Basis:** C-004; paper: Fig. 1
- **Would settle it:** Drop the contrast, or show at fixed temperature that 4Hb varies much less with field than 1T-TaS2.
- **Summary:** Ref. 16 is described fairly, but the contrast fails because 4Hb's anomaly is also strongly field dependent.

## Group B summary

- Verdicts: 5 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-05
- Registry changes made in this phase: none
