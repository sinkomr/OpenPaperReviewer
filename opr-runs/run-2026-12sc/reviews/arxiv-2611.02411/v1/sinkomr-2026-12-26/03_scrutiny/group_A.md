# Phase 3, group A: Coupling and induced gap

### A-01: gate tunability of the coupling

**Claim (verbatim).** "Here, we demonstrate this tunable coupling in PbTe-Pb nanowires" (Abstract)

**Internal evidence.** Fig. 1: Δ read from line cuts falls from 0.34 meV (VSG 0.935 V) to 0.15 meV (5 V). Fig. S7 (second device) falls from about 0.6 meV to 0 at large positive VSG. Coupling is not measured directly; the gap is its proxy.

**Literature.** Gate-tunable coupling through the induced gap and effective g is established in InSb-Al and InAs-Al [C-005, C-003].

**Alternatives.** A gap change can also come from a different subband or a different VTG setting (see A-02). These do not explain the collapse to 0.17 meV or less at 5 V, or to zero in device 2 at 6 V.

**Standard practice.** Two devices show the trend (P-8). The g-factor was not tracked against VSG, which would be a second indicator (optional).

**Strongest reading.** The induced gap in two devices can be strongly reduced with the super gate, which is what gate-tunable coupling predicts.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, Fig. S7d; C-005
- **Summary:** Large, same-sign gap reduction at high super-gate voltage in two devices.

### A-02: the four gap values

**Claim (verbatim).** "As VSG increases, the gap size (Δ) decreases from 0.34 meV to 0.30 meV, 0.27 meV, and finally 0.15 meV." (Sec. on Fig. 1; Fig. 1c,d)

**Internal evidence.** Each value is one line cut at one chosen VTG, with no uncertainty or extraction rule; the notebook enters them by hand. At nominally the same VSG other figures give other values. VSG ≈ 2 V: 0.30 meV in Fig. 1c, about 0.34 meV in Fig. 2b and 0.33-0.36 meV in five of the six B scans of Fig. 3 (VSG 1.92-2.04 V, deposit; the sixth, 3g, has asymmetric peaks, half-separation 0.29 meV). VSG = 2.48 V: 0.26 meV (Fig. S6j, deposit). VSG = 4 V: 0.27 meV in Fig. 1c, about 0.23 meV in Fig. 2d (VTG 1.51 V), 0.30 meV in Fig. S5b (VTG 0.935 V). VSG = 3.45 V: 0.22 meV (Fig. S5a), below two of the 4 V values.

**Literature.** No outside source needed.

**Alternatives.** VTG, charge history or which coherence-like peak is picked can move the value by 0.03-0.07 meV; the paper does not test this.

**Standard practice.** Gap versus VSG at several VTG, with a spread (P-2). Missing, and needed because the claimed change between 0.935 and 4 V is 0.07 meV.

**Strongest reading.** The line cuts shown have these values, but they are single settings. At fixed VSG the gap scatters by about 0.06 meV, comparable to the listed change from 0.935 to 4 V. Pooling the field scans, a decline remains (about 0.33-0.36 meV at 1.5-2 V, 0.22-0.30 meV at 3.45-4 V, 0.17 meV at 5 V).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1c vs Fig. 2b,d and Fig. S5a,b
- **Would settle it:** Δ(VSG) at several VTG per VSG, with a stated extraction rule and spread.
- **Summary:** Single cuts; other figures give values up to 0.04-0.06 meV different at the same super gate.

### A-03: systematically smaller and softer gap

**Claim (verbatim).** "the coupling strength can be tuned from strong to weak, resulting in a systematically smaller and softer gap." (Conclusion)

**Internal evidence.** The trend holds from strong settings to 5 V. It is not systematic point by point: see A-02 for Δ. For softness, subgap over coherence-peak conductance in the Fig. 1c cuts rises from about 0.035 (0.935 and 2 V) to 0.06 (4 V) and 0.09 (5 V); subgap over above-gap conductance is 0.14, 0.15, 0.25, 0.11 (deposit). In the B = 0 spectra of the field scans the same ratio is 0.09-0.21 for VSG 1.5-2.0 V and 0.13-0.36 for 3.45-5 V: overlapping.

**Literature.** Several mechanisms can be considered for a soft gap; [C-017] finds interface inhomogeneity with moderate dissipation the only one consistent with the experiments it examined (abstract read).

**Alternatives.** Barrier transmission and noise at large VSG also raise subgap conductance.

**Standard practice.** A hardness ratio plotted against VSG (P-11). Not given.

**Strongest reading.** Between the paper's strong (1-2 V) and weak (4-5 V) settings the gap is on average smaller and softer (see A-02 and the field scans), though not spectrum by spectrum or monotonically in VSG. At 3.45-4 V the hardness ratios overlap the strong-coupling ones; in Fig. 1c the subgap-to-outside ratio is highest at 4 V and lowest at 5 V, while subgap-to-peak rises to 5 V.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c-d, Fig. 2b,d, Fig. S5; C-017
- **Would settle it:** Δ and a subgap ratio versus VSG at matched barrier transmission, several VTG each.
- **Summary:** Smaller and softer on average, but neither monotonic nor separated spectrum by spectrum; no hardness measure or spread is given.

### A-04: softer with more positive gate

**Claim (verbatim).** "the gap becomes increasingly soft, i.e. with increasing subgap conductance, as VSG becomes more positive." (Sec. on Fig. 1)

**Internal evidence.** No number is given. The raw subgap conductance in Fig. 1c does not increase monotonically (lowest at 4 V); relative to the peaks it rises mildly up to 4 V and more at 5 V (ratios in A-03).

**Literature.** None cited.

**Alternatives.** Different tunnel-barrier transmission in each cut.

**Standard practice.** Normalised subgap conductance versus VSG.

**Strongest reading.** Normalised to the peak height, the Fig. 1c cuts fill in as VSG rises; 'increasing subgap conductance' in absolute terms is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c
- **Would settle it:** A normalised subgap conductance versus VSG.
- **Summary:** Holds only for a normalised measure, which the paper does not define.

### A-05: wave function pulled away from Pb

**Claim (verbatim).** "A more positive VSG attracts the electron wavefunction deeper into the PbTe nanowire, reducing its weight in the Pb shell." (Sec. on Fig. 1)

**Internal evidence.** No electrostatic calculation. In Fig. 1a and S1c the super gate is above the wire, on the same side as the Pb film, which covers about one third of the width. A positive top gate draws electrons toward the gate side; whether that moves weight away from Pb (for instance to the uncovered flanks) is a question of screening in this geometry that the text does not address.

**Literature.** The III-V analogy uses gates placed away from the superconductor [C-005], so it does not carry over directly.

**Alternatives.** Subband occupation changes; µ changes; redistribution toward the uncoated flanks.

**Standard practice.** A Schrödinger-Poisson calculation for the actual cross-section.

**Strongest reading.** The sign of the gap change is compatible with a gate-induced redistribution; its direction in this cross-section is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a, Fig. S1c; C-005
- **Would settle it:** Schrödinger-Poisson simulation of the gated cross-section.
- **Summary:** Mechanism asserted for a geometry where the gate sits on the superconductor side.

### A-06: dramatic modulation

**Claim (verbatim).** "The modulation is dramatic, indicating that the proximitized PbTe region is highly gate-tunable despite the screening of its large dielectric constant" (Sec. on Fig. 1)

**Internal evidence.** The change is 0.34 to 0.27 meV (about 20%) over VSG 0.9-4 V and large only at 5 V.

**Literature.** None.

**Alternatives.** Onset of a new regime or instability at 5 V, where the data are noisy.

**Standard practice.** Same as A-02.

**Strongest reading.** The gap can be tuned by about a factor of two over the full gate range, mostly between 4 and 5 V.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d
- **Would settle it:** Denser Δ(VSG) data between 3 and 5 V.
- **Summary:** Factor of two overall, but modest until the last volt.

### A-07: strong coupling is intermediate

**Check.** Δ ≤ 0.36 meV against about 1 meV in PbTe-Pb wires without the interlayer [C-004, read as preprint]. The comparison holds; other growth differences are not excluded as part of the reason.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1; C-004
- **Summary:** Gap values well below the cited no-interlayer devices.

### A-08: second device

**Check.** Fig. S7c,d shows Δ near 0.6 meV for VSG ≤ 0 V falling to 0 at 6 V. The same caption reports no robust ZBPs in this device, although its gap at negative VSG is larger than device 1's: a large gap alone did not give robust ZBPs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S7
- **Summary:** Second device shows a gate-dependent gap.

## Group A summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
