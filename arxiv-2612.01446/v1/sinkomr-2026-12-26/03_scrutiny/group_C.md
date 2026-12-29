# Group C: temperature profiles and transport regime

### C-01: quasi-linear gradient at 8 V

**Check.** Fig. 4a shows WSe2 falling nearly linearly from about 390 to 185 K over 9 µm, with scatter of about ±8 K. The description holds as a reading of the data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The 8 V profile is close to linear.

### C-02: linear profile means α close to -1

**Check.** The paper's formula gives for α = -1 an exponential profile, T = Th (Tc/Th)^(x/L); between 395 and 185 K the midpoint is √(395·185) = 270 K against 290 K for α = 0. A linear profile corresponds to α = 0, as the main text's α = 0 curve also shows. (The p.31 text points to Fig. 4c, the 4 V panel, which is noise.)

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: S9 formula; Fig. 4a
- **Would settle it:** a fit of α to the 8 V profile with its interval.
- **Summary:** The formula gives a linear profile for α = 0, not -1.

### C-03: linear above 300 K, nonlinear below

**Claim (verbatim).** "while the temperature profiles are linear above 300 K, they become clearly nonlinear below this temperature" (Abstract)

**Internal evidence.** Fig. 4a (8 V) stays linear from 390 K down to about 185 K, so a large linear part lies below 300 K. Fig. 4g and Fig. 5b show curvature that depends on bias and bath together, with temperatures on both sides of 300 K. No temperature-controlled series isolates a crossover.

**Literature.** None needed.

**Alternatives.** Bias-dependent strain or thermometry offsets (C-05).

**Standard practice.** Profiles versus temperature at fixed power (P-9).

**Strongest reading.** The "linear above, nonlinear below 300 K" division is contradicted by Fig. 4a. At some intermediate biases (6-7.5 V) HS2 profiles have a non-uniform gradient; at 8 V they do not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a,g; Fig. 5b
- **Would settle it:** profiles at fixed ΔT for several bath temperatures on two devices.
- **Summary:** The 8 V profile is linear far below 300 K.

### C-04: flake colder than the contact

**Claim (verbatim).** "At V=6.5 V, the measured temperature along the suspended 2D is even colder than that of the contact." (p.6)

**Internal evidence.** In S15 the WSe2 reaches about -127 °C against cold Si of about -105 °C, a dip of about 20 K at error bars near ±8 K. S15 calls it about two standard deviations and possibly noise; the main text (p.6-7) nevertheless states the inversion without that caveat and draws the non-Fourier conclusion from it, so the caveat does not reduce this to a minor point. Offsets of up to 15 K were added to the 2D data in Figs. 4c-g (p.6), and zero-bias offsets reach tens of kelvin (A-03). A steady minimum below both ends with no heat sink there is not allowed for diffusive conduction.

**Literature.** None needed.

**Alternatives.** Position-dependent Raman offset, the first candidate, is visible at zero bias.

**Standard practice.** Offset-free, repeated profile (P-6, P-14).

**Strongest reading.** The converted WSe2 readings dip below the cold Si readings.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: S15; p.6
- **Would settle it:** repeated 6.5 V maps with the zero-bias map subtracted.
- **Summary:** The paper's own supplement places the dip near noise.

### C-05: deviation from Fourier transport

**Claim (verbatim).** "Our results show a striking deviation of thermal transport from the classical diffusion regime described by Fourier's law" (Abstract)

**Internal evidence.** The case is the step-shaped profiles of one device (HS2), plus HS3 transverse data. A non-uniform gradient at constant heat flow follows from Fourier's law if k·t·W varies with x (thickness steps, irregular width, a parallel Si or contact path, k(T)). The text concedes a local k(T, x) description. The authors' best reply is that the step is absent at 0 V and 8 V on the same flake, sits inside the suspended span, recurs at several biases and bath temperatures (Figs. 4, 5b) and roughly mirrors on reversal. That is right as far as it goes: neither a static offset nor fixed geometry alone produces it. An effect that changes with bias or temperature still could, such as strain or buckling of the WSe2 (not separated for HS2, A-04) or a changing contact or k(T, x). The inverted gradient (C-04) points to the thermometry. No size, width or time-dependent test is made.

**Literature.** Phonon hydrodynamic signatures are predicted as size-dependent (Poiseuille flow, Knudsen minimum) in graphite near 100 K [C-007]; a step in a longitudinal profile is not the predicted signature.

**Alternatives.** Strain-induced WSe2 shifts that change with bias; bias-dependent buckling or contact; optical-acoustic non-equilibrium; offsets. None is excluded by measurement. Reversal (C-09) does not separate them.

**Standard practice.** An independent thermometer, zero-bias subtraction and scaling tests (P-5, P-7, P-14, P-16).

**Strongest reading.** WSe2-derived profiles of HS2 are non-linear at some biases, for reasons not identified.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 5a; S6-16; S15
- **Would settle it:** the same profiles with hBN and WSe2 read together and zero-bias and strain corrections, on a second flake of uniform width.
- **Summary:** The step is real in the readings, but bias-dependent thermometry and diffusive explanations are not excluded.

### C-06: ΔT2D of 140 K and 120 K

**Check.** Fig. 4e shows Si ends of about 265 and 175 K, a difference near 90 K (±10 K); the flake's extreme span is about 120 K. Fig. 4f gives about 120 K. About 140 K is reached only by including the single highest WSe2 point and the dip below the cold contact.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e,f
- **Would settle it:** a table of Thot, Tcold and ΔT2D per bias.
- **Summary:** The 6.5 V value exceeds what Fig. 4e shows.

### C-07: disappears below 4 V

**Check.** At 0 and 4 V, WSe2 scatter and offsets (about ±25 K) are comparable to any expected ΔT, so absence of a step cannot be told from noise.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b,c
- **Would settle it:** longer integration at 4-5 V.
- **Summary:** The low-bias data cannot resolve a step.

### C-08: zero-bias profile is constant

**Claim (verbatim).** "At V= 0 V, Figure 4b, the temperature is constant, and used as a reference. This confirms that the temperature variation was due to heating." (p.7)

**Internal evidence.** Fig. 4b rises from about 115-130 K on the supported left part to about 160-180 K on the suspended part and falls again at the right (±10 K), though nothing is heated. S6-16a shows the same pattern.

**Literature.** None needed.

**Alternatives.** Strain or substrate shift of the WSe2 peak.

**Standard practice.** A flat null within noise, or subtraction of it (P-4).

**Strongest reading.** Within the suspended span the 0 V readings show no steady slope beyond their scatter; the step is against the supported ends, which anchor the temperature drop. Heating changes the profile by more than this structure at high bias.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b; S6-16a
- **Would settle it:** a zero-bias map with residuals against the bath, and subtraction of it from powered maps.
- **Summary:** The null map has a supported-suspended step of tens of kelvin.

### C-09: symmetry on reversing heat flow

**Claim (verbatim).** "In both the linear and non-linear regimes, the temperature profile was symmetric with respect to the center of the suspended two-dimensional material. This measurement supports the idea that the nonlinearity is due to unusual thermal transport in the 2D flake and not to a localized defect." (p.7)

**Internal evidence.** Fig. 5a shows reversed profiles that roughly mirror the forward ones, with the steep part near the cold end each time. Hot-side Si values are estimated (grey bars) and the mirroring is by eye.

**Literature.** None needed.

**Alternatives.** This argues against a defect at one fixed position, but an effect tied to the hot or cold side (strain from cantilever expansion, a temperature-dependent offset) mirrors too.

**Standard practice.** A quantitative overlay and an alternative that predicts no mirroring (P-5).

**Strongest reading.** A single fixed local defect is unlikely to be the cause.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a
- **Would settle it:** overlay of x against L - x with zero-bias subtraction.
- **Summary:** It disfavours a fixed defect, not artifacts that follow the heat direction.

### C-10: same ΔT, different bath temperatures

**Claim (verbatim).** "Figure 5b shows three measurements at different Tbath values, with the same 𝛥𝑇2𝐷 = 125K. As 𝑇𝑏𝑎𝑡ℎ increases, the non-linearity decreases, indicating that it is not uniquely related to the variation of 𝛥𝑇2𝐷." (p.7)

**Internal evidence.** The Si end readings in Fig. 5b are about 265/170, 345/210 and 392/235 K: differences near 95, 135 and 157 K (±10 K). Read from the WSe2 itself, the drops are about 125, 125 and 150-170 K. So the first two can be read as matching, but not the third, hottest run, on which the trend rests. Bath temperatures differ by only 29 K while the hot end differs by about 130 K.

**Literature.** None needed.

**Alternatives.** The trend may follow power or ΔT.

**Standard practice.** Hold one variable fixed (P-9).

**Strongest reading.** The nonlinearity is weaker in the panel with the highest temperatures and largest difference; two runs may share ΔT2D.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5b
- **Would settle it:** the three runs with measured equal ΔT.
- **Summary:** The third run's temperature difference is clearly larger than 125 K.

### C-11: transverse profile confirms non-Fourier transport

**Claim (verbatim).** "This measurement further confirms a deviation from the classical heat transport regime in the suspended hBN samples." (p.7)

**Internal evidence.** Fig. 5c / S5-15d: one of five cuts is roughly parabolic (320-440 K), one is flat near 425 K, others jump by 60 K between adjacent points. The temperatures come from the two-peak decomposition without stated uncertainty, on a sample identified as h11BN. Transverse gradients also arise diffusively from a geometry where the flake edge or width changes.

**Literature.** [C-006] for the stress-temperature coupling.

**Alternatives.** Noise, strain residue, two-dimensional diffusive flow.

**Standard practice.** Uncertainties and a diffusive simulation of the same geometry (P-12, P-16).

**Strongest reading.** Some cuts show transverse temperature variation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c, S5-15
- **Would settle it:** repeated cuts with errors compared with a diffusive COMSOL prediction.
- **Summary:** Noisy data with no diffusive comparison.

### C-12: fits the hydrodynamic framework

**Claim (verbatim).** "This empirical approach fits well with the hydrodynamic regime framework, even if the experimental observations remain to be defined quantitatively." (p.8)

**Internal evidence.** Asserted. The same sentence says the observations "remain to be defined quantitatively", the next paragraph calls evaluation difficult (p.8), and the conclusion presents the hydrodynamic regime only as a new avenue to investigate, so no conclusion rests on it.

**Literature.** Hydrodynamic transport is diagnosed by size or width scaling and wave-like response [C-007]; none is measured. The bulk monoisotopic data of [C-001] follow ordinary three-phonon calculations above 150 K.

**Alternatives.** As in C-05.

**Standard practice.** A quantitative prediction compared with data (P-16).

**Strongest reading.** Hydrodynamic effects are a hypothesis to test.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.7; C-001; C-007
- **Would settle it:** width dependence of the flux or time-resolved second-sound measurement on the same material.
- **Summary:** No hydrodynamic signature is tested.

### C-13: optical heating at a contact

**Check.** The set-up and methods describe electrical Joule heating of one Si microheater, and S4 argues laser heating is avoided. The S15 sentence contradicts this.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: S15 p.41; Methods p.8
- **Would settle it:** correct the sentence, or state any optical drive.
- **Summary:** The drive is electrical everywhere else.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 5 Unsupported, 5 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
