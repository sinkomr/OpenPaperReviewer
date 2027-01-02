# Phase 3: group D

### D-01: band mixing can favour the non-polarized sector

**Check.** Fig. 4b (12 sites) changes sign at N1max = 3 and ED Fig. 12b at N1max = 1. Other sizes differ: 15-site results stay near or below zero and 9-site results mostly favour PVP below 4.1°. The claim says "can", and the paper states the finite-size limits (P-12).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shown on 12 sites; strongly size dependent, as the paper says.

### D-02: ΔE < 1 meV between FTI and PVP states

**Claim (verbatim).** "…interacting continuum model calculations that reveal the extreme closeness in energy (ΔE < 1 meV) between the putative FTI … and PVP states" (Abstract)

**Internal evidence.** The sub-meV numbers (Fig. 4b, ED Fig. 12) compare the lowest states of the NP and PVP sectors on 9-16 sites. The paper says these calculations cannot characterize the state in each sector (p. 21), so they are not energies of an FTI. On 36 sites with valley-isotropic interaction (λ = 1), ED Fig. 14a shows PVP below NP by several meV per cell (colour-scale reading, about 4 ± 2), and the ground state is fully polarized (Fig. 4c) (P-12, P-13). ΔE is per unit cell.

**Literature.** [16] (C-004) finds an FTI at ν = −4/3 only with a large added short-range attraction.

**Alternatives.** Closeness of sector energies is compatible with many unpolarized states, not only an FTI.

**Standard practice.** Energies of the identified states at matched approximations, with finite-size scaling.

**Strongest reading.** In small-cluster band-mixing ED, NP and PVP sector energies differ by under 1 meV per unit cell.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b,c; ED Figs. 12, 14a; p. 21; C-004
- **Would settle it:** A band-mixed calculation on a size where the NP ground state can be identified as an FTI.
- **Summary:** Sub-meV values are sector energies on small clusters, not FTI versus PVP.

### D-03: near degeneracy explains the small switching fields

**Claim (verbatim).** "…explaining the experimental observation of small magnetic field in inducing first-order phase transitions." (p. 11)

**Internal evidence.** No estimate is given. Zeeman estimate: sectors (−2/3, −2/3) and (−1, −1/3) differ by ΔN = 2/3 hole per cell in valley imbalance, so the energy difference in field is (ΔN/2)·g·µB·B = (1/3)·g·µB·B. With g = 10 (assumed; 3-30 scanned) and B = 5 mT, and µB = 57.9 µeV/T: 3.33 × 57.9 µeV/T × 0.005 T ≈ 1 µeV per cell (0.3-3 µeV). A 1 meV difference needs about 5 T (g = 10). The calculated differences (0.01-0.9 meV, size and truncation dependent) are larger than what mT fields supply and are not resolved at the µeV level.

**Literature.** No source cited.

The authors' reply is that the sectors are so close that a small field tips the balance; that holds only if their difference is tuned to within about 1 µeV per cell, which none of the calculations shows.

**Alternatives.** Switching fields of hysteretic magnets are set by domain nucleation and pinning (coercivity), not by the bulk energy difference between phases.

**Standard practice.** A quantitative link between ΔE and field.

**Strongest reading.** Nearly degenerate sectors make a field-driven transition plausible in principle; the mT scale is not explained.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b; p. 11
- **Would settle it:** Measured or calculated orbital-plus-spin moment and a ΔE resolved at µeV, or a treatment of domain nucleation.
- **Summary:** mT fields supply about 1 µeV per cell, far below the calculated differences.

### D-04: upper twist-angle limit similar to experiment

**Check.** ED Fig. 14d: at 4.0° the FTI survives only for λ below about 0.15, and it is absent above. The experiment sees the window at 3.9° and not at 4.0°. The model has no matching lower limit: the FTI is most robust at 3.4°, while the window is absent at 3.3° (outside the computed range). λ is free, and model parameters are fixed at 3.89° values (P-13).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 14d; Fig. 4c
- **Would settle it:** Angle-dependent model parameters and a physical estimate of λ.
- **Summary:** Upper limit is similar only for strongly suppressed intervalley coupling.

### D-05: FTI stable up to λ ~ 0.5

**Check.** ED Fig. 14d: the upper edge is about λ = 0.65 at 3.4°, 0.4-0.45 at 3.6-3.8°, 0.35 at 3.9° and under 0.15 at 4.0° (reading ±0.03), at spread/gap ratios that reach 2-3 at the edge. The Fig. 4c caption calls the whole non-white region a well-formed FTI, but Methods 8.3.7 says the ratio "should be small for a well-formed FTI". At the experimental angles the limit is lower than 0.5 (P-13).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: ED Fig. 14d
- **Would settle it:** A stated spread/gap criterion applied per angle.
- **Summary:** At 3.7-3.9° the limit is below 0.5, and lower for a well-formed FTI.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: D-03 set to not headline: it is an explanatory remark, and the abstract rests on D-02
