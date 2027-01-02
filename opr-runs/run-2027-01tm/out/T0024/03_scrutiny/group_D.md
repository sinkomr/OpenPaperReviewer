# Phase 3: Group D, Comparison with DFT

### D-01: Overall agreement with DFT

**Claim (verbatim).** "The calculations reproduce the low-energy peak, the low conductivity of PtSe2 above this peak, and the continuum of PtTe2." (Sec. III, p.4)

**Internal evidence.** Vector data of Fig. 2. PtSe2: a peak at about 1300 cm^-1 (scaled axis) matches the position; height 0.65e3 against 0.09e3 measured (the inset multiplies experiment by 3). PtTe2: measured 1.86e3 at 1131 cm^-1; calculated 0.51e3, rising from 600 to 3500 cm^-1 with a shoulder near 1400 cm^-1 but no peak. The C→D term alone has a broad hump near 1100 cm^-1 of about 0.37e3, a fifth of the measured height. Low PtSe2 conductivity and a PtTe2 continuum are reproduced.

**Literature.** None needed.

**Alternatives.** Broadening or k-mesh could blur a weak peak, but the mesh is dense and no broadened peak appears. The PtTe2 peak may involve a shifted Fermi level, many-body effects or another band pair.

**Standard practice.** Peak-by-peak comparison with stated residual differences (P-17). (P-17)

**Strongest reading.** The calculations give the PtSe2 peak position (after 1.21 scaling), weak PtSe2 conductivity above it, and a PtTe2 continuum.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a,d
- **Would settle it:** A calculated PtTe2 spectrum, possibly with an adjusted Fermi level, that shows a maximum near 1131 cm^-1, or a statement that it does not.
- **Summary:** The calculated PtTe2 spectrum has no low-energy peak, and the calculated PtSe2 peak is about seven times the measured one.

### D-02: No scaling needed for PtTe2

**Claim (verbatim).** "For PtSe2, the energy axis of the calculated spectra is multiplied by a factor of 1.21 to match the experiment, whereas no scaling is required for PtTe2." (Sec. III, p.4)

**Internal evidence.** PtTe2, unscaled: σ1 reaches 4e3 at 4920 cm^-1 (calculation) and 6860 (experiment), a ratio of 1.39, larger than the 1.21 applied to PtSe2 (the ratio depends on the level chosen: 1.1 at 2e3). At 5000 cm^-1 the calculation is 4.5e3 against 2.5e3. The two agree to about 20% only between about 2500 and 3500 cm^-1; below that the calculation is lower, including the peak (D-01).

**Literature.** The paper itself invokes semilocal-functional underestimation for PtSe2.

**Alternatives.** Interband broadening or matrix-element errors could also lower the measured rise; the paper does not discuss the difference.

**Standard practice.** The same correction criterion applied to both compounds (P-17). (P-17)

**Strongest reading.** No scaling was applied to PtTe2 and the overall rise of a mid-infrared continuum is obtained; the agreement is qualitative. The paper calls the scaling a phenomenological correction that leaves band assignments unchanged (Sec. III, p.4), so the conclusions do not depend on this sentence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d
- **Would settle it:** A fit of one energy factor for PtTe2 by the same criterion used for PtSe2, with residuals.
- **Summary:** Unscaled PtTe2 agreement is only qualitative: the main calculated rise lies about 30% lower in energy than the measured one.

### D-03: Nature of the scaling

**Check.** Correct by construction. The scaled energies are not carried to the bands or overlap, and stretching the axis at fixed σ1 adds 21% to the integrated weight.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a,c
- **Summary:** True by construction: only the plotted spectral axis is scaled.

### D-04: Origin of the low-energy peak

**Claim (verbatim).** "The low-energy peak originates from C→D transitions near K, whereas most of the interband conductivity arises from B→C transitions." (Sec. III, p.4; Conclusions)

**Internal evidence.** PtSe2: C→D gives a sharp peak at the measured position. PtTe2: C→D is a hump of about 0.35e3 near 1100 cm^-1, and the total has no maximum, against a measured peak of 1.86e3 (D-01). The B→C statement holds (72% and 60% of the calculated weight).

**Literature.** None needed.

**Alternatives.** For PtTe2 the measured peak could come from other states near EF; the calculation does not discriminate.

**Standard practice.** Assignment of a peak needs the calculation to produce it (P-17). (P-10, P-17)

**Strongest reading.** The C→D term does have a broad maximum near 1100 cm^-1 in PtTe2, at the measured position. In the calculation the only transitions of appreciable weight at 1100 to 1300 cm^-1 in PtSe2, and the largest part near 1100 cm^-1 in PtTe2, are C→D. The PtSe2 assignment is established; the PtTe2 one is plausible but not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c,d,f
- **Would settle it:** The same calculation reproducing the PtTe2 peak, or a k-resolved decomposition showing a sharp C→D contribution.
- **Summary:** Supported for PtSe2; for PtTe2 the calculated C→D term is a broad low hump and the total has only a shoulder, not the measured peak.

### D-05: Continuum assignment

**Claim (verbatim).** "The calculations attribute this continuum to transitions from a predominantly chalcogen-p band into a Pt-d band." (Abstract)

**Internal evidence.** In Fig. 2f B→C rises from about 0.4e3 at 1500 cm^-1 to 4.4e3 at 5000 cm^-1 and dominates. Fig. 3 shows B with chalcogen p weight and C with Pt d.

**Literature.** Consistent with the described orbital trend [C-010].

**Alternatives.** C→D contributes up to about half below 2000 cm^-1.

**Standard practice.** Quantitative orbital weights are not given (D-07). Magnitudes are off above 3500 cm^-1 (D-02). (P-10)

**Strongest reading.** As written, as a statement about the calculation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2f, 3
- **Summary:** B→C is the main calculated contribution from about 1500 to 8000 cm^-1.

### D-06: Onsets explain weak PtSe2 response

**Claim (verbatim).** "the B→C transitions begin at about 2125 cm−1 on the scaled energy axis, above the low-energy peak. This explains the weak interband conductivity between this peak and the strong absorption band at 1.50 eV." (Sec. III, p.3-4)

**Internal evidence.** Fig. 2c: B→C is about 0.2e3 at 5000 and 0.75e3 at 7000 cm^-1, so it is allowed but weak far above onset.

**Literature.** None needed.

**Alternatives.** Small joint density of states or matrix elements at low photon energy.

**Standard practice.** Separate onset from strength (P-10). (P-10)

**Strongest reading.** The onset explains the absence of B→C below about 2125 cm^-1; above it the weakness reflects small calculated weight.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Would settle it:** Joint density of states and matrix elements for B→C versus energy.
- **Summary:** An onset at 2125 cm^-1 cannot explain weakness between 2125 and about 8000 cm^-1, where B→C is allowed.

### D-07: Orbital character of band B

**Check.** Fig. 3 line widths and the DOS below EF support it qualitatively. Orbital fractions at the Fermi wave vectors are not tabulated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Summary:** Fat bands and DOS show mainly chalcogen p weight; no numbers are given.

### D-08: Anisotropy

**Claim (verbatim).** "The calculated anisotropy is weak in both compounds." (Appendix D, p.7)

**Internal evidence.** Vector data of Fig. 7: σzz/σxx is about 0.4 for PtSe2 at 15000-18000 cm^-1 and about 0.5 for PtTe2 from 5000 to 13000 cm^-1; integrated ratios above 2700 cm^-1 are 0.59 and 0.67. At low frequency the order reverses: σzz/σxx is about 5 near 4000 cm^-1 in PtSe2 and nearly 3 near 2000 cm^-1 in PtTe2.

**Literature.** None needed.

**Alternatives.** A reading in which a factor of two is "weak" for a layered compound is possible but not stated.

**Standard practice.** Figure and text should agree (P-8). (P-8)

**Strongest reading.** Both compounds conduct out of plane too; the anisotropy is a factor of about two over much of the range, which some would call modest for a layered compound, but it is several-fold at low frequency. The main-text comparison uses σxx and is unaffected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7
- **Would settle it:** Restating the anisotropy with numbers.
- **Summary:** Fig. 7 shows σzz and σxx differing by about a factor of two over much of the range, and several-fold at low frequency.

## Group D summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
