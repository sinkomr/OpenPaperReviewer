# Phase 3: Group E

### E-01: Model framework

**Claim (verbatim).** "These results support the robustness of our theoretical framework and its predictive power" (Sec. 2.1, p. 7)

**Internal evidence.** Eq. 2 and Eq. 4: (P/ε)·d is a voltage, set equal to an energy in Eq. 4. Eq. 1 adds μ cos(ωt+φ)E to energies without defining μ. Eq. 5 multiplies Ic sin φ by a Boltzmann factor, which is not a Josephson tunnelling relation and diverges or vanishes as T → 0. No fit curve is shown.

**Literature.** None opened.

**Alternatives.** Not applicable.

**Standard practice.** A model compared with data with parameters and residuals (P-2).

**Strongest reading.** A qualitative idea that polarization changes a barrier.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. 1-5
- **Would settle it:** Fit curves of Ic(ω) with the equations actually used.
- **Summary:** The equations are not used to predict any measurement and are dimensionally or physically inconsistent.

### E-02: Fitted parameters

**Claim (verbatim).** "The extracted parameters are summarized in Supplementary Table S1 and align with established dielectric and polarization values of BNT" (Sec. 2.1, p. 7, Table S1)

**Internal evidence.** The table gives ranges, not fitted values, and no fit is shown.

**Literature.** The table points to BNT literature listed in the SI; not opened.

**Alternatives.** Different definitions of P; not stated.

**Standard practice.** Fitted values with uncertainties and fit plot (P-3, P-7).

**Strongest reading.** No agreement is shown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-01
- **Basis:** paper: Table S1, Figs. 2a, 3b, 4f
- **Would settle it:** Per-temperature fitted values and the fit.
- **Summary:** Table S1 (P 1-9 µC/cm², εr 200-1000, resonance 0.35-0.45 THz) disagrees with the paper's own measurements (P up to 46, ε ≈2000, peak at 1.5 THz).

### E-03: Model sensitivity

**Claim (verbatim).** "Higher P and εr values enhance the effective coupling, leading to increased Ic" (SI p. 49)

**Internal evidence.** At P = 9 µC/cm², Ic falls from 450 µA (εr = 200) to 90 µA (εr = 1000). The points follow Ic = 10⁴ P/εr µA exactly (P in µC/cm²), a simple ratio, although the main text calls the dependence strongly non-linear.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Caption matching figure (P-9).

**Strongest reading.** In the plotted model Ic is proportional to P/εr.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-01
- **Basis:** paper: SI p. 49
- **Would settle it:** State the model equation that generated the plot.
- **Summary:** The plotted model has Ic falling with εr, opposite to the caption.

### E-04: Barrier heights

**Claim (verbatim).** "the barrier height decreases markedly with increasing voltage, dropping from 0.11 to 0.037 eV" (Sec. 2.8, p. 23, Fig. 4d,e)

**Internal evidence.** e × 5 mV / (k × 90 K) = 0.64, a pure number. At 3-5 mV text values 0.11→0.037 eV agree with the plotted points, but the 80 and 90 K values quoted (0.52, 0.58 at 3 mV) read ≈0.56, 0.61.

**Literature.** The tunnelling references [59]-[61] were not opened.

**Alternatives.** Not applicable.

**Standard practice.** Barrier from a Simmons or Brinkman fit of J(V) with area and thickness (P-8).

**Strongest reading.** Some voltage-dependent quantity is plotted.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 11, Fig. 4d,e
- **Would settle it:** The raw J(V) and the extraction formula.
- **Summary:** Eq. 11 (eV/kTc) is dimensionless and cannot give barrier heights of 0.04-0.8 eV from voltages of 1-5 mV.

## Group E summary

- Verdicts: 0 Supported, 0 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
