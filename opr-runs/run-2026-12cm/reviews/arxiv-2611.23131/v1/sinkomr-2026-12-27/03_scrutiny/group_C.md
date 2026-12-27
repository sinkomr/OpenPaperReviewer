# Phase 3: Group C: Spectro-temporal dielectric response and phonons

### C-01: Broadband time-resolved capability

**Check.** Spectra are displayed to 15 THz at most; the resolution is stated, not shown. The data shown cover 2-12 THz with sub-100 fs steps; the 20 THz figure is a stated specification.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The data shown cover 2-12 THz with sub-100 fs steps; the 20 THz figure is a stated specification.

### C-02: Extracted dielectric response is the intrinsic one

**Claim (verbatim).** "we can extract the intrinsic, phonon-resolved transient dielectric response shown in Fig. 3A, B." (SI Note 8, p. S11)

**Internal evidence.** At 2.7 THz, Fig. S7 gives n ≈ 3.3 and κ ≈ 0.1, so equilibrium ε ≈ 11 + 0.7i (Im part uncertain by about a factor of two). Fig. 3C gives Δε_im = -42 and Fig. 3A, S8C give Δε_re ≈ +38. The excited ε is then about 49 - 41i: large optical gain lasting over 7 ps. The paper does not claim gain and argues against population inversion. The extraction includes 'subtracting the divergent low-frequency tail', with no function, range or size given.

**Literature.** Negative transient conductivity in NiPS3 has been reported as population inversion for resonant pumping at 7 K [C-004]; so a pumped NiPS3 sample need not be passive. The paper distinguishes its case from that (p. 6) and reports no gain.

**Alternatives.** An error of sign, phase or time zero in the reflection analysis; the low-frequency subtraction; surface roughness or Fresnel prefactor near strong phonons; or real gain, which the paper does not argue.

**Standard practice.** Passivity of the extracted ε is a routine check. Checklist items P-6, P-8, P-12.

**Strongest reading.** The reflected THz field changes after pumping (Fig. S8A, B). The quantitative Δε of Fig. 3 is not established. Severity is Major: the ΔE maps (Fig. S8A, B) show the changes near 2.7, 5.7 and 8 THz without the extraction.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3C, Fig. S7C, D, Note 8; C-004
- **Would settle it:** Raw reference and pumped waveforms, the full extraction without any subtraction, and a check that total Im ε ≥ 0.
- **Summary:** The extracted values imply strong, long-lived terahertz gain that is neither argued nor excluded, and a subtraction in the extraction is undescribed.

### C-03: Timing of the dielectric changes

**Claim (verbatim).** "rapidly drops to negative and reaches the minimum at ∼3 ps, while the real dielectric response Δ𝜀 re undergoes a concurrent rise" (Results, p. 7)

**Internal evidence.** Fig. 3C: -25 at 0.28 ps, -42 at 1.6 ps, -41 at 2.9 ps, fitted minimum near 1.2 ps; values relax upward afterwards. Note 8 also gives a ~90 % rise of Δε_re over its itinerant-carrier peak; in Fig. S8C that holds only against the single t = 0 point (≈21 to ≈39), not against the 0.1-0.4 ps values near 33. Eventual build-up 'over ∼3 ps' is used to tie the mode to localization.

**Literature.** No outside source bears on this beyond those cited.

**Alternatives.** Not applicable.

**Standard practice.** Checklist items P-9.

**Strongest reading.** The response changes sign by about 0.1 ps and is deepest at 1-3 ps. No data lie between 0.3 and 1.6 ps, and the 1.6 and 2.9 ps values agree within error bars, so "∼3 ps" is loose rather than excluded.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3C
- **Would settle it:** Fitted rise times per frequency with uncertainties.
- **Summary:** At 2.7 THz the data are compatible with a flat minimum from 1.6 to 3 ps, but the fit bottoms near 1.2 ps and 60 % is reached by 0.3 ps.

### C-04: Different behaviour of the two phonons

**Claim (verbatim).** "the 5.7 THz mode sustains a relative steady amplitude, whereas the 8.0 THz mode undergoes a 70% suppression" (Results, p. 7)

**Internal evidence.** This is a statement about the plotted induced values; their absolute scale is subject to C-02, and Δε_im at fixed frequency mixes amplitude, shift and width.

**Literature.** No outside source bears on this beyond those cited.

**Alternatives.** No further ordinary explanation identified.

**Standard practice.** Checklist items P-6.

**Strongest reading.** The induced Δε_im at the two phonon frequencies evolves differently.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3C
- **Summary:** The extracted Δε_im falls from about 47 to 13 at 8.0 THz and stays near 50 at 5.7 THz.

### C-05: Renormalization of the Ni-S phonons

**Claim (verbatim).** "accompanied by pronounced renormalization of Ni–S optical phonons" (Abstract)

**Internal evidence.** Fig. 3B shows a small step in the 5.7 and 8.0 THz stripes near 0.2 ps, of order 0.1 THz by eye, and Fig. 3C a fall of Δε_im at 8.0 THz. No table of resonance parameters exists. Calling this pronounced is not quantified.

**Literature.** No outside source bears on this beyond those cited.

**Alternatives.** A broad changing background under a fixed phonon changes Δε at that frequency without any renormalization.

**Standard practice.** Checklist items P-6, P-14, P-2.

**Strongest reading.** The pumped spectra differ from equilibrium at both phonon resonances and change within about 0.2 ps.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3B, 3C
- **Would settle it:** Oscillator fits of the pumped ε(ω) at each delay with parameters and uncertainties.
- **Summary:** The response at the phonon frequencies changes, but no frequency, width or strength is extracted.

### C-06: Sustained bleaching at 8.0 THz

**Claim (verbatim).** "The sustained bleaching tracks a redistribution of oscillator spectral weight associated with changes in the local Ni–S restoring force rather than dissipative absorption." (SI Note 8, p. S13)

**Internal evidence.** A bleach is a negative change. Fig. 3C shows +47 falling to about +11, a decaying induced increase. No analysis of spectral weight or force constant is shown.

**Literature.** No outside source bears on this beyond those cited.

**Alternatives.** A transient broadening or background that decays within 0.3 ps.

**Standard practice.** Checklist items P-9, P-14.

**Strongest reading.** The induced positive Δε_im at 8.0 THz decays by about 70 % and then holds.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3C
- **Would settle it:** Integrated oscillator strength and frequency of the 8.0 THz mode against delay.
- **Summary:** Δε_im at 8.0 THz stays positive: the pumped sample absorbs more there, not less, and no spectral weight is integrated.

### C-07: Blueshift of both phonons

**Claim (verbatim).** "of both modes undergoes a prompt frequency blueshift" (Results, p. 7)

**Internal evidence.** Both stripes move up slightly near 0.2 ps in Fig. 3B; no cut or number is given.

**Literature.** No outside source bears on this beyond those cited.

**Alternatives.** Interference of a phonon line with a changing background.

**Standard practice.** Checklist items P-2, P-14.

**Strongest reading.** The maxima of Δε_im near both phonons move up slightly after about 0.2 ps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3B
- **Would settle it:** Fitted frequencies against delay.
- **Summary:** A small step is visible in the map but is not quantified.

### C-08: Blueshift shows excitonic contraction and electrostriction

**Claim (verbatim).** "This dynamic stiffening indicates the subsequent spatial contraction of the excitonic wavepacket, exerting localized electrostrictive stress on the NiS6 octahedra" (Results, p. 7)

**Internal evidence.** No size, stress or coupling estimate is given.

**Literature.** No outside source bears on this beyond those cited.

**Alternatives.** Carrier screening, anharmonic coupling to hot phonons, or a background change.

**Standard practice.** Checklist items P-5, P-7.

**Strongest reading.** Nothing beyond the shift of C-07.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3B
- **Would settle it:** A structural probe (ultrafast diffraction) or a calculation linking a fitted shift to a radius.
- **Summary:** A small unquantified shift does not measure the size of a wavefunction or a stress.

### C-09: Emergence of a 2.7 THz vibrational mode

**Claim (verbatim).** "accompanied by pronounced renormalization of Ni–S optical phonons and the emergence of a transient 2.7 THz vibrational mode" (Abstract)

**Internal evidence.** Fig. S8A shows a band of |ΔE| near 2.7 THz at 300 K that strengthens after 1 ps, the most direct evidence. In the extracted ε the region is a broad negative Δε_im from about 2 to 3.5 THz with large positive Δε_re. A newly infrared-active phonon adds a positive absorption peak with a dispersive real part; no such line shape, frequency or width is shown, and the edge lies at the low-frequency limit where a tail was subtracted (C-02). A separate emergent mode at 2.7 THz is not distinguished from a feature of the phonon-polariton reflection response.

**Literature.** The equilibrium spectrum has no resonance there (Fig. S7).

**Alternatives.** Reflection-geometry interference in the excited layer, the subtraction, or a change of the electronic background.

**Standard practice.** A mode is normally shown as a resonance with a fitted centre and width. Checklist items P-7, P-14, P-4.

**Strongest reading.** The pumped reflected field has a transient spectral feature near 2.7 THz.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3A-C, Fig. S8A; Fig. S7
- **Would settle it:** The pumped ε(ω) line shape at 2.7 THz with a fitted positive oscillator, and its absence in equilibrium and under 800 nm pumping.
- **Summary:** A band near 2.7 THz grows in the reflected-field change, but it is not shown to be a vibrational resonance.

### C-10: 4.5 THz mode and the factor of three

**Claim (verbatim).** "the negative Δ𝜀im amplitude of the 2.7 THz mode is ∼3 times that of the 4.5 THz mode" (Results, p. 8)

**Internal evidence.** At 1.6 ps: -42 against about -14.

**Literature.** No outside source bears on this beyond those cited.

**Alternatives.** A smooth negative background falling with frequency gives a similar ratio.

**Standard practice.** Checklist items P-14.

**Strongest reading.** The extracted Δε_im is about three times more negative at 2.7 than at 4.5 THz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3C, Fig. S8D
- **Would settle it:** Fitted oscillator strengths of both features.
- **Summary:** The plotted values give about three, but they are induced values at two frequencies, not established mode strengths.

### C-11: Mode-specific dipole coupling

**Claim (verbatim).** "indicates that the nonequilibrium dynamics are governed by mode-specific dipole coupling rather than available phase space" (Results, p. 8)

**Internal evidence.** No calculated dipole values are reported.

**Literature.** No outside source bears on this beyond those cited.

**Alternatives.** A common electronic background with frequency dependence.

**Standard practice.** Checklist items P-5.

**Strongest reading.** The two features differ in size.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S4B, Note 4
- **Would settle it:** Calculated mode effective charges compared with fitted strengths.
- **Summary:** A k=0 infrared response does not scale with the phonon density of states, so the comparison does not discriminate.

### C-12: Kinetic bounce of the 5.7 THz response

**Claim (verbatim).** "displaying a sub-100 fs transient drop and rapid upward turnaround (a kinetic bounce) before evolving into monotonic decay" (SI Note 8, p. S12)

**Internal evidence.** Fig. 3C early values are about 55 ± 6, 51, 50 ± 1.5, 53, 55, 57 ± 1. The fitted curve does not follow the dip. Note 9 uses the bounce to argue that the 5.7 THz mode decouples, which removes the competing 2×5.7 THz channel.

**Literature.** No outside source bears on this beyond those cited.

**Alternatives.** Noise or the pump-probe overlap artefact.

**Standard practice.** Checklist items P-11, P-2.

**Strongest reading.** The 5.7 THz value rises from about 50 to 57 between 0.1 and 0.3 ps. What that says about decoupling is judged under E-02.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3C
- **Would settle it:** Repeated scans with finer steps and a fit that includes the dip.
- **Summary:** The rise between 0.1 and 0.3 ps exceeds the error bars, but the initial drop rests on a t = 0 point with an error as large as the drop.

### C-13: Same behaviour below and above the Néel temperature

**Claim (verbatim).** "the overall spectro-temporal evolution remains qualitatively similar at both temperatures, indicating that the primary localization dynamics are robust against long-range magnetic ordering" (SI Note 8, p. S11)

**Internal evidence.** Only ΔE is shown at 75 K. The 1.2 THz stripe there is consistent with the known magnon [C-001].

**Literature.** No outside source bears on this beyond those cited.

**Alternatives.** Not applicable.

**Standard practice.** Checklist items P-9.

**Strongest reading.** Features near the same frequencies appear at both temperatures.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S8A, B, Fig. 2E
- **Would settle it:** Extracted Δε at 75 K beside 300 K.
- **Summary:** The maps share features but differ in the 5.7 THz region and the 75 K negative signal is much weaker.

## Group C summary

- Verdicts: 2 Supported, 7 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-09
- Registry changes made in this phase: none
