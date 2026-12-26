# Phase 3: Group B, Ligand calculations

### B-01: Smaller ligand gap

**Check.** Gap from Fig. 1a: HHTP 0.93 − (−7.22) = 8.15; TBA 0.30 − (−6.98) = 7.28 (units assumed eV; level of theory not stated). Narrowing on extension is expected. The polarizability part relies on Table S1, not supplied; a larger conjugated molecule being more polarizable is established chemistry. 'Progressively' describes a series although only two ligands are compared.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a
- **Summary:** Fig. 1a shows the gap narrowing from about 8.15 to 7.28; the direction is as expected.

### B-02: Stronger dimer binding

**Claim (verbatim).** "the ligands exhibit ... more negative dimer binding energies (Figure 1a, Table S1)" (Results, p. 2)

**Internal evidence.** Figure 1a shows levels and transfer integrals but no binding energy.

**Literature.** Stronger π-stacking for a larger arene is the expected direction.

**Alternatives.** The value depends on the dimer geometry and dispersion treatment, neither stated.

**Standard practice.** P-17.

**Strongest reading.** Plausible, but not shown in the material available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2
- **Would settle it:** Table S1 with the dimer geometries and method.
- **Summary:** Binding energies are only in Table S1, which was not supplied; Fig. 1a shows none.

### B-03: Larger transfer integral

**Claim (verbatim).** "the TBA dimer exhibits a substantially larger intermolecular transfer integral than the HHTP dimer" (Results, p. 2; Fig. 1a)

**Internal evidence.** Figure 1a, read at 400 dpi, prints HHTP t_e = 65 meV, t_h = 39 meV and TBA t_e = 44 meV, t_h = 169 meV. The hole value rises by 169/39 = 4.3 times; the electron value falls to 44/65 = 0.68 of the HHTP value. The text does not say which carrier it means and does not mention the decrease. Dimer geometry and method are not stated.

**Literature.** Transfer integrals in π-stacked dimers depend strongly on the relative slip and rotation, not only on molecular size; this is a recollection of organic-semiconductor theory, not checked here (refs 32, 33 not opened).

**Alternatives.** The authors could reply that holes are the relevant carriers (ref. 28 finds this framework p-type [C-001]); the paper does not say so. The hole-integral increase may also come from the particular dimer geometry chosen rather than from extension as such; nothing in the main text excludes this.

**Standard practice.** P-17: the dimer geometry should be given and matched to the packing in each framework.

**Strongest reading.** For the dimers computed, the TBA hole transfer integral is about four times the HHTP one, and the electron one is smaller.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1a; C-001
- **Would settle it:** Both integrals computed for the slip geometries found in the Cu2TBA and Cu-HHTP crystal structures, with a scan over slip.
- **Summary:** True for holes (39 to 169 meV); the electron transfer integral falls (65 to 44 meV).

## Group B summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
