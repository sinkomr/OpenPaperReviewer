# Scrutiny, group D: 2D isotherms

### D-01: Disk mass

**Claim (verbatim).** "the radii of the nanotube disks was 10.21 Å and the mass 1800 Da corresponding to the radius and mass of a primitive unit cell of a (10,10)@(15,15) DWCNT" (§2.5.2, p.5)

**Assessment.** An armchair (n,n) primitive cell has 4n atoms: 40 + 60 = 100 atoms × 12.01 Da = 1201 Da. 1800 Da is 1.5 times that. It changes disk vibration frequencies by about 20 % in the flexible runs.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §2.5.2
- **Would settle it:** Correct the text or rerun flexible cases with 1200 Da.
- **Summary:** A (10,10)@(15,15) armchair cell has 100 C atoms, about 1200 Da.

### D-02: Rigid-bundle hysteresis at 50 and 77 K

**Claim (verbatim).** "As shown in the figure at σ = 1.72 Å (to be compared with half the gap between the bundle disks, i.e., 1.7 Å) we got clear hysteresis loops." (§3.4, p.8)

**Assessment.** The loops are visible and large at 50 K. The paper defines metastability on an arbitrary ~10 ns window, so these are loops at that timescale. Number of independent runs and the meaning of error bars are not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 6 shows open loops at 50 and 77 K for σ = 1.72 Å on the simulated timescale.

### D-03: Window of hysteresis

**Claim (verbatim).** "The specificity is high with the loop disappearing within ±0.01 Å around 1.72." (§3.4, p.8)

**Assessment.** Fig. 6 shows only σ = 1.5, 1.72 and 1.8 Å.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Would settle it:** Show isotherms at 1.70–1.74 Å.
- **Summary:** No isotherms near 1.71 or 1.73 Å are shown.

### D-04: 150 K loop in the flexible bundle

**Claim (verbatim).** "a small but discernible loop is now observed at 150 K qualitatively reproducing the experimental results." (§3.4, p.9)

**Assessment.** At low ρT the desorption points lie above the adsorption points in the 150 K flexible panel. The earlier abstract reports hysteresis at 150 K [C-001]. The agreement is qualitative only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A small loop is visible, and the earlier study reports hysteresis at 150 K.

### D-05: Equilibrium points lie on desorption

**Claim (verbatim).** "reveals a desorption at equilibrium in the flexible bundles and only marginally out of equilibrium in the rigid case." (§3.4, p.9)

**Assessment.** At 50 and 77 K the crosses fall on the flexible desorption branch and slightly below the rigid one. Only a few points are computed and no convergence test is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The few Monte Carlo crosses sit on or just below desorption.

## Group D summary

- Verdicts: 3 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-02, D-05
- Registry changes made in this phase: none
