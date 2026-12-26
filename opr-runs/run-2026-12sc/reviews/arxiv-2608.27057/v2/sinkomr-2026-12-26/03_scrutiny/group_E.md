# Group E: Heat propagation

### E-01: Fast initial rise

**Claim (verbatim).** "A rapid temperature rise occurs during the first ∼ 1 µs before the system enters the slower equilibration regime described by Eq. 4." (Sec. V)

**Internal evidence.** At 1 µs the normalised signal is near 0.85 at 0.2 mm, 0.15 at 1.6 mm and 0.04 at 2.5 mm.

**Literature.** Not applicable.

**Alternatives.** Distance-dependent spreading time.

**Standard practice.** Not applicable.

**Strongest reading.** The near thermometer rises within about 1 µs; the far ones take longer.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5a
- **Would settle it:** Give the rise time per distance.
- **Summary:** At 1.6 and 2.5 mm little of the plotted rise has occurred by 1 µs.

### E-02: Delay grows linearly with distance

**Claim (verbatim).** "The extracted onset delay times scale linearly with thermometer distance from the heater" (Sec. V, Fig. 5b)

**Internal evidence.** A least-squares line through (0.22 mm, 330 ns), (1.58 mm, 682 ns), (2.51 mm, 880 ns) has residuals of −7, +16 and −10 ns, below the 40 ns sample spacing. Three points give a weak test.

**Literature.** Not applicable.

**Alternatives.** A t ∝ d^2 law does not fit these three points (segment slopes in d^2 of 143 and 52 ns/mm^2).

**Standard practice.** More distances would be better (optional).

**Strongest reading.** Onset delay rises about linearly over three distances for the paper's onset definition.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Summary:** The three plotted onsets are close to a straight line.

### E-03: Propagation velocity

**Claim (verbatim).** "a quasi-ballistic heat propagation velocity of 3.9±0.1 mm µs−1" (Abstract; Fig. 5b)

**Internal evidence.** An unweighted fit to the plotted markers gives slope^-1 = 4.14 ± 0.21 mm/µs and intercept 284 ± 21 ns. The drawn line (3.93 mm/µs, 274.5 ns) passes 33 ns above the 2.5 mm marker; how it was weighted is not said, and the quoted ±0.1 and ±4 ns do not follow from the plotted scatter. Using instead the first crossing of 10%, 25% or 50% of the plotted maximum in Fig. 5a gives 2.9, 2.0 and 1.7 mm/µs, each still nearly linear. The marked onsets sit at only about 3% of maximum.

**Literature.** Moshel et al. find that the apparent velocity from detection times depends on drive power, because reaching a detectable quasiparticle density takes longer farther away, and is lower than the phonon velocity [C-002].

**Alternatives.** Threshold delay that grows with distance; different thermometers (A-03); geometric paths. The onset is defined in the paper as the first departure from baseline, so the 25% and 50% crossings also measure how the rise broadens with distance; they show sensitivity to the definition, not a better velocity.

**Standard practice.** Uncertainty from the onset definition and power dependence (P-6, P-13).

**Strongest reading.** The first-detectable response arrives later at larger distance at an apparent speed of about 4 mm/µs for this threshold and power.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5a, 5b; C-002
- **Would settle it:** Onset velocity against heater power, threshold and fit model, with per-point uncertainties.
- **Summary:** The plotted points give 4.1 ± 0.2 mm/µs unweighted, and the value depends strongly on the onset threshold.

### E-04: Consistent with quasi-ballistic transport

**Claim (verbatim).** "reveal an onset delay, consistent with a quasi-ballistic heat propagation" (Abstract)

**Internal evidence.** Linear d-t fits the three onsets; d^2 does not. The claim is worded as consistency. The speed is not fixed by this (E-03).

**Literature.** Moshel et al. use linear flight time plus a detection term [C-002].

**Alternatives.** Scattered transport with detection threshold can look near-linear over three points.

**Standard practice.** Power dependence would strengthen it (optional).

**Strongest reading.** The data are compatible with quasi-ballistic arrival.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b
- **Summary:** A linear onset-distance relation is compatible with quasi-ballistic flight and not with a simple diffusive d^2 law.

### E-05: Explanation of the low speed

**Claim (verbatim).** "This reduction is expected where at sub-Kelvin temperatures thermal energy is predominantly carried by slower transverse acoustic phonon modes" (Sec. V)

**Internal evidence.** The paper quotes v_TA = 4.7 to 5.8 mm/µs, all above 3.9. It adds surface reflections, not modelled.

**Literature.** Moshel et al. attribute a low apparent velocity to detection delay [C-002]. Refs. [36, 45] were not opened.

**Alternatives.** Detection threshold (E-03), reflections, scattering.

**Standard practice.** A ray or Monte Carlo estimate.

**Strongest reading.** Transverse modes and longer paths can lower the speed; detection delay is another cause.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. V; C-002
- **Would settle it:** As for E-03.
- **Summary:** 3.9 mm/µs is below even the transverse velocities quoted, so mode mix alone does not explain it.

### E-06: RF control shows a shared offset

**Claim (verbatim).** "confirming that the residual offset is shared by both thermal and electronic excitation pathways." (Sec. V, Fig. 5b)

**Internal evidence.** The triangle is at 284 ns, the drawn intercept at 274.5 ns and the unweighted intercept at 284 ± 21 ns. The control gates the RF drive, not the transistor gate.

**Literature.** Not applicable.

**Alternatives.** The two paths could have different latencies that happen to agree.

**Standard practice.** Time the heater drive path too.

**Strongest reading.** An offset of about 280 ns appears with and without the heater pulse.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b
- **Would settle it:** Measure the heater-line delay.
- **Summary:** The values agree, but the control does not use the heater drive line.

### E-07: Residual delay from quasiparticle generation

**Claim (verbatim).** "We attribute this remaining delay to quasiparticle generation dynamics and pair-breaking conversion efficiency within the thin-film superconductor" (Sec. V)

**Internal evidence.** 274 − (180 + 15) = 79 ns, as stated. But the RF-gating control, with no substrate phonons, also shows about 284 ns, about 90 ns above the 195 ns budget. That excess therefore need not involve phonon pair-breaking, although gating the drive may itself disturb quasiparticles. The loopback covers the readout path, not the pulse line, bias tee and gate. The intercept also depends on the onset threshold (314 to 400 ns for 10 to 50%).

**Literature.** Moshel et al. describe a quasiparticle-accumulation delay that grows with distance rather than a fixed offset [C-002].

**Alternatives.** Heater-line latency, readout electronics not in the loopback, filter or demodulation response, onset-fit bias.

**Standard practice.** An end-to-end latency calibration (P-4).

**Strongest reading.** About 80 ns of delay is unaccounted for.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b; C-002
- **Would settle it:** Loopback through the heater line plus a comparison with an instantaneous on-chip stimulus.
- **Summary:** The control without a heat pulse shows the same offset, and the heater line delay was not measured.

## Group E summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
