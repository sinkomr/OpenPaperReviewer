# Scrutiny, group A: Surface states and capacitance

### A-01: Surface states detected by layer-resolved capacitance

**Claim (verbatim).** "Here, we use layer resolved capacitance measurements[26–29] to directly detect these surface states for N ≈ 13 layer rhombohedral graphene devices." (Abstract; p. 3, Fig. 1e-j)

**Internal evidence.** C_t and C_b differ in the way surface-polarized carriers require: both near c in a diamond around D = 0, one depressed at large n·D, both low at high |n| (Fig. 1e-f). C_asym vanishes at D = 0 and changes sign with carrier type at finite D (Fig. 1g,h,j). The region boundaries follow single-gate lines, as in Fig. 1i.

**Literature.** Single-gate tracking in a dual-surface regime is also reported in the cited transport preprint on R8G [C-001].

**Alternatives.** A uniform (bulk) distribution of carriers would give the same C_t and C_b and no single-gate boundaries; the measured asymmetry excludes it. Contact or series-resistance effects could lower one capacitance but would not track the sign of n·D in this way.

**Standard practice.** The absolute scale depends on offset subtraction and on setting c from the data (P-14; see A-02). The contrast between regions does not.

**Strongest reading.** Surface-localized carriers are detected through the relative behaviour of the two gate capacitances.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1e-j, Fig. S5c-d
- **Summary:** Gate-resolved capacitance shows distinct dual-, single-surface and bulk regions with the expected symmetry.

### A-02: Nearly all states are on the surfaces at low density

**Claim (verbatim).** "we quantify the extent of surface polarization, revealing that at low densities nearly all of the electronic states near the Fermi level are localized on either the top or bottom surface." (p. 1)

**Internal evidence.** The text on p. 3 reads C_sym ≈ 2c at low density as showing that the change in density matches the geometric capacitance to the surfaces. The Methods (p. 9) define c by C_sym = 2c in that same region, after subtracting parasitic offsets of 0.56, 0.60 and 1.69 c fixed by assuming zero signal in chosen regions. What is measured independently are ratios: C_sym falls to about 0.9 of the dual-surface value at high |n| (≈1.8 c).

**Literature.** No outside measurement of the absolute layer fraction was found.

**Alternatives.** Charge spread over a few outer layers, equal on both sides, would also give a dual-surface plateau that the calibration then labels 2c. The 10 % drop at high density and the Fig. 1c calculation make strong surface weight likely but do not give 'nearly all' from data.

**Standard practice.** A calibration of c independent of the sample region (hBN thickness and area, or quantum-oscillation gate calibration with the offsets fixed separately) is what would make the fraction measured (P-14). No uncertainty is given (P-2).

**Strongest reading.** At low density the states are predominantly surface-like, as the relative capacitance contrast and the band calculation indicate; the fraction is model- and calibration-dependent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p. 9 (c defined by C_sym = 2c in the dual-surface region)
- **Would settle it:** c computed from the measured hBN thickness and compared with the dual-surface C_sym after an independent offset calibration.
- **Summary:** The value C_sym = 2c at low density is set by the calibration, so it cannot by itself measure the fraction of states on the surfaces.

### A-03: Graphite capacitance ratio and dielectric constant

**Claim (verbatim).** "we estimate that c0 /c ≈ 13.3, implying an outof-plane dielectric constant ϵ⊥ R13G ≈ 16.6 for the rhombohedral graphite." (p. 5)

**Internal evidence.** c0/c recomputes from C_sym/c = 1 + (1 + c/c0)^-1: at C_sym = 1.93 c, c/c0 = 0.075 and c0/c = 13.3. The result is very sensitive: C_sym = 1.92 c gives 11.5 and 1.94 c gives 15.7, so a ±0.01 reading error is about ±15-20 %. Turning c0/c into ε⊥ needs the hBN thickness and permittivity (ε⊥ = (c0/c) ε_hBN d_graphite / d_hBN); neither thickness of hBN nor c is printed.

**Literature.** The Methods calculation uses ε⊥ = 3 with remote-band screening treated separately.

**Alternatives.** A small error in the parasitic offsets or in c changes C_sym by more than the 0.01 that matters here.

**Standard practice.** A derived constant needs its inputs and an uncertainty (P-2, P-11).

**Strongest reading.** c0/c of order ten follows from the stated reading; ε⊥ cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5; Methods p. 9
- **Would settle it:** Report d_hBN (or c in F/m²) and an uncertainty on the single-surface C_sym.
- **Summary:** The hBN thickness or gate capacitance needed to turn c0/c into ε⊥ is not given, and no uncertainty is stated.

### A-04: Enhanced dielectric constant attributed to remote bands

**Claim (verbatim).** "The enhancement of the rhombohedral graphite dielectric constant as compared to that of hBN can be attributed to the large dielectric response of the bands away from the Fermi level." (p. 5)

**Internal evidence.** The statement is not followed by a number: no model value of ε⊥ from the remote bands is compared with 16.6. The Hartree calculation uses ε⊥ = 3 and screens layer potentials with the bands, which could produce an effective value but is not evaluated.

**Literature.** None cited.

**Alternatives.** Calibration error in C_sym (see A-03) could move the inferred value by a large factor.

**Standard practice.** A mechanism claim would compare a computed effective dielectric response with the measured one.

**Strongest reading.** Band screening is a plausible source of the enhancement; it is not demonstrated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; Methods p. 13
- **Would settle it:** Evaluate c0 from the self-consistent layer potentials of the paper's own model.
- **Summary:** No calculation of the 16.6 value from the bands is shown.

### A-05: Single-gate tracking from surface screening

**Check.** The boundaries in Fig. 1i run at constant V_t or V_b. The cited R8G work gives the same screening explanation [C-001]. 'Completely' is an idealization that the slight curvature of the boundaries does not contradict at this resolution.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1i; C-001
- **Summary:** Standard screening argument, consistent with the data and with the R8G preprint.

### A-06: Negative compressibility at sharp features

**Check.** Fig. S5g shows C_sym rising from a baseline near 2.00 c to about 2.06 c and higher at two transitions. The excursions are local, so the calibration concern of A-02 does not remove them. Dynamical or contact artefacts at first-order transitions are not discussed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S5g
- **Summary:** The line cut shows sharp excursions above 2c on top of a flat calibrated baseline.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
