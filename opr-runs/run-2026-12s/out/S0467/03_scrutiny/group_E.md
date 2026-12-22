# Group E: Optical properties

### E-01: Feature at 1.5 eV

**Claim (verbatim).** "A weak feature near 1.5 eV may be associated with an intra-4f transition of Yb3+." (p. 20; Fig. 4)

**Internal evidence.** Fig. 4 shows a narrow spike at 1.52 ± 0.03 eV (about 815 nm) next to dips to zero at 1.25-1.4 eV.

**Literature.** [C-002] states that 4f13 has only two multiplets separated by about 10000 cm-1 and reports lines at 9760-10505 cm-1 (1.21-1.30 eV) for Yb3+ in Y2SiO5. 1.5 eV is 12100 cm-1.

**Alternatives.** Speculation: an instrumental step or spike at the detector/grating changeover of the spectrophotometer (commonly near 800-850 nm, unverified here); the genuine Yb3+ absorption near 1.27 eV sits where the baseline is folded (E-02).

**Standard practice.** A blank BaSO4 run over the same range would show an instrumental feature (P-6).

**Strongest reading.** There is a small narrow feature at 1.52 eV; it is not a Yb3+ f-f line.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4; C-002
- **Would settle it:** A baseline/blank spectrum with the changeover wavelength moved.
- **Summary:** Yb3+ has one excited 4f multiplet near 10000 cm-1 (about 1.24 eV); 1.5 eV lies above its crystal-field levels.

### E-02: Weak sub-gap absorption

**Claim (verbatim).** "At low photon energies, the transformed absorption-related quantity 𝛼𝐾𝑀 remains close to zero, indicating weak absorption in this region" (p. 20; Fig. 4)

**Internal evidence.** α_KM is 0-0.2 below 3 eV. In Fig. S2 (αhν)^0.5, proportional to |1-R|, falls to zero with V-shaped cusps near 1.25, 1.40 and 2.97 eV (calculation from Eq. 1: (1-R)²/2R vanishes only at R = 1).

**Literature.** Not applicable.

**Alternatives.** R passing through 1 against the BaSO4 reference (sample more reflective than reference, or drift); an exact tangency at R = 1 three times is implausible.

**Standard practice.** Report R(λ) and the baseline procedure (P-5, P-20).

**Strongest reading.** Sub-gap absorption is weak; its value and shape are not reliable.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2; paper: Fig. 4
- **Would settle it:** Publish the raw reflectance spectrum and blank.
- **Summary:** Absorption is small, but the curve touching zero and rising again indicates reflectance crossing 1, an uncorrected baseline.

### E-03: Optical gap value

**Claim (verbatim).** "Optical measurements based on diffuse-reflectance spectra and Tauc analysis yield an estimated optical gap of ∼3.28 eV under the direct-allowed transition assumption" (Abstract; p. 21; Conclusions)

**Internal evidence.** Intercept 545.32/166.51 = 3.275 eV. Points digitized from Fig. 5b over 3.35-3.50 eV give 3.275 eV.

**Literature.** The method is the usual Tauc construction [21]; [21] itself was not opened and concerns amorphous Ge.

**Alternatives.** Fit window moves the intercept by about ±0.03 eV (E-04); the transition type moves it by about 0.28 eV (E-05); baseline (E-02) by an unknown, probably smaller, amount.

**Standard practice.** An uncertainty that includes these choices (P-4).

**Strongest reading.** A direct-allowed Tauc estimate of 3.28 eV, stated as an assumption-dependent estimate, is what the data give.

The claim carries its own assumption; the model choice is judged in E-05.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b
- **Summary:** Under the stated assumption the fit reproduces 3.28 eV; no uncertainty is given and the indirect alternative differs (E-05).

### E-04: Fit-window stability

**Claim (verbatim).** "additional fits were performed over neighboring intervals, yielding approximately identical optical gaps with deviations of less than 0.01 eV" (p. 21)

**Internal evidence.** Digitized from Fig. 5b: 3.30-3.40 eV gives 3.243; 3.35-3.45, 3.263; 3.35-3.50, 3.275; 3.40-3.50, 3.291 eV. The data curve upward, so the intercept drifts with the window.

**Literature.** Not applicable.

**Alternatives.** Very small shifts (about 0.01 eV) of the window would give agreement within 0.01 eV.

**Standard practice.** List windows and results (P-9).

**Strongest reading.** The gap is stable to about ±0.03 eV for reasonable windows.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b; paper: p. 21
- **Would settle it:** A table of intervals and intercepts.
- **Summary:** The intervals are not given; windows shifted by 0.05 eV on the plotted data move the gap by 0.01-0.03 eV.

### E-05: Indirect model set aside

**Claim (verbatim).** "it exhibited a pronounced kink in slope near approximately 3 eV rather than a single well-defined linear absorption-edge region" (p. 22; Fig. S2)

**Internal evidence.** The kink at 2.97 eV is the cusp of |1-R| (E-02). From 3.05 to 3.45 eV the points digitized from Fig. S2 are close to linear and extrapolate to 2.99-3.00 eV for four windows, as stable as the direct fit.

A check in verification: converting the points above 3 eV back to R and dividing by a trial baseline of 1.1-1.3 moves the indirect intercept only from 3.00 to 2.94-2.98 eV (direct 3.28 to 3.27 eV).

**Literature.** Powder reflectance alone does not fix direct versus indirect; a calculation for the related Gd2MoO6 gives an indirect gap [C-009], a different compound.

**Alternatives.** A baseline offset, not the band structure, makes the kink; after removing the offset the indirect plot would show an ordinary edge.

**Standard practice.** Correct the baseline, then compare both transition types, or use single-crystal transmission or a band calculation (P-20).

**Strongest reading.** The data are compatible with either a direct-type estimate of 3.28 eV or an indirect-type one near 3.0 eV; the reason given for preferring the former does not hold. The wide-gap conclusion survives.

**Defence.** The paper states that 3.28 eV is an estimate 'under the direct-allowed transition assumption rather than as definitive evidence of a direct fundamental bandgap' (p. 22), and repeats the assumption in the abstract and conclusions. No conclusion ignores it, so the gap wording and the wide-gap statement stand as written. The paper does not say that the alternative gives about 3.0 eV; that is a caveat to add.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2
- **Would settle it:** Baseline-corrected reflectance analysed both ways, or polarized transmission on a thin crystal with a DFT band structure.
- **Summary:** The kink is where the plotted quantity touches zero (reflectance equal to 1); above it the indirect plot is linear and extrapolates to about 3.0 eV.

### E-06: Wide-gap oxide

**Check.** The edge rises above about 3.05 eV in Fig. 4 and the crystals are colorless; either Tauc model gives a gap of 3 eV or more.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4; paper: Methods p. 5
- **Summary:** A sharp edge near 3 eV and colorless crystals agree.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
