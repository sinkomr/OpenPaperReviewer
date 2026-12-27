# Group A: Structure and sample

### A-01: Structure type

**Check.** Fig. 1c shows the I4/mmm reflections indexed and a small difference curve apart from a few peaks near the strongest lines. No agreement factors are printed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c; paper: Table 1
- **Summary:** Powder pattern and two-phase fit support the ThCr2Si2-type cell.

### A-02: Impurity fraction

**Check.** The fraction is what the two-phase fit returns. It agrees with the low-T moment: 5.1 wt.% Mn5Ge3 is 0.037 mol per mol main phase, times 5 x 2.64 muB = 0.49 muB/f.u., against 0.45 measured at 8 T [C-008]. The quoted 0.2 % is a fit uncertainty only; no R factors are given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1; paper: Fig. 2b; C-008
- **Summary:** Refinement value agrees with the saturation moment to about 10 %.

### A-03: c/a value

**Check.** Table 1 gives a = 4.3052(2) and c = 10.9289(4) Å, so c/a = 2.5385(2), not 2.535(3). The other four columns recompute correctly. The value appears in the abstract, but the claim that the abstract depends on is the comparison (A-04), which is unaffected by 0.0035; it is therefore not marked headline.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Table 1
- **Would settle it:** Correct the value or the lattice parameters.
- **Summary:** c/a recomputed from the paper's own a and c is 2.5385, not 2.535(3).

### A-04: c/a smaller than in BaMn2Pn2

**Check.** Table 1 gives 2.54; the Jacobs and Pandey study reports c/a about 3.25 for BaMn2Pn2 [C-003].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1; C-003
- **Summary:** 2.54 against about 3.25 for the pnictides.

### A-05: Enhanced interlayer Mn interaction

**Claim (verbatim).** See registry: "indicating enhanced interlayer interaction between the moment-bearing Mn-ions"

**Internal evidence.** Interlayer Mn spacing is c/2 = 5.46 Å. Table 2 gives an energy cost of 0.142 (PBEsol) and 0.145 eV/f.u. (r2SCAN) for AFM-C against AFM-G, which differ only in the stacking along c.

**Literature.** For BaMn2As2, J1 = 13 meV and Jc/J1 = 0.1 with S = 5/2 [C-007]; classically E(C) - E(G) = 4 Jc S^2 per f.u. = 4 x 1.3 meV x 6.25 = 33 meV. The DFT value here is about four times larger.

**Alternatives.** A small c/a can also come from a large a (BaMn2Ge2 has the smallest c/a in Table 1 and the longest Ge-Ge distance), so the ratio alone is a weak indicator. The energy difference in Table 2 does not rely on it.

**Standard practice.** No exchange constants are measured (P-6). Inelastic neutron scattering would be the direct test, and is optional for the claim as hedged.

**Strongest reading.** Interlayer magnetic coupling is stronger than in the pnictide, as supported by the calculated energies.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 2; paper: Table 1; C-007
- **Summary:** DFT stacking energy is about four times the BaMn2As2 interlayer scale; c/a alone would be weak.

### A-06: Ge-Ge dimerization and cT structure

**Check.** dGe-Ge = c(1-2z) = 2.627 Å recomputes. It is 0.18 Å (7 %) longer than the 2.45 Å single bond. Ref. 38 uses the same comparison of pnictogen distance with the covalent length and treats intermediate distances as an intermediate regime [C-004]. So partial interlayer bonding is plausible; dimerization and a collapsed state are not shown by a distance alone.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1; C-004
- **Would settle it:** Bond analysis (charge density or COHP) from the existing DFT run.
- **Summary:** Short Ge-Ge distance suggests some interlayer bonding, not established dimerization.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02, A-06
- Registry changes made in this phase: none
