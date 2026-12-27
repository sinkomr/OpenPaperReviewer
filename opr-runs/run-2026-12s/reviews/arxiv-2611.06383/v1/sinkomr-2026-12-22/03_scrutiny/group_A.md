# Group A scrutiny

### A-01: alloy composition

**Check.** The nominal composition and a mass change below 0.04 wt% over six re-melts are stated (p. 45). No chemical analysis is reported, but the claim only says the target was considered obtained.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Mass balance makes the nominal composition reasonable; no chemical assay is given.

### A-02: transformation temperatures

**Claim (verbatim).** "The martensite start (Ms), finish (Mf), austenite start (As) and finish (Af) temperatures of the specimen prepared in this procedure were 408 K, 314 K, 375 K and 460 K, respectively." (Appendix, p. 45)

**Internal evidence.** Four temperatures are stated with no measurement method, curve or uncertainty (p. 45).

**Literature.** No outside source used.

**Alternatives.** Different methods (calorimetry, microscopy, strain) can give temperatures that differ by several kelvin; nothing says which was used.

**Standard practice.** A transformation-temperature claim normally names the method and criterion (P-2).

**Strongest reading.** The values are reported; how they were obtained is not.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Appendix, p. 45
- **Would settle it:** The thermal-analysis curve or the method and criterion used.
- **Summary:** Stated without method, data or uncertainty.

### A-03: extrapolation of lattice parameters

**Claim (verbatim).** "The lattice parameter values at Ms and θc given in Section 3 were linearly extrapolated from those in Table 3." (Appendix, p. 45)

**Internal evidence.** Refitting all five rows of Table 3 by least squares gives, at 408 K, α = 0.9697, β = 1.0291, γ = 0.9995, not the stated 0.9712, 1.0296, 1.0003 (slopes per K: α −4.6e-5, β −1.14e-4, γ −7.8e-5). No linear fit to any subset of two or more rows gives any of the three stated values to four decimals. Using only 403 and 393 K gives α = 0.9696, β = 1.0308, γ = 1.0004. α is 0.9699 to 0.9705 for T ≥ 383 K with no upward trend, so no linear extrapolation to 408 K reaches 0.9712. The θc values (α = 0.9745, β = 1.0272, γ = 1.0002, p. 14) lie above all tabulated α, although Table 3's trend has α falling on heating.

**Literature.** No outside source needed.

**Alternatives.** Table 3 may be mistyped, or the values may come from a different data set or analysis; the paper gives nothing to decide. The differences at 408 K (0.0015, 0.0005, 0.0008) are inside the stated ±0.003, so this concerns the stated procedure and the product αβ more than the angles. With the refitted α and β the two smallest rotation angles move from 0.47° and 0.55° to 0.52° and 0.61° and the ordering of pairs is unchanged; γ = 1 and αβ = 1, assumed on p. 14, remain reasonable within ±0.003 (Table 3).

**Standard practice.** P-10: an extrapolation should be reproducible from the tabulated points.

**Strongest reading.** The stated values are within ±0.003 of the measured ones; they are not a linear extrapolation of Table 3.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 3, p. 46; paper: Sec. 3.1, p. 14
- **Would settle it:** The fit that produced the values at 408 K and at θc, with θc stated.
- **Summary:** Linear fits to Table 3 do not give the values the paper says were obtained that way.

### A-04: volume change near one

**Claim (verbatim).** "det Ui = αβγ = 1.0002 is extremely close to 1" (Sec. 3.1, p. 14)

**Internal evidence.** The product of the p. 14 values is 1.0002 (recomputed 1.00025). The extrapolation of Table 3 itself gives αβγ = 0.9974 (A-03). With ±0.003 on each ratio the product is uncertain by about ±0.005.

**Literature.** No outside source used.

**Alternatives.** A volume change of a few tenths of a percent is compatible with the data.

**Standard practice.** P-2: no uncertainty is carried into the product.

**Strongest reading.** The volume change is small, |det U − 1| of order 0.5 % or less; not shown to be 2e-4.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 14; paper: Table 3
- **Would settle it:** Lattice parameters at Ms with an uncertainty, or direct dilatometry.
- **Summary:** Small volume change is supported; the quoted closeness exceeds the data's accuracy.

### A-05: middle eigenvalue close to one

**Check.** Table 3 gives γ = 1.0003 at 403 K and 1.0001 at 393 K, with ±0.003 accuracy, so |γ − 1| is at most a few times 10^−3 near Ms. That supports "very close to 1" as worded.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Measured γ near Ms is within 0.3 % of 1.

### A-06: bound on |γ − 1|

**Claim (verbatim).** "Since |λ2 − 1| < 4 × 10−4 we assume from now on that 0 < α < γ = 1 < β." (Sec. 3.1, p. 14)

**Internal evidence.** The bound follows from the single value 1.0003. Table 3 states ±0.003, about eight times the bound, and the Table 3 extrapolation gives |γ − 1| = 5e-4.

**Literature.** No outside source used.

**Alternatives.** γ could differ from 1 by a few parts in a thousand.

**Standard practice.** P-2, P-10.

**Strongest reading.** |γ − 1| ≲ 0.003; γ = 1 is a reasonable modelling assumption.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 3
- **Would settle it:** A refinement of γ near Ms with precision better than 4e-4.
- **Summary:** The 4e-4 bound is far tighter than the stated accuracy.

### A-07: orientation spread within variants

**Claim (verbatim).** "the orientation dispersion for each variant is less than 1.1◦" (Sec. 2.1, p. 7)

**Internal evidence.** Fig. 2b shows variant 1 only; the text gives 1.1° for variant 1 and says similar results were obtained for the other 11 (p. 9), without numbers.

**Literature.** No outside source used.

**Alternatives.** The spread is comparable to the EBSD angular resolution, and it is larger than the 0.47° and 0.55° incompatibility angles it is used beside.

**Standard practice.** P-4: clean-up and assignment tolerance are not given.

**Strongest reading.** Variant 1 has a spread of about 1.1°; the same is asserted for the rest.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; paper: p. 9
- **Would settle it:** A table of orientation spread for all 12 variants.
- **Summary:** Shown for one variant of twelve.

### A-08: no internal twins

**Claim (verbatim).** "the martensitic plates are not internally twinned because the middle eigenvalue of the transformation strain is very close to 1" (Sec. 2.1, p. 7)

**Internal evidence.** Each variant appears in one orientation in the EBSD data. γ ≈ 1 means a habit plane needs no internal twinning. No TEM of this alloy is shown.

**Literature.** [25] reports TEM of habit-plane variants in a β-Ti alloy, but its abstract does not settle this for Ti76Nb22Al2 [C-001].

**Alternatives.** Twins finer than the EBSD step would not be resolved.

**Standard practice.** P-8, P-9: step size is not given.

**Strongest reading.** No twins are seen at the EBSD scale, and theory does not require them.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7
- **Would settle it:** TEM of a plate, or the EBSD step size against expected twin width.
- **Summary:** Absence of fine twins is inferred, not observed.

### A-09: no dislocations (cited)

**Claim (verbatim).** "Previous studies in similar alloys [25] have shown that dislocations do not exist inside these martensitic plates." (Sec. 2.1, p. 7)

**Internal evidence.** Asserted by citation only.

**Literature.** Only the abstract of [25] was read; it does not mention dislocations [C-001].

**Alternatives.** Not applicable.

**Standard practice.** P-9.

**Strongest reading.** Cannot be judged from the material read.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-001
- **Would settle it:** The full text of [25] or TEM of this alloy.
- **Summary:** The cited statement is not in the part of the source that could be read.

### A-10: plates share gradient 1 + a1⊗n1

**Claim (verbatim).** "This means that the martensitic plates are compatible with austenite and have approximately the same deformation gradient: R1U1 = 1 + a1 ⊗ n1." (Sec. 2.1, p. 9)

**Internal evidence.** The computed trace of n1 matches the long axis of variant-1 plates (Fig. 2b). n1 is almost edge-on (84° from the surface normal by the indices given), which makes the trace well defined. Variants were assigned by matching to calculated orientations.

**Literature.** No outside source used.

**Alternatives.** One surface trace fixes one line in the habit plane, not the plane; EBSD gives lattice orientation, not the full deformation gradient. Assignment to the nearest of 12 theoretical orientations makes agreement partly built in.

**Standard practice.** P-4: the misorientation tolerance and residuals are not given.

**Strongest reading.** Plate traces and orientations are consistent with the theoretical variants.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; paper: Appendix, p. 46
- **Would settle it:** Residual misorientation for each variant, and two-surface trace analysis of habit planes.
- **Summary:** Consistent with theory but not an independent measurement of the gradient.

### A-11: grain boundary undeformed

**Claim (verbatim).** "the smoothness of the GB and the apparent lack of correlation between the microstructures on either side suggest that it is undeformed" (Sec. 2.1, p. 9)

**Internal evidence.** Fig. 2a shows a smooth prior-austenite boundary with fine plates beside it.

**Literature.** No outside source used.

**Alternatives.** A boundary can stay smooth while being sheared or stretched by a few per cent, so smoothness does not distinguish y = x from a uniform deformation.

**Standard practice.** P-3: no reference line or marker.

**Strongest reading.** The boundary shows no visible kinking; y = x is a reasonable modelling assumption, which is how the text uses it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; paper: p. 9
- **Would settle it:** Surface relief or digital image correlation across the boundary.
- **Summary:** Smoothness is weak evidence for zero boundary displacement.

## Group A summary

- Verdicts: 2 Supported, 6 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-03, A-05
- Registry changes made in this phase: none
