# Group A: Insulating state and Wigner crystal

### A-01: Low-density insulator in other RG systems

**Check.** Lu et al. report a large-Rxx insulator at v <= 1/2 (C-006) and a very insulating low-filling region (C-007); Han et al. report a highly resistive region beside the superconductors (C-005).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-005; C-006; C-007
- **Summary:** The opened cited works report resistive states at lower density.

### A-02: Two cSC regions at zero field

**Check.** Fig. 1b shows two low-Rxx regions with dashed outlines; Han et al. (C-005) report the corresponding superconducting regions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b; C-005
- **Summary:** Fig. 1b shows both regions and the source reports them.

### A-03: Highly insulating region

**Check.** Fig. 1b shows a grey mask surrounded by the saturated colour scale. The mask criterion and the data under it are not given (P-7), which does not change that the region is highly resistive.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b
- **Summary:** Resistive surroundings and masked region are visible; mask criterion unstated.

### A-04: Threshold and hysteresis

**Check.** Fig. 1c: G ≈ 0, then about 40 µS; switching on at |V| ≈ 1.55 mV and back at about 1.05-1.2 mV in both polarities (reading ±0.1 mV). One point, one temperature, one device; this limits generality, not the observation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c
- **Summary:** Fig. 1c shows threshold switching with hysteresis at the marked point.

### A-05: Threshold/hysteresis as WC signature

**Claim (verbatim).** "Such threshold behavior and hysteresis are characteristic transport signatures of a Wigner crystal and reflect collective pinning by disorder and subsequent depinning under a critical driving electric field" (§I, p. 2)

**Internal evidence.** The observation is A-04. No measurement in the paper shows that the hysteresis comes from depinning rather than from another bistability.

**Literature.** Threshold conduction is a reported Wigner-solid signature (C-010, C-015). Altshuler et al. argue, for disordered InO, TiN and YSi films, that electron overheating in a steeply temperature-dependent insulator gives hysteretic current jumps with no collective state (C-002). Munyan et al., the paper's [43], address this by estimating the dissipated power and checking that the hysteresis does not depend on sweep rate (C-015). Han et al. note that dc transport may not separate an Anderson solid from a Wigner solid (C-001).

**Alternatives.** Electron overheating: once switched on, the dissipated power is about G V² = 40 µS × (1.55 mV)² ≈ 1×10⁻¹⁰ W (≈5×10⁻¹¹ W at switch-back), at a 20 mK bath; C-015 reports about 10⁻¹² W above threshold in its films. Nothing in the paper excludes heating. Contact or percolative breakdown: not tested.

**Standard practice.** Benchmark practice contrasts the hysteretic state with a neighbouring non-hysteretic insulator and follows threshold against density and temperature (P-14, C-001); none is shown here.

**Strongest reading.** The I-V curve is consistent with a pinned electron solid; it is not specific to one, and the pinning-depinning mechanism is not demonstrated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c; C-001; C-002; C-015
- **Would settle it:** Threshold and hysteresis versus temperature, density, B and sweep rate, with a non-hysteretic reference point, or narrow-band noise.
- **Summary:** Consistent with depinning, but heating bistability and other insulators are not excluded.

### A-06: The insulator is a Wigner crystal

**Claim (verbatim).** "we show that the highly insulating state in rhombohedral pentalayer graphene (R5G) corresponds to a Wigner crystal phase" (Introduction, p. 1; Abstract)

**Internal evidence.** Fig. 1b (insulator at finite density) and one I-V loop (Fig. 1c). No temperature, density or field dependence of the threshold anywhere in the paper.

**Literature.** Han et al. (C-001), cited here only for the mWC, report a pinned-WC assignment in tetra-, penta- and hexalayer rhombohedral graphene, using threshold and hysteresis set against a non-hysteretic lower-density insulator and temperature dependence. This raises the plausibility of the assignment.

**Alternatives.** Anderson insulator or disorder-localised electron solid, heating bistability (C-002), another correlated insulator: none excluded by a measurement in this paper.

**Standard practice.** P-14 not met; P-12: nothing for this state from R5G_2.

**Strongest reading.** R5G has a highly insulating state at finite density that shows, at one point, the threshold and hysteresis expected of a pinned Wigner crystal.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c; C-001; C-002
- **Would settle it:** Threshold, hysteresis and noise mapped across the region and against temperature, on both devices.
- **Summary:** Rests on one I-V loop; consistent with a WC but not shown to be one over the region.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-06
- Registry changes made in this phase: none
