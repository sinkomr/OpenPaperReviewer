# Group B: Electronic structure calculations

### B-01: Steep bands and Weyl points

**Claim (verbatim).** "First-principles calculations identify steep linear dispersions and field-induced Weyl points near the Fermi level." (Abstract; §3; Fig. 3)

**Internal evidence.** Fig. 3a shows steep crossing bands and Fig. 3c,d shows crossings with opposite Wannier winding in the c-polarized (CFM) state. The Fermi level was set by 'A small adjustment of the electron count' whose size is not given, so 'near the Fermi level' cannot be checked. Only the CFM crossings are shown; nothing is shown for an in-plane field.

**Literature.** No outside source tests this.

**Alternatives.** With a different electron count or U, the crossings sit at a different energy; no sensitivity test is shown.

**Standard practice.** State the electron-count shift and compare the Fermi surface with a measurement (quantum oscillations, ARPES).

**Strongest reading.** DFT+U, with an adjusted Fermi level, finds steep bands and Weyl crossings within about 0.2 eV of that level for moments polarized along c.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §3; §8 First-Principles Calculations; Fig. 3
- **Would settle it:** The unshifted band structure with the shift quantified, and a calculation for in-plane magnetization.
- **Summary:** Holds for c-polarized DFT with an unreported Fermi-level shift.

### B-02: CFM Weyl points close to EF

**Claim (verbatim).** "the Weyl points in the CFM state lie close to EF, making their contribution to the low-energy electronic structure more prominent" (§3, p. 5)

**Internal evidence.** Fig. 3c puts W1/W2 near +0.05 eV and W3/W4 near −0.18 eV, relative to a Fermi level shifted by an unstated amount.

**Literature.** None.

**Alternatives.** The proximity may follow from the chosen shift.

**Standard practice.** Report the shift.

**Strongest reading.** Two of the pairs shown lie within 0.05 eV of the adjusted Fermi level.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c; §8
- **Would settle it:** The electron-count shift and the unshifted energies.
- **Summary:** Proximity depends on an unreported adjustment.

### B-03: Computed intrinsic AHC

**Check.** Fig. 3e reads about 600 Ω⁻¹cm⁻¹ at E_F, inside the quoted range. The quoted two-decimal precision is not meaningful given the unstated Fermi-level shift.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with Fig. 3e at the Fermi level.

### B-04: AHC peaks at Weyl energies

**Claim (verbatim).** "The pronounced peaks occur near the energies of the Weyl points, consistent with the enhanced Berry curvature expected around Weyl nodes." (§3, p. 6; Fig. 3e)

**Internal evidence.** One arrow sits on a local maximum at E_F; the other (≈−0.17 eV) is not a prominent peak. The largest features are near +0.7 and +0.9 eV, where no Weyl point is shown in the main figures.

**Literature.** None.

**Alternatives.** Peaks can arise from avoided crossings without Weyl nodes.

**Standard practice.** Decompose Berry curvature in k space.

**Strongest reading.** A peak near E_F coincides with one marked Weyl energy.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e
- **Would settle it:** k-resolved Berry curvature at the peak energies.
- **Summary:** The largest peaks are far from the marked Weyl energies.

### B-05: Orbital character of conduction bands

**Claim (verbatim).** "In the PM state, the bands near EF are dominated by hybridized Dy-4d and B-2p orbitals" (§3, p. 5; also §7, §8, Fig. 3a)

**Internal evidence.** Fig. 3a shows d and p character near E_F.

**Literature.** The cited reference [55] is, by its title, about 5d materials.

**Alternatives.** Dy is [Xe]4f¹⁰6s²; its 4d shell is a filled core level far below E_F. The conduction d states are 5d.

**Standard practice.** Label the shell correctly and check the Wannier projections used.

**Strongest reading.** Hybridized Dy d (5d) and B 2p states form the bands near E_F.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; atomic configuration of Dy (established knowledge, no source opened)
- **Would settle it:** Correct the label throughout and confirm the Wannier90 projections.
- **Summary:** The d states near EF are Dy 5d, not 4d.

## Group B summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03
- Registry changes made in this phase: none
