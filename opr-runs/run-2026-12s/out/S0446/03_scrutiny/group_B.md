# Group B: Coupling and RSJ model

### B-01: Odd steps and a negligible flux amplitude in the 0.08 µm² loop both

**Claim (verbatim).** "the device is predominantly driven by an oscillating microwave current flowing through the SQUID" (SI 7.4, p. 15)

**Internal evidence.** Both parities appear in Fig. 1c. Order of magnitude: the field through the loop is at most about 2.5 µT, so the oscillating flux is 2.5e-6 T × 8e-14 m² = 2e-19 Wb = 1e-4 Φ0, far too small to modulate Ic by the amounts seen.

**Literature.** Kondo et al. report that a flux-driven DC SQUID shows mainly even steps at zero static flux and enhanced odd steps at half a flux quantum [C-002]. The parity argument therefore holds only near zero static flux, which the Fig. 1c condition (0 mT) meets approximately.

**Alternatives.** Heating gives no steps. Flux drive is excluded on amplitude.

**Standard practice.** Adequate.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c, Fig. 9; C-002
- **Summary:** Odd steps and a negligible flux amplitude in the 0.08 µm² loop both point to a current drive.

### B-02: Pickup by an extended part of the probe is well supported; the route

**Claim (verbatim).** "We propose that the superconducting leads contacting the SQUID act as antennas and convert the incident microwave field into an AC current through the SQUID" (Sec. 2, p. 5)

**Internal evidence.** The response persists tens of µm from the resonator (Fig. 3d, e) while the SQUID loop is about 0.3 µm across, so the pickup is extended. Only magnetic flux is modelled.

**Literature.** None cited for the mechanism beyond [48], which is a review of scanning SQUID.

**Alternatives.** Capacitive coupling of the CPW electric field to the arms, or currents on the wiring, would also give an AC current. Nothing tests these; the λ/4 open end, where E dominates, is not measured.

**Standard practice.** A comparison at electric and magnetic antinodes (P-12).

**Strongest reading.** The SQUID is driven by currents collected by an extended part of the probe.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, e; Fig. 4
- **Would settle it:** ΔIc maps at the open end and at the shorted end for equal stored energy.
- **Summary:** Pickup by an extended part of the probe is well supported; the route (inductive, capacitive or through wiring) is not separated.

### B-03: Above threshold both experiment and RSJ show Ic falling linearly with

**Claim (verbatim).** "The simulations reproduce the observed linear suppression of the critical current with increasing drive amplitude" (Sec. 2, p. 5)

**Internal evidence.** Fig. 1d shows both. The experimental axis is sqrt(W) and the simulated axis is current in units of Ic; the offset the paper reports is a matter of this unknown scale plus a threshold.

**Literature.** Linear suppression is expected for an overdamped junction driven far below fc.

**Alternatives.** None needed.

**Standard practice.** An overlay on common axes would help.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d
- **Summary:** Above threshold both experiment and RSJ show Ic falling linearly with drive amplitude.

### B-04: No thermal model, temperature dependence or noise measurement is

**Claim (verbatim).** "Below the detection limit of −31.8 dBm, the critical current is determined by thermal fluctuations, not included in the simulations" (Sec. 2, p. 5)

**Internal evidence.** The threshold is read from one Ic trace. The dashed line labelled -31.8 dBm is drawn at (9.2 ± 0.3)e-4 sqrt(W), about -30.7 dBm, against 8.1e-4 for -31.8 dBm.

**Literature.** [49] to [51] were not opened.

**Alternatives.** Readout noise, the PID or threshold criterion used to define Ic, or wiring noise currents (filters act near 1 kHz only) can set the same floor. The thermal noise current 2ekBT/ħ at 2.9 K is 0.12 µA, giving rounding of order 1% of Ic, so thermal effects are plausible but not shown.

**Standard practice.** A noise measurement or a temperature sweep.

**Strongest reading.** There is a threshold of about -31 to -32 dBm below which no Ic change is resolved at 2.873 GHz.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d
- **Would settle it:** Ic noise versus SQUID temperature, or an RSJ simulation with a noise term.
- **Summary:** No thermal model, temperature dependence or noise measurement is shown for the floor.

### B-05: An independent RSJ integration gives ΔIc = 12.5 µA for 13.9 µA at

**Claim (verbatim).** "we find that a reduction in Ic of 12.3 µA corresponds to a maximum detected microwave current amplitude of 13.9 µA in the SQUID" (Sec. 4, p. 7)

**Internal evidence.** 76.5 - 64.2 = 12.3 µA. Review check: RSJ with i = idc + iac cos Ωt, Ω = 4.1024/96.2 = 0.0426, iac = 13.9/76.5: critical current reduced by 12.5 µA. Agrees. No uncertainty is quoted, and a junction with a sinusoidal current-phase relation is assumed for SNS links.

**Literature.** None needed.

**Alternatives.** None relevant.

**Standard practice.** Uncertainty and a current-phase-relation check are optional.

**Strongest reading.** As written, within the RSJ model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 4, p. 7
- **Summary:** An independent RSJ integration gives ΔIc = 12.5 µA for 13.9 µA at 4.10 GHz.

### B-06: The arithmetic is right, but the loss budget and field model carry

**Claim (verbatim).** "this power results in a microwave magnetic field amplitude of approximately 1.8 µT" (SI 7.6, p. 16)

**Internal evidence.** 3 - 5 - 18 = -20 dBm; sqrt(10/3.16) = 1.78; times 1 µT = 1.8 µT. The single 5 dB cable loss is applied at 2.873 GHz although Fig. 7 shows transmission varying strongly with frequency; the field comes from a perfect-conductor model that resonates at 4.8 GHz rather than 4.10 GHz; the passband of the QMC-CRYOBPF-3309 filters is not given.

**Literature.** None.

**Alternatives.** A different in-band loss at 2.873 GHz would rescale all the Bµw values.

**Standard practice.** A stated uncertainty on the loss at each frequency (P-2).

**Strongest reading.** The field on the feedline is of order 1 µT at the quoted powers.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI 7.6, Table 1; Fig. 7
- **Would settle it:** Cold calibration of the input line at the frequencies used.
- **Summary:** The arithmetic is right, but the loss budget and field model carry unquantified uncertainty.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-04
- Registry changes made in this phase: none
