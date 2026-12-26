# Group E: loops and topology

### E-01: period scales with inverse area

**Check.** Three loop sizes give periods near 4, 10 and 45 mT, on one line in Fig. 4j. Table p. 22 agrees with h/2e/A within 9 % except loop B (56.7 expected, 49.4 mT measured).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Periods follow loop area over a factor of about ten.

### E-02: C = 1.06 and Φ0 = h/2e from the fit

**Claim (verbatim).** "Fitting this model to our data of seven loop devices, as is shown in Figure 4j, yields C = 1.06 and Φ0 = h/2e" (p. 6)

**Internal evidence.** A straight line through the origin has one parameter, the product C·Φ0; the two cannot both be fitted. With C fixed near 1 by the geometry, the slope matches h/2e (h/e would need C ≈ 2). The text also writes Aeff = C·Φ0/ΔB although C is already inside Aeff (Eq. 1). The caption mentions a dashed h/e line that is not in Fig. 4j. Device cards give "Frequency (1/mT)" values such as 231.8 that are in 1/T. Fig. 4j says 8 devices, the text 7.

**Literature.** [60], [61] not opened.

**Alternatives.** Not applicable.

**Standard practice.** State what is fixed and fitted (P-4).

**Strongest reading.** C·Φ0 ≈ 1.06·h/2e.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 1, p. 6, Fig. 4j
- **Would settle it:** fix Φ0 = h/2e, report C with its uncertainty.
- **Summary:** Only the product of C and Φ0 is determined by the slope.

### E-03: Little-Parks oscillations are observed

**Claim (verbatim).** "Little-Parks oscillations are observed in loop-shaped nanowire networks in an out-of-plane magnetic field." (Abstract)

**Internal evidence.** Oscillations of the switching current with h/2e/area periods in seven loops, both current directions (pp. 23–26), traces differing between devices. Extraction: peak finder, Savitzky–Golay background (parameters not given), FFT. The oscillations are visible in the raw maps.

**Literature.** Fluxoid quantization [72], [73] (not opened; textbook).

**Alternatives.** Normal-state h/e Aharonov–Bohm periodicity is excluded by the period and by the zero-resistance state.

**Standard practice.** Little–Parks is classically R or Tc near Tc; Ic oscillation is a common low-temperature variant.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4, pp. 22–26
- **Summary:** Flux-quantum periodicity is visible in raw maps of all loop sizes.

### E-04: no half-period shift

**Claim (verbatim).** "The half-period shift indicative of a topological superconducting state is absent" (Abstract). The observation is judged here; the word "indicative" is E-05.

**Internal evidence.** Reviewer re-fit of the plotted background-subtracted traces (pp. 24–26): cosine plus quadratic background over ±1.5 and ±2.5 periods, with zero and scale taken from each panel's own gridlines. Offset of the nearest |Ic| maximum from B = 0, for the two current directions (a fraction of 0 means a 0-ring, 0.5 a π-ring):

| Loop (size) | positive current, fraction | negative current, fraction | mean offset, mT (fraction) |
|---|---|---|---|
| B (250 nm) | 0.06 | 0.00 | +1.4 (0.03) |
| E (250 nm) | 0.06 | 0.00 to 0.02 | +1.3 (0.03) |
| A (500 nm) | 0.18 to 0.21 | 0.11 to 0.13 | +1.6 (0.16) |
| F (500 nm) | 0.31 to 0.34 | 0.17 to 0.21 | +2.5 (0.25) |
| G (500 nm) | 0.14 to 0.19 | 0.27 to 0.32 | +2.1 to +2.4 (0.21 to 0.25) |

The 250 nm loops are clearly 0-rings. The 500 nm loops sit around a quarter period, where 0 and π are equally far; at face value F (positive current) and G (negative current) lie nearer π than 0. If the common offset of about 1.3 mT seen in the 250 nm loops is remanent field, the 500 nm means fall to 0.03–0.13 and they are 0-rings too. The paper neither states nor applies such a calibration. The 750 nm loops (C, D) have 4.3 mT periods, an irregular period at zero field in D, and are excluded by the paper itself (p. 6). Page 7 nevertheless says no π shift "in any of the loop devices".

**Literature.** Remanent field is a recognized problem; Li et al. used zero-field cooling and s-wave control rings [C-008].

**Alternatives.** A field offset (assumed), diode-like asymmetry between branches.

**Standard practice.** Field-zero calibration much finer than a quarter period (P-21).

**Strongest reading.** No π shift in the two 250 nm loops; the 500 nm loops are consistent with 0 given a plausible offset the paper does not establish; 750 nm undetermined.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 6–7, 24–26
- **Would settle it:** zero-field cooling with a co-measured s-wave reference ring, per loop.
- **Summary:** Established for 250 nm loops; larger loops need a field calibration or are undetermined.

### E-05: sign-changing order parameters should give a π shift

**Claim (verbatim).** "For superconducting loops with sign-changing order parameters (such as the p-wave symmetry, often associated with topology), half flux quanta should be present, leading to a shift of π in Little-Parks oscillations." (p. 6)

**Internal evidence.** Cited to [62]; the abstract turns it into "indicative of a topological superconducting state".

**Literature.** The half-quantum shift of Geshkenbein, Larkin and Barone comes from sign changes across grain boundaries: an odd number of π junctions round a polycrystalline loop [C-008]. A loop need not contain one. In single-crystal rings, Almoalem et al. (the preprint of [62]) argue a π shift can occur only for a two-component order parameter [C-009]. The odd-parity states the In-doped SnTe source retains (A1u, A2u; it sets aside Eu, which breaks lattice symmetry) belong to one-dimensional representations [C-005].

**Alternatives.** Not applicable.

**Standard practice.** State the grain structure and order-parameter classes the test can detect (P-20).

**Strongest reading.** A π shift, when seen, can signal a sign-changing order parameter; it is not required by one.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-008; C-009; C-005
- **Would settle it:** a prediction for these loop crystallography and candidate order parameters.
- **Summary:** π shifts require particular junction or two-component conditions; sign change alone does not force them.

### E-06: absence explained by trivial channels

**Claim (verbatim).** "absent, which is explained by dominant trivial transport channels obscuring any topological signatures." (Abstract)

**Internal evidence.** No measurement separates bulk, surface or interface transport: no gate, angle or thickness dependence.

**Literature.** As E-05: for loops made from monocrystalline wires, a one-component odd-parity state is not expected to shift the oscillation, so a 0-ring is expected with or without topological superconductivity. Grain boundaries at branch junctions are not examined.

**Alternatives.** Conventional s-wave superconductivity; topological odd-parity superconductivity in a single-crystal loop; surface states present but subdominant. The data do not distinguish them. The bulk carrier density (A-04) shows that trivial bulk carriers exist, not that they carry the supercurrent.

**Standard practice.** Show the probe discriminates before interpreting its null (P-20).

**Strongest reading.** No evidence for non-trivial pairing was obtained.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-05
- **Basis:** paper: pp. 6–7; C-008; C-009
- **Would settle it:** a phase- or surface-sensitive probe (tunnelling spectroscopy, gate or field-angle dependence).
- **Summary:** A null from a test that would be null either way cannot show that trivial channels dominate.

### E-07: a platform for topological superconductors

**Claim (verbatim).** "our studies provide a novel platform for realizing in-situ deposited topological superconductors once trivial bulk states are depleted." (p. 2)

**Internal evidence.** Depends on an interface layer that is not observed (C-05), a top surface in the TCI phase that is not measured, and depletion that is not attempted.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Demonstrate the ingredients (P-11).

**Strongest reading.** SAG SnTe loops and Hall bars that superconduct are a usable starting point for further study.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: pp. 2, 7
- **Would settle it:** identified pairing source plus gate control of the bulk carriers.
- **Summary:** Ingredients of the proposed platform are hypotheses.

### E-08: zero field accurately determined

**Claim (verbatim).** "From the symmetry of our data in positive and negative magnetic field directions, it is concluded that the self-inductance of the devices is small enough to accurately determine the zero-field value, except for the largest loop size." (p. 6)

**Internal evidence.** The smooth envelope is symmetric to the eye on a ±200 mT scale, which does not fix zero to the 1–2 mT needed for 10 mT periods. Reviewer re-fit finds mean offsets of about +1.3 to +2.5 mT (E-04). Symmetry in B also does not measure self-inductance.

**Literature.** Remanence must be controlled [C-008].

**Alternatives.** Trapped or remanent magnet field.

**Standard practice.** Calibration with a reference and stated sweep history (P-5, P-21).

**Strongest reading.** Zero is known to a few mT, adequate for 45 mT periods.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6, pp. 24–26
- **Would settle it:** a quoted zero-field uncertainty from a reference measurement.
- **Summary:** Envelope symmetry does not establish zero to a fraction of the shorter periods.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04, E-05, E-06
- Registry changes made in this phase: none
