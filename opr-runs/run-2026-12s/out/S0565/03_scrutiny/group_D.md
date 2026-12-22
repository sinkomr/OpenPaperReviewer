# Phase 3: Group D

### D-01: direct gap at Γ with a 1.32 eV exciton

**Claim (verbatim).** "At moderate pressure, CrSBr is a direct band gap semiconductor with a bright exciton at 1.32 eV. The direct band gap is found at the Γ point." (p. 12-13)

**Internal evidence.** Fig. 3c shows Γ-Γ below Γ-Z at low pressure. The DFT+U described on p. 16 gives Kohn-Sham gaps and no excitons, so 1.32 eV cannot be a result of it.

**Literature.** Ref. 7 gives a direct gap of 1.5 eV and excitons near 1.35 eV at ambient pressure [C-002].

**Strongest reading.** The calculation gives a direct gap at Γ at low pressure; the exciton energy is experimental.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 16; C-002
- **Would settle it:** A statement of where 1.32 eV comes from.
- **Summary:** Direct gap follows from the DFT; the exciton energy does not.

### D-02: calculated crossover agrees with experiment

**Claim (verbatim).** "Figure 3c shows that independent of the magnetic ground state considered, the crossover occurs around P = 6 GPa, in good agreement with the experimentally determined value of P = 6.3 GPa." (p. 13)

**Internal evidence.** In Fig. 3c the direct and indirect curves nearly coincide from about 3.5 to 6 GPa, FM separating earlier than AFM; the grey band is about 4.6-6.2 GPa. So "around 6" is at the upper edge. The 6.3 GPa "experimental value" is the last pressure at which XA is seen, not a measured crossover (C-05).

**Alternatives.** With near-degenerate curves, small changes of U or structure move the crossing by GPa; no sensitivity is given.

**Strongest reading.** The calculated ordering changes in the range of roughly 4-6 GPa for both magnetic states.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Would settle it:** Crossover pressure against U and relaxation symmetry.
- **Summary:** A crossover near 4-6 GPa is computed, but the experimental number compared with it is not a crossover.

### D-03: metallic at 20-25 GPa

**Claim (verbatim).** "For pressures in the range P = 20 − 25 GPa, CrSBr is expected to show a metallic behavior as suggested by our calculations showing a pronounced decrease of the band gap." (p. 13)

**Internal evidence.** At 19.5 GPa Fig. 3c gives about 0.11 eV (FM) and 0.47 eV (AFM). The AFM curve falls about 0.047 eV/GPa between 15 and 19.5 GPa, so linear extrapolation gives about 0.2 eV at 25 GPa and closure near 30 GPa. Methods say experimental lattice constants were used, but these end near 12.6 GPa; the source of those for 13-20 GPa is not stated.

**Literature.** Kozlenko et al. report further structural transitions at about 16 and 28 GPa at room temperature [C-005].

**Alternatives.** Gap errors of GGA+U of a few tenths of eV.

**Strongest reading.** The calculated gap falls strongly with pressure; the FM state would close in the low 20s of GPa.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, p. 16
- **Would settle it:** Calculations to 25 GPa with stated structures.
- **Summary:** The AFM gap in the figure is still open at 20-25 GPa by extrapolation, and structures there are unmeasured.

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
