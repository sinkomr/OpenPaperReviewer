# Group E: Gate response

### E-01: n-type regime

**Check.** Fig. 6(a) is noisy but monotonic within noise; consistent with electron-like transport.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a)
- **Summary:** Resistance rises from about 118 to 160 Ω toward negative gate with no maximum.

### E-02: Thickness explanation

**Check.** Offered as a possibility; thicknesses of this and earlier devices are not compared.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. V
- **Would settle it:** Gate capacitance and thickness comparison.
- **Summary:** No thickness comparison or screening estimate is given.

### E-03: Junction A rises

**Check.** Read from the embedded Fig. 6(b) image. One sweep on one junction of one device; repeatability is not shown (noted under E-09).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6(b)
- **Summary:** Junction A ridge rises from about 0.26 µA at +38 V to 0.46 µA at −38 V.

### E-04: B and C fall at negative gate

**Check.** At I = 0 dV/dI is at best about 12 Ω (B) and 20 Ω (C) at Vg ≈ 0, rising to about 59 and 88 Ω at −38 V, with no switching peaks. Narrower statement: the superconducting dip of B and C weakens at negative gate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6(d,f)
- **Would settle it:** Define an Ic criterion, or show line cuts and lower-temperature data.
- **Summary:** The dip in dV/dI weakens at negative gate, but B and C never reach zero resistance, so no critical current is measured.

### E-05: Positive-gate tunability

**Check.** Zero-bias dV/dI goes from 12 to 36 Ω (B) and 20 to 42 Ω (C) between 0 and +38 V; the width below 60 Ω shrinks by about 40% (0.33 → 0.18 µA, 0.29 → 0.17 µA). Read from the embedded images with the colour bar, uncertainty about ±5 Ω. The width shrinks also at 40 and 80 Ω thresholds. Defence: the change is smaller than on the negative side, but relative to junction A's own change it is not small, and no passage of the paper qualifies 'little'.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(d,f)
- **Would settle it:** Plot zero-bias dV/dI versus Vg.
- **Summary:** In the paper's own panels the B and C dips weaken strongly toward +40 V.

### E-06: Arm widths

**Check.** Visual comparison of Figs. 6(c,e); C is faint in both.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(c,e)
- **Summary:** The maps at ±40 V show the A arm wider and the B arm narrower at −40 V.

### E-07: Ref. 37 comparison

**Check.** [37] (C-002, full text): parameters were 'tuned by iteration to match the experimental data'; gating was modelled by lowering Ic and raising Rn of one leg relative to the others. Its Table I values for a given leg differ between configurations (Ic,1 180 vs 350 nA), with no ungated baseline. The inference may be right but is the present authors' reading.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002
- **Would settle it:** Quote the ungated baseline or ask the source for it.
- **Summary:** The cited table has differing currents for ungated legs, but the source does not state an increase and gives no zero-gate reference.

### E-08: p-type patches

**Check.** [29] (C-005) reports saturation in the p-type regime; [41] (C-004, graphene) reports lower Ic for p-doping with Fabry-Perot oscillations. Neither treats spatially inhomogeneous puddles, so the alternative is not excluded.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; C-004
- **Would settle it:** Local gating or repeated cooldowns.
- **Summary:** The sources report lower Ic or saturation in uniformly p-gated junctions, not for patchy potentials.

### E-09: Multiterminal origin of gate anomaly

**Claim (verbatim).** "We therefore conclude that the observed behavior is most likely associated with the trijunction geometry itself, potentially involving a genuine multiterminal contribution beyond purely pairwise coupling." (Sec. VI, p. 8)

**Internal evidence.** The only evidence is that junction A's Ic rises while B and C fall (Fig. 6), in one device and one cooldown as shown. No model produces the rise from non-pairwise coupling.

**Literature.** [12] (C-003; arXiv version read) discusses coherent multiterminal contours; I did not find in it the pairwise-versus-coherent argument for a gate anomaly (published version not accessible).

**Alternatives.** Gate-dependent heating by the resistive B and C junctions at the fixed bias point (the paper itself notes Joule heating reduces arm widths); gate-dependent current partition (RB/RC enters the cut); local disorder or a Fabry-Perot-like resonance in junction A; device drift or switching. Only the p-type patch case is discussed.

**Standard practice.** Repeat sweeps, a second device, two-terminal gate control, temperature dependence (P-4, P-5, P-7, P-16).

**Defence.** The paper frames Sec. VI as speculation, and its closing paragraph says the response 'could hint' at the effect and that 'other explanations cannot be fully excluded from the data alone'. No headline claim rests on it, so the finding is Minor; 'most likely' still remains unshown.

**Strongest reading.** Junction A has an unexplained gate dependence. Not marked headline: the abstract omits gating, and the conclusion states only the weaker 'could hint', while calling other explanations not fully excluded.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. VI, Fig. 6; C-003
- **Would settle it:** Repeat on device 2 and on a two-terminal control junction, with Ic versus bias-point heating tested.
- **Summary:** No measurement or model links the gate anomaly to three-terminal coherence; ordinary causes are not tested.

## Group E summary

- Verdicts: 3 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
