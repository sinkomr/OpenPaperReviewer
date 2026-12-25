# Group A: Device and transport features

### A-01: Side contacts: proximity effect and end states

**Check.** [29] (C-005, full text) supports that side contact of thin TI flakes gives a proximity effect. It does not measure end-state hybridization, and nothing here does. Narrower established statement: side contacting yields a usable proximity effect with surface-consistent SQUID behaviour.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005
- **Would settle it:** Spectroscopy comparing side- and top-contacted devices.
- **Summary:** The cited predecessor shows side contacts give a good proximity effect; reduced hybridized end-states is not tested in this paper.

### A-02: Surface transport as cited

**Check.** [29] (C-005) reports a nano-SQUID period matching the cross-section and, in one device, vanishing Ic at minima. The statement about this paper's own devices is judged under B-09.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005
- **Summary:** The cited work reports surface-dominated supercurrent in this geometry and material.

### A-03: Multiterminal Josephson features

**Claim (verbatim).** "Here we turn to the platform of the side-contacted TI trijunction and present experimental evidence for a multiterminal Josephson effect." (Abstract)

**Internal evidence.** Figs. 1(c,d) show a closed zero-resistance region in (I1,I2) with three arms of reduced dV/dI; Fig. S1 reproduces them with other terminals grounded; Fig. S6(a) shows them in device 2.

**Literature.** Matches the features described for three-terminal junctions in [12] (C-003).

**Alternatives.** A network of three independent two-terminal junctions produces the same features. The paper does not claim more than that here ('multiterminal' in the sense of a shared three-terminal device).

**Standard practice.** Two devices and multiple groundings (P-12, P-4). No uncertainty on contour values is needed for this qualitative claim.

**Strongest reading.** The devices behave as three-terminal Josephson devices. This does not by itself show coherent coupling beyond pairwise junctions.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1, S1, S6(a)
- **Summary:** Closed CCC and three single-junction arms are directly visible in two devices and three grounding configurations.

### A-04: Resistor-network picture of the arms

**Check.** The zero-current lines in Figs. 1(d) and S1(d) follow the arms, as the current-division argument requires.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(d)
- **Summary:** Standard current-partition argument; arm positions agree with it.

### A-05: MAR attribution

**Check.** Features in region E are visible but no analysis places them at V = 2Δ/ne. Heating and other network effects are not addressed. The attribution is plausible but not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II
- **Would settle it:** dI/dV versus junction voltage showing subharmonic gap positions.
- **Summary:** No voltage positions, gap value or temperature dependence are given to identify MAR.

### A-06: No multiplet signatures

**Check.** Fig. 1(c,d) show no distinct line along V1 = -V2 type conditions beyond the arms; the statement is limited to the resolution of these maps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1
- **Summary:** No extra lines at multiplet voltage conditions are apparent in the maps shown.

### A-07: Cut isolates junction A

**Check.** Fig. S3(b): tilted and horizontal cuts agree after the 1.10 factor, which I recomputed for a slope of 2.1 (1/cos(25.5°) = 1.11). Heating from B and C remains, as the paper says (Suppl. I).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S3
- **Summary:** Two different cuts give the same curve after the stated geometric rescaling.

### A-08: Zero-current line slope

**Check.** With A = 0–2, B = 0–1, C = 1–2 (Fig. 1b, Suppl. I), V_A = 0 and I_A = 0 give I2 = −V1/RC and I1 = V1(1/RB + 1/RC), so dI1/dI2 = −(RC/RB + 1) = −1.85 with Table S1, not −(RB/RC + 1) = −2.18. Fig. S3(a) shows about −2.1, so either the formula or the RB, RC entries are swapped. The cuts themselves are unaffected.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Suppl. III, Table S1, Fig. S3(a)
- **Would settle it:** State measured RB and RC and correct the formula or table.
- **Summary:** The perpendicular-cut rule is sound, but the zero-line slope formula is inverted relative to the paper's junction labels.

## Group A summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
