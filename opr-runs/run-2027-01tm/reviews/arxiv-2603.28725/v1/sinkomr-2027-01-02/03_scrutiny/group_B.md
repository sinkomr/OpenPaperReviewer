# Group B: the gap at 490 meV

The reviewer recovered the plotted data points of Figs. 2g,h and 3g from the PDF's vector paths and refitted them (free widths and positions, optional Fermi edge). χ² values use a noise model set by the reviewer (3.5% of peak, scaled as √intensity), so only differences are meaningful.

### B-01: suppression of intensity at the crossings

**Check.** Fig. 2c shows reduced intensity near E − E_F ≈ −0.65 eV on the branches, absent before pumping (Fig. 2a) and absent for s polarization (ED Fig. 5d). The EDC refit under B-02 supports a splitting there. Momentum-averaging or heating would broaden but not produce a polarization-dependent notch.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A pump- and polarization-dependent notch is visible where the EDC fits find a splitting.

### B-02: multiple-peak EDCs

**Check.** Refit of Fig. 2h: two Lorentzians give χ² = 156 (k5) and 175 (k7) against 65 and 91 for four (73 points, Fermi edge included); two Voigt peaks give 134 and 141. The equilibrium EDCs (Fig. 2g) are adequately described by two peaks (40, 45). The pumped spectra need more than two components.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** An independent refit needs more than two peaks with the pump on, not off.

### B-03: four peaks, gap in VB and CB

**Claim (verbatim).** "clearly split into four peaks upon pumping (Fig. 2h), signaling a gap opening at the resonance points both for the VB and CB" (p.7)

**Internal evidence.** The refit with four free peaks gives splittings of 0.25–0.27 eV (VB) and 0.22–0.48 eV (CB, the high value being an unconstrained run with a Fermi edge at k5; 0.22–0.26 eV in the other three). In the plotted fits all outer peaks of Figs. 2h and 3g have the same width (FWHM 0.441 eV) and the upper pair sits one ħω above the lower pair; the methods do not say that any parameter is fixed or tied.

**Literature.** Zhou et al. show the same kind of splitting analysis for black phosphorus [C-010].

**Alternatives.** Replicas of the Dirac-point region shifted by ħω fall near −0.9 and +0.1 eV, not at the four peak positions. At exact resonance the shifted replica of one branch coincides in energy with the other, so it cannot create a new peak.

**Standard practice.** State constraints and show a free fit (P-9, P-11).

**Strongest reading.** The claim holds; the CB splitting is less sharply fixed than the VB one.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Splitting survives a free refit, although the paper's fit constraints are not stated.

### B-04: gap value

**Claim (verbatim).** "the light-induced hybridization gap is extracted to be ∆ = 241 ± 18 meV" (p.7)

**Internal evidence.** The plotted components of Fig. 2h are separated by 245–246 meV. The free refit gives 248–271 meV (VB, with and without Fermi edge). ED Fig. 4 shows about 264 meV at 490 meV drive and 4.1 mJ/cm². The quoted error combines fit error and window choice only.

**Literature.** None needed.

**Alternatives.** Fixing or freeing widths and the treatment of the Fermi cutoff move the value by a few tens of meV.

**Standard practice.** A systematic term for the fit model (P-3, P-11).

**Strongest reading.** Δ ≈ 0.22–0.27 eV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2h, ED Figs. 4e, 7; reviewer's refit of Fig. 2h
- **Would settle it:** The fit model with its constraints, and Δ under alternative constraints.
- **Summary:** Value reproduced roughly; the ±18 meV omits the fit-model systematic.

### B-05: resolved unambiguously

**Claim (verbatim).** "much larger than our experimental energy resolution45 , allowing the light-induced hybridization gap to be resolved unambiguously" (p.7)

**Internal evidence.** The resolution of 71 meV (ED Table 1) is well below Δ. The fitted lines are much broader (FWHM about 0.44 eV, and 0.46 eV in ED Fig. 1d) than Δ, so the split peaks overlap heavily and Δ is obtained through a fit model, not read off the data.

**Literature.** Zhong et al. report 71 ± 2 meV for the probe source [C-013].

**Alternatives.** See B-04.

**Standard practice.** Compare Δ with the total linewidth, not only the instrument (P-11).

**Strongest reading.** Instrumental resolution does not prevent detecting the splitting by fitting.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2h, ED Fig. 1d; C-013
- **Would settle it:** Δ with free lineshape parameters and their covariance.
- **Summary:** The intrinsic linewidth exceeds the gap; "unambiguously" rests on the fit model.

### B-06: fit residuals

**Check.** ED Fig. 6 shows small residuals for the four-peak fit. This shows the model can describe the data, not that it is unique.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Residuals are small, as stated.

### B-07: integration window

**Check.** ED Fig. 7 gives 237, 241, 245 meV for windows 0.0018–0.0180 Å⁻¹.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Variation of ±4 meV is within the stated bound.

### B-08: a light-induced gap is observed

**Claim (verbatim).** "Here, we report direct observation of Floquet-induced hybridization gap in monolayer graphene under resonant driving by a strong light field." (abstract)

**Internal evidence.** Pump-only splitting at the resonance momenta (B-02, C-01), a size that follows the fluence (C-05), a second drive energy (C-06) and dependence on polarization (D-05) agree. The evidence is from one technique, one sample and EDC fits; no number of repeat runs is given.

**Literature.** Floquet theory predicts such gaps [C-011, C-012]; analogous gaps were reported for a topological insulator [C-014] and black phosphorus [C-010].

**Alternatives.** Heating and space charge broaden or shift rather than split at selected momenta; Volkov dressing acts on final states and cannot hybridize initial bands.

**Standard practice.** A repeat on a second sample and the raw difference spectra at k5, k7 (P-20, P-10) would strengthen it; neither is required for the claim to stand.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Several independent dependences point to a Floquet hybridization gap.

## Group B summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-08
- Registry changes made in this phase: none
