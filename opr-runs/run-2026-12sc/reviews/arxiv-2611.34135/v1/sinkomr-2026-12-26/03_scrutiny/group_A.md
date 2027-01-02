# Phase 3: Group A: Circuit and detector

### A-01: single-photon isolation

**Claim (verbatim).** "We show a cryogenic electronic circuit operating close to the SNSPD in the cryostat, which can isolate single-photon detection events directly from the SNSPD signal." (Abstract)

**Internal evidence.** Fig. 3b has a plateau near 1100 ps and Fig. 3c shows the derivative falling to about 1 % of the neighbouring peak there. Recomputed from the released delay scan [C-001]: the plateau is 31.1 kcps of 80.8 kcps, a fraction 0.384; the area of the TDC histogram above the same cut is 0.384.

**Literature.** Timing-based photon-number discrimination on one SNSPD is established [C-010].

**Alternatives.** A plateau could arise from dark counts or from clock feed-through. The count rate beyond 1600 ps is about 0.1 to 0.3 kcps, and the SR latch blocks output without a detector pulse (Fig. 2b).

**Standard practice.** P-8: the 1/2 confusion is small; P-9: the reference shares the front end (see D-01). "Directly from the SNSPD signal" still needs an external laser clock set by a delay generator, which the text and Fig. 1b state.

**Strongest reading.** The claim as written, with a laser-clock timing reference.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b,c
- **Summary:** Delay scan shows a flat plateau that passes single-photon events; released data agree with the TDC fraction.

### A-02: low-pass in photon number

**Check.** Fig. 3b,c: increasing the clock delay removes first the three-and-more, then the two-photon population.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** Rejecting early edges removes the higher photon numbers, as the delay scan shows.

### A-03: latch blocks spurious output

**Check.** The reset input is held while no detector pulse is present; this is a property of the drawn logic.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Summary:** Follows from the described set/reset logic; no dedicated test is shown.

### A-04: inductive shunt

**Check.** [30] used an 8 µH, 50 Ω parallel reset circuit to prevent latching [C-012]; this paper draws 390 nH and 50 Ω.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; C-012
- **Summary:** A passive parallel reset path is the standard anti-latching measure used in the cited work.

### A-05: inductance widens separation

**Check.** [22] gives rise time scaling with sqrt(L/n) [C-010]; [31] reports large photon-number resolution with a large-inductance microstrip detector [C-008, abstract only].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-008; C-010
- **Summary:** Consistent with the rise-time scaling of the hotspot model and the cited large-inductance work.

### A-06: detector efficiency

**Claim (verbatim).** "This additionally has the benefit of providing a high detection efficiency of (86 ± 5) % due to the large area of the detector." (Sec. I)

**Internal evidence.** Fig. 6b reads 86 ± 2 % (reading uncertainty) above 34 µA. The calibration uses a second detector with a factory efficiency; its uncertainty is not given. Table I lists a bias of 42 ± 5 µA, above the 40 µA end of Fig. 6, and the text does not say at what bias the efficiency applies.

**Alternatives.** Efficiency can be high for reasons other than area (optical stack, coupling), and no area or geometry is stated.

**Standard practice.** P-2: the reference uncertainty should be carried into the quoted ± 5 and stated.

**Strongest reading.** A measured efficiency near 86 % at saturation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b, App. C
- **Would settle it:** An uncertainty budget for the reference-detector calibration, and the detector geometry.
- **Summary:** 86 % is shown; the ± 5 has no stated origin and the large-area explanation is not tested.

## Group A summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
