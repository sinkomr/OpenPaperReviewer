# Group D: Quantum Hall resistance

### D-01: Plateau

**Check.** The paper has no transport figure (P-14). The comparison in D-03 implies quantization at one field, but not the shape or width of a plateau.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6
- **Would settle it:** R_xy and R_xx against field at the measurement current.
- **Summary:** No R_xy or R_xx trace is shown.

### D-02: Longitudinal resistance

**Claim (verbatim).** "The longitudinal resistance is maintained below 1 mΩ, verifying near-dissipationless quantum transport of the graphene quantum Hall device." (Experimental validation, p. 6)

**Internal evidence.** Only the bound is printed. The Methods name a current source and nanovoltmeter but give no current, contact pair or readings. 1 mΩ at 50 µA is 50 nV, so the bound is measurable.

**Literature.** The technical guidelines ask for the longitudinal voltage on both sides of the device, under the current used, and for contact resistances [C-006]; the graphene companion guide treats contact resistance and quantization conditions [C-007].

**Alternatives.** A small R_xx on one side does not exclude a bad voltage contact or dissipation on the other side.

**Standard practice.** R_xx on both sides, contact resistances, measurement current, both current directions (P-14).

**Strongest reading.** Reported, not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6; C-006
- **Would settle it:** The R_xx readings on both sides with current and contact resistances.
- **Summary:** A bound with no data, current, contact pair or method.

### D-03: Hall resistance agreement

**Claim (verbatim).** "the Josephson and quantum Hall subsystems agree with their expected quantized values within relative standard uncertainties of 2.6×10-9 and 1.4×10-8, respectively" (Abstract)

**Internal evidence.** Quantum Hall half of the abstract sentence. 8.0×10⁻⁹ / 1.42×10⁻⁸ = 0.56 standard uncertainties. √(13.2² + 0.2² + 5.0²) = 14.1 (printed 14.2; rounding of inputs). The measured ratios, number of readings, dates and the national standard's own uncertainty are not listed; the Methods speak of the 'combined uncertainty of the 100 Ω transfer resistor', which may hold the last. Adding, say, a further 5×10⁻⁹ would give 1.5×10⁻⁸ and leave the agreement as it is.

**Literature.** The guidelines recommend CCC bridges for resistance ratios at the lowest uncertainties [C-006].

**Alternatives.** An agreement at 1.4×10⁻⁸ could not hide dissipation or contact errors larger than a few parts in 10⁸, so it is itself a test of quantization at that level.

**Standard practice.** Readings, drift and transport of the 100 Ω resistor, contact checks (P-11, P-14).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 2; p. 6
- **Summary:** Deviation 8.0e-9 with combined uncertainty 1.4e-8 against the national standard.

## Group D summary

- Verdicts: 1 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
