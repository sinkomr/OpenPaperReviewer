# Group A: film, capping layer and Hall transport

### A-01: film thickness and growth

**Check.** Growth parameters are stated (p.4). The film fringes in Fig. 1(a), spaced about 0.6° near 2θ = 44°, give t = λ/(Δ2θ cos θ) = 1.54 Å / (0.0105 × 0.927) ≈ 158 Å, consistent with 15.4 nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(a)
- **Summary:** XRD fringes reproduce the stated thickness.

### A-02: capped channel is less resistive

**Check.** Fig. 2(a) shows it at every temperature. Eq. (1) reproduces the plotted 300 K values: 1/(e n μ) = 4.7 kΩ/sq (capped) and 12.8 kΩ/sq (non-ALD).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a)
- **Summary:** Shown directly and consistent with n and μ.

### A-03: capping raises density and mobility

**Claim (verbatim).** "Al2O3 dielectric capping layer enhances carrier density and mobility" (Abstract)

**Internal evidence.** At 300 K the same channel goes from n2D = 1.70 to 2.76 × 10^13 cm^-2 and from 28.66 to 47.80 cm²/Vs (p.5, Fig. 2b,c). The products reproduce the resistivities. At low temperature the non-ALD Hall density exceeds the capped one, but the paper flags those data as unreliable (A-08).

**Literature.** An Al2O3 passivation effect on SrSnO3 contacts is reported in the abstract of ref. 19 [C-010].

**Alternatives.** The 200 °C ALD step itself (anneal, removal of adsorbates, reduced surface depletion) is not separated from a property of the Al2O3 film. That bears on the cause (A-04), not on the before/after change.

**Standard practice.** One channel, before and after; no second device (P-13). Optional for a change this large.

**Strongest reading.** Capping this channel raised n2D by about 60% and μ by about 65% at 300 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-010
- **Summary:** Large before/after change on one channel, internally consistent.

### A-04: attribution to modulation doping and screening

**Claim (verbatim).** "consistent with dielectric-induced modulation doping and improved screening of charged impurities" (Abstract)

**Internal evidence.** The data show density and mobility rising together. No measurement isolates fixed charge in the oxide or the screening length.

**Literature.** The abstract of ref. 19 reports Ohmic behaviour after Al2O3 passivation [C-010].

**Alternatives.** Surface passivation or annealing during ALD would give the same before/after change. Nothing excludes it (P-5).

**Strongest reading.** As worded ("consistent with") the statement holds: added carriers with higher mobility are compatible with charge transfer and screening. It does not select that mechanism.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Summary:** The data are compatible with the stated mechanism, which the paper words as consistency only.

### A-05: low-temperature density drop read as freeze-out

**Claim (verbatim).** "which rapidly drops to 2.16 × 1013 cm-2 at 1.7 K, suggesting the freeze-out of thermally populated carriers at low temperatures" (p.5)

**Internal evidence.** Fig. 2(b): flat near 2.72 from 50 to 300 K, then 2.63 (20 K) to 2.16 (1.7 K). With n3D ≈ 1.8 × 10^19 cm^-3, far above the Mott density of about 1.4 × 10^18 cm^-3 [C-004], the carriers are degenerate, and a drop confined below 20 K is not thermal activation.

**Literature.** For La:SrSnO3 on GdScO3, ref. 13 finds that an apparent density drop with a resistance upturn is the electron-electron interaction (EEI) correction to the Hall coefficient, not freeze-out [C-001].

**Alternatives.** EEI predicts ΔRH/RH = 2 ΔR/R; weak localization changes R only. From 20 to 1.7 K, ΔRH/RH ≈ 2.63/2.16 − 1 = 0.22 and ΔR/R ≈ 7.7/6.15 − 1 = 0.25 (R from Eq. 1), a ratio of about 0.9, in the range expected for EEI plus WL.

**Strongest reading.** The Hall slope rises below 20 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(b); C-001; C-004
- **Would settle it:** ΔRH and ΔR against ln T.
- **Summary:** Degenerate carriers; the drop matches an interaction correction better than freeze-out.

### A-06: surface roughness from a small exponent

**Claim (verbatim).** "Such a small α indicates that carrier transport is dominated by temperature-insensitive scattering mechanisms, in this case likely surface roughness scattering" (p.5)

**Internal evidence.** α = 0.063 (Fig. 2c): mobility changes by about 25% over 1.7–300 K.

**Literature.** Ref. 18 concerns Si MOSFET inversion layers [C-013]. In degenerately doped SrSnO3, ionized-impurity scattering is part of the mobility model [C-004].

**Alternatives.** For degenerate carriers, ionized-impurity, alloy and neutral-defect scattering are also nearly temperature independent. None is excluded. A thickness series or density dependence would be needed.

**Strongest reading.** Temperature-insensitive elastic scattering dominates.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(c); C-004; C-013
- **Would settle it:** Mobility against thickness or gate-controlled density.
- **Summary:** Temperature insensitivity does not identify surface roughness.

### A-07: mixed mechanism in the uncapped channel

**Claim (verbatim).** "which can be attributed to a combination of surface roughness scattering (α ≈ 0) and ionized impurity scattering (α ≈ 1.5)" (p.5)

**Internal evidence.** α = 0.504 from a fit that includes low-temperature points the paper itself calls unreliable.

**Alternatives.** α ≈ 1.5 is the non-degenerate (Brooks-Herring) law. At these densities the carriers are degenerate and ionized-impurity scattering depends weakly on T, so an intermediate exponent is not a mixture of 0 and 1.5. Barriers, percolation or localization in a 13–60 kΩ/sq channel are not excluded.

**Strongest reading.** The uncapped mobility falls on cooling.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c); paper: p.5
- **Would settle it:** A transport model using degenerate-statistics rates on reliable data.
- **Summary:** The 1.5 exponent does not apply to degenerate carriers.

### A-08: caution about uncapped low-temperature data

**Check.** The stated reasons (channel resistance against input impedance, out-of-phase signal, Rxx mixing) are reasonable grounds for excluding the data from WL analysis.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.5
- **Summary:** A sensible, disclosed exclusion.

## Group A summary

- Verdicts: 5 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
