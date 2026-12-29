# Group E: first-principles calculations

### E-01: Calculated transition pressures

**Claim (verbatim).** "The calculated structural phase transitions are cI32-𝐼𝑚3ˉ (#204) at 5.8 GPa and hR24-𝑅3ˉ𝑐 (#167) at 18.2 GPa, which agree reasonably well with the experimental observations." (Results, p. 9; Fig. 3a)

**Internal evidence.** Experiment: Im-3 by 2.6 GPa, R-3c from 10.8-13.2 GPa, single phase from 18-29 GPa.

**Literature.** Im-3 sets in at 0.7 GPa [C-003].

**Alternatives.** Functional dependence and very small enthalpy differences.

**Standard practice.** State the discrepancy.

**Strongest reading.** Sequence reproduced; pressures differ by up to several GPa, and for Im-3 by a large factor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 3a, s1; C-003
- **Would settle it:** State both discrepancies.
- **Summary:** The order is reproduced, but Im-3 is observed below 2.6 GPa against 5.8 GPa calculated.

### E-02: Predicted mP16 structure

**Claim (verbatim).** "enthalpy calculations identify a lower-symmetry mP16-𝑃2/𝑐 structure" (Abstract; Fig. 3)

**Internal evidence.** Curves are close near the crossing and separate by 60 GPa. No structure search beyond mode-following is reported, so this is the lowest of the candidates considered.

**Literature.** Not needed.

**Alternatives.** Other structures not searched; spin-orbit coupling is not stated for the enthalpies.

**Standard practice.** Lattice parameters and coordinates of a predicted structure are normally tabulated; they are not.

**Strongest reading.** mP16-P2/c is lower in enthalpy than R-3c above about 43 GPa within this calculation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Summary:** Fig. 3a shows mP16 lowest above the stated 43 GPa among the structures compared.

### E-03: Phonon instability of R-3c

**Claim (verbatim).** "driven by phonon instability of the 𝑅3ˉ𝑐 phase." (Abstract; Results p. 9)

**Internal evidence.** Fig. 4a shows R-3c at 40 GPa only, below the 43 GPa crossing. The soft mode, its wavevector and the pressure at which it turns imaginary are not given. Fig. s5 reports λ, ωlog and Tc for hR24 at 50-80 GPa; if a mode is imaginary there, those numbers depend on how it was treated, which is not stated.

**Literature.** Not needed.

**Alternatives.** mP16 could be lower in enthalpy without any dynamical instability (first-order transition).

**Standard practice.** Show the unstable dispersion (P-27).

**Strongest reading.** A lower-enthalpy mP16 structure was found, reportedly by following a mode.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 9; Figs. 4a, s5
- **Would settle it:** R-3c phonon dispersion at 45-60 GPa, and how unstable modes entered the λ sums.
- **Summary:** No imaginary phonon mode is shown, and R-3c coupling results are reported up to 80 GPa without comment on stability.

### E-04: Strong coupling with Re and O contributions

**Claim (verbatim).** "Density functional theory calculations show strong electron-phonon coupling in the hR24-𝑅3ˉ𝑐 structure, with substantial contributions from both low-frequency Re vibrations and high-frequency oxygen-related phonon modes" (Abstract; Fig. 4)

**Internal evidence.** 0.75 + 0.47 = 1.22. Without spin-orbit coupling, stated. Computed at 40 GPa, where the experiment is past the R-3c range.

**Literature.** Shan et al. calculate λ of about 0.9 at 34 GPa in R-I, with Re and O both contributing [C-001].

**Alternatives.** Smearing and q-mesh convergence are not reported.

**Standard practice.** Convergence tests (P-26).

**Strongest reading.** As claimed, within isotropic Eliashberg theory.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** Fig. 4 gives λ = 1.22 with 0.75 below 7 THz and 0.47 above, with atom-projected modes.

### E-05: Calculated Tc at 40 GPa

**Claim (verbatim).** "the estimated Tc = 20.1 K for hR24-𝑅3ˉ𝑐 at 40 GPa" (Results, p. 10; Fig. 4 caption)

**Internal evidence.** McMillan-Allen-Dyne: Tc = (ωlog/1.2) exp[-1.04(1+λ)/(λ - μ*(1+0.62λ))] with λ = 1.22, ωlog = 308.2 K, μ* = 0.16: exponent -1.04×2.22/0.939 = -2.459; Tc = 256.8×0.0855 = 22.0 K. Fig. s5c shows about 22 K at 40 GPa. The same formula reproduces the other points (14.9 K at 25 GPa, 5.8 K for mP16). 20.1 K would need μ* ≈ 0.18.

**Literature.** Formula as named by the paper [47]; it was not opened and is checked here against the paper's own other points.

**Alternatives.** A different μ* or a correction factor used for this one value; none is stated.

**Standard practice.** Quoted numbers follow from stated inputs (P-26).

**Strongest reading.** Tc is about 22 K for these inputs.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 10, Fig. 4, Fig. s5c
- **Would settle it:** Correct the value or state the extra setting.
- **Summary:** The paper's λ, ωlog and μ* give 22.0 K, as Fig. s5c also plots, not 20.1 K.

### E-06: Calculated Tc comparable with experiment

**Claim (verbatim).** "yielding a calculated Tc comparable with the experiment." (Abstract)

**Internal evidence.** Calculated (Fig. s5c): 4.7 K at 20 GPa, 15.2 at 25, 22 at 40, 22.6 at 50-55. Measured midpoint (Fig. 1a, 6): about 14 K near 20-22 GPa, 13.7 at 28, about 9.5 near 40, 8 at 50. The comparison in the text is made at 40 GPa, where the sample is no longer single-phase R-3c. Onsets (17.5 K at 28 GPa) are closer. μ* = 0.16 is chosen without justification; spin-orbit coupling is omitted.

**Literature.** Shan et al. obtain about 15 K at 34 GPa [C-001].

**Alternatives.** Agreement at one pressure with an adjustable μ* can occur by choice of setting.

**Standard practice.** Compare calculation and experiment at the same pressures and phases, with the μ* sensitivity (P-26).

**Strongest reading.** Phonon-mediated coupling in R-3c gives Tc of the right order, and close to experiment near 25 GPa.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1a, 4, s5c, 6
- **Would settle it:** Overlay calculated and measured Tc(P) over 16-35 GPa with a μ* range.
- **Summary:** Agreement holds near 25 GPa; at 20 GPa theory is about 5 K against 14 K, and at 40 GPa 22 K against about 10 K.

### E-07: Calculated dome

**Claim (verbatim).** "The increase in 𝜆 is accompanied by a decrease in 𝜔𝑙𝑜𝑔 , and the competition between these two quantities produces the calculated broad dome-like Tc evolution." (Results, p. 10-11; Fig. s5)

**Internal evidence.** Fig. s5c: 4.7 to 22.6 K from 20 to 50 GPa, then 20.7 K at 80 GPa. R-3c is calculated stable only to 43 GPa.

**Literature.** Not needed.

**Alternatives.** Dynamical instability above 43 GPa (E-03).

**Standard practice.** Compare only within stability.

**Strongest reading.** The calculation gives a rise that flattens above 40 GPa.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. s5c
- **Would settle it:** State that the calculation does not reproduce the measured maximum.
- **Summary:** A weak maximum appears only near 50-55 GPa, outside the R-3c range; inside it the calculated Tc just rises, unlike the measured dome.

### E-08: λ rises as the bond angle falls

**Check.** Fig. s5a,d show 0.61 and 1.22, 139° and 131°. Both are functions of pressure, so this is co-variation, not an isolated effect of angle.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. s5
- **Summary:** Fig. s5 plots these calculated values.

### E-09: Weaker coupling and lower Tc in mP16

**Claim (verbatim).** "This reconstructed higher-coordination phase has a reduced density of states at the Fermi level, weaker electron-phonon coupling, and a much lower calculated Tc" (Abstract; Fig. 4d-f)

**Internal evidence.** Compared at different pressures (50 and 40 GPa), but Fig. s5 shows the contrast persists at 50 GPa (R-3c 22.6 K). Tc(mP16) recomputes to 5.8 K with ωlog ≈ 390 K.

**Literature.** Not needed.

**Alternatives.** Instability of R-3c at 50 GPa would undermine the comparison there.

**Standard practice.** Same pressure for both phases.

**Strongest reading.** As claimed, within the calculation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d-f; Fig. s5
- **Summary:** N(EF) is about 1.5 against 1.9-2.0 states/eV/f.u., λ 0.65 against 1.22, and Tc 5.8 K recomputes.

### E-10: Explanation of the loss of bulk superconductivity

**Claim (verbatim).** "providing a microscopic explanation for the loss of bulk superconductivity in the higher-pressure phase." (Abstract; Introduction p. 3; Conclusions p. 22)

**Internal evidence.** Magnetization stops at 37 GPa, at the edge of the transition, with onset Tc still about 12.5 K. Zero resistance persists to 50 GPa (Fig. 6c). The experimental cell (B-13) is unphysical and mP16 is only fitted by lattice (B-14). Measured Tc at 50 GPa is about 8 K against 5.8 K calculated.

**Literature.** The preprint of Shan et al. attributes the high-pressure resistive drops to residual, over-compressed R-I phase [C-002].

**Alternatives.** Pressure gradients, residual R-3c, or disorder could give the broad transitions.

**Standard practice.** Measure the property being explained in the phase concerned (P-21).

**Strongest reading.** If the high-pressure phase is mP16, theory expects a much lower Tc than R-3c would have.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 6c, 7a, s1; Table S2
- **Would settle it:** Susceptibility above 40 GPa on a sample whose phase is determined.
- **Summary:** It is a conditional explanation: no bulk probe reaches the new phase, its structure is not identified, and resistive Tc stays near 8-10 K to 50 GPa.

### E-11: Experimental bond angles compared with theory

**Claim (verbatim).** "The experimental 𝛼𝑟𝑒𝑓 and 𝛼𝑎𝑐 values are also shown in (d) for comparison." (Fig. s5 caption)

**Internal evidence.** Fig. s5d at 25 GPa: αac ≈ 119°, αref ≈ 129°. With θac = 30.4°, 180° - 2θ = 119.2°, while cos α = 1/3 - (4/3)cos²θ gives 131.2°. αref ≈ 129° matches Table S1 (128.9°), consistent with θref having been back-calculated by the same wrong relation (B-05). The lower αac points near 20-32 GPa (116-125°) are all affected. Corrected values lie 4-5° below the calculated 135.5° at 25 GPa, not 16°.

**Literature.** Not needed: geometry.

**Alternatives.** None found: the relation follows from corner-sharing rigid octahedra rotated about [111].

**Standard practice.** Conversion formulas match the tilt system (P-25).

**Strongest reading.** Experiment and calculation agree better than the figure shows. No conclusion in the text rests on the plotted experimental angles (p. 10 uses the calculated ones), so a replot is enough.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. s5d; Table S1; Fig. 2d
- **Would settle it:** Replot with the rhombohedral relation.
- **Summary:** The plotted experimental Re-O-Re angles equal 180° - 2θ, which is wrong for this tilt system; at 25 GPa the true lattice-derived value is 131°, not 119°.

## Group E summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04, E-09
- Registry changes made in this phase: none
