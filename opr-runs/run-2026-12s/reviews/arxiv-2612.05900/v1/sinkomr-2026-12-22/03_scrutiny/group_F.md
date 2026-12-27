# Group F: Low-Sn nano-Hall bars

### F-01: Lower buffer conduction at 8.5 at.%

**Check.** SI Table 1: 6e17 cm^-3 against 11e17 and 22e17. Fig. SI-2a: lowest conductivity at all temperatures.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both the etched-buffer conductivity and the ECV hole density are lowest for 8.5 at.%.

### F-02: Fluctuations identified as UCF

**Claim (verbatim).** "their reproducibility together with their characteristic temperature dependence identify them as UCFs arising from mesoscopic quantum interference" (Sec. 3.5, p. 15, Fig. 4a,c,d)

**Internal evidence.** Fig. 4d shows aperiodic structure that is largely mirrored between positive and negative B, at the same positions from 1.6 to 6 K, with amplitude falling on warming; Fig. SI-4e shows fluctuations in a second device. Repeat sweeps are not shown, but the B symmetry expected of a two-point-like longitudinal signal serves as a repeat. The sharp B = 0 and ±1.8 T structure includes residual weak localization and background.

**Literature.** Refs 28-30 give the theory of the fluctuations [C-028] [C-029] [C-030, unverified].

**Alternatives.** Noise (excluded by recurrence and symmetry); SdH (excluded by the absence of 1/B periodicity and by the low mobility, mu B below 0.1).

**Standard practice.** Repeat sweeps and a noise floor would be good to have (P-8).

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Aperiodic features recur at matching fields in both field directions, damp on warming and appear in a second device.

### F-03: Single electron channel in the 8.5 at.% device

**Claim (verbatim).** "The Hall resistance remains linear throughout the investigated magnetic-field range and exhibits the negative slope characteristic of n-type conduction (Fig. 4b), indicating that transport is dominated by a single electron channel" (Sec. 3.5, p. 14)

**Internal evidence.** Fig. 4b: the slope weakens steadily with temperature; Fig. SI-4d shows the single-band density rising from about 1.7e19 to 4e19 cm^-3 between 2 and 8 K. A degenerate electron gas at this density does not gain carriers over a few kelvin, so a second conduction path or a geometric effect is present. The text gives about 1e19 cm^-3 and 50 cm^2/Vs; Fig. 4b prints 2-4e19 and 30-70; SI Table 1 gives 4e19.

**Literature.** No outside source is needed beyond the paper.

**Alternatives.** Parallel buffer conduction, which would contradict the assumed isolation.

**Standard practice.** Two-channel check over temperature (P-9).

**Strongest reading.** Conduction is mainly n-type with low mobility.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; Fig. SI-4d; SI Table 1
- **Would settle it:** Temperature-dependent buffer subtraction for this wafer.
- **Summary:** Rxy is near linear and n-type, but its slope falls by tens of percent from 1.6 to 6 K, unexpected for one degenerate channel.

### F-04: Why the mobility is low

**Claim (verbatim).** "The reduced mobility is consistent with increasing contributions from disorder, boundary scattering, and fabrication-induced imperfections as the device dimensions approach the nanoscale35." (Sec. 3.5, p. 15)

**Internal evidence.** Fig. SI-4d gives l_mfp = 2-3 nm; my estimate from mu = 50 cm^2/Vs, m = 0.08 m0 and n = 2e19 cm^-3 is about 3 nm. Width 1 um and contact spacing 800 nm exceed it by more than 250 times. The paper also says the value agrees with earlier planar measurements.

**Literature.** Ref 35 concerns InAs nanowire field-effect mobility falling at radii approaching 10 nm [C-035], a different regime.

**Alternatives.** None that changes the verdict.

**Standard practice.** Ordinary practice for this kind of statement.

**Strongest reading.** The disorder part holds: low mobility reflects bulk disorder and L-valley conduction. The boundary-scattering part does not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. SI-4d; Sec. 3.5; C-035
- **Would settle it:** Compare with a large-area bar of the same wafer.
- **Summary:** Disorder can explain the low mobility, but a mean free path of about 2 nm in a 1 um bar leaves no room for appreciable boundary scattering.

### F-05: Reduced buffer conduction enables UCF

**Claim (verbatim).** "reduced buffer conduction enables the observation of universal conductance fluctuations" (Abstract; Sec. 3.5; Conclusion)

**Internal evidence.** UCF are seen in a 1 um wide Hall bar on 8.5 at.% material and are not reported in 200-300 nm wires on 12 at.% material. No 12 or 14 at.% nano-Hall bar of the same geometry and no 8.5 at.% nanowire is shown. Moving to 8.5 at.% also changes the Γ occupation, mobility, disorder, device resistance (about 0.9 kohm against 3-4 kohm), probe configuration and l_phi.

**Literature.** No outside source is needed beyond the paper.

**Alternatives.** The Hall-bar geometry removes contact resistance from the signal; different disorder and coherence; either would give the same observation with any buffer.

**Standard practice.** One variable changed at a time (P-5, P-6).

**Strongest reading.** UCF are observed in the 8.5 at.% Hall bar, whose buffer conducts least.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; Fig. 4; Sec. 3.5
- **Would settle it:** The same nano-Hall-bar geometry on the 12 at.% wafer, or a buffer-removed versus buffer-present pair at fixed Sn.
- **Summary:** The 8.5 at.% device differs from the wires in composition, geometry, resistance and carrier mix at once, so nothing isolates the buffer.

## Group F summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-02, F-05
- Registry changes made in this phase: none
