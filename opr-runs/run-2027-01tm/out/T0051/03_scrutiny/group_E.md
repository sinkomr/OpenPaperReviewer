# Phase 3: Group E, Nernst conductivity and mechanism

### E-01: α extraction

**Check.** α = σxx·SA + σA·Sxx recomputed at 300 K: x=0.45: 6.41 (plot 6.27); x=0.09: 4.52 (4.53); x=0.21: 5.37 (5.42) A m⁻¹K⁻¹. Mismatches at 160 K, x=0.09: the 4(d) loop saturates near 3.96 but 4(g) plots 3.74±0.17; the 4(a) inset plots SAyx = 2.55 at 150 K, its loop saturating near 2.72.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1(n), 4
- **Summary:** Recomputation reproduces the 300 K values; small internal mismatches noted.

### E-02: Linear α(T) below 160 K

**Claim (verbatim).** "the αAyx of these three compounds exhibit a linear temperature dependence below 160 K" (p.4, Fig. 4(g-i))

**Internal evidence.** x=0.21 and 0.45 follow straight lines within bars. For x=0.09 the 120 K point (3.86) lies about 0.33 above the line and the 160 K point (3.74) about 0.22 below it (bars about ±0.17). The lines have intercepts of about 2.25, 1.8, 2.95 A m⁻¹K⁻¹: affine, not proportional.

**Strongest reading.** α rises approximately linearly, with a large offset, from 40 to 160 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(g-i)
- **Would settle it:** Data below 40 K and fit residuals.
- **Summary:** Approximately straight for two samples; not for x=0.09 within bars.

### E-03: Mott relation followed

**Claim (verbatim).** "At low temperature, the αAyx induced by the Berry curvature exhibits a linear behavior with temperature … following the Mott relation" (p.4)

**Internal evidence.** The Mott expression the paper prints, α = −(π²kB²T/3|e|)(∂σ/∂E), vanishes at T = 0. The plotted fits extrapolate to 2.25, 1.8 and 2.95 A m⁻¹K⁻¹, about 65-90 % of the 40 K values (x=0.45: α/T = 3.60/40 = 0.090 at 40 K and 5.45/160 = 0.034 at 160 K, a factor 2.6).

**Literature.** The Mott relation for anomalous transport links α to the energy derivative of the measured σxy [C-002]; at low T it gives α ∝ T for a temperature-independent derivative.

**Alternatives.** α ∝ T could hold only below 40 K, with a crossover above; or ∂σ/∂E depends strongly on T, which the fit does not include. Neither is examined.

**Standard practice.** Data below 40 K and a fit through the origin or including σxy(T) are needed (P-17).

**Strongest reading.** α increases from 40 to 160 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(g-i) and the Mott formula on p.4
- **Would settle it:** α below 40 K for the three crystals.
- **Summary:** The fits do not go to zero at T = 0, against the relation invoked.

### E-04: Intrinsic mechanism

**Claim (verbatim).** "indicating the ANE in these three compounds stem from the intrinsic Berry curvature mechanism [30]" (p.4)

**Internal evidence.** The sole evidence is the linear segment, which has a non-zero intercept (E-03). σAxy changes strongly with temperature (C-05).

**Literature.** The Mott relation normally holds for scattering-induced transport, and was shown to hold with an intrinsic AHE too, so obeying it does not select a mechanism [C-002]. The review [C-003] describes intrinsic AHC as roughly independent of σxx in the good-metal regime.

**Alternatives.** Skew scattering, side jump, magnon or Pr-moment scattering; none tested.

**Standard practice.** Scaling of σAxy or ρAyx with ρxx, or a calculation matched to α (P-18).

**Strongest reading.** Intrinsic contributions may be present.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(g-i), Fig. 3; C-002
- **Would settle it:** Temperature and disorder scaling of ρAyx against ρxx, with DFT values.
- **Summary:** Linearity does not distinguish mechanisms, and the data depart from α ∝ T.

### E-05: Deviation above 160 K

**Check.** All three fall below the extrapolated lines by 250-300 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(g-i)
- **Summary:** Visible in the figure.

### E-06: Mechanism of the enhancement

**Claim (verbatim).** "This significant improvement can be predominantly attributed to Pr-doping-induced Fermi level modification, which directly leads to a redistribution of Berry curvature across the Fermi surface." (Abstract, p.1; conclusion p.5)

**Internal evidence.** No quantity in the paper measures or calculates the Fermi level or Berry curvature of a doped composition. The chain is: AHC differs (C-05), so the Fermi level moved, so Berry curvature redistributed. La³⁺ and Pr³⁺ carry the same charge in the usual picture; Table I shows only a c/a change. The conclusion hedges ('suggested to stem'); the abstract says 'predominantly'.

**Literature.** No source for a Pr-induced Fermi shift is cited; [26] concerns the parent [C-001].

**Alternatives.** c/a distortion changing bands without a rigid shift; Pr 4f states or moments; changed scattering; crystal-to-crystal variation in Co or La stoichiometry.

**Standard practice.** Calculation for doped compositions, carrier density or ARPES, and a separation of intrinsic and extrinsic parts (P-7, P-18).

**Strongest reading.** x=0.45 has a larger α and SAyx at 300 K than the quoted parent; the cause is open.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: abstract; Figs. 3, 4; Table I
- **Would settle it:** DFT (with Pr 4f treatment) for x≈0.45 predicting σxy and αxy, compared with measured values at measured composition.
- **Summary:** No measurement or calculation supports the stated cause.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see Depends on lines in the registry
- Registry changes made in this phase: none
