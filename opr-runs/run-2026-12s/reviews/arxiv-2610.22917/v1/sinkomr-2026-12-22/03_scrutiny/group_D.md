# Group D: Specific heat and coupling

### D-01: Field exceeds Hc2 and no transition is seen

**Claim (verbatim).** "At 3000 Oe (more than Hc2 (0)) magnetic field, superconductivity is fully suppressed." (Sec. III E; Fig. 6a)

**Internal evidence.** No anomaly at 3000 Oe and the field exceeds all Hc2(0) estimates (1961-2619 Oe).

**Literature.** C-001 reports surface superconductivity above Hc2, which carries negligible heat capacity.

**Alternatives.** The low-T 3000 Oe data fall below the extrapolated normal-state fit (D-02); that is treated as a fit problem.

**Standard practice.** -

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a
- **Summary:** Field exceeds Hc2 and no transition is seen.

### D-02: Quoted coefficients do not reproduce the figure and the fit misses the

**Claim (verbatim).** "yields γn = 10.62 mJ/mol K2 and β = 9.81 mJ/mol K4 and δ = 0.04 mJ/mol K6" (Sec. III E; Fig. 6a)

**Internal evidence.** At T² = 97 K² these give 10.62 + 952 + 376 ≈ 1340 mJ mol⁻¹ K⁻² against about 770 plotted; δ must be negative (about -0.02). The paper says Cn is extracted from 3000 Oe data above Tc, but the dashed fit extrapolated below that range lies well above the measured 3000 Oe data, which are normal-state there (about 58 against 25 at T² = 4). Those data would extrapolate to a negative intercept, so γn is not secured.

**Literature.** No outside source needed.

**Alternatives.** A sign typo explains δ but not the low-temperature mismatch. The fit range above Tc explains why the fit misses those points, but leaves the extrapolated γn untested against them.

**Standard practice.** P-8.

**Strongest reading.** The data do not determine γn to the quoted precision.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6a
- **Would settle it:** A fit to normal-state data at higher field or lower T with range and uncertainties.
- **Summary:** Quoted coefficients do not reproduce the figure and the fit misses the low-T normal-state data.

### D-03: Atom count in the formula is twice the formula unit

**Claim (verbatim).** "From β, we derived the corresponding Debye temperature, θD = 106.11 K" (Sec. III E)

**Internal evidence.** 106 K requires N = 6 atoms; In2Bi has 3 per formula unit, and the paper itself uses 3nR = 9R for the Dulong-Petit limit. With N = 3, β = 9.81 gives 84 K.

**Literature.** C-002 quotes ω_ln ≈ 46 K for In2Bi; not the same quantity.

**Alternatives.** If the molar unit were the two-formula-unit cell, the high-T limit would be 150 J mol⁻¹ K⁻¹, not the 80 plotted.

**Standard practice.** P-8.

**Strongest reading.** θD from this β is 84 K; the full-range Debye curve with about 106 K describes intermediate T but not the low-T data.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III E
- **Would settle it:** Recalculation with N = 3.
- **Summary:** Atom count in the formula is twice the formula unit.

### D-04: Correct arithmetic on an insecure γ

**Claim (verbatim).** "The DOS (Density of states) at Fermi energy N(EF ) = 4.51 states/(eV f.u.) was estimated" (Sec. III E)

**Internal evidence.** 3γ/(π²kB²) with γ = 10.62 gives 4.50.

**Literature.** -

**Alternatives.** -

**Standard practice.** Uncertainty should follow γ.

**Strongest reading.** Arithmetic correct; inherits the uncertainty of γ (D-02).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Sec. III E
- **Would settle it:** A defensible γ.
- **Summary:** Correct arithmetic on an insecure γ.

### D-05: Two incompatible values for the same quantity

**Claim (verbatim).** "The value λe-ph = 0.67 is consistent with previous report [29] and obtained from low temperature specific heat data using MacMillan’s formula" (Sec. III E)

**Internal evidence.** Eq. 14 with the paper's θD, Tc and μ* gives 1.05, as stated a few lines later; 0.67 does not follow.

**Literature.** [29] not readable (C-003).

**Alternatives.** A leftover from another analysis.

**Standard practice.** P-7, P-8.

**Strongest reading.** The paper's own formula gives 1.05 (or 1.22 with θD = 84 K).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 14
- **Would settle it:** Delete or explain 0.67.
- **Summary:** Two incompatible values for the same quantity.

### D-06: Formula presumes one electron per formula unit

**Claim (verbatim).** "The Fermi energy, Ef = 0.33 eV was estimated using the relation" (Sec. III E)

**Internal evidence.** The relation π²kB²NA/2γ assumes one carrier per formula unit (N(EF) = 3n/2EF with n = 1). In2Bi has many valence electrons and a multi-sheet Fermi surface, and γ is mass-enhanced.

**Literature.** C-001 describes a complex multi-sheet Fermi surface.

**Alternatives.** With n = 11 valence electrons per f.u. the free-electron figure is about 11 times larger.

**Standard practice.** State the carrier density.

**Strongest reading.** No meaningful EF is established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III E
- **Would settle it:** Carrier density from Hall data or band structure.
- **Summary:** Formula presumes one electron per formula unit.

### D-07: Full-range Debye fit does not independently confirm γn or the low-T θD

**Claim (verbatim).** "The best possible fit gives the Sommerfeld coefficient γn = 10.93 mJ/mol K2 and θD = 106.65 K. These values are consistent with the values obtained later." (Sec. III E; Fig. 6b)

**Internal evidence.** The Debye curve follows C(T) only roughly over 2-290 K, deviating at tens of kelvin and at low T; a full-range fit cannot fix γn. Agreement with 106.11 K relies on the atom-count error (D-03).

**Literature.** -

**Alternatives.** A single Debye temperature cannot describe a soft heavy-element lattice at all T.

**Standard practice.** Residuals.

**Strongest reading.** An effective θD near 106 K describes intermediate-T heat capacity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b
- **Would settle it:** Low-T fit range and residuals.
- **Summary:** Full-range Debye fit does not independently confirm γn or the low-T θD.

### D-08: Jump read correctly; normalisation rests on an insecure γn

**Claim (verbatim).** "The normalized specific-heat jump, ∆C/γn Tc = 1.61, exceeds the weak-coupling BCS value of 1.43" (Sec. IV; Fig. 7)

**Internal evidence.** Fig. 7 jump 17.0 ± 0.3 mJ mol⁻¹ K⁻² / 10.62 = 1.60. The denominator is not secured (D-02) and no uncertainty is given; a 13% higher γn would remove the excess over 1.43. Conversely, if only about 7.2 mJ mol⁻¹ K⁻² belongs to the superconducting part (D-10), the ratio for that part is about 2.4.

**Literature.** C-004 gives the BCS value 1.426.

**Alternatives.** A broadened transition or a non-superconducting fraction shifts the ratio.

**Standard practice.** P-2.

**Strongest reading.** The jump is about 17 mJ mol⁻¹ K⁻²; the ratio depends on γn.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Fig. 7; paper: Fig. 6a
- **Would settle it:** γn with uncertainty and an entropy-conserving construction.
- **Summary:** Jump read correctly; normalisation rests on an insecure γn.

### D-09: Strong coupling stands; 1.05 rests on a wrong θD

**Claim (verbatim).** "electron-phonon coupling constant, λe−ph = 1.05 suggest strongly coupled type-II superconductivity" (Abstract; Sec. III E)

**Internal evidence.** Eq. 14 with θD = 106.11, Tc = 5.69, μ* = 0.13 gives 1.049. With the atom count corrected (θD = 84 K) it gives 1.22. McMillan's formula with θD is approximate at this coupling; μ* is assumed.

**Literature.** C-002 reports λ = 1.45 (Allen-Dynes, ω_ln) for In2Bi, also strong coupling.

**Alternatives.** μ* between 0.10 and 0.15 moves λ by roughly ±0.1.

**Standard practice.** P-2.

**Strongest reading.** λ is about 1.0-1.5, strong coupling; 1.05 is not the value the paper's data give.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 14; C-002
- **Would settle it:** θD recomputed and an ω_ln-based estimate.
- **Summary:** Strong coupling stands; 1.05 rests on a wrong θD.

### D-10: A single-gap curve fits, but not with the stated parameters

**Claim (verbatim).** "In the superconducting state, the electronic specific heat is best described by an s-wave BCS model with a gap 2∆0 /kB Tc = 4.05." (Abstract; Sec. III E; Fig. 7)

**Internal evidence.** With α = 2.025 and γn = 10.62 the α-model requires ΔC/T → -10.6 as T → 0, about -7.8 at 2 K and a jump of about 19-20. The plotted curve tends to -7.1, reads -5.6 at 2 K and peaks at 17. It is therefore not that model. It is matched (rms about 0.2 mJ mol⁻¹ K⁻², digitised, below 5.65 K) by an α-model with α ≈ 2.2 (2Δ0/kBTc ≈ 4.4) and a superconducting coefficient of about 7.2, leaving about 3.4 (a third of γn) as a residual linear term. With α = 2.025 and a free coefficient (about 8.0) the match is poorer (rms 0.7) but near the data scatter. The curve's entropy integral is close to zero, so entropy balance is not at issue. No other model is compared.

**Literature.** C-004 gives ΔC/γTc = 1.426 (α/1.764)².

**Alternatives.** A residual normal fraction, a second small gap, or a normal-state subtraction problem (D-02) could each produce the missing third; none is discussed.

**Standard practice.** P-13.

**Strongest reading.** Cel from 2 K to Tc is described by a nodeless single-gap curve with a gap above weak coupling, if only about 70-75% of γn is assigned to it. The value 4.05 and a fully superconducting γn = 10.62 are not established together.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; paper: Eqs. 15-16; C-004
- **Would settle it:** The fit parameters, including the superconducting and residual γ, and a two-gap comparison.
- **Summary:** Plotted curve is not α = 2.025 with γn = 10.62; a single-gap fit needs a reduced superconducting fraction.

## Group D summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-09, D-10
- Registry changes made in this phase: none
