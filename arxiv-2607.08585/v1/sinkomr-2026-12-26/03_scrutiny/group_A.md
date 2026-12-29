# Group A

### A-01: junction as single-vortex sensor

**Claim (verbatim).** "The JJ sensor signals the presence of individual vortices in the superconducting leads nearby the junction through shifts in the Fraunhofer interference pattern" (Abstract)

**Internal evidence.** Fig. 1(c) shows sharp rightward jumps in the strong-leads pattern; the shifts are a fraction of the period 1.8 Φ0/W², consistent with a single vortex. The weak-leads data (Fig. 2) show switching rather than single resolved jumps.

**Literature.** Ref. [46], published version, demonstrates the sensor on this device [C-001]; vortex-induced junction phase shifts are established in Nb films [C-006].

**Alternatives.** Josephson vortices in the junction (addressed in Sec. II A, claim A-04); charge or gate instabilities, which would not give a shift that scales with field as a flux offset does.

**Standard practice.** P-17 met through Ref. [46].

**Strongest reading.** The junction responds to individual vortex events in the leads.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c); C-001; C-006
- **Summary:** Published demonstration on the same device and the observed shifts support it.

### A-02: weak-screening Fraunhofer form

**Check.** Eqs. (1) and (2) follow from the weak-screening theory: J0(1.705 BW²/Φ0) has its first zero at 2.405/1.705 = 1.41, and the J0 envelope falls as 1/√B for large argument [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-003
- **Summary:** Matches the cited theory, read as the arXiv version.

### A-03: asymmetric pattern from a near vortex

**Check.** Stated with a pointer to Figs. 14–16 of Ref. [46]; its main text describes modelled vortex positions that shift and round the minima [C-001]. The supplementary figures were not opened, so the check is partial.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** Consistent with the cited work's main text.

### A-04: short-junction limit

**Claim (verbatim).** "we conclude that our device resides in the short-junction limit W ≤ 2ξJ with a static current-pattern in the junction." (Sec. II A)

**Internal evidence.** Recomputed: j0 = Φ0/(3√3 π µ0 ξ λL²) with ξ = 40 nm, λL = 2.7 µm gives 3.5×10^4 A/cm²; D = 9.1×10^2/3.5×10^4 = 1/38; 2ξJ = 2ξ/D = 3.1 µm > W = 1.1 µm. The margin is a factor 2.8.

**Literature.** Inputs from Refs. [46], [47]; published [46] gives λL about 2.8 µm and ξ about 40 nm [C-001].

**Alternatives.** A long junction with metastable fluxon states; excluded by the estimate if ξ and D are right. λL drops out of j0 as λL^-2, so λL = 3.5 µm gives 2ξJ = 1.8 µm, still above W.

**Standard practice.** P-9 reproduced.

**Strongest reading.** The estimate places the junction in the short limit.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II A; C-001
- **Summary:** Recomputed estimate holds with margin.

## Group A summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-04
- Registry changes made in this phase: none
