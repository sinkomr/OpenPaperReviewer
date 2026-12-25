# Phase 3: Group A: Device and design

### A-01: Two junctions of different width

**Claim (verbatim).** "The asymmetric SQUID is formed by two Josephson junctions with different widths" (Sec. II.A, p. 2; Fig. 1(a),(b); abstract)

**Internal evidence.** The embedded micrograph shows the two Al arms at about 0.65 and 0.95 um (ratio about 1.45, read from pixel profiles, ±0.15). The text gives no value for w1 or w2.

**Literature.** No outside source needed.

**Alternatives.** Colour fringes and blur could change the apparent widths, but not enough to remove the difference.

**Standard practice.** Stating the widths is normal practice (P-14); it is a disclosure gap and does not change the verdict.

**Strongest reading.** The two junctions differ in width, by roughly a factor of 1.5.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b) micrograph
- **Summary:** The micrograph shows two arms of visibly different width, though no widths are stated.

### A-02: Width asymmetry breaks the symmetry

**Claim (verbatim).** "two Josephson junctions with an intentionally designed width asymmetry to break inversion symmetry" (Abstract; Sec. I, p. 1)

**Internal evidence.** A flux-odd non-reciprocity (Fig. 2c) requires the two arms to be inequivalent [C-002]. The size of the inequivalence does not follow from the widths: the micrograph ratio is about 1.45, the fitted first harmonics are I2/I1 = 168/54 = 3.1, and the fitted second-to-first ratios differ tenfold (0.97 and 0.1). For purely sinusoidal junctions the measured range (about 248 to 348 nA) would need I1 ≈ 50 and I2 ≈ 298 nA, a ratio of 6; a width ratio of 1.45 would give a minimum near 18 % of the maximum instead of the observed 71 %. The harmonic model lowers the required ratio but does not remove the mismatch.

**Literature.** Souto et al. [C-002] require unequal junctions (in harmonic content, not only in size) and a sizable higher harmonic.

**Alternatives.** Unequal interfaces or transparency from fabrication and annealing; an extra flux-independent supercurrent path through the flake; non-uniform current density. Nothing in the paper separates these from width. The authors' earlier device [C-001] showed a large diode effect with asymmetry that was not intentionally controlled.

**Standard practice.** A design claim normally comes with the designed dimensions, a symmetric control or a width series (P-4). None is given.

**Strongest reading.** The two arms of this device are inequivalent and were drawn with different widths.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b); paper: Fig. 2(b); paper: model parameters, p. 3; C-002
- **Would settle it:** Widths and single-junction critical currents (or several SQUIDs with different width ratios, including a symmetric one).
- **Summary:** The junctions must be inequivalent, but the paper does not show that their widths set the inequivalence.

### A-03: Simpler fabrication

**Claim (verbatim).** "thereby simplifying the fabrication process" (Abstract; Sec. III, p. 5)

**Internal evidence.** Sec. III compares with interferometers that rely on edge states or gate tuning. No process data are given in the main text; the text also describes an added 'extended annealing' step.

**Literature.** The gate-tuned InAs device [C-010] needs gates, so the claim holds against it. The edge-state Ta2Pd3Te5 device [C-001] was made by exfoliation, Ti/Al contacts and annealing with no gate and no intentional asymmetry, and reports 73 % efficiency with a definition twice this paper's (about 36 % in this paper's units), above the 17 % here.

**Alternatives.** Not applicable (a comparative statement).

**Standard practice.** A simplicity claim needs a stated comparison of steps or yield.

**Strongest reading.** Relative to gate-tuned interferometers this design needs no gate; a designed width difference replaces reliance on accidental asymmetry.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III; C-001; C-010
- **Would settle it:** A side-by-side list of fabrication steps, yield and device-to-device spread for each route.
- **Summary:** No gate is needed, unlike gate-tuned devices, but no fabrication step is shown to be saved relative to the cited edge-state device.

### A-04: Bulk-mediated transport by design

**Claim (verbatim).** "These modifications collectively promote bulk-mediated supercurrent transport" (Sec. I, p. 2)

**Internal evidence.** Neither the annealing effect nor the role of w3 is measured: no single-junction interference pattern, no comparison of annealed and unannealed devices, and w3 has no value.

**Literature.** The authors' earlier work [C-001] reports edge-dominated supercurrent in Ta2Pd3Te5 and similar contact annealing.

**Alternatives.** Edge-channel transport in one or both junctions.

**Standard practice.** Current distribution is normally inferred from single-junction interference patterns.

**Strongest reading.** The design was intended to favour bulk transport.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. I, p. 2; Sec. II
- **Would settle it:** Single-junction Fraunhofer patterns over a wider field range, before and after annealing.
- **Summary:** No measurement in the paper locates the supercurrent in the bulk.

### A-05: Transition temperature

**Check.** About 170 of 340 ohm at 0.57 K. Zero resistance is reached only below about 0.2 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(b)
- **Summary:** Read off Fig. 1(b) the half-resistance point is at 0.57 K.

### A-06: Transparency from the I-V curve

**Claim (verbatim).** "The I − V curve exhibits a nonzero transparency (supplementary Fig. S1" (Sec. II.A, p. 2)

**Internal evidence.** No value of transparency or excess current is given in the main text.

**Literature.** Higher harmonics need high transparency [C-002]; 'nonzero' transparency alone does not show this.

**Alternatives.** Cannot be assessed.

**Standard practice.** A transparency value with method.

**Strongest reading.** Nothing beyond the statement.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: ref. [39]
- **Would settle it:** Supplementary Fig. S1 with the transparency value and method.
- **Summary:** The evidence is only in supplementary material that was not supplied.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
