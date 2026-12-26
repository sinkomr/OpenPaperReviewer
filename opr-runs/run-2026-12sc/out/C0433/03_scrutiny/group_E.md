# Group E: The 1430 cm-1 feature

### E-01: Sharp feature at 1430 cm-1

**Claim (verbatim).** "The IR spectra also exhibit a narrow peak at 1430 cm−1, which has no obvious change with temperature." (Sec. 3, p. 5; Figs. 2, 4)

**Internal evidence.** Fig. 2 shows a spike near 1430 cm−1 at all temperatures; Fig. 4 shows the 40 K line, well above the noise.

**Literature.** No comparable spike is visible, at reproduced figure resolution, in the reflectance of the authors' related compound (C-005) or of K0.8Fe2-ySe2 (C-002).

**Alternatives.** Whether it is intrinsic is a separate question, taken under E-03.

**Standard practice.** One would show it on a second crystal (P-16).

**Strongest reading.** The measured spectra of this sample have a narrow temperature-independent feature near 1430 cm−1.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2; Fig. 4; C-002; C-005
- **Summary:** The feature is clear in the data shown.

### E-02: Fano line shape and q

**Claim (verbatim).** "The Fano parameter q determines the asymmetry of the resonance and is equal to 1.58 in the case of T = 40 K (see Fig. 4)." (Sec. 3, p. 6)

**Internal evidence.** The line is clearly asymmetric. No baseline, ω0, γ or uncertainty is given, and the plotted fit misses the dip (fit 190, data 181). I digitized the data curve of Fig. 4 and refitted Fano plus a polynomial baseline: ω0 = 1428-1430 cm−1, γ = 18-21 cm−1, q = 1.18 (linear baseline, 1000-2000 cm−1, the poorest fit) to 1.38 (quadratic), 1/q = 0.72-0.85; the other windows and baselines give 1.31-1.36.

**Literature.** The method paper subtracts the electronic background before writing the Fano profile (C-016).

**Alternatives.** A different baseline moves q.

**Standard practice.** State the baseline and the errors (P-19).

**Strongest reading.** An asymmetric line with q of order 1.2-1.6, depending on the baseline.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-016
- **Would settle it:** Publish the baseline and fit errors.
- **Summary:** Asymmetry is clear, but q = 1.58 comes with no baseline and a digitized refit gives 1.2-1.4.

### E-03: Two-magnon Fano coupling

**Claim (verbatim).** "It has an asymmetric Fano lineshape, indicating a coupling of the discrete mode presumably related to some electronic transition to a two-magnon continuum." (Abstract; Sec. 3, p. 5; Sec. 4)

**Internal evidence.** A Fano shape shows that a narrow state overlaps some continuum; it does not say which. The discrete mode is not identified. Nothing shown depends on magnetism: no temperature, field or composition dependence.

**Literature.** The Raman two-magnon peak of this family is a broad peak near 1600 cm−1 whose intensity changes at Tc (C-006). The vacancy-ordered matrix that carries these magnons is also present in the crystals of C-002 and C-005, whose reflectance shows no visible 1430 cm−1 spike.

**Alternatives.** (1) A surface species on the air-cleaved sample: carbonates absorb strongly at 1400-1500 cm−1 (C-017), and these alkali-rich surfaces were cleaved in air. The narrow width (about 20 cm−1) counts somewhat against a disordered carbonate layer. (2) A continuum of ordinary electronic states (the mid-infrared σ1 is rising here, Fig. 4). Neither is excluded. In the authors' favour, the same ambient cleave gave a superconducting gap signature and no visible line in their related crystals (C-005).

**Standard practice.** Repeat on an inert-atmosphere or UHV cleave and on a second crystal (P-20).

**Strongest reading.** An asymmetric narrow line near 1430 cm−1 overlaps a continuum; its origin is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4; Sec. 2, p. 3; C-002; C-005; C-006; C-017
- **Would settle it:** Measure a UHV- or glovebox-cleaved crystal; if the line stays, track it across TN-reduced or vacancy-free compositions.
- **Summary:** A Fano shape stands; the two-magnon identification is not shown and a surface origin is not excluded.

### E-04: 1/q as coupling strength

**Check.** 1/q does quantify asymmetry. Reading it as an electron-magnon coupling strength assumes the unproven assignment, and q also depends on the ratio of dipole matrix elements, so it is not a calibrated coupling.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** E-03
- **Basis:** paper: Sec. 3, p. 6; C-016
- **Would settle it:** A model linking q to a coupling constant, after the assignment is established.
- **Summary:** 1/q measures asymmetry, not a calibrated electron-magnon coupling.

### E-05: Printed Fano prefactor

**Check.** With ωpl and γ in the same frequency units, ωpl/γ is dimensionless, whereas a conductivity in these units is a frequency: the plasma frequency must be squared, as in the paper's own Drude-Lorentz definitions.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. 3, pp. 5-6
- **Would settle it:** Print ωpl squared.
- **Summary:** The printed prefactor is dimensionally wrong; the square of ωpl is missing.

### E-06: Contradiction of the Raman study

**Claim (verbatim).** "Our results contradict to [44] since the Fano-shaped peak is observed in IR reflectance in both the normal and SC states." (Sec. 3, p. 5)

**Internal evidence.** The argument needs the IR line to be the Raman two-magnon excitation and the probed surface to be superconducting; neither is shown.

**Literature.** The Raman abstract says the two-magnon intensity 'falls sharply' below Tc and infers a strong mutual exclusion; the body puts the loss at 5-10%, with superconductivity checked before and after (C-006). The peak does not disappear.

**Authors' best reply.** The dispute is absent from the abstract and Sec. 4 (p. 9), whose conclusion, mesoscopic coexistence, does not depend on it and is compatible with the microscale phase separation of the Raman study. Removing or rewording the sentence leaves every conclusion standing, so the severity is Minor.

**Alternatives.** A line persisting in both states is compatible with a partial loss of Raman weight, or with a different origin.

**Standard practice.** Comparing the same quantity: integrated intensity across Tc.

**Strongest reading.** The IR line is present above and below the nominal Tc.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3, p. 5; C-006
- **Would settle it:** Integrated weight of the line against temperature on a surface shown to be superconducting.
- **Summary:** Persistence of a different, sharp IR line does not contradict a partial drop in Raman intensity.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other claims depend on: E-01, E-02, E-03
- Registry changes made in this phase: none
