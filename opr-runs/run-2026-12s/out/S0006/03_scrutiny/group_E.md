# Group E

### E-01: Spin-wave emission and propagation imaged

**Claim (verbatim).** "spin-wave emission and propagation" (Abstract, p. 2; Sec. 3.4, Fig. 5)

**Internal evidence.** Fig. 5: a DW in a 245 nm wire (Fig. 5a), ac current 5.5×10^10 A/m² (Oersted field µ0 J r/2 = 4.2 mT at the periphery, calculation) at the third harmonic, 1056.61 MHz (3 × 352.202 = 1056.606 MHz), six delays T/6 = 158 ps apart. Fig. 5b shows XMCD at six delays; the DW itself does not visibly move. Fig. 5c shows differences of same-polarization images shifted by half a period (range ±0.03) which show a periodic texture; Fig. 5d shows cross-sections averaged over 34 nm, in which maxima shift with delay along the authors' guide lines, away from the DW at about 650 nm on both sides, with a period of about 170 nm. The probe's finite pulse length reduces a 1.06 GHz amplitude by exp(−(ωσ)²/2) = 0.99 for σ = 20 ps (calculation), negligible. The contrast scale bar of Fig. 5d is 1 %. No noise level, no pump-off control and no uncertainty are shown. The texture in Fig. 5c also shows vertical stripe-like variation in every frame; whether it is noise cannot be told from the figure.

**Literature.** Imaging of spin waves emitted by oscillating textures with time-resolved scanning X-ray microscopy is established (Körber et al. 2021b, C-003, uses phase-resolved time-resolved STXM on propagating spin waves; Wintz 2016 and Mayr 2021, cited by the paper, were not opened: C-019, C-031). The paper's use of ptychography is the new part: Butcher et al. 2025b (C-001) imaged one-dimensional spin waves in DWs with time-resolved STXM (1071 MHz, not an integer multiple of 500 MHz), and for their ptychography frames (500 and 1000 MHz) they state that no frequency or wave vector can be assigned to the motion of the DW nodes.

**Alternatives.** Standing waves from two sources, imperfect cancellation of static contrast in the difference (drift or probe change between the two images), and reconstruction artefacts could produce periodic textures. A drift artefact would not shift consistently with delay; the shifting maxima in Fig. 5d favour a real signal, but the guide lines are drawn by the authors. The paper's own interpretation already includes interference between the emission of neighbouring DWs (E-04).

**Standard practice.** A careful spin-wave imaging demonstration shows noise levels or a pump-off or off-resonance reference, the phase of the response versus position with uncertainty, and the dispersion consistent with a simulation (P-6, P-29). Only part of this is given; the paper defers the physics to a separate paper (p. 11).

**Strongest reading.** XMCD ptychography at six delays shows a periodic dynamic contrast of about 170 nm period whose maxima move away from the DW with time at 1056.61 MHz, consistent with emitted spin waves; the amplitude of about 1 % of the signal and the absence of a noise estimate or control limit how firmly this is quantified.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Sec. 3.4 p. 16; C-001; C-003
- **Summary:** Fig. 5c,d show a periodic dynamic contrast whose maxima move with delay away from the DW; a noise estimate and control are missing.

### E-02: Wavelength of 170 nm and one wavelength per period

**Claim (verbatim).** "Longitudinal cross-sections of the latter (Figure 5d) clearly show that the wave moves away from the DW by one wavelength 170 nm over one period, as expected for the emission of spin waves." (Sec. 3.4, p. 16; Fig. 5d)

**Internal evidence.** The 170 nm comes from the guide lines of Fig. 5d. From the geometry of the lines (read from a 300 dpi crop; 1200 nm axis = 410 px, 2.9 nm per px) the left-most lines shift by about 70 nm over about 0.43 of a period, which gives about 170 nm per period; the right-hand lines shift in the opposite direction. The statement is consistent with the figure at the reading uncertainty of about ±30 nm on the shift. Phase 7 read the guides as vectors in the PDF: per period they shift 186–193 nm on the left of the DW and 153–157 nm on the right (maxima 185–189 and 167–174 nm apart at fixed delay), so 170 nm is the mean of two sides that differ by 15–20 %; the paper gives one value. The data maxima move outward by about 30 nm per T/6 on both sides. It implies a phase velocity of 170 nm × 1.0566 GHz = 180 m/s (calculation). The word 'clearly' is stronger than the figure supports: the blue cross-sections contain additional wiggles of similar amplitude (for instance double maxima near 400–700 nm), no uncertainty is given and the guide lines are drawn by hand.

**Literature.** Not applicable (no cited value for the wavelength).

**Alternatives.** Noise features in the difference image of the same period could be traced by hand into guide lines; an objective extraction (phase of a sinusoid fitted to each delay, or a space-time Fourier analysis) would exclude this.

**Standard practice.** P-3, P-11 and P-29 call for an uncertainty and an objective extraction; neither is given.

**Strongest reading.** The cross-sections are consistent with outward-moving maxima of about 170 nm per period, within roughly ±30 nm, by hand-drawn guides; 'clearly' overstates the evidence and no uncertainty is stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d, Sec. 3.4 p. 16
- **Would settle it:** A fit of the phase versus position and delay with uncertainty, or a space-time Fourier transform of the six cross-sections, with the noise level of the difference images.
- **Summary:** The 170 nm per period is consistent with the guides drawn on Fig. 5d; no objective extraction or uncertainty is given.

### E-03: Waves on both sides of the DW

**Check.** Fig. 5c,d show maxima moving outward on both sides of the DW. The explanation is a symmetry argument: across a DW the circulation of the azimuthal magnetization reverses, and so does the sign of k for an outward wave, so the Damon-Eshbach condition (surface localization set by the sign of k times the direction of magnetization) is unchanged. The argument is consistent with the Damon-Eshbach description the paper quotes (records of Eshbach & Damon 1960 and Damon & Eshbach 1961 confirmed; not opened: C-028, C-029).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A sound symmetry argument consistent with Fig. 5; the cited theory sources were not opened.

### E-04: No SW emission from one of two DWs; waves from neighbours

**Claim (verbatim).** "We believe that we are instead imaging the SWs arising from the neighboring DWs (say, labeled n − 2, n and n + 2), outside the field of view, and that no SW is emitted from one of two DWs." (Sec. 3.4, p. 16)

**Internal evidence.** The statement is a belief following the observation that for the next DWs the waves 'seem to move towards the DW'. The paper shows no image of a neighbouring DW (only one DW is in the field of view, Fig. 5a), and does not show waves moving towards it. The supporting argument is that 'what is observed with an ac excitation is the phase velocity, which is always positive'. That is not a general rule: for a mode with negative group velocity (backward waves) the phase propagates toward the source, and a standing pattern from two sources has phase fronts moving either way. The paper cannot track excitation phase in Sec. 3.5 but in Fig. 5 the excitation is locked to the ring, so a phase-resolved test is possible in principle.

**Literature.** Otálora et al. 2016 (the prediction of non-reciprocity in nanotubes, C-018) was not opened. Körber et al. 2021b (C-003) determine the asymmetry from phase-resolved images at several frequencies in both directions, which is the kind of data this claim would need.

**Alternatives.** Backward waves; interference of emission from neighbouring DWs (the paper's own reading); a standing wave between reflections at the field-of-view edge or at the DW; asymmetry in contrast sensitivity.

**Standard practice.** To claim one-way emission one measures both sides of a second DW and the dependence on the circulation sequence (P-30). None is shown, and the claim depends on E-05.

**Strongest reading.** The images show waves moving away from one DW; the waves that 'seem to move towards the DW' at the next DW are described but not shown, and the one-way emission is an unproven reading.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-05
- **Basis:** paper: Sec. 3.4 p. 16, Fig. 5a; C-003
- **Would settle it:** Images of two neighbouring DWs with opposite circulation sequences at the same frequency, showing the propagation direction on each side.
- **Summary:** No image of the neighbouring DW; the argument about phase velocity does not exclude backward waves.

### E-05: TetraX confirmation of a band gap for one direction

**Claim (verbatim).** "We have confirmed with micromagnetic simulations using the TetraX software(Körber et al., 2021a) that a band gap is indeed open for one direction of propagation for a given set of magnetization circulation around the DW" (Sec. 3.4, p. 16)

**Internal evidence.** No simulation result, geometry, material parameter or dispersion appears in the paper. The text says the analysis 'will be provided elsewhere (Curci et al., 2027)', a work not published as of this review. The sentence says 'confirmed', which is stronger than 'we expect'.

**Literature.** TetraX is cited as Körber et al. 2021a (C-023). Its text (arXiv v1, read in Phase 7) describes the finite-element dynamic-matrix method and does not use the name TetraX; Martin et al. 2026 (C-013, full text) describe TetraX as a finite-element dynamic-matrix package and list this paper among its references, which supports the attribution. The contrast with 'the weaker non-reciprocal effect predicted for tube' (Otálora et al. 2016, C-018) is not checkable here.

**Alternatives.** Not applicable.

**Standard practice.** A simulation claim is shown with parameters and a plot (P-31); here it is deferred, and Sec. 3.1 (p. 11) states that the physics is not analysed in this manuscript, so the paper itself limits the status of these statements.

**Strongest reading.** The evidence is in a separate work that was not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.4 p. 16; Sec. 3.1 p. 11
- **Would settle it:** The simulated dispersion for the wire geometry and the circulation sequences of Fig. 5a.
- **Summary:** The simulations are not shown and the cited analysis is not yet published.

### E-06: Prior experiments only on hexagonal nanotubes

**Check.** Körber et al. 2021b (C-003, full text): time-resolved STXM on vortex-state hexagonal nanotubes, asymmetric dispersion. Giordano et al. 2023 (C-004, arXiv preprint full text): BLS on hexagonal Ni80Fe20 nanotubes with vortex or mixed states, non-reciprocal modes inferred with simulations. The paper's description ('directly from magnetic images' for the first, 'indirectly via micromagnetic simulations' for the second) matches. 'Only a few' cannot be confirmed without a literature search; I did not search beyond these two.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Both cited works read; the exclusivity of "only a few" is not tested.

### E-07: Detecting spin waves down to 25 nm wavelength

**Claim (verbatim).** "First, it should allow to detect spin waves with wavelength down to 25 nm or so, which is comparable to that of SWs created by moving DWs in tubes in the so-called magnonic regime" (Sec. 3.4, p. 17)

**Internal evidence.** No data in the paper show a wavelength below 170 nm; the finest measured feature in any dynamic image is about 50 nm FWHM (B-04). A 25 nm wavelength requires a resolution of about 12 nm or better and sensitivity at a small amplitude: the observed periodic signal at 170 nm is about 1 % of the full contrast, and a detector response averaging over 50 nm would reduce a 25 nm period to a small fraction. The sentence is hedged ('should').

**Literature.** Yan et al. 2011 (C-027; abstract read in Phase 7) is cited for the wavelength of waves created by moving DWs; the abstract describes Cherenkov-like spin-wave emission by DWs in nanotubes but gives no wavelength, so the 25 nm comparison is not checked.

**Alternatives.** Not applicable.

**Standard practice.** A claim of detection of a given wavelength would be shown on the transfer function of the measurement (resolution test, P-23).

**Strongest reading.** A projection that follows from the method's nominal resolution, not shown for this implementation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.4 p. 17; Fig. 5d, Fig. 4
- **Would settle it:** A resolution estimate for the delay-resolved images and the measured amplitude versus wavelength.
- **Summary:** No resolution or modulation-transfer measurement shows sensitivity to a 25 nm wavelength.

## Group E summary

- Verdicts: 3 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02, E-05
- Registry changes made in this phase: none
