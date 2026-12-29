# Group A: Materials and matching

### A-01: droplet size

**Check.** Stated as a mean and a standard-deviation ratio. The sample size and method of sizing the gel batches are not given; nothing central depends on the second digit (P-10).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** routine sizing, stated without sample size

### A-02: Debye length

**Claim (verbatim).** "we used 10 mM potassium chloride (KCl) corresponding to a Debye length of 6 nm" (p. 4)

**Internal evidence.** For a 1:1 salt, λ_D = sqrt(ε_r ε0 k_B T / (2 N_A e² c)). At 295 K and c = 10 mol m⁻³, ε_r = 79 gives 3.0 nm; a water–glycerol mixture with lower ε_r ≈ 60 (recollection) gives 2.7 nm. The 1 mM SDBS only shortens it.

**Literature.** The earlier paper on this system estimates 2 nm with 20 mM KCl [C-001], which scales to 2.8 nm at 10 mM.

**Alternatives.** 6 nm would correspond to about 2.5 mM salt.

**Strongest reading.** The screening length is about 3 nm, so the hard-sphere-like conclusion holds more strongly.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4; C-001
- **Would settle it:** correct the value or the salt concentration.
- **Summary:** 10 mM 1:1 salt gives about 3 nm, not 6 nm

### A-03: optimal water fraction

**Claim (verbatim).** "rwopt = 0.482 is the water content for optimal refractive index matching" (p. 5)

**Internal evidence.** Fig. 1d has a measured maximum at r_w = 0.48 (ξ ≈ 150 µm). Eq. 2 has four free parameters and diverges at r_w^opt; the points at 0.52, 0.55 and 0.60 lie off the curve by more than their error bars, so the three-figure value has no stated uncertainty (P-2). The point spacing near the peak is 0.01, so the optimum is located to about ±0.01. Which X_dense the droplets had in this test is not stated, and the gel samples' r_w is not given.

**Literature.** Glycerol mass fraction 0.52 has n ≈ 1.40 (recollection), close to the oil indices quoted, which agrees.

**Alternatives.** ξ also includes absorption and dye effects, which vary with composition; not tested.

**Strongest reading.** Attenuation is weakest near r_w ≈ 0.48 ± 0.01 for the droplets tested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, Eq. 2
- **Would settle it:** an uncertainty on r_w^opt from the fit, and the X_dense and r_w used for the gels.
- **Summary:** optimum near 0.48 is shown; three-figure precision is not

### A-04: substantially improved index matching and deeper imaging

**Claim (verbatim).** "We have substantially improved density and refractive index matching … enabling reliable imaging at greater depths using confocal microscopy." (Sec. IV). This block judges the index-matching and depth part; density is A-07.

**Internal evidence.** Fig. 1 compares compositions of the present system only. No depth profile or ξ is given for the earlier system, no gel image at depth is shown, and no usable depth is quoted (P-7).

**Literature.** The earlier work already index-matched with water:glycerol about 51:49 by weight [C-001], that is r_w ≈ 0.51, against 0.48 here. On the paper's Fig. 1d, ξ at 0.50–0.52 is about 82–93 µm and at the 0.48 peak about 150 µm, but those points are for the new droplets, which contain PFT, so they do not measure the old system.

**Alternatives.** A gain at 0.48 over 0.51 could be real; it depends on the sharp peak of one point.

**Standard practice.** An improvement claim shows old and new side by side: attenuation length or usable depth.

**Strongest reading.** The solvent was optimised for the new droplets by an intensity-attenuation measurement. Improvement over the earlier system is not measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1; C-001
- **Would settle it:** ξ or usable imaging depth for the earlier composition (no PFT, r_w 0.51) and the new one, same optics.
- **Summary:** optimisation shown, but no comparison with the earlier system

### A-05: matching point between X_dense 0.14 and 0.20

**Claim (verbatim).** "This indicates that the matching point lies between Xdense of 0.14 and 0.20." (p. 5)

**Internal evidence.** Table I lists positive l_g and Δρ (sediment) for 0.33, 0.20 and 0.14 and negative for 0.11 and 0.09, and the sentence before says the left three sediment and the right two cream. The sign change is therefore between 0.11 and 0.14 (P-8).

**Strongest reading.** Matching lies between X_dense 0.11 and 0.14.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5 and Table I, p. 6
- **Would settle it:** correct the interval, or the table if the observation was different.
- **Summary:** the table puts the sign change between 0.11 and 0.14

### A-06: density differences in Table I

**Claim (verbatim).** "Density difference ∆ρ(g/cm3 ) 0.05 0.02 0.01 -0.05 -0.03" (Table I)

**Internal evidence.** By the paper's definition Δρ = k_BT / (l_g V g), V = πd³/6 = 1.03×10⁻¹⁷ m³, k_BT = 4.07×10⁻²¹ J at 295 K, l_g = (l_g/d)·2.7 µm:

| X_dense | l_g/d | Δρ recomputed (g cm⁻³) | Δρ in table |
|---|---|---|---|
| 0.33 | 4.98 | 0.0030 | 0.05 |
| 0.20 | 10.98 | 0.0014 | 0.02 |
| 0.14 | 18.28 | 0.0008 | 0.01 |
| 0.11 | −7.71 | −0.0019 | −0.05 |
| 0.09 | −5.03 | −0.0030 | −0.03 |

The table is 10 to 26 times larger than its own l_g values give. It is also not ordered: |Δρ| must scale as 1/|l_g|, yet −7.71 is listed with 0.05 and −5.03 with 0.03 (P-8). If the axis is a natural logarithm, Fig. 2b slopes agree with the l_g values for X_dense 0.14 (−0.48 at 25 µm, l_g ≈ 52 µm against 49) and roughly for 0.33, but not for 0.09 (+0.42 at 9.5 µm, ≈ 23 µm against 14).

**Alternatives.** With l_g quoted in units of d, a different droplet size would need d ≈ 1.4 µm to reconcile the 0.14 column, against 2.7 µm stated.

**Strongest reading.** Either the Δρ row or the l_g row is wrong.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I, Fig. 2b, Sec. II C
- **Would settle it:** the d used for each sample and the corrected row.
- **Summary:** Δρ values do not follow from the listed gravitational lengths

### A-07: residual mismatch about 0.01 g cm⁻³, a marked improvement

**Claim (verbatim).** "The density mismatch in this case is around 0.01 gcm−3 which is a marked improvement over previous work" (p. 6)

**Internal evidence.** Fig. 2b shows a slowly decaying profile for X_dense = 0.14, l_g ≈ 18d, which is direct evidence of a small mismatch in the test solvent. The quoted number does not follow from that l_g (A-06): it gives 0.0008 g cm⁻³. The profile is fitted over 25 µm, about half of l_g, with no uncertainty and no equilibration check beyond "overnight" (P-13). The solvent of this test is described only as "the continuous index-matching solvent", and neither r_w nor X_dense of the gel samples is stated.

A consistency check from recalled handbook densities, not used as a basis: 52 wt% glycerol is about 1.13 g cm⁻³, PDMS oil about 0.97, PFT 1.44 (paper). Droplets with X_dense = 0.14 would then be about 1.04 and cream strongly (Δρ ≈ −0.09), and matching would need X_dense near 0.33. Table I instead shows X_dense 0.33 sedimenting. Either the density test used a lighter solvent than the index-matched one, or a value is misreported.

**Literature.** The earlier system was not density matched [C-001].

**Alternatives.** Density matched only in a solvent other than the gel solvent.

**Standard practice.** State the solvent composition of the matching test and of the samples.

**Strongest reading.** In the solvent used for the test, droplets with X_dense 0.14 have a long gravitational length, an improvement on an unmatched system. That the gels of Figs. 4–13 are matched is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. 2b, p. 5–6; C-001
- **Would settle it:** r_w and X_dense of the density test and of the gels, with a sedimentation profile in the gel solvent.
- **Summary:** long l_g shown, but number is wrong and gel solvent not stated

### A-08: stability and solvatochromism preserved

**Claim (verbatim).** "these modifications preserve colloidal stability and do not compromise the solvatochromic response of Nile red" (Sec. IV)

**Internal evidence.** The appendix reports emission peaks near 545 nm (droplets) and 640 nm (continuous phase) and a blue shift with PFT, without showing spectra. Fig. 5 shows bright droplet rims and contacts. No stability data over time are shown (P-3).

**Alternatives.** Bright rims everywhere (Fig. 5) show dye enrichment at free interfaces too, so brightness between droplets can come from two overlapping rims.

**Strongest reading.** Intact droplets and a fluorescence contrast are visible after adding PFT; that the contact response is unchanged is not tested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. A, Fig. 5
- **Would settle it:** spectra and contact-channel contrast with and without PFT, and droplet sizes after storage.
- **Summary:** asserted; only images shown

## Group A summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-07
- Registry changes made in this phase: none
