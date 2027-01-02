# Group C: Neutron diffraction and magnetic structure

### C-01: Long-range AFM order

**Claim (verbatim).** "the appearance of additional reflections at T < TN unambiguously suggests an AFM ground state in BMTO" (Sec. III.C, p. 4; Fig. 3(a))

**Internal evidence.** Fig. 3(a,b). Onset about 3 K; chi and Cm give 2.5 K and Fig. 4 marks 3.3 K. The differences do not affect the existence of order.

**Alternatives.** A magnetic impurity phase would not index with the host cell; all three d values do (C-02).

**Standard practice.** P-3: instrument resolution is not given, so the correlation length behind 'long-range' is not quantified.

**Strongest reading.** Antiferromagnetic Bragg order below about 3 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(a,b)
- **Summary:** New reflections at d about 3.2, 4.1 and 7.4 A appear between 3.5 and 3 K at non-nuclear positions.

### C-02: Propagation vector

**Claim (verbatim).** "which can be indexed with a magnetic propagation vector k = (1/3, 1/3, 1/2)" (Sec. III.C, p. 4)

**Internal evidence.** 1/d^2 = 4(h^2+hk+k^2)/(3a^2) + l^2/c^2 with a = 5.8175 and c = 7.1264 A: (1/3,1/3,1/2) 7.44 A; (2/3,2/3,1/2) 4.17 A; (4/3,1/3,1/2) 3.21 A.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(a); paper: Sec. III.C
- **Summary:** Recomputed d spacings are 7.44, 4.17 and 3.21 A, matching the observed peaks; k_z = 1/2 gives antiparallel stacking.

### C-03: 120-degree order on both sites

**Claim (verbatim).** "below which the moments on both nonequivalent sites form a 120◦ AFM order within the ab-plane and are antiferromagnetically aligned along the c-axis" (Abstract; Sec. III.C, Fig. 3(c,d); Sec. V)

**Internal evidence.** Model 4 assumes equal moments on both sites, so the Mn2 moment is imposed rather than measured. The diffuse intensity is interpolated and fixed before the fit; no uncertainty on the moment.

**Alternatives.** Order on Mn1 alone (model 2); unequal moments (model 5); other in-plane arrangements with the same k. A powder average over domains can leave a 120-degree and an amplitude-modulated in-plane structure with the same intensities (calculation-level expectation, not tested here).

**Standard practice.** P-14: R factors of the rejected models and a symmetry analysis of powder-equivalent structures are needed.

**Strongest reading.** Order with k = (1/3,1/3,1/2), antiparallel along c, compatible with 120-degree in-plane order on Mn1.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c); paper: Sec. III.C
- **Would settle it:** Single-crystal or high-statistics polarized neutron data; at least, a table of R factors and refined moments for all five models.
- **Summary:** The data support k and stacking; four powder reflections on a fixed diffuse background (RF 20.6) do not fix the 120-degree arrangement or an ordered moment on the minority site.

### C-04: Model selection

**Claim (verbatim).** "Among the above models, model 4 shows the best agreement with the NPD pattern, reflected by the smallest RF = 20.6." (Sec. III.C, p. 4)

**Internal evidence.** Only model 4's RF is given. Model 5 refines the two moments independently; setting them equal gives model 4, and Mn2 = 0 gives model 2.

**Alternatives.** RF may differ from the minimised chi^2, or model 5 may not have converged; the paper says neither.

**Standard practice.** P-14.

**Strongest reading.** Model 4 reproduces the four reflections reasonably.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III.C
- **Would settle it:** chi^2, Rwp, RF and moments for models 1-5.
- **Summary:** The other R factors are not shown, and model 5 contains model 4 as a special case, so it cannot fit worse in the refined quantity.

### C-05: Reduced ordered moment

**Claim (verbatim).** "The refined Mn2+ moment is about 0.715 µB per Mn site. After taking into account the anti-site Ta/Mn mixing, the ordered moment remains far below the theoretical value of 5 µB for Mn2+ with S = 5/2." (Sec. III.C, p. 6)

**Internal evidence.** If 0.715 muB is per site: Mn1 ion 0.715/0.58 = 1.2 muB, Mn2 ion 0.715/0.17 = 4.2 muB. If per ion, the reduction holds on both.

**Alternatives.** Partial static order and short-range weight, as the paper says.

**Standard practice.** P-2.

**Strongest reading.** The ordered moment averaged over sites is far below 5 muB.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.C; paper: Table I
- **Would settle it:** State moments per Mn ion for each site with uncertainties.
- **Summary:** The normalisation is ambiguous and there is no uncertainty; per crystallographic site, 0.715 muB on the 17 percent occupied site would be 4.2 muB per ion.

### C-06: Coexisting long and short range

**Claim (verbatim).** "This indicates that short-range and long-range orders coexist in BMTO" (Sec. III.C, p. 4; title; Abstract)

**Internal evidence.** Fig. 3(a): broad maximum from 6 K to 2 K under the reflections from 3 K down. Its d is near that of (1/3,1/3,0), 8.73 A (calculation), consistent with in-plane correlations without fixed stacking.

**Alternatives.** Low-energy dynamic correlations integrated by the diffractometer would look the same; macroscopic phase separation is not distinguished from coexistence in one volume. Neither removes the two-component observation.

**Standard practice.** P-3.

**Strongest reading.** Bragg order and short-range (static or slow) correlations in the same sample.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a)
- **Summary:** Sharp magnetic reflections and a broad maximum near 8.5 A are both present at 2 K.

### C-07: Reverse Monte Carlo

**Claim (verbatim).** "the diffuse scattering was analyzed by reverse Monte Carlo analysis, which reproduces the broad maximum near d ≈ 8.5 Å very well … the resulting spin correlations are AFM for the nearest-neighbor Mn1–Mn1 pairs" (Sec. III.C, p. 4)

**Internal evidence.** Not shown.

**Standard practice.** P-6.

**Strongest reading.** A broad maximum exists (C-06).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.C
- **Would settle it:** Fig. S7 with box size, sites included and correlation values.
- **Summary:** The fit is only in Fig. S7.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-06
- Registry changes made in this phase: none
