# Phase 3: Group C, Temperature-dependent transport

### C-01: 30-nm film superconducts

**Check.** Fig. 6 shows the drop to zero from about 1.10.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Summary:** R/R300 drops to zero in Fig. 6.

### C-02: Tc of the thick film

**Check.** Read from Fig. 6 at 600 dpi: the drop is at 2.6 ± 0.5 K. No low-temperature inset or Tc criterion is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Summary:** Consistent with Fig. 6 at its resolution.

### C-03: Resistance rises on cooling

**Check.** Fig. 6 and Fig. 7 agree: Gs = 150.6 µS at 2 K gives R/R300 = 1.85 with Rs(300 K) = 3589 Ω/sq.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Summary:** R/R300 reaches about 1.85 at 2 K.

### C-04: Superconductor–insulator transition not shown

**Claim (verbatim).** "clearly indicates a superconductor-insulator transition." (Abstract)

**Internal evidence.** Only 30 nm and 1.54 nm were cooled. The 1.54-nm film has no transition down to about 2 K. Its conductance falls only logarithmically, from about 172 µS at 20 K to 151 µS at 2 K; extrapolating the paper's own fit, Gs reaches zero only near 10⁻⁷ K. The Discussion and Conclusions call it better described as a disordered diffusive conductor than an activated or hopping insulator, and do not mention a superconductor–insulator transition.

**Literature.** The Tc(d) laws the paper cites give a finite Tc below the measured range at 1.54 nm: Erbe et al., Tc = 6.71 K × (1 − 1.38/1.54) = 0.70 K (Si substrate) [C-001]; Banerjee et al., 7.5 K × (1 − 1.46/1.54) = 0.39 K [C-002]. Those films are Mo-rich, so the numbers do not transfer, but they show that "no transition above 2 K" is expected of a superconductor here.

**Reply for the authors.** At 2 K the 1.54-nm film has Rs = 6.6 kΩ/sq, just above h/4e² = 6.45 kΩ/sq, a value often associated with thickness-tuned superconductor–insulator transitions, and dR/dT < 0 where the 30-nm film superconducts (field knowledge, not checked against a source). The paper does not make this argument. The threshold is not a test by itself, no film near a boundary was cooled, and the upturn is weak and logarithmic. In two dimensions such an upturn may end in strong localization at lower T, but it may also be cut off by superconductivity; data above 2 K cannot tell, and the 10⁻⁷ K extrapolation shows only how weak the measured trend is, not what the ground state is.

**Alternatives.** Superconducting below 2 K; a metal with weak localization and interaction corrections (the paper's own reading); a granular film.

**Standard practice.** Several thicknesses or a field sweep across the transition, data well below 1 K (P-15).

**Strongest reading.** Superconductivity is seen at 30 nm and not above 2 K at 1.54 nm. That is not an SIT, narrow or broad: no insulating state is shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 6; paper: Sec. 4; paper: Conclusions; C-001; C-002
- **Would settle it:** R(T) of the 1.54-nm film (and films around it) to below 0.3 K, with magnetic field.
- **Summary:** No data below 2 K, a weak logarithmic upturn, and the paper itself calls the film a diffusive conductor.

### C-05: No transition above 2 K

**Check.** Holds down to about 2 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Summary:** Curve rises monotonically to the lowest temperature.

### C-06: Sweep agreement shown for one film

**Claim (verbatim).** "The close agreement between cooling and warming measurements demonstrates that these temperature dependences are reproducible and that no pronounced thermal hysteresis is present." (Sec. 4, p.13)

**Internal evidence.** Fig. 7 has cooling and warming data and fits for 1.54 nm. Fig. 6 shows one curve per film with no sweep direction.

**Literature.** None.

**Alternatives.** Cooling–warming agreement shows thermometry and sample stability, not reproducibility between samples.

**Standard practice.** Show both sweeps for each curve.

**Strongest reading.** The 1.54-nm film at 2–20 K shows no hysteresis.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Would settle it:** Both sweeps for both films over the full range.
- **Summary:** Shown only for the 1.54-nm film at 2–20 K; not for the 30-nm film.

### C-07: Approximately logarithmic conductance

**Claim (verbatim).** "In the 2-20 K range, the sheet conductance of the 1.54-nm film exhibits a reproducible logarithmic temperature dependence" (Abstract; Sec. 4; Conclusions)

**Internal evidence.** Digitized from Fig. 7 (600 dpi): B = 9.2 µS, R² = 0.9992, close to the printed values. The residuals are not random: in the reviewer's refit about +0.4 µS at 2 K, −0.2 µS in mid-range and +0.5 µS near 20 K (about +0.6 µS at 2 K against the printed line). A power law Gs ∝ T^0.057 fits better (rms 0.08 against 0.18 µS), but over one decade with a 14% change the two are nearly indistinguishable.

**Literature.** Logarithmic corrections are standard in 2D [C-008, C-010].

**Alternatives.** As above; "approximately logarithmic" (the Conclusions' wording) is the exact description.

**Standard practice.** Residuals shown (P-16).

**Strongest reading.** Approximately logarithmic, same on cooling and warming.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Summary:** Linear in ln T to within about 0.4% over one decade.

### C-08: Fitted slopes

**Check.** No uncertainties are quoted; the conclusion does not depend on them.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Summary:** Digitized slope 9.2 µS agrees within reading error.

### C-09: Prefactor

**Check.** e²/(πh) = e²/(2π²ħ) = 12.33 µS; 9.33/12.33 = 0.757.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 4
- **Summary:** 9.33/12.33 = 0.76.

### C-10: Consistent with quantum corrections

**Claim (verbatim).** "consistent with quantum corrections to diffusive transport in a strongly disordered quasi-two-dimensional conductor." (Abstract; Conclusions)

**Internal evidence.** ln T form, prefactor 0.76, Rs from 5.8 to 6.6 kΩ/sq.

**Literature.** Interaction [C-008] and localization [C-010] corrections give ln T in 2D.

**Alternatives.** A granular metal can also give ln T conductance (unverified judgement); continuity of the film is not established (A-09). The claim is only one of consistency. Weak localization and interaction are not separated, which the paper says.

**Standard practice.** Magnetoresistance would separate the terms.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; C-008; C-010
- **Summary:** Sign, form and size of the correction fit 2D theory; "consistent with" claims no more.

### C-11: Hopping and activated forms disfavoured

**Check.** Reviewer's fits to digitized Fig. 7 (rms in Gs): ln T 0.18 µS; 2D Mott 0.67; Efros–Shklovskii 0.96; Arrhenius 1.8 µS. Characteristic temperatures 0.03, 0.07 and 0.29 K, all below 2 K, so those forms are not self-consistent. The paper should print these.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 4; paper: Fig. 7
- **Summary:** Confirmed by refitting digitized data, though the paper shows no fits or numbers.

### C-12: Regime statement rests on one film

**Claim (verbatim).** "the logarithmic Gs(T) dependence suggests that the ultrathin regime is better described as a strongly disordered diffusive conductor with substantial quantum corrections than as a conventional activated or hopping insulator" (Sec. 4, pp.15–16)

**Internal evidence.** R(T) exists only for 1.54 nm. The 0.96-nm film has 5 times its sheet resistance and was not cooled.

**Literature.** Liu et al. report Mott hopping in sputtered a-MoSi [C-004], so the insulating side exists in this material system.

**Alternatives.** The 0.96-nm film may be activated or discontinuous.

**Standard practice.** R(T) on the films the statement covers.

**Strongest reading.** True of the 1.54-nm film.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7; paper: Table 3
- **Would settle it:** R(T) of the 0.96-nm film.
- **Summary:** Shown for the 1.54-nm film only, not for the "ultrathin regime" including 0.96 nm.

### C-13: Thick and thin films differ

**Check.** 125 against 3589 Ω/sq (factor 28.7) and superconducting against non-superconducting above 2 K. Growth power of the 30-nm film is not stated; a difference that large is unlikely to come from it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6; paper: Table 3
- **Summary:** The two films behave qualitatively differently.

## Group C summary

- Verdicts: 10 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none (the abstract's sentence on the two films was split into C-01, C-03 and C-04 at registration)
