# Group C: Muon sites, simulations and model tests

### C-01: Similarity of the three muon sites

**Check.** Table S1 gives 0, 4, 167 meV (Cs) and 0, 1, 109 meV (K) with near-identical neighbor distances.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Table S1 bears it out.

### C-02: Parameter-free agreement above T*

**Claim (verbatim).** "A very good quantitative agreement with the simulated spectra is observed for the data above T∗ inside the CDW state (40 K for CsV3Sb5 and RbV3Sb5, and 65 K for KV3Sb5)" (§II.C, p. 5)

**Internal evidence.** Fig. 4a: Cs data at 40 and 100 K follow the curve closely. Fig. 4b: K at 6 mT, data 0.968 (65 K) and 0.973 (100 K) against 0.954 simulated, so the simulated depth (≈0.046) is about 1.4–1.7 times the measured one; the 8–10 mT region also differs. Fig. 4c: Rb simulation is deeper and flatter at 5–6 mT than the data. For Cs the 40 K spectrum is already slightly shifted relative to 50 K (Fig. 3c).

**Literature.** The earlier Rb analysis used a fitted model in which the high-temperature amplitude factor was 0.75 [C-001].

**Alternatives.** Normalization and background removal (ref. [63]) affect depths.

**Standard practice.** No goodness-of-fit measure is given (P-16).

**Strongest reading.** Dip positions are reproduced; depths agree well for Cs and only roughly for K and Rb.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Would settle it:** Residuals and a χ² for each compound.
- **Summary:** Good for Cs; K and Rb depths differ visibly.

### C-03: ZF simulation against data

**Check.** Fig. S3 and Fig. S5c,d show the site-1 curve close to the high-temperature data, with small departures at early times. The comparison is by eye.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Simulated and measured ZF curves are close.

### C-04: Anharmonic shift of the muon

**Check.** No calculation for Cs or K is shown; SM S3 says anharmonicity was neglected, citing the Rb study. The 10⁻³ Å figure cannot be checked from this paper (P-4).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM S3
- **Would settle it:** Zero-point or temperature-dependent muon position calculation for Cs and K.
- **Summary:** The number is asserted, not shown for these compounds.

### C-05: A c-axis muon shift as the cause

**Claim (verbatim).** "A gradual shift of the muon’s equilibrium position along the c-axis can also be excluded, as this would substantially change the relaxation rate of ZF asymmetries" (§II.C, p. 5)

**Internal evidence.** The paper shows no calculation of ZF rates against muon height. An estimate supports the exclusion. In the weak-coupling limit (ω_d τµ ≪ 1) the dip area scales as the square of the dipolar coupling, area ∝ d⁻⁶. For µ–V, ω_d = (µ0/4π) ħγµγV/d³ with d = 3.54 Å is ≈0.014 µs⁻¹, so ω_d τµ ≈ 0.03 (tens of percent larger with spin matrix elements): weak coupling. A 3-fold area needs d smaller by 3^(1/6) = 1.2, about 0.6 Å. The µ–Sb distance is only 1.76 Å, so such a move would change ZF rates by far more than observed.

**Literature.** Site geometry from Table S1.

**Alternatives.** Lateral hopping or a second site (D-11) is a different case and is not excluded by this.

**Standard practice.** A shown calculation would be expected (P-4).

**Strongest reading.** A simple displacement of site 1 cannot produce the area change.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** An order-of-magnitude estimate agrees with the paper's argument.

### C-06: Static fields do not deepen the dips enough

**Claim (verbatim).** "the possible appearance of static internal fields of electronic origin coupled through hyperfine interactions with V nuclei and the muon is not sufficient to yield the observed increase in the resonances dip" (§II.C, p. 6)

**Internal evidence.** Fig. 5b: with 3000 random draws up to 0.2 mT (muon) and 3 mT (V), the lower envelope lies ≈0.0026 below the reference at the 4.5 mT dip (depth ≈0.012), about +20 %, less at the other dips; much of the envelope at low field is a baseline change. The observed area change is about +200 % (depths roughly double or more). The bounds are generous against the 0.1 mT ZF estimate and NMR.

**Literature.** Feng et al. infer a static internal field at V of about 0.36 mT below 45 K [C-010], well inside the bound.

**Alternatives.** Fluctuating fields are not simulated (D-01).

**Standard practice.** Done for the Cs minimal model only (P-4).

**Strongest reading.** Static fields of the allowed size cannot explain the area increase in CsV3Sb5.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Simulated static fields change depths far less than observed.

### C-07: Scaled one-V model

**Check.** Fig. S4 right: the 'background + 6 × one V' curve dips below the full model, by about 0.014 at 6 mT and 0.02 at 9.4 mT, roughly 20–40 % deeper. Positions agree. The Fig. 5 test compares relative changes, so it is little affected.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S4
- **Would settle it:** State the depth error of the scaled model.
- **Summary:** Positions reproduced; depths overshoot.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-06, C-05
- Registry changes made in this phase: headline flag set to no for C-02 (the abstract does not depend on it)
