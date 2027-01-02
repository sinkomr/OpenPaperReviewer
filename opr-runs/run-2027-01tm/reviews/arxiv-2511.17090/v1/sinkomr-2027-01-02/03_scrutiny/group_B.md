# Phase 3: Group B

### B-01: Resistance peak in the gap

**Check.** Fig. 2a,b shows one pronounced peak per sweep direction, with n-type to p-type behaviour on either side taken from the gate polarity. Assigning the peak to the gap is the ordinary reading for this structure [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Peaks are plainly present in both directions.

### B-02: Gap tunable to zero top-gate voltage

**Check.** Fig. 2d shows the down-sweep peak position crossing zero near VBG = -7 V. The up-sweep peak stays between -4.3 and -6.4 V, so this holds for the down-sweep only, as the caption says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The down-sweep peak crosses zero top-gate voltage.

### B-03: Peak resistance against back-gate voltage

**Claim (verbatim).** "As VBG decreases, the peak resistance increases systematically." (p. 6)

**Internal evidence.** Fig. 2c: the down-sweep rises from ≈ 34 to ≈ 228 kΩ between -1 and -10 V. The up-sweep rises to ≈ 100 kΩ at -7 V and then falls to ≈ 97, 91 and 83 kΩ at -8, -9 and -10 V.

**Literature.** No outside source is needed.

**Alternatives.** None; this is a reading of the plot.

**Standard practice.** Text and figure should agree for both traces shown (P-9).

**Strongest reading.** The down-sweep peak resistance increases monotonically.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Would settle it:** Restrict the sentence to the down-sweep.
- **Summary:** True for the down-sweep only; the up-sweep turns over below -7 V.

### B-04: Edge-only transport in the gap

**Claim (verbatim).** "Since transport in the band-gap region is mediated entirely by helical edge channels[30]" (p. 6)

**Internal evidence.** No measurement in this paper separates edge from bulk conduction in the large device.

**Literature.** Ref. 30 [C-001] finds negligible bulk conduction at low temperature in its devices and reports length-independent quantization in microscopic ones, but also device-to-device variation of the residual bulk conductivity; its large bars needed an edge/bulk separation. Benlemqwanssa et al. [C-002] find dissipative edge currents in 10 to 70 µm bars. Neither covers the back-gate fields used here.

**Alternatives.** Parallel bulk conduction that changes with back-gate field; not excluded for this device and field range (P-13).

**Standard practice.** A nonlocal measurement or multi-probe separation on the measured device (P-12).

**Strongest reading.** Edge channels are expected to carry most of the gap current at 4.2 K, by analogy with the published devices.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-002
- **Would settle it:** Nonlocal resistance of this device as a function of VBG.
- **Summary:** The cited work makes edge-dominated transport plausible but does not establish it for this device and these fields.

### B-05: Mechanism of the back-gate trend

**Claim (verbatim).** "this trend reflects a reduction in the phase coherence length[33]." (p. 6)

**Internal evidence.** Only Rmax(VBG) is offered; λ is not extracted at any VBG. The up-sweep does not follow the trend (B-03).

**Literature.** Lunczer et al. [C-006] (abstract) is about HgTe and gate training: charging of dielectric trap states changes the scattering length. It does not report a back-gate field dependence in this material.

**Alternatives.** A change of residual bulk conduction with field (a larger gap or less overlap at negative VBG would raise Rmax); a field-dependent gap size; a different trapped-charge state at each VBG. None is excluded.

**Standard practice.** Separating λ from bulk conduction needs length-dependent or multi-probe data at several VBG (P-5).

**Strongest reading.** The rise of down-sweep Rmax could reflect shorter λ.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; C-006
- **Would settle it:** Edge and bulk conductances extracted at several VBG.
- **Summary:** The mechanism is asserted; no measurement separates it from bulk-conduction changes.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04 (B-05)
- Registry changes made in this phase: splits or merges, or none: none
