# Scrutiny, group E: Calculations

### E-01: Calculated bulk gap

**Check.** The plotted band edges are about 50 meV apart. It applies to the ordered cell (A-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(a)
- **Summary:** Fig. 4(a) shows edges near -0.04 and +0.01 eV.

### E-02: HSE check

**Check.** No band structure, parameters or figure for the hybrid-functional run is given.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** HSE bands with the inversion energy and gap marked.
- **Summary:** No HSE result is shown, and it is unclear whether 50 meV is the gap or the inversion energy.

### E-03: Gap and Z2 invariant

**Claim (verbatim).** "Theoretical calculations confirm a bulk bandgap and a nontrivial Z2 topological invariant (000;1)." (Abstract)

**Internal evidence.** The gap is plotted in Fig. 4(a). The Z2 indices are stated from a parity criterion; the parity table is not printed.

**Literature.** An earlier calculation found Ge2Bi2Te5 topologically insulating [C-003]. A later preprint obtains a strong topological insulator for all degrees of Ge/Bi order it considered [C-002].

**Alternatives.** Dependence on structure and functional; the outside work indicates the index is robust to intermixing.

**Standard practice.** A parity table (P-9), optional here.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 4(a); C-003; C-002
- **Summary:** For the ordered cell, the result agrees with an earlier prediction and with an independent later calculation.

### E-04: Surface states on the Te termination

**Check.** Fig. 4(b) shows the gap-crossing surface state on the Te termination of the ordered cell.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(b)
- **Summary:** A strong index implies a surface Dirac state, and Fig. 4(b) shows one.

### E-05: Calculation confirms the measured structure

**Claim (verbatim).** "This nontrivial band structure is further confirmed by theoretical calculations." (Introduction, p. 1)

**Internal evidence.** Calculated node: about -0.01 eV relative to the calculated E_F, at the top of the projected valence band; measured node: +0.29 eV in a hole-doped sample. The offset is what hole doping would give (p. 4 states that the sample is highly hole-doped), but no shifted overlay tests it. The calculated upper branch turns over about 40 meV above the node (W shape); the measured branch rises monotonically past 0.4 eV and is about 0.15 eV above the node at 0.15 1/Angstrom, where the calculated one is within about 40 meV of it. The only cut calculated is along M, and no velocities are compared.

**Literature.** The preprint [C-002] reports a W-shaped state for its ordered cell too and that this cell does not reproduce its ARPES.

**Alternatives.** Rigid doping shift explains the energy offset but not the shape.

**Standard practice.** Overlay with a stated shift and a quantitative comparison of velocities and gap (P-10).

**Strongest reading.** Both experiment and calculation show a Dirac-like crossing at Gamma.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(c-d), Fig. 4(b); C-002
- **Would settle it:** Overlay of calculated surface spectral function, for measured occupancies, on Figs. 3(c,d).
- **Summary:** The calculation gives a surface Dirac cone, but the shape of its upper branch differs from the measured one and no overlay is made.

## Group E summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-03, E-04
- Registry changes made in this phase: none
