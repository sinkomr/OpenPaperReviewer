# Group E: Spectral dependence of the modes and coupling

### E-01: CDW modes peak at 1.48 eV

**Claim (verbatim).** "All CDW-derived modes, AM, ZFP1 , and ZFP2 , show maximum FFT intensity around 1.48 eV that is clearly distinguishable from the background." (p. 6, Fig. 5(b–d))

**Internal evidence.** Fig. 5(b) shows the AM peaking at 1.477 eV. Read from the vector paths, the 20 points of Fig. 5(c) (ZFP1, stated to be from the FFT after 10 ps) equal those of Fig. 5(b) (AM) to within 0.006 of the peak at every energy, although the late-time signal is far weaker and Fig. 5(c) shows a background 40% of its peak. Independent data would not agree this closely, so Fig. 5(c) does not show a separate ZFP1 measurement as labelled. ZFP2 (Fig. 5d) peaks at 0.99 on a background of 0.72, and lies below background at 1.40 eV. The caption calls ZFP1 panel (d).

**Literature.** No outside source bears on these profiles.

**Alternatives.** The AM profile may follow the probe pulse spectrum (see E-03): with the 818 nm pulse the fitted AM amplitude is nearly flat from 800 to 845 nm (1.95–2.51 × 10^-4) (P-8).

**Standard practice.** Uncertainties, repeats and the integration and background windows are not given (P-4, P-7).

**Strongest reading.** With the main pulse, the AM intensity peaks near 1.48 eV; ZFP2 has a small excess over background with a maximum there.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5(b–d)
- **Would settle it:** The numerical FFT spectra behind Fig. 5(b) and (c), with the windows used.
- **Summary:** Holds for AM and weakly for ZFP2; the ZFP1 panel duplicates the AM data.

### E-02: A1g profile

**Check.** Fig. 5(e): 0.99 at 1.40 eV, 0.19–0.23 from 1.45 to 1.50 eV (at or below the background of 0.19–0.28), 0.53 at 1.57 eV. As a description of the plotted main-pulse data this is correct. The 1.40–1.41 eV points lie at the extreme edge of the pulse spectrum (Fig. S4a) and carry no uncertainty (P-7).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Correct description of the plotted profile.

### E-03: Distinct spectral dependences

**Claim (verbatim).** "the oscillatory components exhibit distinct spectral dependences between the optical phonons and the CDW-derived modes" (abstract; conclusion)

**Internal evidence.** With the 825 nm pulse, Fig. 5(b) and (e) differ plainly. Reviewer reanalysis of the vector traces in Fig. S4(b) (damped sinusoids at 3.46 and 6.15 THz plus smooth background, 0.35–4.9 ps; amplitudes in 10^-4). A1g at 800 / 811 / 823 / 834 nm probe: pulse centred at 800 nm, 0.09 / 0.23 / 0.44 / 0.47; pulse at 835 nm, 0.40 / 0.50 / 0.31 / 0.19. A direct Fourier transform gives the same pattern (peaks at 6.09–6.20 THz, 3.5 to 21 times the 7–9 THz floor). At a fixed probe wavelength the A1g amplitude changes by a factor of up to about 5 with the pulse used, and its trend with probe wavelength reverses between the two pulses. A second analysis made in verification (matrix pencil, free frequencies and damping, amplitudes referred to 0.35 ps) gives the same reversal: 0.10 / 0.18 / 0.41 / 0.45 and 0.31 / 0.43 / 0.28 / 0.17. The contrast of Fig. 5 is also not repeated: with the 800 nm pulse the fitted AM amplitude (1.56 / 2.28 / 3.23 / 3.01) and the A1g amplitude are both larger at 823–834 nm than at 800 nm. The ratio of the two still varies with probe wavelength within each pulse, so some mode dependence remains, but its shape depends on the pulse.

**Literature.** Nakamura et al. [C-012], Eq. (2), give the spectrally resolved coherent-phonon signal at optical frequency Ω in terms of the probe field at Ω ± ω (derived for a transparent medium), so it depends on the pulse spectrum as well as on the material.

**Alternatives.** Hypothesis: the A1g profile is set largely by probe spectral filtering: ħω = 25 meV for A1g against a pulse width of about 90 meV, so the signal is enhanced in the spectral wings. Each tuned pulse also changes the pump photon energy, so pump effects are not excluded; a pump effect alone would not reverse the probe-wavelength trend between pulses.

**Standard practice.** A probe whose spectrum is flat over the window (white light), or repetition with shifted spectra, would be needed to assign the profile to the material (P-3, P-8).

**Strongest reading.** For this laser spectrum the AM and A1g FFT intensities have different probe-energy profiles. That they are properties of TiSe2 independent of the pulse is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Fig. S4(a,b); C-012
- **Would settle it:** The Fig. 5 analysis repeated with a second pulse spectrum or a broadband probe.
- **Summary:** Differences are real for one pulse spectrum, but the paper's own Fig. S4 shows the profiles change with the pulse.

### E-04: A1g minimum matches carrier minimum

**Claim (verbatim).** "The reduction of the phonon intensity around 1.48 eV is consistent with the reduction of the carrier response amplitude at nearly the same energy, strongly supporting this interpretation." (p. 6)

**Internal evidence.** Read from Fig. 4(a), at 1.477 eV the carrier amplitude A1 is 5.7 × 10^-4, 85% of its maximum of 6.75; at 1.448 eV, where the A1g intensity already sits at its floor (Fig. 5e), it is 93%. A0 is at 80% and A2 at about 56% of maximum at 1.477 eV. The carrier response vanishes near 1.51 eV, not 1.48 eV.

**Literature.** No outside source is needed.

**Alternatives.** The A1g floor extends from 1.45 to 1.50 eV, so it overlaps the start of the carrier zero crossing at its upper end. It does not track the carrier amplitude across the rest of the range.

**Standard practice.** A common plot of the two, with uncertainties, would show the comparison (P-6, P-9).

**Authors' best reply.** "Around 1.48 eV" and "nearly the same energy" may mean the carrier zero crossing near 1.51 eV, within the probe bandwidth of the A1g floor. But the paper's argument is that both follow the derivative of one reflectance spectrum, and at 1.45 eV the A1g intensity is at its floor while A1 is at 93% of its maximum.

**Strongest reading.** Both profiles are small somewhere near 1.50–1.51 eV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a), Fig. 5(e)
- **Would settle it:** Overlay of |A1(E)| and the A1g amplitude (square root of FFT power) with error bars.
- **Summary:** At 1.48 eV the carrier response is near its maximum, not reduced.

### E-05: A1g, carriers and heating share a mechanism

**Claim (verbatim).** "In other words, the A1g phonon, photoexcited carriers, and the lattice-heating affect the M -point optical transition energy." (p. 6)

**Internal evidence.** The support offered is the coincidence judged in E-04, which fails, and the derivative argument judged in C-01. A1g has a broad floor from 1.45 to 1.50 eV; the carrier terms peak there and cross zero at 1.51 eV. No coherent phase is shown.

**Literature.** Sayers et al. [C-003] use the spectral dependence of both amplitude and phase of coherent modes to assign couplings in TaSe2.

**Alternatives.** Probe spectral filtering (E-03) can give an A1g minimum near the pulse centre without any property of the transition.

**Standard practice.** A derivative response predicts a π phase change of the A1g oscillation across its zero; the FFT power plots discard phase (P-10).

**Strongest reading.** A1g coupling to the 1.5 eV transition is plausible and untested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-01, E-04
- **Basis:** paper: Figs. 4(a), 5(e); C-003
- **Would settle it:** A1g phase and signed amplitude against probe energy, measured with a second pulse spectrum.
- **Summary:** Its two supports, a matching minimum and a derivative shape, are not established.

### E-06: CDW modes weakly coupled to M point

**Claim (verbatim).** "This discrepancy suggests that the CDW modes are not strongly coupled to the M -point optical transition." (p. 6)

**Internal evidence.** The inference is that a profile unlike the derivative shape means weak coupling to that transition. The AM intensity is the largest of the modes and peaks at 1.48 eV, close to the resonance.

**Literature.** Novko [C-006] places the CDW-induced excitations near 0.4 eV and finds the M-point states unaffected by CDW order; this concerns static order, not the amplitude-mode coupling.

**Alternatives.** A mode that modulates the width or strength of the resonance, not its energy, gives a change that is largest near resonance. The AM profile would then indicate coupling to the same transition. Probe-spectrum effects (E-03) are also not excluded.

**Standard practice.** The real and imaginary parts of the modulated dielectric function would be fitted (P-9).

**Strongest reading.** AM and A1g may modulate the reflectivity in different ways.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: Fig. 5(b); C-006
- **Would settle it:** Signed amplitude and phase of each mode over a wider probe range, fitted with shift, width and strength modulation.
- **Summary:** A non-derivative profile does not show weak coupling.

### E-07: Coupling to CDW-phase transitions

**Check.** No transition is identified, no datum outside 1.40–1.58 eV is shown, and the paper says the reflectance there is dominated by the M-point transition and that calculations are needed. The sentence is hedged ("may"); it is a proposal to test.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6–7
- **Would settle it:** Probing the CDW-gap transitions (near 0.4 eV per ref. 28) for the AM.
- **Summary:** A proposal without supporting data.

### E-08: Zone-folded modes like the AM

**Check.** The similarity rests on Fig. 5(c), which duplicates the AM data (E-01), and on Fig. 5(d), where most of the signal is a background with the same shape (0.72 of 0.99 at the peak) (P-6, P-8).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Fig. 5(b–d)
- **Would settle it:** Independent ZFP1 spectra and background-subtracted ZFP2 with uncertainties.
- **Summary:** The ZFP1 evidence duplicates the AM panel and ZFP2 is mostly background.

### E-09: Mode-selective coupling

**Claim (verbatim).** "the oscillatory components exhibit distinct spectral dependences between the optical phonons and the CDW-derived modes, suggesting the mode-selective coupling." (abstract; title; conclusion)

**Internal evidence.** The only evidence is the contrast between the Fig. 5 profiles. Reviewer reanalysis of the vector traces in Fig. S4(b) (damped sinusoids at 3.46 and 6.15 THz plus smooth background, 0.35–4.9 ps; amplitudes in 10^-4). A1g at 800 / 811 / 823 / 834 nm probe: pulse centred at 800 nm, 0.09 / 0.23 / 0.44 / 0.47; pulse at 835 nm, 0.40 / 0.50 / 0.31 / 0.19. A direct Fourier transform gives the same pattern (peaks at 6.09–6.20 THz, 3.5 to 21 times the 7–9 THz floor), and so does a matrix-pencil analysis with free frequencies and damping made in verification. No coupling strength, phase or model is given.

**Authors' best reply.** The tuned pulses also change the pump, the paper uses Fig. S4 only for the initial response, and within each pulse the A1g and AM amplitudes still vary differently with probe wavelength. A pump change at a given setting multiplies all probe wavelengths alike, so it cannot by itself reverse the probe-wavelength trend; the analysis starts at 0.35 ps, after pulse overlap. A remaining mode difference within one pulse does not show a difference in coupling, because filtering also depends on the mode frequency.

**Literature.** Nakamura et al. [C-012] show that a spectrally resolved phonon signal depends on the probe spectrum. Sayers et al. [C-003] infer selective coupling from amplitude and phase over 1.75–2.65 eV with a broadband probe.

**Alternatives.** Spectral filtering of the phonon-modulated probe affects modes of different frequency differently (25 meV for A1g, 14 meV for the AM), giving mode-dependent profiles with no difference in coupling. Pump-photon-energy effects also vary between pulses. Nothing in the paper excludes either.

**Standard practice.** Demonstrating mode-selective coupling normally needs a probe-independent measure of each mode's modulation of the dielectric function, with phase (P-8, P-10).

**Strongest reading.** The mode spectra differ with this pulse; selective coupling is a possible explanation among others.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: Fig. S4(b), Fig. 5; C-012
- **Would settle it:** Mode amplitude and phase spectra that stay the same when the pulse spectrum is changed.
- **Summary:** The paper's own supplementary traces show the spectral dependence varies with the probe pulse, so coupling cannot be inferred.

### E-10: Relevance to ultrafast control

**Check.** No control is demonstrated and no particular finding is tied to a route for control. To be testable it would need to name the quantity controlled and the drive.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: conclusion
- **Would settle it:** A stated, testable control proposal.
- **Summary:** Too general to test.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 6 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-03, E-04
- Registry changes made in this phase: E-06 marked not headline (not in the title or abstract)
