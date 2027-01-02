# Phase 3: Group C, Heterodyne model

### C-01: Correct within Eq. (1), which contains only the sample's chi2.

**Check.** With chi2 = 0, Eq. (1) gives only Q^2, hence only 0 and 2Omega. This is a statement about the model; other static SH fields outside it are judged under C-02 and G-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (1)
- **Summary:** Correct within Eq. (1), which contains only the sample's chi2.

### C-02: IR(Omega) shows a static coherent SH field, not that it comes from bulk inversion breaking.

**Claim (verbatim).** "which reflects a nonzero χ(2) and serves as the primary TFISH signature of inversion-symmetry breaking" (p. 3)

**Internal evidence.** Fig. 3a shows an Omega peak linear in field. Intensity |chi_s + chi' Q0 cos wt|^2 gives Fourier amplitudes 2 chi_s chi' Q0 (at Omega) and chi'^2 Q0^2/2 (at 2Omega), so chi_s/(chi' Q0) = A(Omega)/(4 A(2Omega)). At 1000 kV/cm A(Omega)/A(2Omega) = 0.35/3.2 = 0.11, giving 0.027 (static intensity 7e-4 of the peak phonon-induced one) if peak heights compare as amplitudes, that is with equal linewidths. A product of two decaying oscillations decays twice as fast, so the 2Omega line should be broader; read that way the ratio is 0.11/8 = 0.014 (intensity 2e-4). Both assume the static and phonon fields are in phase; otherwise chi_s is larger. The static field needed is therefore of order 1e-4 to 1e-3 of the peak phonon-induced intensity (reading uncertainty about 20%).

**Literature.** In Bi2Se3, centrosymmetric in the bulk, Bowlan et al. observed SHG oscillating at the driven phonon frequency because of the static surface SHG, and at twice that frequency from the bulk [C-001]. That measurement used 30 degree incidence on a surface with C3v symmetry, so it shows the mechanism, not that an ideal ZrTe5 surface at normal incidence does the same.

**Alternatives.** Any static 2-omega field with the right polarization and coherence serves as local oscillator: (i) near-surface SH where steps, strain, miscut or defects break the mirror normal to a; (ii) stray 400 nm light from optics. The paper states normal incidence (p. 4). An ideal (010) surface of Cmcm then gives no in-plane SH (reviewer's symmetry argument: the mirrors normal to a and to c both contain the b direction and forbid every all-in-plane rank-3 component). This removes the ideal surface, not (i) or (ii).

**Standard practice.** A demonstration normally includes the same measurement on a centrosymmetric reference, sample rotation by 180 degrees about the normal, and THz polarity reversal with phase-resolved FFT (P-6, P-24).

**Strongest reading.** A static, coherent SH field interferes with the phonon-induced SH field in this experiment.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; C-001
- **Authors' strongest reply:** normal incidence forbids an ideal-surface term, the a/c contrast is pronounced, and the SI polarization analysis (not available) favours the bulk. The reply narrows the alternatives but shows no test of depth or of stray light.
- **Would settle it:** Rotate the crystal by 180 degrees about b with everything else fixed: a sample-borne polar LO reverses the sign of the IR(Omega) term relative to the optics-borne one; report the Omega phase.
- **Summary:** IR(Omega) shows a static coherent SH field, not that it comes from bulk inversion breaking.

### C-03: The linear and quadratic field scalings match interference of phonon-induced and static SH fields.

**Check.** The Omega and 2Omega scalings (1.1, 2.1) are what interference between a static and a phonon-modulated SH field gives, and the same interference is reported for a surface static term in Bi2Se3 [C-001]. Which static term it is here is judged in C-02 and G-02.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; C-001
- **Summary:** The linear and quadratic field scalings match interference of phonon-induced and static SH fields.

### C-04: Frequencies match; relative peak heights do not, and parameters are in the SI.

**Claim (verbatim).** "Incorporating the 1.2 THz Raman-active phonon into the simulation reproduces the main features of the experimental spectra" (p. 3, Fig. 2c,d)

**Internal evidence.** All four frequencies appear. Heights differ: simulated IR(Omega)/IR(2Omega) = 0.23/0.75 = 0.31, measured 0.21/(0.93 as plotted at x0.5, i.e. 1.86) = 0.11.

**Literature.** None needed.

**Alternatives.** The frequencies are inputs of the model, so matching them is weak evidence.

**Standard practice.** Parameters and their origin are in the unavailable SI (P-2).

**Strongest reading.** The model produces peaks at the observed four frequencies.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c; paper: Fig. 1f
- **Would settle it:** The parameter table and a direct overlay of simulated and measured spectra.
- **Summary:** Frequencies match; relative peak heights do not, and parameters are in the SI.

### C-05: Mixing explains the frequencies, but Fresnel modulation is not separated from Raman modulation of chi2.

**Claim (verbatim).** "Mixing of this Raman-induced Fresnel modulation with the nonlinear response of the 1.38 THz infrared-active phonon produces components at ΩR and 2ΩIR + ΩR" (p. 3)

**Internal evidence.** 1.2 and 3.96 = 2 x 1.38 + 1.2 THz match a Raman-IR mixing product.

**Literature.** Not checked against an outside source.

**Alternatives.** Raman-coordinate dependence of dchi2/dQ_IR, not only of the Fresnel factor, also produces mixing products; nothing shown separates the two.

**Standard practice.** A separate linear-reflectivity measurement at 400/800 nm under the same pump would test the Fresnel route.

**Strongest reading.** The two peaks involve the 1.2 THz mode combined with the driven IR mode.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Would settle it:** THz-pump linear reflectivity at 800 and 400 nm under the same conditions.
- **Summary:** Mixing explains the frequencies, but Fresnel modulation is not separated from Raman modulation of chi2.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
