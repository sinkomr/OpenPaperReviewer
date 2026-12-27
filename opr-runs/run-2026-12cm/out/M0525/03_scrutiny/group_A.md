# Phase 3: Group A, Crystal and molecular structure (diffraction)

### A-01: Transition then progressive bending

**Claim (verbatim).** "SC-XRD reveals an initial transition from the γ- to β-polymorph, followed by progressive bending deformation of the coronene framework with further compression." (Sec. 1, p. 3; Fig. 5a)

**Internal evidence.** The inset table of Fig. 2 and Fig. 5a show the cell change at 1.0 GPa and θbent falling from 178.7(4)° at 5.2 GPa to 176.8° at 19.5 GPa. The maximum atomic height rises from about 0.02 to 0.08 Å (p. 6).

**Literature.** None needed beyond the paper.

**Alternatives.** Refinement noise at high pressure: the trend over five pressures is monotonic within the error bars, and the paper states that the height exceeds the positional uncertainty only near 15 GPa.

**Standard practice.** Completeness, restraints and hydrogen treatment should be reported for high-pressure refinements (P-8); they are not in the main text.

**Strongest reading.** A γ to β change below 1 GPa, then a small chair-like distortion growing above about 5 GPa.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1; Fig. 2 inset table; Fig. 5a
- **Summary:** Both steps are shown; the deformation is small (about 3°) and appears above about 5 GPa.

### A-02: Cell changes at the transition

**Check.** Text, Fig. 2a and the inset table agree. The cell volumes recomputed from a, b, c and β agree with the printed values within 0.2 Å3.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Consistent across text, figure and table.

### A-03: The 1.0 GPa phase is β-coronene

**Check.** Space group and herringbone angle (48.3°) match the β form. C-001 reports β with P21/n, herringbone angle 49.71°, and its appearance on cooling below about 150 K; C-003 identifies the low-temperature phase as β. The specific temperature of 80 K was not found in the text of C-001 read.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Potticary et al. and Salzillo et al. describe β-coronene with these features.

### A-04: b axis is the most compressible

**Check.** From 1.0 to 19.5 GPa, a falls 7.5 %, c 6.5 %, and b 16.3 % using b = 3.0898 Å. The table prints b = 2.0898(6) Å at 19.5 GPa, which does not give the printed volume of 461.2 Å3; 3.0898 Å does. It is a typographical error.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed percentages agree; one table digit is wrong.

### A-05: Equation-of-state parameters

**Claim (verbatim).** "The resulting bulk modulus (K0) was 8.1(6) GPa, with its pressure derivative (K’0) of 9.3(8) and a fitted reference volume (V0) of 320.1(6) Å³." (Sec. 2.1, p. 4; Fig. 2b)

**Internal evidence.** The third-order Birch-Murnaghan expression with V0 = 320.1 Å3, K0 = 8.1 GPa, K' = 9.3 gives P = 0.04 GPa at the 1.0 GPa volume (318.7 Å3 per molecule) and 10.1 GPa at 230.6 Å3 (19.5 GPa). With the same K0 and K' but V0 ≈ 355 Å3 the eight β points are reproduced (r.m.s. 0.27 GPa), about as well as by a free refit (V0 ≈ 344 Å3, K0 ≈ 13 GPa, K' ≈ 7.0, r.m.s. 0.25 GPa; two volumes read from Fig. 2b). The plotted curve starts near 340 Å3. The quoted set is therefore inconsistent; which parameter is wrong cannot be settled.

**Literature.** None needed beyond the paper.

**Alternatives.** A non-zero reference pressure would change the meaning of V0, but none is stated, and adding 1 GPa to the computed values still gives only 11.1 GPa at the last point.

**Standard practice.** An EoS fit reports the reference pressure and reproduces its data (P-6).

**Strongest reading.** The β volumes follow a smooth third-order curve; V0 is misreported, and K0 is between about 8 and 13 GPa depending on V0.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b; inset table of Fig. 2
- **Would settle it:** The EosFit output file and the V(P) table with uncertainties.
- **Summary:** The quoted set misses the data by up to 9 GPa because V0 is inconsistent; with a corrected V0 the quoted K0 and K′ can fit.

### A-06: Bulk modulus comparable to other PAHs

**Claim (verbatim).** "The bulk modulus is comparable to those reported for PAHs, including naphthalene (C₁₀H₈, K₀ = 8.4(10) GPa), anthracene (C₁₄H₁₀, K₀ = 8.4(5) GPa),[28] and dicoronylene (C₄₈H₂₀, K₀ = 9.1(2) GPa).[29]" (Sec. 2.1, p. 4-5)

**Internal evidence.** The reference values agree with the sources opened. The coronene K0 is not pinned down: the quoted K0 and K' fit the data only with V0 ≈ 355 Å3 instead of the quoted 320.1 Å3, and a free refit gives about 13 GPa (A-05).

**Literature.** C-007 gives the naphthalene and anthracene values (with K' = 5.5 and 8.0). C-008, a preprint of ref. 29, gives 9.1(2) GPa. K0 and K' are correlated, so moduli fitted with different K' are only loosely comparable.

**Alternatives.** None material.

**Standard practice.** No gap beyond what is noted above.

**Strongest reading.** Coronene's bulk modulus is of the same order as those of other PAHs, about 8 to 13 GPa.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** A-05
- **Basis:** paper: Fig. 2b; C-007; C-008
- **Would settle it:** A corrected fit, compared at a common K'.
- **Summary:** The same order of magnitude holds; the exact K0 awaits a consistent equation-of-state fit.

### A-07: Planar below 5 GPa

**Check.** Fig. 2c and Fig. 5a agree; Fig. S8 was not supplied.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The statement is limited to what the refinement resolves.

### A-08: Bending angle above 5.2 GPa

**Claim (verbatim).** "The resulting bending angle, θbent, increased progressively above 5.2 GPa, from 1.3(4)° to 3.19(13)° at 19.5 GPa." (Sec. 2.1, p. 6; Fig. 5a)

**Internal evidence.** Fig. 5a shows 178.7°, 178.4°, 177.7°, 177.3°, 177.4°, 176.8°. The ambient point deviates by 0.75°, more than at 1.0 or 4.1 GPa, so about 0.7° is a floor of the method.

**Literature.** None needed beyond the paper.

**Alternatives.** None material.

**Standard practice.** No gap beyond what is noted above (P-8).

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a
- **Summary:** The trend above 5 GPa exceeds the error bars and the low-pressure scatter.

### A-09: β retained to 19.5 GPa

**Claim (verbatim).** "The β-polymorph was retained up to 19.5 GPa, with no further crystallographic phase transition detected." (Sec. 2.1, p. 6)

**Internal evidence.** P21/n cells with smooth a, b, c, β are tabulated to 19.5 GPa.

**Literature.** C-002 (abstract) reports transitions at 1.5 and 12.2 GPa to P2/m and Pmmm and near-loss of crystallinity above 17.1 GPa. The paper lists it (ref. 51) but does not discuss the disagreement in the main text. Different pressure media or powder against single crystal could explain it; the paper states no medium.

**Alternatives.** A subtle transition that keeps the metric smooth: the structures are not shown beyond the tabulated cells.

**Standard practice.** State the pressure medium and discuss the earlier report (P-3, P-9).

**Strongest reading.** This crystal keeps a P21/n β cell to 19.5 GPa.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: inset table of Fig. 2; C-002
- **Summary:** Single-crystal cells are continuous to the highest pressure.

### A-10: Loss of reflections above 19.5 GPa

**Claim (verbatim).** "At pressures beyond this limit, the diffraction reflections of coronene disappeared, most likely because of pressure-induced loss of crystallinity." (Sec. 2.1, p. 6)

**Internal evidence.** No diffraction pattern or pressure value is shown.

**Literature.** None needed beyond the paper.

**Alternatives.** Crystal damage, gasket collapse or non-hydrostatic strain on one crystal.

**Standard practice.** No gap beyond what is noted above.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1, no pattern shown
- **Would settle it:** The patterns above 19.5 GPa and the pressure medium.
- **Summary:** No data are shown for it.

## Group A summary

- Verdicts: 7 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01, A-07, A-08
- Registry changes made in this phase: none
