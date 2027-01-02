# Phase 3: Group A, Sample, magnetism and thermodynamics

### A-01: Néel temperature

**Check.** The χ(T) cusp (Fig. 1b) and the λ-shaped Cp peak (Fig. 2a) agree, and Refs. [14] and [22] as opened report about 7.4-7.5 K [C-002, C-003].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b, Fig. 2a
- **Summary:** Susceptibility cusp and heat-capacity anomaly both show the transition, agreeing with earlier single-crystal reports.

### A-02: Effective moment and divalent Eu

**Check.** 7.94 µB is expected for Eu2+ (S = 7/2). Refitting the deposited 0.5 T data [C-010] over 40-300 K with the 14.8 mg mass in the file header gives µeff = 7.8 µB; the 2-3% difference is the size of a mass or calibration error and does not affect the valence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1a, SI S2
- **Summary:** Moment is within 1.3% of the Eu2+ free-ion value; a plain refit of the deposited data gives 7.8, still Eu2+.

### A-03: Curie-Weiss temperature

**Claim (verbatim).** "gives the paramagnetic Curie temperature θP = 3.5 K" (Sec. III, Fig. 1a; SI S2)

**Internal evidence.** Fig. 1a caption says H along c; SI S2 says H perpendicular to c. No uncertainty is given.

**Literature.** Refs. [22] report negative values under the same sign convention [C-003]; see A-07.

**Alternatives.** Refit of the deposited files [C-010] (χ = M/H, no diamagnetic or demagnetization correction): θP = 5.2 K (file labelled H ∥ c, 0.5 T, 40-300 K) and 6.4 K (file labelled H ⊥ c, 0.1 T); changing the window of the first fit gives 4.1-7.7 K.

**Standard practice.** An uncertainty and the fit window dependence would be expected (P-2).

**Strongest reading.** θP is positive, of order a few kelvin.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a caption, SI S2; C-010
- **Would settle it:** State the field direction, the corrections applied and an uncertainty from the fit window.
- **Summary:** A positive (ferromagnetic) θP holds, but 3.5 K is not recovered from the deposited data by a plain fit and the field direction is stated both ways.

### A-04: Magnetic entropy

**Check.** R ln 8 = 8.314 x 2.079 = 17.29 J mol-1 K-1; 16.6 is 96% of it. The integral starts at 2 K and depends on the lattice background, which can account for a few percent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Summary:** 16.6 is 96% of R ln 8 = 17.3 J/(mol K).

### A-05: Acoustic modes dominate

**Claim (verbatim).** "indicating that acoustic modes are dominant in the lattice specific heat." (Sec. IV, Eq. 1)

**Internal evidence.** p = 0.36 is quoted without uncertainty.

**Literature.** No source is cited.

**Alternatives.** Refit of the deposited Cp data [C-010] with Eq. 1: fit from 30, 40, 50, 60 K gives p = 0.33, 0.43, 0.64, 0.69 and θE = 75, 88, 108, 111 K, while γ stays 8.1-8.4 mJ mol-1 K-2.

**Standard practice.** With 5 atoms per cell only 3 of 15 branches are acoustic; the Debye weight (1-p) of an effective two-term model does not measure their share.

**Strongest reading.** The model describes Cp above 40 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, Eq. 1; C-010
- **Would settle it:** Quote uncertainties and window dependence, or drop the mode assignment.
- **Summary:** The Einstein weight and temperature move strongly with the fit window, and a Debye weight is not a count of acoustic modes.

### A-06: Density of states from γ

**Claim (verbatim).** "The obtained value, N (EF ) = 3.6 states/eV lies in between the theoretically predicted values of 1 states/eV [22] and 13 states/eV [29]." (Sec. IV)

**Internal evidence.** 3 x 8.1e-3 J mol-1 K-2 / (9.870 x 6.022e23 x (1.3807e-23 J/K)^2) = 2.14e19 J-1 = 3.44 eV-1.

**Literature.** The two theory values [22], [29] were not checked in the sources.

**Alternatives.** A hole density of 2.3e19 cm-3 in a simple parabolic band would give a far smaller N(EF) (of order 0.05 eV-1 per f.u. for a Fermi energy near 0.1 eV, a rough estimate), so γ from a high-temperature fit may contain more than conduction electrons.

**Standard practice.** Uncertainty on γ is not given.

**Strongest reading.** N(EF) = 3.4 eV-1 follows from the fitted γ.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV formula and γ = 8.1 mJ mol−1 K−2
- **Would settle it:** Correct the arithmetic; fit γ at low temperature in a field that removes the magnetic contribution.
- **Summary:** The paper's formula and γ give 3.44 states/eV per formula unit, not 3.6.

### A-07: Sign and value attributed to Soh et al.

**Claim (verbatim).** "We note that Soh et al. [22], most likely by mistake, changed the sign of θP = 3.3 K derived from their data and also of that cited from [23] to the negative one." (Sec. III; SI S2)

**Internal evidence.** No data of Soh et al. are reproduced.

**Literature.** arXiv:1806.00559v3 [C-003], Table I and text: "θp = −3.8(2) K" for this work; the −3.3 K row carries the lattice constants 4.698, 7.723 Å that the paper's Table S1 assigns to Ref. [37]. Published version not opened.

**Alternatives.** The published version could differ from v3.

**Standard practice.** -

**Strongest reading.** The sign of θP reported in [22] is negative; whether that sign is an error is a separate question that a sign-convention check would settle.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003
- **Would settle it:** Quote [22]'s own −3.8(2) K and check the published table.
- **Summary:** In the accepted-version preprint of Ref. [22] the authors' own value is −3.8(2) K; the −3.3 K in its table is another study's entry.

### A-08: θP attributed to Su et al.

**Claim (verbatim).** "Su et al. [14] obtained a positive θP = 4.6 K" (Sec. III)

**Internal evidence.** -

**Literature.** arXiv:1903.12532v1 SI [C-002]: "Weiss temperature of θp = -4.6(5) K". APL Materials refused the automated download (HTTP 403).

**Alternatives.** The sign may have been changed on publication.

**Standard practice.** -

**Strongest reading.** The magnitude 4.6 K is confirmed in the preprint; the sign is not.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-002
- **Would settle it:** Check the published APL Materials article.
- **Summary:** The arXiv version of Ref. [14] gives θp = −4.6(5) K; the published article could not be opened.

### A-09: Resistivity ratio compared with Su et al.

**Claim (verbatim).** "The residual resistivity ratio (ρxx (300K)/ρxx (40K)) for our sample is 1.93, very close to 2 reported in [14], indicating a very similar crystal quality." (SI S6)

**Internal evidence.** ρ(300 K)/ρ(40 K) ≈ 1.7/0.88 = 1.93 from Fig. S5a.

**Literature.** arXiv:1903.12532v1 [C-002]: "being approximately 1.5". Published version not opened.

**Alternatives.** The number may have changed on publication.

**Standard practice.** -

**Strongest reading.** The ratio of this sample is 1.93.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-002; paper: Fig. S5a
- **Would settle it:** Check the published article.
- **Summary:** 1.93 follows from Fig. S5a; the preprint of Ref. [14] gives about 1.5, and the published article could not be opened.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
