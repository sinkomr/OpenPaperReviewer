# Group A: Device and parameters

### A-01: Array and normal resistance

**Check.** 8.96 MΩ/825 = 10.86 kΩ per junction, as stated. Fig. 2 (left) is consistent in scale: 825 × 2Δ/e = 0.33 V matches the jumps near ±0.3 V.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 2; Fig. 2
- **Summary:** Arithmetic and gap-voltage scale agree.

### A-02: Josephson energy

**Check.** Ic = πΔ/(2eR) with Δ = 200 µeV and R = 10.86 kΩ gives 28.9 nA and EJ = ħIc/2e = 59.4 µeV (0.69 K).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 2
- **Summary:** Recomputed value agrees.

### A-03: Charging energy from thermometry

**Claim (verbatim).** "Coulomb blockade thermometry [19] at T ≈ 4.2 K was used to estimate the charging energy EC/kB ≈ 0.226 K (EC ≈ 20 µeV)." (p. 2)

**Internal evidence.** No conductance dip, fit or uncertainty is shown. At 4.2 K the expected dip is only about EC/(3kBT) = 0.226/12.6 = 1.8 %, so its width and depth set the precision.

**Literature.** [19] is the thermometry method; it was not opened and no verdict rests on its content. The paper's [9] obtains C from junction area [C-001], which would serve as a cross-check here.

**Alternatives.** Stray capacitance, junction non-uniformity or self-heating can shift a thermometry value; nothing in the paper bounds them.

**Standard practice.** A trace with fit and error bar, or C from junction area (P-9). Needed, because EC enters Eq. (1) exponentially: with EJ fixed, EC 20 % lower or higher moves the charge-e threshold from 113 µV to 82 or 144 µV.

**Strongest reading.** EC is probably of order 20 µeV; its accuracy cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2
- **Would settle it:** Show the thermometry conductance dip with its fit, and an area-based capacitance.
- **Summary:** No data or uncertainty for a parameter the theory depends on exponentially.

### A-04: Phase-slip amplitude

**Check.** Eq. (1) with the quoted EJ and EC gives 2.48 µeV (paper: 2.5); the exact Cooper-pair-box value lies below the large-EJ/EC formula, as expected at EJ/EC ≈ 3. The value holds for the quoted inputs; their accuracy is A-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 2, Eq. (1)
- **Summary:** Consistent with Eq. (1) given the inputs.

### A-05: Stray capacitance

**Claim (verbatim).** "we estimate the stray capacitance along the lines of Refs. [21, 22] and find Cg ≈ 50 aF" (p. 2)

**Internal evidence.** The stated formula with l = 1.5 µm, w = 0.2 µm, h = 500 µm, εeff = 6.45 gives 54 aF. It treats one isolated island over a ground 500 µm away. Fig. 1 shows further metal strips beside the chain.

**Literature.** [21] and [22] were not opened; the verdict does not rest on them. Haviland et al. note that without a ground plane the two-capacitance model of an array is only approximate [C-001].

**Alternatives.** Neighbouring electrodes, substrate metal or leads could change the effective Cg.

**Standard practice.** A simulation of the capacitance matrix or a measured screening length (P-9). The theory threshold scales as Cg^-1/2, so a factor of 2 in Cg moves 113 µV to 80 or 160 µV.

**Strongest reading.** Cg is of order 50 aF as an order-of-magnitude estimate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2; Fig. 1; C-001
- **Would settle it:** Electrostatic simulation of the actual layout, or a length series.
- **Summary:** Order-of-magnitude estimate, too coarse to test agreement at the 30 % level.

### A-06: Deep insulating regime

**Check.** 59 µeV/1.6 meV = 0.037, about 90 times below 32/π² ≈ 3.2. Even a tenfold error in Cg leaves it below the critical value. The value 32/π² follows from the phase-only action of the chain.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 1, 2
- **Summary:** Robust to the uncertainty of Cg.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02, A-03, A-04, A-05, A-06
- Registry changes made in this phase: none
