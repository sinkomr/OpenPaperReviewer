# Phase 3: Group A, Device and model basis

### A-01: Device

**Check.** Stated with a schematic; the bending features in Fig. 2(a) are what a weakly nonlinear resonator gives. No micrograph or design values are in the paper.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(a)
- **Summary:** Plain device description, consistent with the measured Duffing response.

### A-02: Device parameters

**Check.** The arithmetic is consistent (275 + 49 = 324 kHz). How K, κe and κi were fitted, and their uncertainties, are not shown in the paper (P-2).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.2
- **Would settle it:** The fits and calibration data with uncertainties.
- **Summary:** Extraction of K and the rates is not shown and the supplement is absent.

### A-03: Stated master equation

**Claim (verbatim).** "Cooled to 10 mK, the system dynamics follow the master equation ρ̂˙ = −i[Hˆ0, ρˆ]/ℏ + κD[ˆa]ˆρ" (p.2)

**Internal evidence.** The equation as printed has single-photon loss only. The authors' notebooks (Zenodo [82], figures/Fig3.ipynb and Fig4_prep.ipynb, function n_ss) use nth = 0.01 and an extra two-photon loss with rate κ/10 in the single-mode steady state behind Figs. 3(b) and 4(b) [C-008].

**Literature.** nth = 0.01 at 6.55 GHz corresponds to about 70 mK, not 10 mK.

**Alternatives.** None needed.

**Standard practice.** Every dissipator used in a figure should be stated (P-14).

**Strongest reading.** Single-photon loss dominates. This review's calculation of the single-mode model (05_methods.md) shows the two-photon term changes its photon number mainly between about -10 and -7 MHz (at -8.6 MHz, 1.86 without it and 1.30 with it), so it matters for where the bright state collapses but not for the conclusions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.2; paper: Fig. 3(b)
- **Would settle it:** State the dissipators and nth used in each figure.
- **Summary:** The simulations also use thermal occupation 0.01, and the single-mode runs use two-photon loss κ/10; neither is stated.

## Group A summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
