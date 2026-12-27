# Group C: Field-tuned transition and scaling

### C-01: Crossing at Bc = 0.345 T, Rc = 3980 Ω

**Claim (verbatim).** "Interestingly, ρxx(B) curves intersect at one single point, corresponding to a critical magnetic field Bc = 0.345 T and a critical resistance Rc = 3980 Ω that is insensitive to temperature changes." (p. 5)

**Internal evidence.** Fig. 2(b) shows isotherms at 0.3-1.9 K crossing at ±0.35 T near 4 kΩ, marked by arrows, with no visible drift on the plotted scale. Fig. 4(b) at 60 mK shows the zero-bias dip turning into a peak between 0.32 and 0.4 T, consistent with Bc. No isotherm below 0.3 K is shown in Fig. 2(b).

**Literature.** In a closely related device [64] (C-007) the crossing drifts with T (quantum Griffiths behaviour); here the plotted isotherms show no such drift between 0.3 and 1.9 K.

**Alternatives.** A T-independent separatrix over 0.3-1.9 K is what the claim states; drift below 0.3 K is not tested (see C-03).

**Standard practice.** Uncertainties on Bc and Rc are not given (P-21), an optional gap for this observation.

**Strongest reading.** As written, for 0.3-1.9 K.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(b), Fig. 4(b)

### C-02: "Universal" critical resistivity Rc ≈ 0.62RQ

**Claim (verbatim).** "with a universal critical resistivity of 𝑅𝑐 ≈ 0.62𝑅𝑄" (Abstract)

**Internal evidence.** Recomputed: 3980 Ω / 6453 Ω = 0.617, so 0.62RQ agrees with C-01. But Rc equals the field-independent normal-state resistance of this device at ν = 2.5: in Fig. 2(a) every curve from 0 to 1 T converges to ≈3.9-4.0 kΩ for 3 K ≲ T ≲ 6 K, and the high-bias dV/dI is the same value (Fig. 3e, normalized to 1). A separatrix at ρN is what any transition gives when the field barely changes the normal-state resistance; the number is then a property of the device's disorder and filling, not a universal constant. The text itself says the value "is not expected to be strictly universal" (p. 5), contradicting the abstract's "universal" (P-3). "Universality" across samples, doping and in-plane field rests on SM Notes 3, 4, 7, not supplied. The geometric factor for sheet resistance and its uncertainty are not given (P-22, P-34).

**Literature.** In [68] (C-003, full text), films with Rc well below RQ have Rc "very close to the normal state resistance" and lie on the weak-disorder branch; [64] (C-007) finds Rc ≪ RQ in TTG and reads it as departure from the dirty-boson limit. Fisher [62] (C-002, abstract) predicts a universal value at the dirty-boson SIT; experiments across materials scatter widely ([68]).

**Alternatives.** Rc = ρN by construction of a weak-field-effect normal state (above); nothing in the paper excludes this.

**Standard practice.** Universality needs several samples with different ρN giving the same Rc (P-48, P-50).

**Strongest reading.** In this device at ν = 2.5, Rc = 3980 Ω ≈ 0.62RQ, equal to its normal-state sheet resistance; universality is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(a), 2(b), 3(e); p. 5; C-003
- **Would settle it:** Rc from devices or fillings with clearly different normal-state resistance, showing whether Rc tracks ρN or stays at 0.62RQ

### C-03: Finite-temperature scaling with zνB = 2.3

**Claim (verbatim).** "The result of FTS is shown in Fig. 2(c). All the data are collapsed into two distinct branches, one for B > Bc and the other B < Bc, thereby capturing the key evidence of QPT." (p. 5)

**Internal evidence.** Fig. 2(c) shows a reasonable collapse of nine isotherms (0.30-1.10 K) onto two branches, with visible spread on the upper branch at large x. Not stated: how zνB was obtained (free fit, derivative method), its uncertainty, how Bc was fixed, and how the result changes with the window (P-18, P-21, P-26, P-47). The window spans a factor ~3.7 in T and stops at 0.3 K although data reach 60 mK; Fig. 2(a) shows curves on both sides of Bc flattening below ~0.3 K (0.2 T and 0.3 T saturate near 1.7 and 3.4 kΩ instead of going to zero), so the scaling cannot hold towards T → 0 (P-19, P-27). The axis unit "T/K^2.3" should be T/K^(1/2.3) = T/K^0.43 (P-5, cosmetic).

**Literature.** [68] (C-003) quotes 2.3 ± 0.2 with a test of fixed 4/3 and 7/3 and notes that weak-disorder scaling "typically fails at the lowest temperatures". [64] (C-007) finds T-dependent crossings and diverging zν in TTG and uses a moving window.

**Alternatives.** Low-T flattening may be an anomalous metal or quantum Griffiths behaviour ([64]) or incomplete electron thermalization (P-43, P-44); either would change the exponent obtained.

**Standard practice.** A scaling claim normally gives the exponent with an uncertainty and its sensitivity to window and Bc (CL-PHASE-TRANSITIONS 5).

**Strongest reading.** Isotherms between 0.3 and 1.1 K collapse approximately with zνB ≈ 2.3; uncertainty, robustness and the behaviour below 0.3 K are not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a), 2(c); C-003
- **Would settle it:** zνB with an uncertainty from a free fit, its variation with window (including data below 0.3 K) and with Bc, and an electron-temperature check below 0.3 K

### C-04: zνB ≈ 2.3 means quantum-percolative collapse of a Cooper-pair network

**Claim (verbatim).** "Thus, 𝑧𝜈𝐵 ≃ 2.3 reflects a quantum-percolative collapse of the phase-coherent Cooper-pair transport network, where strong phase quantum fluctuations lead to localized bosons without global phase coherence [68,69]." (p. 5-6)

**Internal evidence.** The only evidence is the numerical value from C-03, given without uncertainty. A single exponent product does not identify a mechanism: many universality classes give zν between ~1 and ~2.5, and the paper's own doping-driven SIT gives 1.5 (C-06).

**Literature.** [69] (C-004, abstract) gives ν = 2.4 ± 0.2, z = 1 for quantum Hall plateau transitions, not SITs. [68] (C-003, full text) finds 2.3 ± 0.2 only on the strongly disordered branch with Rc ≈ RQ and a strong insulator; for films with Rc well below RQ and close to the normal-state resistance, a weak insulator and scaling failing at low T, it finds zν ≈ 1.3. The ATTG data (Rc ≈ 0.62RQ = ρN, weak insulator, Fig. 2a; low-T flattening) match the source's weak-disorder markers, not the branch where 7/3 was found.

**Alternatives.** Classical percolation or other classes with an exponent within an unquoted error of 2.3; Griffiths-type effective exponents ([64], C-007).

**Standard practice.** Compare the fit quality with fixed candidate exponents, as [68] does (P-26, P-50).

**Strongest reading.** The fitted product is numerically close to the quantum-percolation value; the mechanism is not established.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a), 2(c); C-003; C-004
- **Would settle it:** zνB with an uncertainty and a fixed-exponent comparison (4/3 vs 7/3), plus Rc and zνB in devices with different disorder

### C-05: Same scaling in other contacts and a second device

**Claim (verbatim).** "We reproduce the SIT scaling behavior with the same critical exponents across different contact pairs in the same sample, as well as in a separate sample with a twist angle of 1.26°, demonstrating the universality of the SIT transition in small-angle ATTG" (p. 6)

**Internal evidence.** Only in SM Note 3, not supplied and not in arXiv ancillary files.

**Literature / Alternatives / Standard practice.** Replication is exactly what P-48 and P-49 ask for; it cannot be judged.

**Strongest reading.** Cannot be judged.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 6 (SM Note 3 not supplied)
- **Would settle it:** SM Note 3 with Rc, Bc, zνB and normal-state resistance for each contact pair and device

### C-06: Doping-driven SIT, zνB = 1.5, Rc ≈ 0.62RQ

**Claim (verbatim).** "FTS of doping-driven SIT yields a critical exponent product 𝑧𝜈𝐵 = 1.5 and a critical resistivity of Rc ≈ 0.62 RQ." (p. 6)

**Internal evidence.** Only in SM Note 4, not supplied. Note: Fig. 1(a) shows normal-state ρ near 4 kΩ also around ν ≈ 3.3, so equal Rc would again be consistent with Rc = ρN (C-02).

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6 (SM Note 4 not supplied)
- **Would settle it:** SM Note 4

### C-07: Prior moiré SITs fermion-dominated or Mott-obscured

**Check.** [64] (C-007, full text) does attribute the TTG insulating state to Anderson localization with Rc ≪ RQ, as the paper says. [63] was not opened, so the "Mott-like gap" half rests on its record only. The characterization of [64] is accurate; the paper does not, however, say what in its own data distinguishes it from [64] (see D-12).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-03 (D-12), C-04 (F-04)
- Registry changes made in this phase: none
