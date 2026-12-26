# Group A

### A-01: Single-phase ribbons

**Claim (verbatim).** "single-phase CeCo5 nanomagnets with a self-organized functional gradient are prepared via a simple highspeed melt-spinning route" (Abstract)

**Internal evidence.** Fig. 1a and Fig. 3a are both for 40 m/s. Every labelled XRD peak, and the small peaks near 22.3° and 48.4°, fall at CeCo5 positions computed with the paper's lattice parameters ((001) 22.34°, (201) 48.21°). The neutron fit shows no unindexed peak. No diffraction pattern of the 50 m/s ribbon is shown, yet the abstract and conclusion 1 extend single phase to 40–50 m/s.

**Literature.** No outside source needed.

**Alternatives.** A secondary phase of a few percent (Ce2Co7, Co) could hide below the noise of one surface XRD scan; the neutron fit, without a stated phase-fraction limit, is the better evidence. Fig. 5f (SAED, 50 m/s) is not indexed.

**Standard practice.** P-7, P-9. A pattern for each wheel speed and a detection limit for second phases are expected. 5 % excess Ce was added and no final composition is given.

**Strongest reading.** The 40 m/s ribbon shows no detectable second phase.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1a, 3a; Sec. 4 item 1
- **Would settle it:** Powder XRD or neutron pattern of the 50 m/s ribbon with a refinement and a second-phase limit.
- **Summary:** Phase analysis is shown for 40 m/s only.

### A-02: Neutron structure refinement

**Claim (verbatim).** "Neutron diffraction refinement at 293 K confirms the CaCu5-type hexagonal structure (space group P6/mmm, lattice parameters a = 4.952(1) Å and c = 3.979(1) Å) and a ferromagnetic structure with propagation vector k = (0, 0, 0)." (Abstract; Fig. 3)

**Internal evidence.** Fig. 3a shows a close fit (Rwp 3.35). Reviewer calculation: with a = 4.952 Å, c = 3.979 Å and one fitted wavelength (≈1.484 Å; none is stated) the peaks fall within about 0.3° of the positions read from the figure. Three printed labels are wrong: "(200)" at 41.3° is (111) (computed 41.32°; (200) is 40.48°), "(003)" at 67.0° is (301) (66.92°; (003) 68.01°), and "(113)" at 77.9° is (221) (77.73°; (113) 78.76°). The XRD peak positions independently agree with the same cell.

**Literature.** CeCo5 in this structure type is established.

**Alternatives.** For k = 0 the magnetic and nuclear peaks coincide; the moment direction drawn in Fig. 3b is a model input.

**Standard practice.** P-14: wavelength, instrument, magnetic R-factor and refinement model are not reported.

**Strongest reading.** The structure type and cell are as stated.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; Fig. 1a
- **Summary:** Cell and structure fit the data; three peak labels in Fig. 3a need correction and the wavelength is missing.

### A-03: Agreement with Daalderop

**Check.** Ref. [19] is a first-principles calculation of the anisotropy energy of YCo5 and related compounds [C-008]. Its abstract reports no measured CeCo5 cell, and the paper gives no number to compare.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-008
- **Would settle it:** Quote the reference lattice parameters and cite their measurement.
- **Summary:** No value is quoted and the cited calculation could not be read in full.

### A-04: Site moments

**Claim (verbatim).** "Co atoms occupying the two high-symmetry crystallographic sites, 2c and 3g, possess magnetic moments of 0.767(22)μB and 1.255(19)μB, respectively." (Sec. 3, p. 7)

**Internal evidence.** The values are refinement outputs with standard errors. No magnetic R-factor, moment model, Ce moment treatment or correlation information is given.

**Literature.** Ref. [20] calculates sizeable orbital moments on Co and a non-negligible moment on Ce [C-009].

**Alternatives.** Fixing the Ce moment at zero would move moment onto Co; correlations with site occupancy or displacement parameters could shift the values.

**Standard practice.** P-3, P-14. Unpolarized powder data with k = 0 put magnetic intensity on nuclear peaks, so the model needs to be stated.

**Strongest reading.** A collinear fit gave these values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3; Fig. 3
- **Would settle it:** Report the magnetic model, magnetic R-factor and a fit with a free Ce moment.
- **Summary:** Fitted values are given without the information needed to judge them.

### A-05: Total moment

**Claim (verbatim).** "Their combined contribution to the total magnetic moment per formula unit ranges from 6.5μB to 7.1μB." (Sec. 3, p. 7)

**Internal evidence.** Recomputed: 2 × 0.767 + 3 × 1.255 = 5.30 μB per formula unit, uncertainty sqrt((2×0.022)² + (3×0.019)²) = 0.07 μB. The stated 6.5–7.1 μB lies far outside this.

**Literature.** Not needed: arithmetic.

**Alternatives.** A large positive Ce moment could close the gap, but the sentence attributes the total to the two Co sites.

**Standard practice.** P-9.

**Strongest reading.** The Co sites give 5.30(7) μB per formula unit.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3, site moments
- **Would settle it:** Correct the total, or state what else was added.
- **Summary:** The paper's own site moments add to 5.30 μB, not 6.5–7.1.

### A-06: Ce moment near zero

**Check.** Ref. [20], cited here, reports "A non-negligible 4f magnetic moment composed of both spin and orbital contributions is found on the cerium site" [C-009]. Ref. [16] studies Ga- and Al-substituted LaCo5 and YCo5, not Ce [C-007]. Spin and orbital parts can partly cancel, so a small net moment is possible, but the cited work does not say it approaches zero.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-009; C-007
- **Would settle it:** Quote a source that gives the net Ce moment of CeCo5.
- **Summary:** The cited calculation reports a non-negligible Ce 4f moment.

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-05, A-06
- Registry changes made in this phase: none
