# Group E: Coherent oscillation

Plot values were read from panels cropped at 330 dpi. "Digitized" and "refit" refer to work done for this review.

### E-01: 270 fs, 3.6 THz

**Claim (verbatim).** "display a time-dependent modulation of intensity with a periodicity of 270 fs (3.6 THz)" (p. 10; Fig. 4a, 4b)

**Internal evidence.** Measured on Fig. 4a, the maxima of the dashed fit are at 0.045, 1.163 and 1.722 ps, with one near 0.6 ps. Three periods take 1.677 ps, so T = 0.559 ± 0.01 ps and f = 1.79 THz. The time from a maximum to the next minimum is 0.28 ps, close to the stated "period". I digitized the 35 points (spacing 70 fs). A sine with a linear background fits best at 1.80 THz and lowers the residual sum of squares from 23.4 to 9.4; at 3.6 THz it lowers it only to 22.3. An FFT of the points after time zero peaks at 1.6–2.1 THz, not 3.6 THz. The same energy window read off the colour map in Fig. 2a gives 1.85 THz. Also, 1/270 fs is 3.7 THz, a rounding matter.

**Literature.** Not needed.

**Alternatives.** A factor of two in the frequency axis of Fig. 4b, or an FFT of a different trace. Its other vertices, at 1.5, 5.05 and 6.05 THz, reach 0.6 to 0.85 of the marked peak.

**Standard practice.** A fitted frequency with uncertainty (P-22). With 1.9 ps of data the FFT resolution is about 0.5 THz.

**Strongest reading.** The 45.9–46.3 eV signal is modulated at 1.8 ± 0.1 THz for about three cycles.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a; Fig. 2a
- **Would settle it:** The numerical trace, the fit parameters and the FFT procedure.
- **Summary:** The sine curve drawn in Fig. 4a has a period of 0.56 ps, 1.8 THz, and so do the data; 270 fs is half of it.

### E-02: oscillations observed

**Claim (verbatim).** "We observe phonon oscillations" (Abstract; p. 10)

**Internal evidence.** The fit amplitude is about 1.4 as drawn and 1.0 from my fit (1e-4). The scatter before time zero is 0.7 (standard deviation, six points). In Fig. 2a the window at 41.3–42 eV, away from the main features, fluctuates by 0.9 (standard deviation after a smooth background), as much as the oscillating window. The modulation is still coherent over three cycles and accounts for about 60% of the variance.

**Literature.** Coherent phonons are well documented in this material by optical reflectance [C-006], which makes the observation plausible.

**Alternatives.** Correlated intensity noise between delays, which edge-pixel referencing may leave. No repeat scans are shown.

**Standard practice.** In a comparable experiment the frequency was fitted with an uncertainty and compared with a Raman value (P-22) [C-008].

**Strongest reading.** A periodic modulation near 1.8 THz is seen in one spectral window. A phonon is the likely cause.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; Fig. 2a
- **Would settle it:** A longer, finer scan repeated on more than one crystal, with an off-resonance window as a null.
- **Summary:** A three-cycle modulation is visible, but at 1.8 THz and not far above fluctuations elsewhere in the same map.

### E-03: mode assignment

**Claim (verbatim).** "The periodicity aligns with a coherent phonon motion associated with the twisting of superatomic clusters" (p. 10)

**Internal evidence.** The comparison is with a range of 1.69 to 5.25 THz, a factor of 3.1, not with a mode frequency. Any oscillation between those limits would "align".

**Literature.** Ref. 18 does report synchronized twisting of superatoms in layers [C-006]; I reached only its abstract, which gives no frequencies. Published theory places the cluster twisting modes as the three lowest optical branches, below all intracluster modes, and links a 2.6 THz mode, inferred from photoemission, to twisting [C-002]. The Raman spectrum in ref. 9 has a line near 117 cm-1, or 3.5 THz, labelled Re–Cl [C-003]. So 3.6 THz may not be a twisting mode, while 1.8 THz may well be.

**Alternatives.** Re–Cl or other intracluster modes if 3.6 THz is right; a twisting mode if 1.8 THz is right.

**Standard practice.** Assignment by frequency and, where possible, symmetry. Twisting is allowed by symmetry in this inversion-symmetric triclinic crystal, so the mode is not excluded.

**Strongest reading.** The assignment to twisting could survive, but at a different frequency from the one stated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: p. 10; Fig. 4a; C-002; C-003
- **Would settle it:** Compare the corrected frequency, with uncertainty, with calculated zone-centre modes.
- **Summary:** The match is made for 3.6 THz, which the data do not show, and to a range of 1.69–5.25 THz that fits many modes.

### E-04: cosine phase implies DECP

**Claim (verbatim).** "The oscillation has a cosine character at t0 that suggests the mechanism of this oscillation is due to displacive excitation of coherent phonons (DECP) rather than impulsive stimulated Raman scattering (ISRS)" (p. 10)

**Internal evidence.** The first maximum of the drawn fit is 45 fs after time zero, a lag of 360° × 1.79 THz × 0.045 ps = 29°. My refit gives a lag of 51°. A pure cosine is 0° and a pure sine 90°. The delay step of 70 fs is 45° of phase at 1.8 THz, and the rise takes about two steps, so time zero is uncertain by a similar amount.

**Literature.** Ref. 38 treats the two mechanisms as parts of one Raman description, with displacive behaviour when the imaginary part dominates [C-010]. A cosine phase after resonant pumping is thus expected and does not exclude a Raman process. In the cited tellurium work the phase was measured as −0.04(1)π with a 6 fs response [C-008].

**Alternatives.** Impulsive or mixed excitation.

**Standard practice.** Phase with uncertainty (P-23).

**Strongest reading.** A phase nearer cosine than sine is possible. For above-gap pumping a displacive mechanism is a reasonable expectation, not a result.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; C-010; C-008
- **Would settle it:** Time zero to about 10 fs and a fitted phase with uncertainty.
- **Summary:** No phase is quoted; the drawn curve and a refit give about 30° and 50°, between cosine and sine.

### E-05: oscillation only in the positive signal

**Claim (verbatim).** "this coherent oscillation is only present in the positive absorption signal at the Re O2 edge" (p. 10)

**Internal evidence.** No trace from the negative band is shown. I read the 47.0–48.2 eV band off the colour map of Fig. 2a. It swings between about 0 and −2.9 (1e-4) with minima near 0.37 and 0.9 ps, and a sine fits best at 1.9 THz with amplitude 0.7 and 47% of the variance. Its fluctuations correlate with those of the positive window (r = 0.54). They also correlate, negatively, with a window below the edge (r = −0.72), so part may be noise. Either way the exclusivity is not shown.

**Literature.** In tellurium the oscillation was mapped against energy and seen in several regions [C-008].

**Alternatives.** An edge shift modulates both sides of the edge.

**Standard practice.** An energy-resolved Fourier map.

**Strongest reading.** The modulation is clearest in the positive band.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; Fig. 4a
- **Would settle it:** The oscillation amplitude and phase plotted against photon energy at both edges.
- **Summary:** Only one window is shown, and the negative band in Fig. 2a is modulated at a similar frequency.

### E-06: hole-mediated displacive excitation

**Claim (verbatim).** "We observe phonon oscillations driven by hole-mediated displacive excitations" (Abstract; p. 10)

**Internal evidence.** The argument is that the oscillation appears in the hole signal, so holes drive it. The first part is not shown (E-05). The second does not follow: a probe window shows where the spectrum is sensitive to the atomic motion, not which carriers push the atoms. The pump creates equal numbers of electrons and holes. The displacive label rests on an unquantified phase (E-04).

**Literature.** The cited tellurium paper reports "coherent coupling of the photo-excited holes and electrons to the A1 phonon mode" and says all the excited electrons are likely to contribute [C-008]. It does not support hole mediation here.

**Alternatives.** Displacement by electrons in Re-d states, by both carriers, by heating at about 1.5 pairs per cluster, or impulsive excitation.

**Standard practice.** A calculated force, or an experiment that changes one carrier population.

**Strongest reading.** The narrower observation, a modulation near 1.8 THz, is judged in E-02. The driving mechanism has no supported form.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p. 10; Fig. 4a; Fig. 2a; C-008
- **Would settle it:** Doping- or pump-energy-dependent amplitude, or a calculated force on the mode from holes and electrons separately.
- **Summary:** Neither "hole-mediated" nor "displacive" is established, and the cited study attributes its phonon to electrons and holes together.

## Group E summary

- Verdicts: 0 Supported, 1 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02, E-04, E-05, E-06
- Registry changes made in this phase: none
