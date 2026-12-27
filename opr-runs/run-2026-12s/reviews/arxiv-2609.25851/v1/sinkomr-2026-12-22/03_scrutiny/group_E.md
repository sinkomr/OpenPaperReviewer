# Group E: Micromagnetics

### E-01: Simulated gate dependence

**Claim (verbatim).** "reproduce electric field-dependent modifications of Hp and Rxx (Hp ) for ∆Kint (E) of ±10% (Figure 4c), consistent with the DFT calculations in electric field polarity" (Sec. 2.4.1, p.10)

**Internal evidence.** Calculation: at ±7.5 V, the paper's ξ gives 100 fJ/Vm x 7.5e7 V/m = 7.5 µJ/m² = 0.6 % of 1.3 mJ/m² (plotted DFT slope: 0.1 %), so ±10 % is 17 to about 90 times larger. If ξ is several times larger, as D-02 allows, the gap narrows. Simulated peaks about 160, 175, 200 mT; experiment about 121, 128, 132 mT.

**Literature.** Not needed.

**Alternatives.** A smaller SrTiO3 field (series SiO2) widens the gap in terms of field.

**Standard practice.** Perturb by the independently estimated ΔKint (P-16).

**Strongest reading.** The claim asserts agreement in polarity only, and the text notes that simulated peak-height changes are more drastic than observed (Sec. 2.4.1, p.10). The ±10 % is an illustrative perturbation and needs saying so.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c, Eq. 4, Fig. 10b
- **Would settle it:** Simulations at ΔKint of 0.1-1 % with statistics over disorder realisations.
- **Summary:** The direction of the shift follows, but the ±10 % of Kint is not tied to the paper's own ξ or DFT slope.

### E-02: Model reproduces experiments

**Claim (verbatim).** "By developing a micromagnetic model that reasonably reproduced the VSM magnetometry, magnetotransport and MFM results" (Sec. 3, p.13)

**Internal evidence.** Read from Fig. 4b,c: measured coercive field about ±18 mT, simulated about ±90 mT (±20 mT); disorder peaks 175 mT against 128 mT. In-plane simulated loops (Fig. 13b) are much sharper with lower coercivity, which the paper notes. The variance is taken only over out-of-plane-favouring regions, a choice the text says is required to get Hc < Hp. The main text says the results follow the qualitative behaviour; the conclusion says the model reproduced the magnetometry.

**Literature.** Not needed.

**Alternatives.** Thermal activation and larger-scale defects, absent in energy minimisation, could explain the gap.

**Standard practice.** State which observables agree and by how much (P-16).

**Strongest reading.** The model gives hysteresis, a disorder peak above Hc and the gate polarity, qualitatively, as the results section says (Sec. 2.4.1, p.10). Sec. 3's 'reasonably reproduced the VSM magnetometry' goes beyond that.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b,c
- **Would settle it:** A parameter set matching Hc and Hp together, with sensitivity analysis.
- **Summary:** Agreement is qualitative only: the simulated out-of-plane coercive field is about five times the measured one, and no quantitative MFM comparison is shown.

### E-03: Pinning mechanism

**Check.** Read as a description of the model. Whether the real film reverses this way is not established (see C-02, E-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Fig. 4a
- **Summary:** As a statement about the simulated landscape this is what the maps show; transfer to the film is not tested.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
