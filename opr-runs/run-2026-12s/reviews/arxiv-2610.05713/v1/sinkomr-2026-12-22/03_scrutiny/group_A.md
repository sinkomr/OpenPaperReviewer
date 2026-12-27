# Group A: Measurement and artefact exclusion

### A-01: Ohmic contacts

**Check.** Fig. 1a shows Vxx linear in current to 5 µA. A four-probe longitudinal voltage does not test the current or voltage contacts; no two-probe I–V is shown. The longitudinal response is linear; contact quality is not established by it (P-3).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a
- **Would settle it:** two-probe I–V between each contact pair.
- **Summary:** Linear four-probe Vxx is shown; it does not by itself show ohmic contacts.

### A-02: Linear Hall voltage

**Claim (verbatim).** "Meanwhile, the Hall voltage Vxy is vanishingly small." (p. 5)

**Internal evidence.** Fig. 1a shows a clearly non-zero, linear Vxy ≈ 0.6 ± 0.1 mV at 5 µA against Vxx ≈ 6.5 mV, about 9 %. That is some 30 times V2ω_xy (19 µV) and 10 times V3ω_xy (55 µV) in Fig. 1c,d.

**Literature.** Not needed.

**Alternatives.** A linear transverse voltage at zero field normally means contact misalignment or resistance anisotropy. It matters here because it is the channel through which longitudinal effects (heating, bias self-gating) reach the Hall probes.

**Standard practice.** The linear Hall voltage should be reported at each operating gate and temperature (P-3, P-8).

**Strongest reading.** Vxy is small compared with Vxx, not compared with the harmonic signals.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1a
- **Would settle it:** linear Vxy at the gate points of Figs. 2 and 3, with a mixing estimate.
- **Summary:** Fig. 1a shows Vxy of about 9 % of Vxx, far larger than the harmonic signals.

### A-03: R(T) and surface states

**Check.** Fig. 1b: R rises on cooling to about 250 K, then falls. This is the usual bulk-freeze-out and surface-conduction behaviour of this compound; the abstract of the cited work reports surface-dominated conduction (C-009).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; C-009
- **Summary:** The non-monotonic R(T) is consistent with surface conduction at low temperature.

### A-04: V2ω reverses on lead swap

**Check.** Fig. 1c shows mirror-image traces of about ±19 µV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The sign reverses with equal magnitude, as plotted.

### A-05: Lead reversal excludes heating

**Claim (verbatim).** "This behavior is distinct from the conventional Hall effect and excludes the contribution of heating effects" (pp. 5–6)

**Internal evidence.** Only Fig. 1c. Source/drain and Hall probes are swapped together.

**Literature.** He et al. use the lead swap to show second-order character, and exclude Joule heating by a different argument: the threefold angular dependence with sign change (C-001).

**Alternatives.** Swapping both pairs rotates the measurement by 180°. Any second-order signal tied to a fixed asymmetry of the device changes sign under that operation: a thermoelectric voltage from a temperature gradient set by asymmetric contacts or thickness rotates with nothing that the swap controls, and a signal from bias self-gating flips with the grounded end. The test therefore does not separate these from an intrinsic Hall response.

**Standard practice.** Longitudinal 2ω, angle or contact-pair dependence, or a thermal control (P-8). The paper refers to S13–S16 (claim A-08), which were not available.

**Strongest reading.** The signal is second order in the drive.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1c, p. 5; C-001
- **Would settle it:** V2ω_xx and V2ω_xy for several source–drain and grounding choices, compared with a symmetry prediction.
- **Summary:** Swapping both lead pairs shows second-order parity but does not exclude thermoelectric or self-gating signals.

### A-06: V3ω unchanged on swap

**Check.** Fig. 1d traces coincide within a few µV, as expected for an odd-order response.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Forward and reversed third-harmonic traces overlap.

### A-07: Frequency independence

**Check.** Fig. 1e,f overlap from 19 to 137 Hz to within about 10 % (137 Hz is slightly high in 2ω). Capacitive pickup would scale with frequency. This does not address quasi-static effects (thermal, self-gating), which the claim does not mention.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The near frequency independence argues against capacitive coupling.

### A-08: Contact-junction and heating checks

**Check.** The evidence is entirely in Figs. S13–S16, which were not available (arXiv has no ancillary files; the publisher page returned 403).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 6
- **Would settle it:** the supplementary figures S13–S16.
- **Summary:** The exclusion of contact and heating artefacts rests only on unavailable supplementary figures.

### A-09: Power-law scaling with current

**Check.** Reading Fig. 3a,d at 2.5 and 5 µA (10 K) gives ratios of about 3.9 (2ω; 4 expected) and 8.5 (3ω; 8 expected), within reading uncertainty. No exponent fit is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Plotted currents-dependence is consistent with quadratic and cubic laws.

## Group A summary

- Verdicts: 5 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
