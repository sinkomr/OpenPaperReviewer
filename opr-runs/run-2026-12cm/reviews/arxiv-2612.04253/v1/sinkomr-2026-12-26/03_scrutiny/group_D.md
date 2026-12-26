# Group D: SNS-MOKE imaging

### D-01: Both states transmit at 2.62 GHz

**Check.** Both 2.62 GHz panels show signal behind the array, at roughly 0.2-0.4 (S) and 0.5 (vortex) of the incident rms from the embedded images (the value depends on the window, the wavelength being about 20 µm).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Wavefronts are visible behind the array in both states.

### D-02: Imaging shows state-selective filtering

**Claim (verbatim).** "Super-Nyquist sampling magneto-optical Kerr effect microscopy directly visualizes this state-selective filtering" (Abstract; Fig. 3)

**Internal evidence.** S state: signal behind the array at 2.73, near noise at 2.84 GHz; vortex: the reverse. The incident wavefronts have the same wavelength in both states at each frequency (fitted k equal within 2%).

**Literature.** The same technique has been used on YIG/CoFeB structures [C-002].

**Alternatives.** A change in excitation between runs would show in the incident region; it does not.

**Standard practice.** Qualitative maps suffice for the visual claim; quantified amplitudes are wanted for the contrast (C-14).

**Strongest reading.** Which frequency is blocked swaps between the two states.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** The 2.73 and 2.84 GHz maps show opposite behaviour for the two states.

### D-03: Texture is the only switching variable

**Claim (verbatim).** "Because the maps are recorded on the same device at the same field, they exclude geometric or field-related artifacts and identify the nanodisk texture as the only switching variable." (Sec. p. 5)

**Internal evidence.** Sinusoid fits to the incident region of the embedded maps give k = 1.82/1.83, 1.00/1.02 and 0.30/0.30 rad/µm (vortex/S) at 2.84, 2.73 and 2.62 GHz. The film's field is therefore the same in both states; only the region under the array differs.

**Literature.** No outside source is needed.

**Alternatives.** A field offset between the two histories would change the incident wavelength, and it does not. This does not address the absolute field (D-04).

**Standard practice.** Adequate (P-11).

**Strongest reading.** With geometry and film field equal, the history-selected disk state is the variable.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Summary:** Identical incident wavelengths in the two states show the film sits at the same effective field.

### D-04: Imaging field

**Claim (verbatim).** "SNS-MOKE maps of the out-of-plane dynamic magnetization at 36 mT" (Fig. 3 caption)

**Internal evidence.** With the Damon-Eshbach dispersion f^2 = f0^2 + fM^2 (1 − exp(−2kd))/4 (d = 63 nm, Ms = 151.1 kA/m, gamma/2pi = 28 GHz/T), the fitted wavenumbers give f0 = 2.569-2.573 GHz for all six maps, equivalent to about 37.2 mT. At 36 mT, f0 = 2.525 GHz, which matches the measured S21 onset (about 2.53 GHz) and the bare-film line of Fig. 4. At 2.62 GHz the maps show a wavelength of about 21 µm, against about 12 µm from the 36 mT dispersion.

**Literature.** The dispersion is the standard lowest-order thin-film expression; anisotropy is neglected.

**Alternatives.** A 1 mT higher field in the imaging set-up, a different γ or anisotropy, or a different region of film. The six-map consistency points to a common offset rather than scatter.

**Standard practice.** State field calibration in each set-up (P-4).

**Strongest reading.** The two states were imaged at the same field, which appears to differ from the VNA's 36 mT by about 1 mT.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; paper: Fig. 4
- **Would settle it:** Report the measured field or bare-film FMR in the SNS-MOKE set-up.
- **Summary:** The wavelengths in all six maps imply a film resonance near 2.57 GHz, about 45 MHz above the one at the stated 36 mT.

### D-05: Coherence of transmitted waves

**Check.** Transmitting panels show regular phase fronts behind the array.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Regular wavefronts appear behind the array where signal is transmitted.

## Group D summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
