# Scrutiny, group B: Mask removal and gate tunability

### B-01: Mask is peeled off

**Check.** Fig. 1f,g show the mask removed and the wire and CdTe facets exposed. No success rate is given, which this claim does not require.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1f-g
- **Summary:** SEMs show the mask gone over the middle wire.

### B-02: Uncovered wires can be screened

**Check.** Fig. 1h shows the same wire covered and uncovered; the rough edge and bump appear only on the uncovered part, and Fig. 6 shows such bumps in cross-section.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1h, 6
- **Summary:** Bumps and rough edges are visible only on the uncovered side.

### B-03: Screening raises device yield

**Claim (verbatim).** "increasing the overall device yield" (Sec. II)

**Internal evidence.** No counts of devices, wires or failures appear anywhere.

**Literature.** None cited.

**Alternatives.** Ultrasonication could itself damage wires or remove the Te cap on some, lowering yield.

**Standard practice.** Yield claims need numerator and denominator (P-8). (P-8)

**Strongest reading.** Screening is possible; a yield gain is expected but not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II
- **Would settle it:** Device yield with and without pre-selection, with counts.
- **Summary:** No yield is given with or without screening.

### B-04: Gate tunability greatly enhanced by mask removal

**Claim (verbatim).** "The mask removal greatly enhanced the gate tunability in quantum devices." (Sec. V)

**Internal evidence.** The lever arms reproduce from the raw data: with mask, half-height about 0.39 mV over a 0.40 V period (about 1.0 meV/V); without, about 1.0 mV over 0.018 V (about 55-60 meV/V). The two devices also differ in Al2O3 thickness (30 and 15 nm), PbTe cross-section (Fig. 2a about 220 nm wide and roughly 50 nm thick, Fig. 2c about 110 by 20 nm), gate and contact layout (Fig. 7a,b) and settings: the archived file for Fig. 2b gives 1 T and a second top gate at 3.35 V, that for Fig. 2d zero field (C-010). The paper's simulation on one wire gives 3.6, far below the measured 55, although capacitance and lever arm are not the same quantity.

**Literature.** The [39] preprint (C-002) reports plunger lever arms of 3 meV/V for a side-gated device and 8, 40 and 50 meV/V for three top-gated ones; its STEM images show a mask on the first and none on the others, though its text does not discuss masks.

**Alternatives.** Thinner oxide, a smaller wire and a different gate layout can each raise the lever arm; the measurement does not separate them. The gap between oxide and wire in Fig. 2a supports a real mask contribution. The authors can reply that they name the oxide difference (Sec. II), that a thinner oxide is itself a benefit of mask removal, and that Fig. 7d holds the wire fixed. This supports the direction and a gain of a few-fold, not the measured contrast, and the other differences are not stated, so the rating stays Major.

**Standard practice.** A matched comparison (P-12) is needed for the size of the effect. (P-4, P-12)

**Strongest reading.** Mask removal raises gate tunability, by a mechanism visible in cross-section and by a few-fold in the paper's own capacitance model. How much of the measured 1.1 to 60 meV/V step it causes is not known.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2, 7; C-002; C-010
- **Would settle it:** Lever arms of devices with and without mask from one chip, with the same wire width, gate layout, dielectric thickness and field, several of each.
- **Summary:** One unmatched device pair shows a large gain; the share due to mask removal is not isolated.

### B-05: Measured lever arms 1.1 and 60 meV/V

**Check.** From the archived data (C-010): about 0.39 mV / 0.40 V = 1.0 meV/V for Fig. 2b, and about 1.0 mV / 0.018 V = 55 meV/V for Fig. 2d, matching 1.1 and 60 within reading error (about 15%). The undisclosed 1 T field of Fig. 2b is treated under B-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b,d; C-010
- **Summary:** The value, and the 60 meV/V of Fig. 2d, reproduce from the raw data.

### B-06: Mask removal pivotal beyond oxide thickness

**Claim (verbatim).** "Although the reduction in Al2 O3 gate dielectric thickness (30 nm in Fig. 2(a) vs 15 nm in Fig. 2(c)) contributes to this increase, the mask removal also plays a pivotal role." (Sec. II)

**Internal evidence.** Fig. 2a shows the oxide held well above the wire by the mask and undercut, and the simulated ratio (3.6) exceeds the oxide ratio (2). The measured ratio (about 55) cannot be used for this, since wire size and gate layout also differ.

**Literature.** Consistent with ref. [39] (C-002), where mask-free top gates give 8-57 meV/V.

**Alternatives.** Wire width and gate layout may also contribute; the claim says only that mask removal plays a role.

**Standard practice.** Matched devices would size the role (P-12). (P-12)

**Strongest reading.** Mask removal contributes materially; its size is not isolated (see B-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 2c, 7c
- **Summary:** The mask gap is visible in cross-section and the simulated gain exceeds the oxide-thickness ratio.

### B-07: Simulation shows 3.6-fold gain from mask removal

**Claim (verbatim).** "corresponding to a 3.6-fold enhancement in gate tunability" (Fig. 7 caption)

**Internal evidence.** 498/137 = 3.6, as stated. The caption gives 40 nm Al2O3 with mask and 20 nm without. A parallel-plate estimate (C inversely proportional to thickness) would leave about 1.8-fold for the mask alone at equal thickness; fringing makes the true figure somewhere between 1.8 and 3.6. In the upper model the oxide reaches the wire, while Fig. 2a shows a gap. Capacitance also is not the lever arm, which divides by the total capacitance.

**Literature.** None cited for the simulation.

**Alternatives.** Part of the 3.6 comes from the thinner oxide. The caption states both thicknesses and why they differ (continuity across the mask), and Sec. II makes the same point, so this is a disclosed, process-level comparison and no conclusion of the paper quotes the 3.6.

**Standard practice.** Change one variable at a time (P-12). Inputs (permittivities, mesh, length) are not given. (P-3, P-12)

**Strongest reading.** The two realistic process stacks, each with the oxide it needs, differ by 3.6 in simulated capacitance. That is a process-level gain, not the effect of the mask alone, and it is how the text's 'with and without mask removal' must be read.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7 caption
- **Would settle it:** The same simulation with equal oxide thickness, and with the gap seen in Fig. 2a.
- **Summary:** The two simulated stacks differ in oxide thickness (40 and 20 nm) as well as in the mask.

### B-08: Mask removal solves Pb-device screening

**Claim (verbatim).** "The protocol of mask removal effectively solves this issue, as depicted in Figs. 2(h-j)." (Sec. II)

**Internal evidence.** Fig. 2e-j are structural: without the mask the Pb that lay on it and the undercut are gone. Fig. 5g shows the required Pb film running continuously from the wire up one CdTe slope, so metal still screens that side.

**Literature.** None cited.

**Alternatives.** Screening by the Pb on the wire and on the slope may dominate, mask or no mask.

**Standard practice.** A gate-response measurement or simulation including the Pb film. (P-4, P-6)

**Strongest reading.** Removing the mask takes away the Pb on the mask and the mask-related gap to the gate; how much tunability a proximitized device gains is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2e-j, 5g
- **Would settle it:** Lever arm or gate response of PbTe-Pb devices with and without mask.
- **Summary:** Mask removal visibly removes the mask-borne causes, but no PbTe-Pb device is measured or simulated, so the issue is not shown to be solved.

### B-09: Better zero-mode control to be reported

**Check.** No data are shown; the text defers them to another work.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II
- **Would settle it:** the data themselves.
- **Summary:** The evidence is not in the paper.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-05
- Registry changes made in this phase: none
