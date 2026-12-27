# Phase 3: Group E, Energy and implications

### E-01: Energy density about 1 aJ/µm3

**Claim (verbatim).** "the energy density imparted to the system per pulse for the valley switching in Ge presented here can be evaluated as … ~ 1 aJ/µm3" (p. 7; conclusion)

**Internal evidence.** The estimate is in the missing SM; the main text says it uses a Drude model that is not accurate in the MIR.

**Literature.** Not applicable.

**Alternatives.** A review order-of-magnitude check (assumed N = 3e16 cm^-3, momentum time 0.3 ps, m = 0.12 me, incident 15 µJ/cm2, n = 4) gives about 1 J/m3 = 1 aJ/µm3; the result scales linearly with the assumed N.

**Standard practice.** State carrier density, spot and which fluence (P-3).

**Strongest reading.** The order of magnitude is plausible for absorbed energy.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 7
- **Would settle it:** The inputs of the estimate, or a measured absorption.
- **Summary:** The inputs are in missing supplementary material.

### E-02: Extremely low energy consumption

**Claim (verbatim).** "valley polarization by off-resonant light pulses at extremely low energy consumption" (Abstract)

**Internal evidence.** The number is absorbed (dissipated) energy per volume of sample. The incident energy is 15 µJ/cm2 per pulse, which is 150 fJ per µm2 of beam (0.15 J/m2), only a very small part of which is absorbed. No device, bit volume or light-recycling scheme is defined, and the NIR pre-pump that creates the carriers is not counted.

**Literature.** Not applicable.

**Authors' possible reply.** The paper argues from heat accumulation (p. 7), for which deposited rather than delivered energy matters, and light that is not absorbed heats nothing. But carrier preparation is not counted: at an assumed 1e16 cm^-3, absorbing one 0.69 eV photon per carrier deposits about 1 fJ/µm3, about 1000 times the drive figure.

**Alternatives.** Low absorption also means most of the optical energy is spent without acting on the carriers.

**Standard practice.** Energy per operation including delivery, for a stated volume (P-8).

**Strongest reading.** Dissipation in the Ge itself may be very small per unit volume.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6–7
- **Would settle it:** Energy delivered and absorbed per switching event for a defined active volume.
- **Summary:** Low dissipated energy density is plausible; low energy consumption per operation is not shown.

### E-03: Contrast with 1 fJ-per-bit antiferromagnet switching

**Claim (verbatim).** "In stark contrast, the energy density imparted to the system per pulse for the valley switching in Ge presented here" (p. 7)

**Internal evidence.** The paper gives 1 fJ per bit for a 30×30×10 nm3 dot, which is 1 fJ / 9e-6 µm3 ≈ 1.1e5 aJ/µm3, against about 1 aJ/µm3 for the Ge drive pulse. The text does not write this conversion out. Adding carrier preparation at an assumed 1e16 cm^-3 (about 1.1e3 aJ/µm3) still leaves about two orders of magnitude.

**Literature.** [56]: abstract reports ultralow-power picosecond switching of Mn3Sn/Ta; the 1 fJ scaling figure is not in the abstract [C-010].

**Alternatives.** The operations differ: a 0.6 % transient imbalance lasting picoseconds against a non-volatile state. Optical delivery to a nanoscale volume is not addressed.

**Standard practice.** Compare per operation, including state retention and readout (P-3, P-8).

**Strongest reading.** The estimated deposited energy density of the drive pulse is far below the density implied for the antiferromagnet dot.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7; C-010
- **Would settle it:** Total energy per operation for equal volume and readout error.
- **Summary:** The energy-density contrast follows from the paper's numbers, but the two operations are not equivalent and carrier preparation is not counted.

### E-04: May far exceed spintronic switching

**Claim (verbatim).** "the sub-picosecond complete valley reversal demonstrated in Fig. 3(d) promises novel ultrafast information processing, which may far exceed the switching technology in spintronics" (p. 7)

**Internal evidence.** The sentence argues from repetition rate and heat. Two pulses 0.87 ps apart were shown; no pulse train, repetition-rate test, readout fidelity or heating measurement. The polarization is under 1 %, decays in picoseconds and needs carriers prepared by a separate optical pulse.

**Literature.** Spintronic references [49]–[56] were not opened beyond records, except the abstract of [56].

**Alternatives.** Optical delivery energy and the NIR pre-pump set the heat load.

**Standard practice.** A repetition-rate and fidelity demonstration (P-7, P-8).

**Strongest reading.** Sub-picosecond sign control of a small transient anisotropy.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7
- **Would settle it:** A multi-pulse sequence at high rate with signal fidelity and total deposited power.
- **Summary:** No repetition rate, fidelity or heat load was measured.

### E-05: Weaker THz fields on chip

**Claim (verbatim).** "similar valley switching is also anticipated to occur with a much weaker field using lower-frequency, picosecond (THz) electric pulses on chip" (p. 7)

**Internal evidence.** Argument from Up ∝ E²/ω².

**Literature.** Not applicable.

**Alternatives.** The formula holds for ωτ much above 1; near 1 THz with sub-ps momentum relaxation ωτ is of order 1, so the gain saturates, and a ps pulse cannot switch within less than a ps.

**Standard practice.** A simulation at the proposed frequency.

**Strongest reading.** Lower frequency gives more kinetic energy per field while ωτ stays above about 1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7
- **Would settle it:** Monte Carlo at THz drive frequencies.
- **Summary:** The 1/ω² gain saturates near ωτ of order 1.

### E-06: Applicable to other indirect-gap materials

**Check.** Hedged outlook. Valley injection, control and detection in Si and diamond are reported in [24], [26] and [48] (the last not opened).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; C-002
- **Summary:** A hedged extension with precedents in Si and diamond.

### E-07: Ideal platform

**Check.** "Ideal" has no stated criterion; it rests on claims narrowed above (B-08, C-05, D-06, E-02).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7
- **Would settle it:** A stated figure of merit compared across platforms.
- **Summary:** Too broad to test.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: splits or merges, or none: none
