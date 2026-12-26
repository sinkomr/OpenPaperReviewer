# Group A: Material, heterostructure and proximity

### A-01: Layer structure

**Check.** Ext. Data Fig. 2 gives 12.4, 2.0 and 9.2 nm from STEM; Fig. 2a and the XRD simulation (13.5/2.1/8.5 nm) agree within 10 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** STEM, EDX and XRD show the stated layers.

### A-02: SQUID moment bound

**Check.** Recomputed: 1e-7 emu = 1.08e13 µB; volume 3 mm × 5 mm × 12 nm = 1.8e-7 cm³; with 2 Mn per a²c (a = 3.80 Å, c = 6.32 Å) that is 3.9e15 Mn; ratio 2.7e-3 µB/Mn, as stated. A single uncompensated plane in about 39 planes of 3.6 µB gives about 0.09. The bound is on a sample average; D-02 treats what it does not exclude.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The bound and the comparison follow from the stated numbers.

### A-03: Broken time reversal without spin splitting

**Claim (verbatim).** "collinear antiferromagnetic CuMnAs, whose electronic structure breaks time-reversal symmetry without generating spin splitting." (abstract)

**Internal evidence.** Fig. 1d and the PT argument on p. 2. They describe the bulk crystal.

**Literature.** Tang et al. [C-006] and Šmejkal et al. [C-005] report broken T and P with PT preserved and doubly degenerate bands.

**Alternatives.** Not applicable to a symmetry statement.

**Standard practice.** Adequate for a statement about the bulk.

**Strongest reading.** As written, for bulk CuMnAs. A 12 nm film between different top and bottom layers is not strictly PT symmetric; that bears on E-03.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1; C-005
- **Summary:** Established symmetry property of bulk antiferromagnetic CuMnAs.

### A-04: Where the departure was identified

**Claim (verbatim).** "CuMnAs is the magnet in which this departure from the usual association between broken T symmetry and spin splitting was identified" (p. 2)

**Internal evidence.** Asserted with two citations.

**Literature.** Both cited works [C-006, C-005] discuss broken T with preserved degeneracy in CuMnAs. Neither passage read establishes that no earlier magnet was recognized this way; magnetoelectric antiferromagnets with PT symmetry were studied long before (recollection, not checked in this run).

**Alternatives.** Not applicable.

**Standard practice.** A priority statement needs a historical source.

**Strongest reading.** CuMnAs is a prominent magnet in which the property was analyzed for Dirac quasiparticles.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-005; C-006
- **Would settle it:** A source on priority, or wording without "was identified".
- **Summary:** The citations show the property in CuMnAs, not that it was first identified there.

### A-05: Asymmetry reverses with Néel vector

**Check.** Fig. 1d shows the two curves mirrored, as symmetry requires (L → −L is time reversal). The energy axis of Fig. 1d is labelled −0.1 at both ends; one label should be +0.1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from symmetry and is shown by the calculation.

### A-06: Superconductivity with the two barriers

**Check.** Fig. 2c shows a sharp transition near 0.35 K for 2.0 nm and a flat R/R_N for 1.5 nm to the lowest point. One sample per thickness.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown directly in Fig. 2c.

### A-07: Sizable proximity coupling

**Check.** A Tc of 0.35 K against a nominal 1.2 K for Al, and its loss at 1.5 nm, indicate strong pair-breaking or inverse proximity from below. No Al film of the same thickness without CuMnAs is shown, and the mechanism (magnetic or metallic) is not separated; the claim does not say which.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The thickness dependence of Tc indicates coupling to the layer below.

### A-08: Agreement with the model

**Claim (verbatim).** "This behavior is consistent with calculations showing a crossover from a strongly suppressed to a sizable superconducting state as the spacer thickness is increased" (p. 3)

**Internal evidence.** Ext. Data Fig. 3: λ_max rises from 0.914 (1 layer) through 0.994 (5) and 1.005 (7), all at T = 1 K. λ_max > 1 means the normal state is unstable at 1 K, that is Tc > 1 K. So the model gives Tc above 1 K at 7 layers (2.0 nm), where the measured Tc is 0.35 K. At 5 layers (1.5 nm) λ_max < 1 says only Tc < 1 K, not no transition down to 20 mK. The calibration gap of 0.17 meV corresponds by BCS to Tc = Δ/1.764 k_B = 1.12 K, so the model places the 2.0 nm film between about 1.0 and 1.1 K.

**Literature.** Model construction follows cited works; not read.

**Alternatives.** Disorder, interdiffusion or Ga in the Al could change Tc; none is modelled.

**Standard practice.** Compare calculated Tc, or evaluate λ_max at the measured temperatures.

**Strongest reading.** The model gives a monotonic increase of the pairing eigenvalue with spacer thickness. It does not reproduce the measured transition temperatures.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Ext. Data Fig. 3; Fig. 2c; Methods p. 7
- **Would settle it:** Calculated Tc for 5 and 7 layers, or λ_max at 0.35 K and 20 mK.
- **Summary:** Model trend agrees, but it predicts Tc above 1 K where 0.35 K is measured.

## Group A summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03, A-06
- Registry changes made in this phase: none
