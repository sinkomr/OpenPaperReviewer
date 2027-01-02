# Phase 3: Group E: Incoherent signal and defects in MoS2

### E-01: Incoherent signal in both MoS2 devices

**Claim (verbatim).** "In both devices we observe the same behavior of incoherent contributions that dominate at small detunings and whose amplitudes follow a 1/δ1s2 dependence (see the SM)." (p. 4-5)

**Internal evidence and literature.** Fig. S11(c),(d) shows the heating rate only; the step amplitudes A_inc are not plotted against detuning. In D1 the rate follows 1/delta^2 from 12 to about 30 meV and falls to between about a tenth and a third of the line at 53 meV. D2 follows the line more closely.

**Alternatives.** Not applicable.

**Standard practice.** Checklist items P-9, P-12; answers are in 05_methods.md.

**Strongest reading.** Both devices show incoherent signals whose heating rate scales roughly as 1/delta^2 at small detuning.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S11(c),(d)
- **Would settle it:** Plot A_inc and the heating rate against detuning for both devices with a fitted exponent.
- **Summary:** Both devices show it, but 1/δ² holds only up to about 30 meV and step amplitudes are not shown.

### E-02: Background-subtracted coherent shift

**Claim (verbatim).** "To isolate the coherent Stark shift, we therefore account for an incoherent background, as shown in Figure 4(b) (see the SM for details)." (p. 4)

**Internal evidence and literature.** For 1s the joint fit follows energy and width closely (Fig. S8(c),(e)). For 2s (Fig. 4(b), S8(d)) the data stay about 0.3 meV above the model at 1-2 ps, against a fitted coherent amplitude of about 0.83 meV. The amplitude may then depend on the background form, which is not varied. This bears on the MoS2 2s/1s ratio (1.39) and its error.

**Alternatives.** Finite relaxation of the incoherent population would produce the excess at 1-2 ps.

**Standard practice.** Checklist items P-7, P-12; answers are in 05_methods.md.

**Strongest reading.** The background treatment works for 1s; for 2s the coherent amplitude carries an unquantified model uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b); Fig. S8(d)
- **Would settle it:** Refit with a finite rise or decay time for the incoherent term and report the change in the coherent amplitude.
- **Summary:** The 2s example fit misses the data by about 0.3 meV at 1-2 ps.

### E-03: Chalcogen defects facilitate absorption

**Claim (verbatim).** "We suggest that this residual absorption is facilitated by naturally occurring chalcogen defects in the MoS2 monolayer." (p. 5)

**Internal evidence and literature.** Broad sub-gap PL (Fig. 4(c)) and its excitation by the red-detuned pump show that long-lived states are populated. Nothing identifies them as chalcogen vacancies in these devices, and no sample with a different defect density is compared (the two devices behave alike).

**Alternatives.** Absorption in the wing of the broadened exciton followed by trapping; interface or h-BN states.

**Standard practice.** Checklist items P-6; answers are in 05_methods.md.

**Strongest reading.** Some absorbed pump energy reaches sub-gap states.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c); Fig. S12
- **Would settle it:** Compare devices or regions with controlled, different sulfur-vacancy density.
- **Summary:** Sub-gap PL shows emitting states; their identity and role are not isolated.

### E-04: MoS2 has the lowest vacancy formation energy

**Check.** [57] computes 1.267 eV for MoS2 and reports the highest defect density of states among the four [C-012]. [55] treats MoS2 only [C-011].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Ref. [57] compares all four and finds MoS2 lowest, with the highest defect density.

### E-05: Sub-gap emission in MoS2

**Check.** Fig. 4(c) shows broad emission down to 1.5 eV at about 1e-2 of the exciton peak. The assignment is hedged.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 4(c) shows the broad emission; origin is stated as likely.

### E-06: PLE shares the detuning law

**Claim (verbatim).** "Furthermore, PL excitation (PLE) spectroscopy reveals that the PL excitation efficiency exhibits the same 1/δ1s2 dependence as the magnitude of the incoherent contributions (see the SM)." (p. 5)

**Internal evidence and literature.** Fig. S12(c): the efficiency is about 1.0, 1.15, 0.73, 0.22 at 14, 20, 30, 50 meV, following 1/delta^2 from 20 meV up and lying 2.5 times below it at 14 meV. Fig. S11(c), same device: the heating rate follows 1/delta^2 from 12 to 30 meV (about 1.4 at 20 meV) and is about 0.04 near 53 meV. From 20 to 50 meV the efficiency falls about 5-fold and the heating rate more than 15-fold. Each follows 1/delta^2 over a range, but not the same range. Reading errors are about 20 %.

**Alternatives.** Saturation-fit systematics in PLE; loss of sensitivity of the heating term at large detuning, where it is small and is dropped above 50 meV.

**Standard practice.** Checklist items P-10, P-12; answers are in 05_methods.md.

**Strongest reading.** Both fall steeply with detuning, roughly as 1/delta^2 in parts of the range.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S11(c); Fig. S12(c)
- **Would settle it:** Overlay PLE efficiency and incoherent amplitudes on one axis with fitted exponents.
- **Summary:** Over 20-53 meV the two curves fall at very different rates.

### E-07: Direct defect absorption negligible

**Claim (verbatim).** "Since direct absorption by defects is vanishingly small [58]" (p. 5)

**Internal evidence and literature.** [58] measures a broad sub-gap absorption of sulfur-vacancy defects in ion-irradiated MoS2 with a cavity, at the 0.1 % level, for densities of 1e11 to 2e12 cm^-2 [C-013]. That is small, not vanishing, and comparable extinction could matter for a signal seen at high pulse intensity.

**Alternatives.** Not applicable.

**Strongest reading.** Direct defect absorption is weak, of order 0.1 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-013
- **Would settle it:** Estimate the absorbed density from the measured defect extinction and compare with that needed for the heating.
- **Summary:** The source measures weak but finite sub-gap defect absorption.

### E-08: Heating rate independent of polarization and state

**Claim (verbatim).** "Looking at the detuning dependence of the normalized heating rate shown in Figures S11(c) and S11(d) we can also confirm, that the heating rate is, apart from small fluctuations, the same for both polarizations and both exciton states." (SM VIII A)

**Internal evidence and literature.** The four data sets overlap in both panels within about 30 %, apart from single points near 40-53 meV.

**Standard practice.** Checklist items P-12; answers are in 05_methods.md.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The four symbol sets overlap within the plotted scatter.

### E-09: Transfer through virtual excitons

**Claim (verbatim).** "we suspect that the red-detuned pump first creates a virtual 1s exciton population, whose density scales as 1/δ1s2 , from which population is subsequently transferred into real defect states." (p. 5)

**Internal evidence and literature.** The only discriminating evidence offered is the 1/delta^2 dependence. Real absorption in the wing of a Lorentzian line of width gamma much smaller than delta also scales as gamma/delta^2, so the exponent does not separate the two pictures. The statement is offered as a suspicion.

**Alternatives.** Lorentzian or phonon-assisted absorption tail followed by trapping.

**Standard practice.** Checklist items P-6; answers are in 05_methods.md.

**Strongest reading.** The incoherent signal tracks the proximity to the exciton resonance.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; SM VIII
- **Would settle it:** Time-resolve the build-up, or vary linewidth and defect density independently at fixed detuning.
- **Summary:** A 1/δ² law also arises from ordinary absorption in the exciton line wing.

## Group E summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
