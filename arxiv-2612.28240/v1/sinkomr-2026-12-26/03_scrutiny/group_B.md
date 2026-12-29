# Phase 3: Group B, Pillar patterning

### B-01: Current transient on the MTJ wafer

**Check.** Fig. 5d shows |J| rising from about 0.41 to 0.44 A/cm² between 2 and 7 s. 'Hints' and 'might' match what one transient can show.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The rise is visible and the reading is hedged.

### B-02: Below 20 nm with a light trim

**Claim (verbatim).** "allowing for a lateral size scaling to below 20 nm without the need for an aggressive lateral trimming" (Abstract; p. 4, Fig. 5c)

**Internal evidence.** After 55° ion-beam etching and a 1 min, 10° trim, Fig. 5c shows upright pillars and labels one D_SEM ≈ 18.6 nm, from vias of nominal 32 nm. The pillar widths in the reproduced panel are about 20 to 25 nm (200 nm bar, image blur ± 5 nm), consistent with that label.

**Literature.** The paper cites [3] and [11] for the trimming problem; not opened.

**Alternatives.** The number is a hard-mask diameter seen from above or at tilt, not the barrier diameter; the paper's wording ('lateral size scaling') does not say which.

**Standard practice.** A diameter distribution per via size with an uncertainty, and a cross-section at the barrier (P-14, P-16). These would be good to have; the claim of scaling below 20 nm does not fail without them.

**Strongest reading.** Electrodeposited Pt masks reach about 19 nm after a 1 min trim, shown for at least one pillar with similar neighbours.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 5c shows narrow pillars after a 1 min trim, one labelled 18.6 nm.

### B-03: Mask survives etching and contacting

**Check.** The paper poses this as open and then shows pillars after etching (Fig. 5c) and transport on many contacted devices (Fig. 5e).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Pillars survive etching and devices were contacted and measured.

### B-04: Limits are flow-specific

**Claim (verbatim).** "most of these constraints come from our specific process flow and are not considered a limitation for future integrations." (p. 5)

**Internal evidence.** Residues, pillar collapse and overgrowth are offered as causes of yield loss; none is measured per device, and no other flow is tested.

**Literature.** None cited.

**Alternatives.** Non-uniform nucleation on small electrodes could be intrinsic to the method.

**Standard practice.** A failure analysis of open and shorted devices, or a second resist or flow.

**Strongest reading.** Some causes are plausibly removable by process development.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** Failure analysis of non-working devices and a run with improved descum or another resist.
- **Summary:** No other flow was tried.

### B-05: Yield by via size

**Claim (verbatim).** "with a yield (related to the number of nano-vias defined by EB) of 11 % for 28 nm, 26 % for 30 nm and 65 % for 32 and 34 nm" (p. 5)

**Internal evidence.** No count of vias or of working devices is given. Fig. 5f shows far fewer points at 28 nm than at the other sizes, which agrees in direction.

**Literature.** Not applicable.

**Alternatives.** The number depends on the screen (R_min > 1 kΩ, TMR > 10 %, coercivity and stray field > 1 mT).

**Standard practice.** n of N for each size, with the screen's rejections broken down.

**Strongest reading.** Yield rises with via size.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4-5
- **Would settle it:** Counts of vias, measured devices and rejections per size.
- **Summary:** Numerators and denominators are not given.

## Group B summary

- Verdicts: 3 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
