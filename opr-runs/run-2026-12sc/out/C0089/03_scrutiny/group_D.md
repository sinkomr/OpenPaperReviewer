# Phase 3: Group D: Discussion and outlook

### D-01: agreement with TDC

**Claim (verbatim).** "We investigate the photon-number resolution of the readout system and found good agreement with a separate analysis performed with a TDC." (Sec. IV)

**Internal evidence.** One-photon fraction 0.384 in both traces; two-photon width 220 against 138 ps. The plot script [C-001] states that the TDC trace is taken with the gate bypassed by moving the clock early, so the timing passes through the same amplifier, trigger and latch; its time axis is shifted by hand by 1610 ps and its vertical scale set separately. Fig. 3 calls it a measurement of the SNSPD rising-edge distribution.

**Alternatives.** Agreement then tests the gating stage, not whether the front end preserves the information in the detector signal.

**Standard practice.** P-9.

**Strongest reading.** The NAND gating reproduces the timing distribution seen by a TDC on the same front end, for one against two or more photons.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c; C-001
- **Would settle it:** A TDC measurement of the detector signal that bypasses the amplifier and trigger under test.
- **Summary:** Agreement is good for one against two or more photons, weaker for higher numbers, and the TDC trace uses the circuit front end.

### D-02: heralding demonstration

**Claim (verbatim).** "we demonstrate the possibility to utilize this readout to herald single photons from an SPDC source." (Sec. IV)

**Internal evidence.** g(2) with the filter is below the all-click value at all six settings, raw and corrected [C-001].

**Literature.** Same effect as [C-003], [C-004], [C-005].

**Alternatives.** A change in source brightness between runs would mimic it; unheralded means match within 1 %.

**Standard practice.** P-3 met by the all-click control.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4; C-001
- **Summary:** Filtered heralding lowers multi-photon content against the all-click control at every power.

### D-03: what is discriminated

**Claim (verbatim).** "the system can only discriminate between the presence of n=0,1 and 2+ photons and cannot distinguish between n=2 and n=3+ photons" (Sec. IV)

**Internal evidence.** Fig. 2b has a single output that pulses for one-photon events. No pulse means vacuum or two or more. A second delay setting gives "any click", but not on the same event.

**Alternatives.** Offline combination with the raw detector signal would separate them but is not the readout described.

**Standard practice.** P-6.

**Strongest reading.** Real-time discrimination is n = 1 against n ≠ 1.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1b, 2b
- **Would settle it:** Describe the output as "exactly one" against "not one", or show a second output.
- **Summary:** The built circuit has one output, so in one setting it cannot tell n = 0 from n ≥ 2.

### D-04: straightforward extension

**Claim (verbatim).** "Extending the system, however, is straightforward, as adding an identical copy of the discrimination circuit with a delay set to discriminate between the 2-photon and 3-photon peaks would readily provide this capability." (Sec. IV; App. E)

**Internal evidence.** In Fig. 3c the minimum between the two- and three-photon peaks is 0.74 of the smaller peak (0.38 for the TDC trace) [C-001]. Fig. 5b, at another illumination, shows about 0.33. The extension is not built or simulated. Sec. II notes the blurring.

**Alternatives.** Better clocking or integration might recover resolution, which the text proposes separately.

**Standard practice.** P-8.

**Strongest reading.** A second branch would give an n = 2 flag, with confusion with n = 3 that depends on conditions. The paper states the two/three blurring (Sec. II), shows the same circuit resolving the two peaks better in Fig. 5b, and suggests integration to improve resolution (Sec. IV), so what is missing is a caveat.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II, Figs. 3c, 5b, 8
- **Would settle it:** Build the second branch, or give the expected P(2|3) and P(3|2) from the measured distributions.
- **Summary:** A second threshold can be added; how well it would separate two from three photons is not shown and varies between the paper's two scans.

### D-05: integrated readout power

**Claim (verbatim).** "Other studies have already demonstrated cryo-CMOS systems for SNSPD readout with a power dissipation as low as 33 µW in an integrated platform [36]." (Sec. IV)

**Internal evidence.** Context only.

**Literature.** [36] abstract: "dissipating only 20 µW" at 0.1 K [C-007].

**Alternatives.** 33 µW may be a different total in the full text, which was not opened.

**Standard practice.** None.

**Strongest reading.** Integrated cryo-CMOS SNSPD readout at tens of microwatts exists.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-007
- **Would settle it:** The full text of [36] for the 33 µW figure.
- **Summary:** The abstract of the cited paper gives 20 µW; the point that integrated readout uses microwatts stands.

### D-06: nTron energy

**Claim (verbatim).** "enabling a very low power dissipation of 10−17 J/bit [37]." (Sec. IV)

**Internal evidence.** Context only.

**Literature.** The preprint and published abstract describe the nanocryotron and give no J/bit value [C-006].

**Alternatives.** None.

**Standard practice.** None.

**Strongest reading.** The cited work demonstrates an nTron amplifier for SNSPD pulses.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-006
- **Would settle it:** The published full text of [37].
- **Summary:** The figure was not found in the preprint of the cited work and the published text was not opened.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
