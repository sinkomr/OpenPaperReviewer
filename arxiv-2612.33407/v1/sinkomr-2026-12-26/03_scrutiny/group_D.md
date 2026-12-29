# Group D

### D-01: Sites fill an octagon

**Check.** Ref. [40], read as arXiv:2210.05691v3, constructs the octagon of inscribed radius d/2 [C-003]. The uniform-octagon RMS radius, recomputed as 0.182 lambda for inradius lambda/4, matches the dashed line in Fig. 4B.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-003
- **Summary:** Source and recomputation agree.

### D-02: Uniform filling at shallow depth

**Check.** At 1.0 Er all rings give 0.177 (+/- 0.003) against 0.182 for uniform filling.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4B
- **Summary:** Width is near the uniform value.

### D-03: Width decreases toward the glass

**Check.** Widths fall from 0.177 to 0.10-0.11 lambda, many times the error bars.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4B
- **Summary:** Large, clear decrease.

### D-04: Outer ring narrows first

**Check.** Green is below red and blue from about 1.2 Er; at 1.5 Er it is 0.165 against 0.173 (+/- 0.003).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4B
- **Summary:** The ordering is visible.

### D-05: Early narrowing shows the outer ring localizes first

**Claim (verbatim).** "directly confirming that it enters the BG first, followed by the middle (red) and inner rings (blue)" (Sec. configuration space)

**Internal evidence.** The outer ring narrows from about 1.2 to 1.5 Er, below the non-interacting critical depth of 1.78 Er (B-01), where no Bose glass is expected at any density. The solid mean-field curves, in a regime the paper treats as superfluid, show the same ordering of the rings.

**Literature.** The single-particle transition at 1.78(2) Er is from [5] [C-002].

**Alternatives.** Density effect in the delocalized ground state: weaker interaction at the edge gives a narrower distribution at every depth. This explains the early ordering without localization.

**Standard practice.** An observable that differs between a delocalized low-density region and a localized one (P-5).

**Strongest reading.** The early narrowing shows lower density in the outer ring. Localization order can be read from where each ring leaves the simulation and stops changing (D-06), not from which narrows first. The paper gives that reading itself (p. 5: the outermost ring freezes out around 2.5 Er, where the size also saturates, and the widths deviate as the rings localize), so removing the word "confirming" leaves the order of the rings standing on that passage. The remaining limits of that evidence are rated under D-06 and C-09.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4B; C-002
- **Would settle it:** Compare each ring's departure from its own ground-state curve, with uncertainties.
- **Summary:** Early narrowing is also the delocalized ground-state behaviour.

### D-06: Bose glass forms first at the edge

**Claim (verbatim).** "We find that the Bose glass forms first at the low-density edge of the trapped cloud." (Abstract; Conclusion)

**Internal evidence.** The argument in the text is the first decrease (D-05), which does not carry it. Other features do point the right way: the outer ring stops changing near 2.6-2.8 Er, the inner rings near 3.1-3.3 Er (Fig. 4B), and the outer ring departs furthest from its ground-state curve.

**Literature.** Ref. [6] predicts this order from the density dependence [C-001].

**Alternatives.** A position-dependent analysis floor or aberration (A-06, Fig. S4) would also make the outer ring stop first, and at a higher width, as observed (0.113 against 0.101).

**Standard practice.** Ring boundaries and a noise-floor test are needed (P-14). One method, three repeats (P-8, P-11).

**Reply from the paper.** The order also follows from the density dependence of the transition (p. 2; Fig. S8A), and the cloud size stops growing near the depth where the outer ring freezes (p. 5). The expectation is sound (B-03), but it is not an observation, and reading either plateau as localization carries the limits set out under C-09.

**Strongest reading.** The outer ring stops following the mean-field ground state at a shallower depth than the inner rings. This is the narrower statement established; it supports edge-first localization if the outer-ring plateau is not an analysis floor and the plateaus mark localization.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4B; C-001
- **Would settle it:** Show the outer-ring pipeline can return widths near 0.06 lambda on synthetic ground-state images.
- **Summary:** Ordering of plateaus supports it; the stated evidence does not.

### D-07: Common saturation value

**Check.** At 4.0 Er the widths are 0.113, 0.105 and 0.101 lambda, within about 12%; each ring is flat above about 3.3 Er within error bars.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4B
- **Summary:** Plateaus are visible and similar.

### D-08: Outer ring freezes around 2.5 Er

**Check.** Green is 0.117 at 2.5 and 0.109 at 2.8, then flat: the plateau starts near 2.6-2.8 Er. 'Around 2.5' is fair at this resolution.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4B
- **Summary:** Onset is close to 2.5 Er.

### D-09: Agreement, then deviation from simulation

**Check.** Curves and data agree within about 0.01 lambda at weak depth; green departs beyond 2.6 Er and the inner rings beyond about 3.2 Er, after first lying slightly below their curves.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4B
- **Summary:** Departure is clear in all rings.

### D-10: Above even denser homogeneous systems

**Claim (verbatim).** "the experimentally observed saturated width is significantly above the values expected even for denser homogeneous systems, see Fig. S8" (Sec. configuration space)

**Internal evidence.** Read from Fig. S8B: n = 7.2 gives about 0.118 lambda at 3.25 Er, 0.112 at 3.5 and 0.104 at 4.0. Inner and middle rings in Fig. 4B sit at 0.098-0.105 over that range, at or below this curve. They are above the n = 4.3 curve (0.090 at 4.0 Er) and lower densities. The outer ring (0.109-0.115) is near the n = 7.2 curve.

**Literature.** No outside source applies.

**Alternatives.** The units of n are not given and the density of each ring is not stated, so which curves count as denser cannot be checked.

**Standard practice.** Quote ring densities in the units of Fig. S8 (P-9, P-15).

**Strongest reading.** Saturated widths are well above the trapped ground-state curves (0.063-0.084 at 4 Er) and above homogeneous curves up to n = 4.3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4B, S8B
- **Would settle it:** State each ring's density in the units of Fig. S8 and overlay the matching curve.
- **Summary:** Inner and middle rings are not above the densest simulated curve.

### D-11: Glass cannot adiabatically follow

**Claim (verbatim).** "This directly demonstrates that the BG cannot adiabatically follow changes in the Hamiltonian [6]" (Sec. configuration space)

**Internal evidence.** The departure of the widths from the ground-state curves is shown (D-09). That it is caused by an inability of the glass to follow adiabatically is not tested: every depth is one 45 ms ramp, with no ramp or hold variation and no reversal.

**Literature.** Ref. [6] found non-restorable coherence in the glass [C-001]; this is the support for the mechanism and it concerns coherence in an earlier experiment.

**Alternatives.** Heating from technical noise or ramp rate, loss, and slow but ergodic relaxation would also leave the system away from the ground state.

**Standard practice.** Loading-duration and reversibility tests (P-13).

**Strongest reading.** The prepared state is not the simulated ground state above about 2.6-3.2 Er; [6] offers non-adiabaticity as the explanation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4B; C-001
- **Would settle it:** Vary the loading ramp and ramp back from deep to shallow lattice.
- **Summary:** Departure shown; 'directly demonstrates' the cause is too strong.

### D-12: Glass freezes local occupations away from the ground state

**Claim (verbatim).** "but also freezes the local site occupations in a configuration distinct from the ground state" (Abstract; Conclusion)

**Internal evidence.** Evidence is the RMS configuration-space width of three rings, constant with final depth and larger than a one-layer mean-field ground state. Site-by-site occupations are not compared between depths, and no time evolution is measured. The right inset of Fig. 4B shows occupations still changing at the deepest lattices, which the caption gives to loss.

**Literature.** Ref. [6] supports non-ergodicity of the glass through coherence [C-001].

**Alternatives.** An analysis floor (A-06), heating or loss (C-05) could flatten an RMS width. Reaching the plateau at different depths in different rings fits localization, but does not exclude these.

**Standard practice.** Compare distributions, not one moment; vary ramp and hold (P-4, P-13).

**Strongest reading.** The coarse distribution over local environments stops changing with final lattice depth and differs from the simulated ground state.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4B
- **Would settle it:** Vary hold time and ramp at fixed deep lattice and compare the full configuration-space distributions.
- **Summary:** A ring-averaged width saturates; frozen site occupations are not shown directly.

### D-13: Occupation drop from three-body loss

**Check.** No atom number, loss rate or density dependence is shown to support the attribution.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4 caption
- **Would settle it:** Show atom number against depth and hold time.
- **Summary:** Loss is asserted without data.

## Group D summary

- Verdicts: 7 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-07, D-09
- Registry changes made in this phase: none
