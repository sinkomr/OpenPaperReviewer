# Phase 3: Group E, Density-functional modelling

### E-01: Distortion governed by coordination

**Claim (verbatim).** "the ionic displacement magnitude of type-B generally declines with increasing distance from the interface, demonstrating that the interfacial structural distortion is predominantly governed by the local coordination environment." (Results, p. 10; Fig. 5b)

**Internal evidence.** The decline is seen for B-1 (0.46 to 0.18 Å). The models impose an oxygen-vacancy gradient that rises to 100% in the KTO slab, so a graded distortion is put in by construction. No model without vacancies or with a uniform concentration is shown to separate coordination from the interface itself. Code, functional, cell, charge state and relative energies are not given. The calculated δ stays at 0.07–0.18 Å at N = 7, where experiment is 0.

**Literature.** Not a literature question.

**Alternatives.** Interface polarity and La substitution could produce the same gradient.

**Standard practice.** Method details, energies, a vacancy-free control (P-3, P-5).

**Strongest reading.** Slabs with imposed vacancy gradients relax to K–Ta offsets that mostly decrease away from the interface.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 10–11; SI pp. 4–5
- **Would settle it:** Vacancy-free and uniform-vacancy controls, formation energies and full DFT settings.
- **Summary:** The controlling variable is imposed and no control isolates it.

### E-02: DFT origin of ferroelectricity

**Claim (verbatim).** "First-principles calculations indicate that the interfacial ferroelectricity is associated with an asymmetric oxygen distribution and electrostatic potential gradient, which together drive distortions of the TaO6 octahedra." (Discussion, p. 12)

**Internal evidence.** The calculations give static relaxed offsets, not two switchable states, energy barriers or a polarization value. No electrostatic potential is plotted; Fig. 5c is a Bader quantity in e/Å that is not defined. The Results say Ta is tightly held in rigid octahedra and K is what moves (p. 11), while the Discussion names TaO6 distortion.

**Literature.** Oxygen vacancies enhancing polarization is reported for a different perovskite [C-013].

**Alternatives.** Static defect-induced offsets that do not switch.

**Standard practice.** Switching path and energies (P-6).

**Strongest reading.** Vacancy-graded slabs develop cation offsets; this does not show ferroelectricity or its origin.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 11–12; Fig. 5
- **Would settle it:** Computed polarization and switching barrier for both states, with potential profile.
- **Summary:** Offsets are computed; ferroelectricity and a potential-gradient mechanism are not.

### E-03: Ta moves less than K

**Check.** Only the relative offset δ between K and Ta is plotted (Fig. 5b, SI Fig. 2). Separate K and Ta displacements from the relaxed structures are never given; Fig. 5d is a schematic.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5b,d; SI Fig. 2
- **Would settle it:** Tabulate K and Ta displacements from the relaxed cells.
- **Summary:** No separate Ta and K displacements are shown.

## Group E summary

- Verdicts: 0 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
