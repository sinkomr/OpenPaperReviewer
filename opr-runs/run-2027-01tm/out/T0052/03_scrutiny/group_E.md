# Phase 3: Group E, Raman-related peaks

### E-01: Fitted exponents are 2.8 and 2.5, over a window of about 120-500 kV/cm.

**Claim (verbatim).** "Both peaks scale approximately as E3THz" (p. 3, Fig. 3b)

**Internal evidence.** The figure gives 2.8 and 2.5 without uncertainties; points above about 500 kV/cm fall below the lines and points below about 120 kV/cm are noisy.

**Literature.** Not applicable.

**Alternatives.** Saturation and noise floor set the window; its choice is not justified (P-22).

**Standard practice.** Exponents with uncertainties and their dependence on window.

**Strongest reading.** Both peaks grow as roughly E^2.5 to E^2.8 in the fitted window.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** Fit exponents with uncertainties for several windows.
- **Summary:** Fitted exponents are 2.8 and 2.5, over a window of about 120-500 kV/cm.

### E-02: Dividing by the measured Q^2 factor leaves E^0.7 and E^0.4, not E^1.

**Claim (verbatim).** "leaving a linear field dependence for the 1.2 THz Raman mode itself" (p. 3-4)

**Internal evidence.** The Raman and interference peaks both scale as Q_R Q_IR^2, and Q_IR^2 ~ E^2.1 from Fig. 3a. The remaining Q_R exponent is 2.8 - 2.1 = 0.7 and 2.5 - 2.1 = 0.4. The two should be the same in the model, and neither is 1.

**Literature.** Vaswani et al. attribute THz excitation of the 1.2 THz A1g mode in ZrTe5 to nonlinear (ionic Raman) coupling through IR modes [C-002], a second-order drive.

**Alternatives.** A second-order drive with saturation, noise-floor or window effects in the fit, or a Fresnel model that omits other terms.

**Standard practice.** A Raman drive is normally identified from the exponent of the mode amplitude itself, for instance in a pump-probe channel linear in Q_R (P-27).

**Strongest reading.** The mixing peaks grow more slowly than E^4 in the window used; the Raman amplitude inferred from them grows sub-quadratically (about E^0.4 to E^0.7). The authors can answer that the paper calls the exponents 'approximately' 3 and that no fit uncertainty is given, so 0.7 may be compatible with 1; 0.4 is harder to reconcile.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; paper: Fig. 3b
- **Would settle it:** Measure the 1.2 THz amplitude directly (linear reflectivity or birefringence) against field, and its phase under THz polarity reversal.
- **Summary:** Dividing by the measured Q^2 factor leaves E^0.7 and E^0.4, not E^1.

### E-03: No field scale is given for either excluded mechanism, and the sources checked do not supply one.

**Claim (verbatim).** "other nonlinear mechanisms, including nonlinear phononics [44] and THz-field-induced tunneling [45], typically require substantially stronger fields" (p. 4)

**Internal evidence.** No estimate is given. The Raman-related peaks are visible from about 80 kV/cm.

**Literature.** Vaswani et al. report THz excitation of the 1.2 THz A1g coherence in a ZrTe5 crystal at fields up to 736 kV/cm and state that IR modes 'can contribute' to it through ionic Raman coupling [C-002]; this is a proposed route, not a demonstrated one. Their threshold near 75 kV/cm is for the long-lived transmission change, not stated for the mode drive. The tunneling paper cited reports a threshold near 200 kV/cm in bismuth, inside the present 80-1000 kV/cm range, with a quasi-linear dependence above it [C-012].

**Alternatives.** The authors can answer that 'typically' is a general statement, that crystals and materials differ, and that their Raman-related peaks appear below 200 kV/cm with no threshold. That answers a transfer of the bismuth number, but leaves the exclusion without a field scale for ZrTe5.

**Standard practice.** Mechanisms are excluded by their field or phase signature, not by a general threshold (P-27).

**Strongest reading.** The paper does not show that these mechanisms are too weak at its fields; which drive acts on the 1.2 THz mode is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4, no estimate; C-002; C-012
- **Would settle it:** Field exponent and driving phase of the 1.2 THz mode compared with Q_IR^2(t).
- **Summary:** No field scale is given for excluding nonlinear phononics or tunneling in ZrTe5; sources checked do not supply one.

### E-04: A mode charge does not follow: the linear law is not shown and other drives are not excluded.

**Claim (verbatim).** "implies that the nominally Raman-active mode carries a finite effective mode charge, allowing it to couple directly to the THz electric field" (p. 4)

**Internal evidence.** It rests on E-02 and E-03. Fig. 1d shows no conductivity feature at 1.2 THz that would show a mode charge.

**Literature.** Anharmonic (ionic Raman) drive of this mode is proposed [C-002]. In bismuth a Raman mode driven by tunneling-created carriers is quasi-linear in field above threshold [C-012], so a linear law alone would not identify a mode charge. Vaswani et al. also report THz emission near 1.2 THz from their driven crystal and assign it to this mode [C-002]; an ideal centrosymmetric lattice would not radiate from such a mode, which leaves some room for the authors' view but does not show a linear drive.

**Alternatives.** Ionic Raman, sum-frequency, carrier-mediated or heating-induced displacive drive. The authors can answer that the first two predict a quadratic law and the residual exponent (0.4-0.7) is far from 2; this holds only without saturation, which the points above about 500 kV/cm suggest is present.

**Standard practice.** A mode charge would be shown by infrared activity at 1.2 THz or a drive following E_THz(t).

**Strongest reading.** The 1.2 THz mode is set in motion by the pump.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; paper: Fig. 1d; C-002; C-012
- **Would settle it:** Infrared spectroscopy along a with enough sensitivity to bound the 1.2 THz oscillator strength.
- **Summary:** A mode charge does not follow: the linear law is not shown and other drives are not excluded.

### E-05: Photon energy alone does not exclude heating of free carriers by an intense THz field.

**Claim (verbatim).** "Displacive excitation of coherent phonons (DECP) [41] is also unlikely given the low photon energy of the THz pulse" (p. 3-4)

**Internal evidence.** Only the photon energy is cited.

**Literature.** Not checked beyond [C-012], where field-driven carrier creation gives a displacive drive at THz photon energy.

**Alternatives.** ZrTe5 has free carriers that absorb THz radiation; the resulting electronic heating can act displacively.

**Standard practice.** A driving-phase analysis separates displacive from impulsive drive.

**Strongest reading.** Interband photo-excitation as at optical frequencies is not expected.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3-4
- **Would settle it:** Initial phase of the 1.2 THz oscillation.
- **Summary:** Photon energy alone does not exclude heating of free carriers by an intense THz field.

## Group E summary

- Verdicts: 0 Supported, 1 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
