# Group D scrutiny

### D-01: Phase-gradient mapping

**Claim (verbatim).** "We introduce a phase-resolved analysis that directly maps the gradient of the CDW phases" (Abstract)

**Internal evidence.** The End Matter describes a Hough-transform wave-vector estimator, and Figs. 3h and S4 show the maps. Window size, filter, noise floor and validation are not given in this paper (P-5); a later preprint gives synthetic tests [C-007].

**Literature.** Phase-gradient and local wave-vector approaches are established in other forms; novelty was not tested here.

**Alternatives.** None for the existence of the maps.

**Strongest reading.** The paper applies a local wave-vector method that yields phase-gradient maps.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 8, Figs. 3h, S4; C-007
- **Summary:** The method is described and its maps shown; performance is not characterized here.

### D-02: Vortices at boundaries

**Claim (verbatim).** "reveals vortices bound to the 1QC –3QI phase boundaries" (Abstract)

**Internal evidence.** Four swirls appear in Fig. 3h and S4b, absent from the Bragg map, near circled defects. One field is shown. All four lie near a drawn line, within roughly the size of a swirl; #3 is the farthest, next to a short segment at the field edge. The rule for drawing the boundary is not stated, winding numbers are not computed, no CDW amplitude map shows cores, and parameter dependence is not shown (P-6, P-9).

**Literature.** A later preprint re-shows such vortices on these data [C-007], not an independent test.

**Alternatives.** Estimator failure where the tracked harmonic is weak; pinning at defects independent of the boundary.

**Reply from the paper.** Fig. S4c gives a vortex-free Bragg control and the swirl senses match the segment colours (Fig. 3h). Fig. S4b is the same field as Fig. 3h, so the generality of "bound to boundaries" rests on four features in one field.

**Strongest reading.** Vortex-like textures in the CDW phase gradient occur in one analysed field, several near 1Q/3Q boundaries.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3h, S4
- **Would settle it:** Loop integrals, amplitude map, several fields and window sizes, and an objective boundary definition.
- **Summary:** Four vortex-like features near boundaries in one field, without winding numbers or a stated boundary rule.

### D-03: 2π slips as coexistence mechanism

**Claim (verbatim).** "These vortices accommodate the momentum mismatch δ through abrupt 2π phase slips, providing a mechanism by which distinct charge orders coexist." (Abstract)

**Internal evidence.** A wavelength mismatch implies dislocations along boundaries not normal to Q: one per 0.298 nm/0.021 ≈ 14 nm of projected length (reviewer estimate, d = √3a/2), so a few in a 20 nm field is the right order. Fig. 4 is a schematic. The slip length is not measured, so "abrupt" (Δx much less than 14 nm) is not shown; the swirls span several nm. Such slips follow from two coexisting wave vectors and do not by themselves explain why both states are stable.

**Literature.** Discommensurations [35] (not opened).

**Alternatives.** Smooth phase adaptation plus defect-pinned dislocations.

**Reply from the paper.** Fig. 4 and p. 4-5 argue that an abrupt slip costs less than stretching the phase along the boundary. That is a schematic argument; no slip width is measured.

**Strongest reading.** The observed dislocations are consistent with how the two periods can be joined at boundaries.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3h, 4
- **Would settle it:** Measure the slip width and the net winding per boundary length on several boundaries.
- **Summary:** Consistent with wavevector matching; abruptness and a causal role in coexistence are not shown.

### D-04: Not lattice dislocations

**Check.** Fig. S4c shows no swirl in the Bragg phase gradient in the same field, and Fig. 3f shows point defects, not extra atomic rows.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S4c
- **Summary:** Bragg-phase map is vortex-free.

### D-05: Chirality rule

**Claim (verbatim).** "the chirality of the vortices follows the local boundary orientation" (p. 4)

**Internal evidence.** n is the boundary tangent; its sign convention is not stated, and #3 is associated only with a short segment at the field edge in Fig. 3h. Four vortices from one field.

**Literature.** Not needed.

**Alternatives.** A two-valued rule can agree by chance.

**Strongest reading.** The senses shown are consistent with the rule.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 3h
- **Would settle it:** State the tangent convention and test more vortices.
- **Summary:** Convention unstated and the sample of vortices is small.

### D-06: Histogram shows 3Q incommensurability

**Check.** Peaks near -1.7 % and +0.6 % are separated by about 2.3 %, matching δ = 2.1 % from Fig. 2e.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3g
- **Summary:** The two peaks agree with the FFT result.

### D-07: No q-resolution limit

**Claim (verbatim).** "This method avoids the fast Fourier transform (FFT) entirely and therefore does not suffer from the reduced q-space resolution that arises from a limited field of view." (p. 8)

**Internal evidence.** No test is shown. A local estimate over a finite window still trades spatial resolution against wave-vector precision; avoiding the FFT does not remove that. A later preprint gives synthetic accuracy of about 10⁻³ [C-007], with precision set by noise and window.

**Literature.** Not needed.

**Alternatives.** FFT peak interpolation also beats the bin width.

**Strongest reading.** The estimator can locate a wave vector more finely than an FFT bin for good signal-to-noise.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8
- **Would settle it:** Benchmark precision against window size and noise.
- **Summary:** Asserted; finite-window limits remain.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
