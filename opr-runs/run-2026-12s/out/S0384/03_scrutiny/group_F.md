# Group F: Interpretation and significance

### F-01: The 2 nm peak supports orbital-to-spin conversion

**Claim (verbatim).** "A clear peak around 2 nm Gd in the Co / Gd / Cr series is visible, which supports the orbital-to-spin conversion scenario of Ref. [16]." (p. 7)

**Internal evidence.** The DL fit measures R_AHE·B_DL (Eq. 5). Multiplying the plotted B_DL/E (Fig. 8a) by R_AHE (Fig. 5) returns the fitted slope per unit current and electric field, up to a constant. For t = 0-5 nm: 1.03, 0.97, 0.86, 1.06, 0.81, 0.43 (10^-9 Ω T m/V). This quantity is flat within about ±15 % from 0 to 4 nm (the 2 nm error bar is larger) and has no maximum at 2 nm. The peak comes entirely from dividing by the R_AHE minimum. This assumes Fig. 5 gives the R_AHE used in Fig. 8.

**Literature.** [16] reports a peak at 3 nm in Co/Gd/Cr with the same harmonic Hall method [C-004]; [C-001] argues such Gd-inserted results may need re-examination for the ordinary Nernst effect.

**Alternatives.** Division by R_AHE is correct if the signal is a torque. A signal that does not scale with R_AHE, such as an ordinary Nernst voltage, would produce the same apparent peak [C-001]. The paper does not discriminate.

**Standard practice.** Show raw slopes; thermal control (P-5, P-12).

**Strongest reading.** The extracted efficiency peaks at 2 nm, resembling [16]; this is consistent with the scenario only on the condition, not yet shown, that the signal is torque.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Eq. 5, Figs. 5, 8a; C-001
- **Would settle it:** raw slope and R_AHE per device, with a Cr thermal control of matched sheet resistance.
- **Summary:** The peak is made by the R_AHE normalization of a nearly flat signal.

### F-02: Unexplained lack of inversion symmetry

**Claim (verbatim).** "Thus, we are left with an unexplained lack of inversion symmetry of the stacks." (p. 8; the DL torque is said not to reverse)

**Internal evidence.** The non-reversal is in the fitted term (E-03). Excluded by measurement: sign handling (Pt pair) and a Co(3)/Gd(2) self-torque (D-03). Not excluded: thermal terms in the Cr stacks. Equal values at t_Gd = 0 in both orders (9.9 and 10.2) occur with no conversion layer at all.

**Literature.** The same non-reversal in Cr/Co was traced to the ordinary Nernst effect, seen in Cr without any ferromagnet; after correction the sign of B_DL reversed between the two orders, though magnitudes still differed several-fold [C-001, preprint]. The effect mimics DL symmetry [C-002].

**Alternatives.** Ordinary Nernst voltage (same sign for both orders, since heat flows to the substrate); different interfaces (SiO2 and TaOx neighbours swap between orders); intermixing differences.

**Standard practice.** A tier-3 symmetry claim needs the thermal origin excluded by measurement and a second technique (P-7); ST-FMR patterns are on the chips but unused.

**Strongest reading.** A cos φ, 1/B_eff-fitted term does not reverse; no symmetry breaking of the torque is established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Eq. 5, Fig. 8a; C-001, C-002
- **Would settle it:** Cr-only and symmetric Cr/Co/Cr controls, wide-field fits, and ST-FMR on the existing patterns.
- **Summary:** A known artefact with this symmetry is not excluded.

Headline flag: set to no. The abstract and conclusion depend only on the hedged statement about the harmonic Hall signal (E-03), not on a symmetry breaking of the stacks.

### F-03: Odd-in-n conversion Hamiltonian

**Claim (verbatim).** "A crystal-field or hybridization-sensitive orbital-to-spin conversion Hamiltonian could have the correct symmetry, i.e. HLS = λeff(n)L · S with λeff(−n) = −λeff(n)." (p. 8)

**Internal evidence.** No derivation, estimate or test. A scalar cannot be odd in a vector without a second direction, and the t_Gd = 0 stacks have no conversion layer.

**Literature.** None cited.

**Alternatives.** As F-02.

**Standard practice.** A model with a testable prediction.

**Strongest reading.** A speculation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8
- **Would settle it:** a microscopic derivation predicting a measurable thickness or material dependence.
- **Summary:** Offered without derivation or test.

### F-04: FL sign change consistent with an interfacial contribution

**Claim (verbatim).** "The FL torque changes sign upon stack inversion, consistent with an interfacial contribution" (Conclusion)

**Internal evidence.** The Oersted field alone reverses with stack order and is larger than the measured value (D-05). So the sign change does not indicate an interfacial term; what is left after subtraction is an opposite, also reversing, part whose origin (interface, bulk Cr or Gd) is not separated.

**Literature.** None.

**Alternatives.** Bulk spin or orbital field-like torque.

**Standard practice.** Thickness dependence of Cr (P-5).

**Strongest reading.** There is a non-Oersted FL part that reverses with stack order; it may be interfacial.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8b, p. 8
- **Would settle it:** FL field against Cr thickness.
- **Summary:** The observed sign change is what Oersted alone gives.

### F-05: Novelty of the non-reversal

**Claim (verbatim).** "The most striking observation in our study, which has not been documented so far in the literature to the best of our knowledge, is the lack of sign reversal of BDL/E upon reversing the stack order in all cases" (p. 7)

**Internal evidence.** Not applicable.

**Literature.** A preprint of 30 July 2026 reports that in Cr/Co "the sign of B_DL stays the same upon inversion of the stacking sequence" [C-001]. It predates this paper by about a month and may not have been known to it.

**Alternatives.** Not applicable.

**Standard practice.** Cite and compare.

**Strongest reading.** New for Cr/Gd/Co series; not new for Cr/Co (the t_Gd = 0 case).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** already settled by the cited preprint.
- **Summary:** Earlier preprint reports the same non-reversal in Cr/Co.

### F-06: Conversion governed by intermixing

**Claim (verbatim).** "orbital-to-spin conversion in Cr/Gd/Co heterostructures is governed not only by the nominal layer sequence but also by interfacial mixing and the resulting ferrimagnetic alloy formation." (Conclusion)

**Internal evidence.** No pair of samples differs in mixing alone. The two orders differ in neighbours, growth template and possibly mixing, and only one order was imaged (A-02). Mixing does affect the normalization (E-07).

**Literature.** Gd-Co alloy composition changes orbital torque [C-007, abstract], which makes the hypothesis plausible.

**Alternatives.** Thermal terms, interface differences.

**Standard practice.** Vary mixing at fixed nominal stack (P-5).

**Strongest reading.** A weaker form holds: the extracted orbital-torque efficiencies depend on interfacial mixing through the magnetization used to compute them; an effect of mixing on the conversion itself is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 7, 8; p. 9
- **Would settle it:** a series with controlled mixing (growth temperature or co-sputtered Gd-Co of set composition) with thermal controls.
- **Summary:** No measurement isolates the effect of mixing on conversion.

## Group F summary

- Verdicts: 0 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-02
- Registry changes made in this phase: none
