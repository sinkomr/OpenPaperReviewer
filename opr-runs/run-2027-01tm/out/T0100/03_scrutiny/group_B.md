# Group B: Band-structure tuning

### B-01: Gap versus back-gate voltage

**Claim (verbatim).** "For VBG = -10 V to -6 V, the gap energy remains nearly constant at Egap ≈ 28.5 meV" (Sec. II, p. 5; Fig. 2b,c)

Fig. 2c shows about 28.5, 28.5, 28, 27.5, 28 meV at -10 to -6 V with bars near ±2.8 meV. Reading slopes from Fig. 2b gives the same order (about 28 meV; calculation). The fit window and origin of the bars are not stated, so the absolute values carry that unstated choice.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Summary:** Plotted values are about 28.5 ± 2.8 meV over this range.

### B-02: Fields cancel at negative back gate

**Claim (verbatim).** "top- and back-gate fields approximately cancel: ETG ≈ VTG,peak/dTG ≈ VBG,peak/dBG ≈ EBG" (Sec. II, p. 5)

V/d is proportional to C·V for each gate. At VBG = -10 V the ridge is at VTG ≈ -0.6 V: CTG·VTG ≈ 29 nC/cm² against CBG·VBG ≈ 150 nC/cm² with the paper's 15 nF/cm² (112 with the slope-derived 11). At -6 V: 72 against 90. The two are close only near -5 V (calculation). This assumes, as the paper's formula does, that voltages are measured from zero; unknown built-in offsets could change the balance, but none is given. The explanation of a constant gap through zero net field is therefore not supported by the numbers shown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; p. 5 capacitances
- **Would settle it:** A stated zero-field reference and the computed net field versus VBG along the ridge.
- **Summary:** The paper's own voltages and capacitances give top and back fields differing about fivefold at -10 V.

### B-03: Gap optimized by dual gating

**Claim (verbatim).** "reaching a maximum value of Egap ≈ 33.1 meV for VBG = +6 V. Therefore, the band gap energy can be optimized using a dual-gating approach." (Sec. II, p. 7; Fig. 2c)

The extremes are 24.6 ± 2.8 meV (0 V) and 33.0 ± 2.9 meV (+6 V): a difference of 8.4 meV, about 2.1 combined standard errors if the bars are independent standard errors (calculation). Neighbouring points from +7 to +10 V sit near 31 meV, so a higher gap at positive VBG is suggested; the single maximum at +6 V is not resolved. Narrower statement: Egap tends to be larger above about +5 V.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Would settle it:** Stated fit windows, repeated Arrhenius sweeps and the resulting uncertainty.
- **Summary:** The variation is about two combined error bars and its error basis is unstated.

### B-04: Van Hove features follow the gates

**Claim (verbatim).** "This tunability is further reflected in the evolution of the van Hove singularities (VHS) in the valence and conduction bands (Figs. 2(d,e)), confirming that the topological band structure responds to the applied electric field." (Sec. II, p. 7; Fig. 2d,e, Fig. S3)

The shoulders in R03,12 change systematically between -10, 0 and +6 V, and the two-carrier analysis in Fig. S3 changes with them. The identification of the shoulders as van Hove singularities rests on the band calculation and earlier work; for the qualitative statement that the spectrum responds to the gates this is adequate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d,e; Fig. S3
- **Summary:** Shoulders change systematically with back-gate voltage and the Hall data agree.

### B-05: Up-sweep and scattering time

**Claim (verbatim).** "data are shown for the up-sweep, where the visibility of the VHS is better due to lower quantum scattering times [56]" (Sec. II, p. 7; SM p. 17)

Ref. [56] reports that gate training raises τq from 0.08 to 0.12 ps and that oscillation amplitudes are larger in the up-sweep [C-007]. Sharper features go with a longer quantum scattering time (lower scattering rate), so 'lower ... times' is the wrong way round; 'lower quantum scattering rates' is presumably meant.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** C-007
- **Would settle it:** Correcting the wording.
- **Summary:** The cited work finds features sharper when the quantum scattering time is longer.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
