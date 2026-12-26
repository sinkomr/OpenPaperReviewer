# Group C: Resistivity and magnetoresistance

### C-01: As-prepared residual resistivity

**Claim (verbatim).** "The residual longitudinal resistivity (𝜌0 ) is found to be ~ 180 µΩ-cm for the as-prepared sample" (Sec. 2.3, Fig. S3a)

**Internal evidence.** The value is in the range published for this alloy family [C-005].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. 2.3 (Fig. S3 not supplied)
- **Would settle it:** Supply Fig. S3a.
- **Summary:** Evidence is in missing supplementary material.

### C-02: Annealed resistivity

**Claim (verbatim).** "In contrast, 𝜌0 decreases significantly for the annealed FeCoNiCrAl sample and becomes 29.3 and 27.4 µΩ-cm" (Sec. 2.3, Fig. 3a)

**Internal evidence.** Fig. 3a shows 29.2 and 27.2 uOhm cm at 5 K, matching the text to 0.2. The same paper reports about 180 uOhm cm before annealing.

**Literature.** Published experiments on AlxCrFeCoNi at x = 1, reproduced in Fig. 3 of Kudrnovsky et al. (read off the plot, +/-10), are about 170 uOhm cm at room temperature and about 160-190 uOhm cm at low temperature (as-cast and homogenized); calculated residual values for the disordered phases are 110-130 [C-005]. The original measurements were not opened [C-012]. The paper supports its value with "A similar resistivity value has been reported for other high-entropy alloys [4, 8]"; the values in [4] (about 8-26 uOhm cm) are for fcc FeCoNiPd and FeCoNiPt, which contain no Al or Cr [C-016], and the resistivity in [8] could not be read (abstract only) [C-006].

**Alternatives.** (1) A geometry-factor error (voltage-probe spacing, cross-section); a factor of 5-6 is large but nothing in the paper excludes it. (2) A current path through a high-conductivity phase or contact arrangement. (3) A real effect of the 900 C anneal (phase separation into B2 and A2); possible but undemonstrated. (4) A units or scaling slip. How far the Hall values would move depends on which dimension were wrong: an error in probe spacing or width changes rho_xx alone, an error in thickness changes rho_xx and rho_xy together.

**Standard practice.** Report probe spacing and cross-section with uncertainty, repeat on a second bar, and compare with published values (P-15, P-19). The claim needs the first two.

**Strongest reading.** One annealed bar gave about 29 uOhm cm with the stated procedure.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3, Fig. 3a; C-005; C-016
- **Would settle it:** Re-measure two bars with independently measured geometry (or van der Pauw) before and after annealing.
- **Summary:** About six times below published AlCoCrFeNi values, with no geometry uncertainty or second specimen.

### C-03: Resistivity ratio

**Check.** 31.8 / 29.3 = 1.085 from Fig. 3a; the ratio is independent of geometry factor.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Summary:** 31.8/29.3 = 1.085.

### C-04: Metallic with minimum

**Claim (verbatim).** "exhibit metallic behavior above 60 K, with resistivity increasing monotonically with increasing temperature" (Sec. 2.3, Fig. 3a)

**Internal evidence.** Fig. 3a shows minima near 60 K at 0 and 90 kOe.

**Literature.** None needed.

**Alternatives.** None material.

**Standard practice.** Adequate.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Summary:** Both curves show a minimum near 60 K and rise above it.

### C-05: Upturn goes as T^1/2 and ignores field

**Check.** Fig. 3a,b: minimum near 60 K at both fields; rho is close to linear in T^1/2 from 5 to 49 K, with visible scatter at 90 kOe.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a, 3b
- **Summary:** The minimum does not move visibly between 0 and 90 kOe.

### C-06: Upturn is an EEI quantum correction

**Claim (verbatim).** "The HEA exhibits metallic transport with pronounced low-temperature minima arising from enhanced electron-electron interaction quantum corrections" (Abstract; Sec. 2.3; Sec. 3)

**Internal evidence.** The fitted gamma = 2.04e-7 Ohm cm K^-1/2 at rho0 = 29.8 uOhm cm corresponds to a conductivity coefficient gamma/rho0^2 = 230 S cm^-1 K^-1/2.

**Literature.** Reviewer estimate from the Altshuler-Aronov form, delta sigma = (e^2/4 pi^2 hbar) x about 1.2 x sqrt(kT/hbar D) (recalled, not opened here), with an assumed diffusivity 0.3-3 cm^2/s, gives 1.5-5 S cm^-1 K^-1/2, about 50-150 times smaller. Co2FeSi films in Fig. 2d of Hazra et al. 2019 with rho near 43 uOhm cm show an upturn of at most about 0.05 uOhm cm (read off), against about 1 uOhm cm here [C-004].

**Alternatives.** (1) Kondo-like or spin-glass-like scattering from Cr moments (FC/ZFC split in Fig. 2a); field insensitivity argues against simple Kondo but not against frozen or antiferromagnetic clusters. (2) Granular or two-phase (A2/B2) transport. (3) Structural two-level systems. (4) A wrong geometry factor changes the absolute coefficient, but even with rho about six times larger the coefficient stays several times above the estimate.

**Standard practice.** Fit the low-T data alone, compare power laws and ln T, and compare the coefficient with theory (P-6, P-10).

**Strongest reading.** The annealed bar shows a field-independent upturn below 60 K that is compatible with a T^1/2 law; its origin in EEI is plausible but not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 1, Fig. 3b; C-004
- **Would settle it:** Extend to below 2 K, compare -T^1/2, ln T and other forms, and check the coefficient against Altshuler-Aronov with a measured diffusivity.
- **Summary:** A field-independent T^1/2-like upturn is shown, but its size is far above what EEI normally gives.

### C-07: Eq. 1 describes rho(T)

**Check.** Recomputed: rho0 = 29.8 (0 kOe) and 27.7 (90 kOe) uOhm cm reproduce the 5 K values within 0.15. rho0 and uncertainties are not reported.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 1, Fig. 3a
- **Summary:** With the printed parameters and a fitted rho0 the equation reproduces 5 and 300 K to 0.2 uOhm cm.

### C-08: EEI-corrected residual resistivity

**Claim (verbatim).** "After correcting the EEI contribution, the zero-field temperature-dependent resistivity shows metallic behavior in the entire temperature range with residual resistivity of 𝜌0,EEI = 27 µΩ-cm" (Sec. 2.3, Fig. 3c)

**Internal evidence.** Eq. 1 has rho = rho0 - gamma T^1/2 + .... Taken as written, with the correction zero at T = 0, removing it gives rho + gamma T^1/2 (+0.46 uOhm cm at 5 K, +3.5 at 300 K) and a residual value equal to the fitted rho0, about 29.8. Fig. 3c instead has rho_corr below rho by about 2.5 at 5 K and equal to it at 300 K. That is approximately what Eq. 1 gives if the correction is set to zero at 300 K, rho - gamma(sqrt(300 K) - sqrt(T)), which yields 26.3 at 5 K. The paper states neither the formula nor the reference temperature, and the data do not fix it.

**Literature.** Hazra et al. plot corrected curves that likewise lie below the raw ones and meet them at 300 K (Fig. 6 of [C-004]), so the paper follows a convention of its cited work. In interaction theory the cutoff is set by elastic scattering, not by the highest measured temperature (reviewer's recollection, not checked in a source), so 300 K is a choice.

**Alternatives.** The authors can reply that a constant offset is absorbed in rho0 and that the correction vanishes at high temperature. That makes the corrected curve a legitimate construction, but its level (27 uOhm cm) then rests on where the zero is put.

**Standard practice.** State the correction formula (P-11).

**Strongest reading.** The temperature dependence of rho_xx without the T^1/2 term is metallic; its absolute level is not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 1 and its parameters; Fig. 3c; C-004
- **Would settle it:** State the correction formula and reference temperature, and justify the reference.
- **Summary:** 27 uOhm cm depends on setting the correction to zero at 300 K, unstated; Eq. 1 as written gives a residual value near 30.

### C-09: Negative MR values

**Claim (verbatim).** "The MR reaches a maximum of approximately -7.1% at T = 5 K and increases to -5.5% at 300 K." (Sec. 2.3, Fig. 3d inset)

**Internal evidence.** (27.2 - 29.2)/29.2 = -6.8 %; (30.0 - 31.8)/31.8 = -5.7 %, within reading error of the quoted values; Fig. 3d agrees.

**Literature.** None needed.

**Alternatives.** A field-dependent instrumental offset would appear as a near-rigid shift of about 2 uOhm cm at all T, which is what Fig. 3a shows; the MR(H) curve shape in Fig. 3d argues it is a real field response.

**Standard practice.** A second specimen would help.

**Strongest reading.** As written for this bar.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, 3d
- **Summary:** The two fields give these ratios, though no repeat or contact-check is shown.

### C-10: MR from suppression of spin disorder

**Claim (verbatim).** "a large negative magnetoresistance of 7% at 5 K originating from the suppression of spin-disorder scattering" (Abstract; Sec. 2.3; Sec. 3)

**Internal evidence.** The text invokes suppression of e-magnon scattering and thermal spin disorder, yet MR is largest at 5 K, where magnons are frozen out and the soft moment is aligned by about 10 kOe (Fig. 2b), while MR keeps growing to 90 kOe (Fig. 3d). The paper's own fit lowers beta from 1.08 to 0.92e-11 Ohm cm K^-2 in field, which is about 0.14 uOhm cm at 300 K and nothing measurable at 5 K, against a resistance change of about 2 uOhm cm. A reply that the spin disorder is static rather than thermal is possible (Fig. 2a shows a ZFC/FC split), but the text argues from e-magnon scattering.

**Literature.** Negative MR of this form is common in disordered ferromagnets; no source was opened that settles this case.

**Alternatives.** (1) Static non-collinear Cr-rich or frozen moments canting in field (compatible with "spin disorder" but not thermal). (2) Weak localization. (3) Granular or interphase spin-dependent scattering between ferromagnetic BCC and weaker B2 regions.

**Standard practice.** MR versus field at several low T, with field orientation, and M(H) on the same bar (P-6).

**Strongest reading.** A negative MR that grows with field and may involve static magnetic disorder.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, Fig. 3d, Fig. 3d inset
- **Would settle it:** Angle-dependent MR and high-field M(H) on the transport bar, plus low-field MR to separate domain and anisotropic terms.
- **Summary:** Field-dependent spin scattering is plausible, but at 5 K there is little thermal spin disorder for a field to remove.

### C-11: Khosla-Fischer fit implies spin-dependent scattering

**Claim (verbatim).** "The strong agreement between experimental data and the KF model over the entire field range indicates that the negative MR is predominantly governed by spin-dependent scattering" (Sec. 2.3, Fig. 3d)

**Internal evidence.** A and B are not given, so their temperature dependence cannot be checked against the model.

**Literature.** The form was built for local moments in a degenerate semiconductor [39] (not opened).

**Alternatives.** Other smooth two-parameter forms would fit.

**Standard practice.** Report A, B with uncertainties and compare with alternatives.

**Strongest reading.** The MR(H) curves follow -A ln(1 + B H^2).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 3, Fig. 3d
- **Would settle it:** Report A(T), B(T) and test them.
- **Summary:** A two-parameter logarithmic form fitting a smooth curve does not select a mechanism; A and B are not reported.

### C-12: MR larger than previous HEA reports

**Claim (verbatim).** "the MR is found to be very large in the present case compared to the previous reports [30]" (Sec. 2.3)

**Internal evidence.** No comparison numbers are given.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. 2.3
- **Would settle it:** Quote the compared values at matched field and temperature.
- **Summary:** The cited source was not opened and no values are quoted.

## Group C summary

- Verdicts: 5 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-02, C-04, C-06, C-08
- Registry changes made in this phase: none
