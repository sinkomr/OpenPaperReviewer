# Phase 3: Group B, Global signatures: critical current and diode effect

### B-01: h/2e critical-current oscillations

**Claim (verbatim).** "Ic exhibits strong oscillations with a periodicity corresponding to one flux quantum Φ0 = h/2e threading the effective cross-sectional area of the nanowire" (p.2)

**Internal evidence.** Periods read from the deposited data are about 2.31 T (A), 1.00 T (B) and 2.4 T (C). Geometric areas would give 1.41, 0.82 and 1.62 T for h/2e, so the effective areas are 0.61, 0.82 and 0.67 of geometric. h/e would need areas larger than the wire for A, so h/2e is favoured. The effective area is not stated in this paper.

**Literature.** [21] tests h/2e against h/e over five devices using a 2.5 nm surface depth [C-002].

**Alternatives.** h/e periodicity would need an effective area above the geometric one.

**Standard practice.** Give effective areas and uncertainties (P-2).

**Strongest reading.** Strong periodic Ic oscillations consistent with h/2e through a slightly reduced cross-section.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1e, 3a, S2a; C-002
- **Summary:** Periodic oscillations are clear and consistent with h/2e.

### B-02: Diode efficiency near 20 %

**Claim (verbatim).** "this SDE reaches an efficiency of η ≈ 20%" (p.2, Fig. 1e)

**Internal evidence.** Deposited data: maximum |η| = 0.216 (device A), 0.27 (device B) [C-003]. No switching statistics or uncertainty; η spikes sit where Ic is smallest.

**Literature.** [28] reports up to 0.3 in similar devices [C-005].

**Alternatives.** Switching-current noise at Ic minima.

**Standard practice.** Repeated switching measurements would give uncertainty.

**Strongest reading.** Peak efficiency about 0.2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1e; C-003
- **Summary:** Data give 0.22 for device A.

### B-03: Diode reversal at half-integer flux

**Claim (verbatim).** "its polarity reverses at half-integer flux quanta, Φ ≈ Φ0 (n + 1/2)" (p.2; Abstract)

**Internal evidence.** Device A: η changes sign at ±1.17 and ±3.48 T (half of the 2.31 T period). Device B: the mean η goes from negative to positive across each of ±0.5, ±1.5, ±2.5 and ±3.5 T, weakly at the outer ones; further smooth zero crossings lie near integers [C-003]. The flux axis is set from the oscillations themselves.

**Literature.** [28] reports the same and attributes the pinning to time-reversal symmetry at half flux [C-005].

**Alternatives.** See E-01: the pinning is expected with or without topology.

**Standard practice.** Meets the observation standard.

**Strongest reading.** Reversal at half-integer flux is observed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1e, 3a; C-003; C-005
- **Summary:** Sign change at half-integer flux is visible in the data.

### B-04: Global signatures in all devices, robust to gate

**Claim (verbatim).** "the global signatures of the topological phase transition — specifically Ic oscillations and the sign reversal of the superconducting diode effect — are also observed in all examined devices and are largely robust against gate voltage" (p.4; SM S1.F)

**Internal evidence.** Device C: the ΔIc(Bx) pattern is nearly the same from VG = -60 to 40 V. Device B: a clear alternating pattern exists only for VG above about 0; for -80 to -20 V the median |ΔIc| is at or below the 6.5 nA step of the data, against 40 nA at 10 to 40 V, and the pattern correlates weakly or negatively with the positive-gate one [C-003]. |η| keeps some stripes near half-integer fields there. Ic oscillations versus gate are not shown in S4. 'All examined devices' gives no count.

**Literature.** [28] itself reports a gate-induced sign reversal of the diode effect at fixed field [C-005].

**Alternatives.** Loss of signal where Ic is small.

**Standard practice.** State the number of devices (P-8).

**Strongest reading.** Robust in device C and in device B at positive gate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S4; C-003; C-005
- **Would settle it:** Ic(Bx) and ΔIc for device B at negative gate with finer current steps, and the device count.
- **Summary:** Robust in C; in B the diode pattern is clear only at positive gate.

### B-05: Global features consistent with the predicted transition

**Claim (verbatim).** "We observe several global superconducting features that appear to show a flux-driven global phase transition consistent with entering the topological regime, including periodic critical current oscillations and a sign reversal in the superconducting diode effect." (Abstract)

**Internal evidence.** Data match the SQUID picture and the model of Fig. 2a,b.

**Literature.** [21] and [28] predict a topological window between half-integer fluxes for asymmetric junctions [C-002, C-005]. A trivial two-junction interferometer with higher harmonics also gives a flux-periodic diode effect [C-001].

**Alternatives.** Trivial asymmetric SQUID; not excluded. The hedged wording ('appear', 'consistent with') claims consistency only.

**Standard practice.** A discriminating signature is not offered (P-10); this matters for E-01.

**Strongest reading.** Consistency holds.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1e, 3a; C-002; C-005
- **Summary:** As a statement of consistency it holds; it does not discriminate from a trivial SQUID.

### B-06: Consistency across devices

**Claim (verbatim).** "This consistency across a number of devices strongly supports a flux-driven global phase transition governed by the phase difference across the nano-SQUID." (p.4)

**Internal evidence.** Three devices show Φ0-periodic Ic, half-flux diode reversal and spectral jumps.

**Literature.** [28] states that a first-order jump of the equilibrium phase at half flux needs skewness above a value set by the asymmetry; otherwise the winding is continuous [C-005].

**Alternatives.** Continuous phase winding would also give periodic Ic and diode reversal; the spectral jumps argue for abrupt changes.

**Standard practice.** A phase-sensitive measurement would test the jump.

**Strongest reading.** Flux controls the junction phase periodically, with abrupt spectral changes near half flux.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3b, 3c, S2; C-005
- **Summary:** Periodic phase control with abrupt changes is supported; topology is a separate question.

### B-07: Vortex origin of irregular jumps

**Claim (verbatim).** "Their strong dependence on the magnetic-field sweep direction points to a vortex dynamics and flux trapping origin within the Nb electrodes." (p.4)

**Internal evidence.** No data for two sweep directions are shown, in the text, SM or deposit [C-003].

**Literature.** None cited.

**Alternatives.** Charge switches, heating, hysteresis of the magnet.

**Standard practice.** Show up and down sweeps.

**Strongest reading.** Irregular jumps occur away from half-integer flux.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.4; C-003
- **Would settle it:** Up and down field sweeps of the same spectra.
- **Summary:** The sweep-direction evidence is not shown.

### B-08: Device C normal-state resistance

**Claim (verbatim).** "Figure S3j displays the critical current and normal-state resistance as a function of VG" (SM p.5, Fig. S3j)

**Internal evidence.** The axis reads 4.8 to 4.9 kΩ and Ic 3.2 to 4.5 µA, giving IcRN ≈ 16 to 22 mV. Nb (Tc ≈ 7 K) has a gap near 1 meV, which limits IcRN to a few mV. Device B gives about 0.3 mV (Fig. 4j). The deposit carries the same values [C-003].

**Literature.** Not needed.

**Alternatives.** A series line or filter resistance not subtracted (Methods describe subtraction for two-terminal data).

**Standard practice.** Plot the junction resistance.

**Strongest reading.** Ic(VG) is shown; the RN values cannot be the junction's.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S3j, Fig. 4j; C-003
- **Would settle it:** The wiring configuration used for device C and the subtracted resistance.
- **Summary:** The plotted RN implies an impossible IcRN.

## Group B summary

- Verdicts: 5 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03, B-05
- Registry changes made in this phase: splits or merges, or none: none
