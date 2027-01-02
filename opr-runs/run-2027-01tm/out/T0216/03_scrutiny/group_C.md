# Phase 3: Group C, Transport

### C-01: Room-temperature ρ and S

**Claim (verbatim).** "The variation of room temperature ρ and S as a function of In concentrations is plotted in Fig. 2(c)." (Sec. 3, p. 4; Fig. 2c)

**Internal evidence.** Fig. 2c (read, ρ ±0.0002 mΩ·m, S ±0.5 µV/K): ρ = 0.0029, 0.0023, 0.0014, 0.0096 mΩ·m; S ≈ 2.5, 24.4, 19.6, 20.8 µV/K taking the axis values as V/K (the label says µV/K, values of order 1e-5). No method, instrument, density, specimen count or uncertainty is given.

**Literature.** Undoped polycrystalline SnTe near 315 K in Jamwal et al. has ρ ≈ 0.37 mΩ·cm (0.0037 mΩ·m) and S ≈ 34 µV/K, read from their Fig. 12 [C-003]. The paper's ρ(0) is similar; its S(0) is about 14 times smaller.

**Alternatives.** For S(0): a measurement problem (contacts, small ΔT, offset voltage, sign), or a sample with an unusual carrier density or second phase. The x = 0.05 sevenfold rise in ρ could be cracks or porosity in one pellet. None is examined.

**Standard practice.** Describe the set-up, calibrate, give uncertainties, repeat specimens (P-10, P-11, P-16); compare x = 0 with literature (P-5, P-8).

**Strongest reading.** These are the values recorded for one set of samples; their reliability as material properties is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; C-003
- **Would settle it:** Re-measure S and ρ of all four samples, including x = 0, against a reference material.
- **Summary:** Values recorded without method or uncertainty; undoped S is far below a published value

### C-02: ρ falls, S rises

**Check.** In Fig. 2c, x = 0.02 and 0.04 both have lower ρ and higher S than x = 0, so the statement holds against the undoped sample up to x = 0.04. It does not hold between doped samples: from 0.02 to 0.04 both ρ and S fall (S 24 to 20 µV/K), and from 0.04 to 0.05 both rise (ρ about sevenfold).

**Severity.** No abstract or summary statement rests on this sentence and Fig. 2c shows the actual values; stating its range corrects it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Would settle it:** Error bars and replicate specimens.
- **Summary:** Holds for x = 0.02 and 0.04 against the undoped sample, not between doped samples

### C-03: Band-structure explanation

**Claim (verbatim).** "It is purely related to the variation of the double valence bands and the position of Fermi surface." (Sec. 3, p. 4)

**Internal evidence.** No carrier concentration, mobility, Pisarenko analysis, temperature dependence or calculation is given.

**Literature.** Valence-band convergence and In resonant states are studied for SnTe [C-001], [C-003]; that does not show they set these room-temperature values "purely".

**Alternatives.** Changes in hole density (In doping, Sn vacancies), porosity, secondary phases and measurement error are all untested.

**Standard practice.** Hall measurements at least (P-6).

**Strongest reading.** Band effects are a possible contribution.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 3
- **Would settle it:** Hall carrier concentration and mobility versus x.
- **Summary:** An exclusive electronic cause is asserted without any test

### C-04: PF from ρ and S

**Check.** Recomputing S²/ρ from Fig. 2c gives 0.002, 0.259, 0.269 and 0.045 mW m⁻¹ K⁻², matching Fig. 2d. The arithmetic holds, but the axis says µW m⁻¹ K⁻² (should be mW) and the S axis says µV/K (values are V/K).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2c-d
- **Would settle it:** Corrected axis units.
- **Summary:** Arithmetic consistent; two axis units are off

### C-05: Highest PF at x = 0.04

**Claim (verbatim).** "The highest power factor and maximum host phases are simultaneously achieved for the Sn0.96In0.04Te sample" (Abstract, p. 1; Sec. 1, 3)

**Internal evidence.** Fig. 2d: 0.259 at x = 0.02 and 0.270 at x = 0.04 (±0.003 reading), a 4% difference; 0.045 at x = 0.05; 0.002 at x = 0. No uncertainties or replicates.

**Literature.** Published undoped SnTe near 315 K gives PF = S²/ρ = (34 µV/K)²/(3.7e-6 Ω·m) = 0.31 mW m⁻¹ K⁻² [C-003], above every sample here. The paper does not claim to beat the literature.

**Alternatives.** A 4% difference is well inside what S (entering squared), contact geometry and specimen-to-specimen variation can produce (judgement; no uncertainty is given).

**Standard practice.** Uncertainty budget and repeat specimens (P-10, P-11).

**Strongest reading.** Among the four recorded values x = 0.02 and 0.04 are highest and not resolved from each other.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2d; C-003
- **Would settle it:** Replicate specimens of x = 0.02 and 0.04 with stated PF uncertainty.
- **Summary:** x = 0.04 exceeds x = 0.02 by only 4% with no uncertainty

### C-06: Maximum S at 4%

**Check.** Fig. 2c shows the largest S at x = 0.02 (about 24 µV/K); x = 0.04 has about 20 µV/K, the lowest of the doped samples. The sentence is very probably a slip for "power factor": the abstract and Sec. 3 pair the 4% sample with the highest PF. It is not in the abstract or title, so it is not headline, and correcting the word leaves the other conclusions unchanged.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Summary:** The paper's own Fig. 2c puts the maximum S at x = 0.02

## Group C summary

- Verdicts: 0 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
