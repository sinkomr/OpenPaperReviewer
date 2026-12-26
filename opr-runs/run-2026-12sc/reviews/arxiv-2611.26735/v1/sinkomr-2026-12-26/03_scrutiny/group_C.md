# Phase 3: Group C, Morphology

### C-01: Surface smoothing

**Claim (verbatim).** "The process achieves an etch per cycle of 5–7 Å/cycle and exhibits surface smoothing." (Abstract (smoothing part))

**Internal evidence.** Fig. 4 shows one as-grown and one ALE image with Sq 370 and 190 pm. The as-grown image is dominated by pixel-scale speckle that the ALE image lacks, and its PSD is offset upward at high frequency. The TLE film paper reports Rq 0.23 ± 0.02 nm (500 × 500 nm scan) for an as-grown film with the same 22.47 nm thickness and transport values [C-002], close to the 0.19 nm quoted after ALE; scan sizes differ.

**Literature.** ALE smoothing is established in other systems [C-009].

**Alternatives.** Different AFM tip or noise floor between the two sessions; chip-to-chip variation; image flattening.

**Standard practice.** P-10 not met: one scan per state, mode, tip and processing unstated, no noise floor. P-3: no time-only or single-half-step control.

**Strongest reading.** In the one pair of images shown, the ALE-treated chip is smoother; the size of the effect is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-002; C-012
- **Would settle it:** AFM with one tip at several scan sizes on the same marked region before and after ALE, several locations, with noise floor and processing stated.
- **Summary:** One scan per state with acquisition unstated; the film-growth paper reports a lower as-grown roughness at a smaller scan size.

### C-02: Roughness values

**Claim (verbatim).** "After etching 4 nm with ALE over 5 cycles, the roughness decreases to ∼190 pm over 2 × 2 µm2." (Sec. III.B, Fig. 4)

**Internal evidence.** 370 pm and 190 pm, no uncertainty, one 2 × 2 µm2 scan each. A separate report of the as-grown TLE film gives 0.23 nm over 500 nm [C-002].

**Literature.** Scan size and resolution affect RMS roughness; PSD comparison needs artefact checks [C-012].

**Alternatives.** Noise-dominated as-grown scan inflating 370 pm.

**Standard practice.** P-2, P-7, P-10 not met.

**Strongest reading.** The quoted values describe two particular images.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-002; C-012
- **Would settle it:** Repeated scans with spread, tip and noise floor.
- **Summary:** No uncertainty or replication, and a lower as-grown value exists for this film type.

### C-03: PSD lower after ALE

**Claim (verbatim).** "Following ALE, the PSD decreases across the spatial frequencies measured" (Sec. III.B, Fig. 4)

**Internal evidence.** In Fig. 4 the ALE curve lies well below the as-grown one above about 0.01 nm-1; at the lowest frequencies they overlap and the first ALE point is higher. The caption says all spatial frequencies.

**Literature.** PSD reconstruction guidance [C-012].

**Alternatives.** Noise-floor difference produces a high-frequency offset.

**Standard practice.** P-4: PSD processing is only named.

**Strongest reading.** PSD is lower after ALE at intermediate and high frequencies in these images.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Would settle it:** PSDs from multiple scan sizes with noise floor.
- **Summary:** Curves overlap at the lowest frequencies.

### C-04: Smoothing attributed to self-limiting chemistry

**Claim (verbatim).** "The surface smoothing observed here arises from the self-limiting surface modification and removal chemistry of ALE" (Sec. IV)

**Internal evidence.** No comparison with a continuous etch of equal depth, or with either half-step alone; self-limitation of fluorination is not shown (A-08).

**Literature.** ALE smoothing is discussed in [C-009].

**Alternatives.** Removal of a rough native oxide; continuous etching that also smooths; measurement noise difference.

**Standard practice.** P-3 not met.

**Strongest reading.** A candidate mechanism.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d, Sec. IV
- **Would settle it:** AFM after equal-depth continuous etch and after ALE of different cycle numbers.
- **Summary:** No control isolates the mechanism.

## Group C summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see Depends on lines in the registry
- Registry changes made in this phase: none
