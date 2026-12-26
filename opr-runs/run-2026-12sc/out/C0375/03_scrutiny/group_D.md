# Group D

### D-01: transmon participation and Q

**Check.** Table II gives 1.5e-6 (42 um gap) while Fig. 4 plots 6.4e-7 (300 um). Both are of order 1e-6 and below the resonators (P-10); see E-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table II, Fig. 4
- **Summary:** Transmons have the lowest participation, about 1e-6 to within a factor of two, and the highest Q.

### D-02: resonator values quoted

**Check.** Fig. 4 points span 7.8e4 to 2.45e5; the Fig. 3f Step 2 median is 2.0e5 and maximum 2.8e5. The participation is 6.2e-6, so '~1e-5' is a rounding (P-6).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4, Fig. 3f, Table II
- **Would settle it:** Correct the quoted value.
- **Summary:** The plotted values are mostly 1 to 2 times 1e5, not about 3 times 1e5.

### D-03: flip-resonators

**Claim (verbatim).** "The flip-resonators have comparable or slightly larger MA participation than the resonators, but their quality factors extend to somewhat higher values" (Sec. III, p. 5)

**Internal evidence.** Participation is 1.52e-5 against 6.2e-6 (2.5 times, more than 'slightly'). The Fig. 4 caption identifies these points as the bump-shorted Step 3 resonators, which are 'Step 3 upper' in Fig. 3f. Read from 400 dpi crops: Fig. 4 spans 4.8e4 to 4.5e5, Fig. 3f 5.5e4 to 3.2e5. Resonator points also differ (7.8e4 to 2.45e5 against 8.7e4 to 2.8e5). Reading uncertainty is about 5 %.

**Literature.** None needed.

**Alternatives.** Different photon numbers or data selections for the two figures; neither is stated.

**Standard practice.** P-6.

**Strongest reading.** The flip-resonators have higher participation and broadly similar Q.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Fig. 3f; Table II
- **Would settle it:** The plotted data for both figures, with any difference in selection stated.
- **Summary:** Fig. 4 flip-resonator values reach 4.5e5, above the 3.2e5 maximum of the same devices in Fig. 3f.

### D-04: inverse correlation

**Check.** Flip-resonators have 2.5 times the participation of resonators and similar or higher Q. With two effective participation groups and different device types (junction or not), a 1/p law is not tested (P-10).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Would settle it:** A geometry series spanning participation on one device type.
- **Summary:** The trend is carried by transmons against resonators; the two resonator types do not follow it.

### D-05: effective loss tangent

**Claim (verbatim).** "The measured data for all three device types are broadly consistent with an effective Au MA loss tangent between tan δMA ∼ 5 × 10−2 and 10−1 ." (Sec. III, p. 5)

**Internal evidence.** If only the Au metal-air layer is lossy, 1/Q = P tan d, so tan d = 1/(QP). Transmons: P = 6.4e-7, Q = 0.56e6 to 1.40e6 give 2.8 to 1.1. Resonators: P = 6.2e-6, Q = 7.8e4 to 2.45e5 give 2.1 to 0.66. Flip-resonators: P = 1.52e-5, Q = 4.8e4 to 4.5e5 give 1.4 to 0.15. The line labelled 1e-1 passes through P = 4.1e-7, Q = 1.47e6, where 1/(QP) = 1.7, and through P = 3.2e-4, Q = 2.05e3, where it is 1.5. Read against the mislabelled lines, the points fall between about 0.01 and 0.2, which may be the origin of the quoted range. The text's lower value, 5e-2, also differs from the legend, whose third line is 5e-1. Using Table II's transmon value 1.5e-6 gives 0.5 to 1.2, still far above 0.1.

**Literature.** Wang et al. find a combined surface loss tangent of 2.6e-3 [C-005]; Chang et al. give 2.0e-3 for in-situ Au-encapsulated Ta [C-003]. The definitions of participation differ (layer thickness, interfaces included), but not by factors of hundreds.

**Alternatives.** The x axis could omit sidewall or other participation used for the lines; the text says the lines are for this interface.

**Standard practice.** P-2, P-10: a loss tangent should be computed from Q and P with its uncertainty.

**Strongest reading.** The measured Q and simulated P imply an effective tan d of order 1 for a 5 nm, permittivity-10 layer, which is implausibly large for a dielectric layer and suggests another loss mechanism (speculation).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4; Table II; Eq. D1
- **Would settle it:** The script that draws the Fig. 4 lines, and the participation used in it.
- **Summary:** Q and P from the paper give tan delta of about 0.15 to 2.8, roughly ten times the quoted range; the plotted lines are off by about 15.

### D-06: 5 um equivalent gap

**Check.** The 6.2 um tick sits at P of about 7e-6, between the two resonator values. The simulation itself cannot be rerun from the text.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** The upper axis of Fig. 4 is consistent with a gap of about 5 to 6 um.

### D-07: Au surface, not bumps, limits coherence

**Claim (verbatim).** "the data are consistent with the resonator process study ... indicating that the exposed Au surface limits the measured coherence rather than other interfaces such as the bump bonds" (Sec. III, p. 5)

**Internal evidence.** The argument rests on D-05 and C-08. The resonator-to-qubit transfer by participation is consistent within a factor of about 3 (2.0e5 times P ratios of 4 to 10 predicts 0.8e6 to 1.9e6), so Au may well matter for the qubits (calculation).

**Literature.** [C-005] for the method.

**Alternatives.** Loss in the Au film or its interface; for the qubits also the Al/Au junction contact and patches, which no control isolates.

**Standard practice.** P-3, P-10.

**Strongest reading.** The Au-containing stack dominates resonator loss and may limit the qubits; the bump surface is unlikely to (A-02).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4; Fig. 3f
- **Would settle it:** Qubits with the Au stripped from the gap edges, or with in-situ Au, compared with the present ones.
- **Summary:** The data implicate the Au stack, not specifically its exposed surface, and the quantitative agreement cited does not hold.

### D-08: bump at current node

**Check.** A shorted end of a quarter-wave resonator has zero voltage and maximum current (established circuit theory). The same paragraph says the bump provides the short.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: App. C, p. 7; App. D, p. 8
- **Would settle it:** Correct the wording.
- **Summary:** A short to ground is a current antinode, not a node.

### D-09: field dependence from In gap

**Claim (verbatim).** "The drop in quality factor can be readily understood from the closing of the superconducting gap in the indium bump before the bumps transition to a normal metal." (App. C, p. 7)

**Internal evidence.** Q falls from 8.5e4 to 5.5e4 by 2.5 mT and levels at about 5e3 from 30 mT, at about 1e7 photons, outside the magnetic shields.

**Literature.** Granel et al. see a drop between 5 and 25 mT for a bump-shorted resonator while references stay flat to 0.8 T [C-002], which supports the reading.

**Alternatives.** Vortices in the NbTiN or Au films from field misalignment; not excluded without a control.

**Standard practice.** P-3, P-11.

**Strongest reading.** The step near the indium critical field is plausibly the bump going normal, and supports superconducting contact below it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; C-002
- **Would settle it:** The same sweep on a resonator without a bump on the same chip.
- **Summary:** The floor above 30 mT fits indium going normal, but no bump-free resonator was swept and Q already falls at 2.5 mT.

### D-10: bump at voltage antinode

**Check.** App. C says the bump shorts the resonator to ground, which forces zero voltage there. If it were at a voltage antinode the omission from the simulation would not be negligible.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: App. D, p. 8; App. C, p. 7
- **Would settle it:** Correct the wording and confirm the flip-resonator model.
- **Summary:** The bump shorts the line, so it sits at a voltage node; omitting it is justified for that reason instead.

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: splits or merges, or none: none
