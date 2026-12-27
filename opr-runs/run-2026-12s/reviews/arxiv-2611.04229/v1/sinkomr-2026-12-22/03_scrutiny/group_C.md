# Scrutiny: group C, Temperature evolution

### C-01: Avoided crossing over a wide range

**Claim (verbatim).** "We observe a pronounced avoided crossing between magnon and phonon modes across a wide range of temperatures" (Abstract)

**Checks.** Internal: Fig. 3a shows a smooth minimum that moves from 12.5 to 8.5 T between 2 and 70 K. At 80 and 90 K the data scatter strongly and "pronounced" is weaker, but 2-70 K is itself a wide range. Literature: [C-002] reports the anticrossing to 85 K. Note that the 70 K raw panel is missing (C-02).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a, Figs. S5-S13; C-002
- **Summary:** A minimum in Delta(H) with rising branches beyond it is clear from 2 to 70 K; independent work sees the anticrossing up to 85 K.

### C-02: Raw spectra at 70 K

**Claim (verbatim).** "Fig. S11. Raw Raman spectra at 70 K under various magnetic fields." (Fig. S11 caption)

**Checks.** Internal: both captions point to the same image object in the PDF, so the panels are identical pixel for pixel (P-16). Its 14 T peaks give Delta = 6.6 +- 0.3 cm-1, matching Fig. 3a at 60 K (6.7) and not at 70 K (7.5). 70 K is the upper end of the stated robust range and the example fitted in Fig. 4a. The processed 70 K points differ from the 60 K points, so this shows a wrong panel in the supplement, not that the 70 K points are wrong. Since Figs. 3a and 4a plot distinct 70 K values, replacing the panel leaves every conclusion standing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. S10, S11 (one embedded image object); Fig. 3a
- **Would settle it:** The 70 K raw field series.
- **Summary:** Figs. S10 (60 K) and S11 (70 K) place one and the same image, which matches the 60 K values, so no 70 K raw data are shown.

### C-03: Gap unchanged to 70 K

**Claim (verbatim).** "First, the minimum separation between the hybridized modes remains nearly unchanged up to approximately 70 K." (Sec. III C, Fig. 3b)

**Checks.** Internal: Fig. 3b and Fig. 4c agree to 0.1 cm-1. My refit of values read from Figs. 2b and 4a gives g = 2.82 and 2.92 (two-mode), 2.86 and 2.90 (three-mode) at 2 and 70 K, so constancy does not depend on the model. Literature: [C-002], a preprint on exfoliated flakes with fields to 9 T, finds lambda = 2.66 at 4 K and 2.40 at 70 K; it reaches the crossing only at higher temperatures, so its low-temperature values are extrapolated. The disagreement is unresolved and lowers confidence. No error bars are given (P-4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3b, 4c; C-002
- **Summary:** g from Delta_min runs 2.82 to 2.75 cm-1 and fitted g is flat; a three-mode refit of the 2 K and 70 K points agrees.

### C-04: Robust coupling (abstract)

**Claim (verbatim).** "find that the coupling strength remains remarkably robust with increasing temperatures" (Abstract)

**Checks.** Internal: Fig. 3b leaves the grey band at 80 and 90 K. The body limits the statement to "up to ~ 70 K" but the abstract does not. The 80-90 K values rest on scattered data (the 90 K minimum is a single point at 7 T well below its neighbours), so neither constancy nor a 30 % drop is established there. Alternative: line broadening biases the fitted positions. Literature: [C-002] finds a decrease with temperature. Narrower statement established: g = Delta_min/2 is constant within about 0.1 cm-1 from 2 to 70 K in this data set.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b; C-002
- **Would settle it:** Peak positions with uncertainties and a global fit at 75-90 K.
- **Summary:** Holds only up to about 70 K; the paper's own values fall to 2.33 at 80 K and 1.98 at 90 K, about 30 % below base.

### C-05: Detuning and resonance field fall

**Claim (verbatim).** "In contrast, the zero-field detuning Δ0 decreases progressively with increasing temperature (Fig. 3c). At the same time, the resonance field Hc, at which the minimum mode separation occurs, shifts systematically toward a lower magnetic field." (Sec. III C; Abstract)

**Checks.** Internal: both decrease monotonically within reading error (flat to 30 K). The raw spectra show M moving toward P on warming. Literature: magnon softening is reported [C-006, C-002], and [C-002] finds the crossing field moving down. Alternative (laser heating) would shift the temperature scale, not the trend.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a,c; Figs. S5-S13; C-002; C-006
- **Summary:** The splitting falls from 13.6 to 7 cm-1 and Hc from 12.5 to 7 T; the shift is visible in the raw spectra and in independent work.

### C-06: Coupling-to-detuning ratio

**Claim (verbatim).** "This distinction can be quantified by the dimensionless coupling-to-detuning ratio: η(T)=2g(T)/Δ0(T)." (Sec. III C, Fig. 3d)

**Checks.** Recomputed: 2 x 2.82/13.6 = 41.5 %, as plotted. But the measured Delta0 equals sqrt(delta^2 + 4g^2) with delta the bare difference: delta = 12.6 and g = 2.724 give 13.73. The ratio of coupling to bare detuning is 43 % at 2 K and about 80 % at 90 K, against 41.5 % and 55.5 % plotted. Sec. IV writes Delta0 = E_M0 - E_P0, a second definition (P-13).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III B, Sec. IV, Figs. 3d, 4b
- **Would settle it:** One definition of Delta0, with eta computed from the bare difference.
- **Summary:** Delta0 here is the hybrid splitting, which contains 2g; Sec. IV redefines Delta0 as the bare difference. The trend survives, the values do not.

### C-07: Strong interaction survives

**Claim (verbatim).** "In FePS3, however, the strong magnon-phonon interaction survives while the two modes move closer to resonance." (Sec. III C)

**Checks.** Strong coupling requires 2g to exceed the linewidths (P-19). At 2 K, widths near 1 cm-1 against 2g = 5.7 (Fig. S4). At 80-90 K the magnon is very broad (Figs. S12, S13) and no width is given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3b, S4, S12, S13
- **Would settle it:** Linewidths against temperature compared with 2g.
- **Summary:** Resolved strong coupling is evident at low temperature; linewidths, which decide it on warming, are not reported.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
