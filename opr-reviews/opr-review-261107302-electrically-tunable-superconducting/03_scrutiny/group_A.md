# Group A: Stripe charge order (Raman, STM)

Re-read before this group: p. 2–3 text; Fig. 1a–l (viewed at 100 and 300 dpi).

### A-01: monolayer-only low-temperature Raman modes

**Claim (verbatim).** "Temperature- and polarization-dependent Raman measurements resolve the nine Raman-active phonon modes … together with two additional low-temperature modes, PA and PZ, that appear only in the monolayer (Figs. 1a–c and Fig. S1)." (p. 2)

**Internal evidence.** Fig. 1c (5 K) shows peaks near 50 cm⁻¹ (PA) and 150 cm⁻¹ (PZ) in the monolayer spectrum and not in the bilayer spectrum; Fig. 1a shows both lines appearing only at low temperature (PA below roughly 50 K, PZ below roughly 70 K on the colour map). The count of nine modes rests on Fig. S1, which is missing; several peaks are visible in Fig. 1c but a count of nine cannot be checked. Laser wavelength, power and heating checks (P-46, P-47) are in the absent Methods.

**Literature.** Bulk/few-layer 1T′-MoTe2 Raman modes are cited [35–37]; not opened (background for mode counting).

**Alternatives.** Defect-activated or substrate (hBN) modes would not normally be temperature-switched in the monolayer only; the bilayer comparison on the same figure argues against a substrate origin. Laser heating is not excluded (no power series shown), but would shift, not create, modes.

**Standard practice.** Power series and calibration (P-46, P-47) are absent from the PDF; their absence does not change what Fig. 1c shows.

**Strongest reading.** Two extra low-temperature Raman lines are present in the monolayer and absent in the bilayer at 5 K; the full mode count is not checkable.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a, 1c

### A-02: PA as amplitude mode, PZ as zone-folded phonon

**Claim (verbatim).** "Their temperature evolution identifies PA as a collective mode of the CDW order parameter and PZ as a zone-folded phonon associated with the CDW superlattice [38, 39]." (p. 2)

**Internal evidence.** The identification rests on the softening and broadening of PA on warming, which is quantified only in Fig. S2 (absent). Fig. 1a shows the lines fading with temperature but the colour scale does not let a reader extract frequency or width.

**Literature.** [38], [39] are amplitude-mode studies in other CDW materials (records match, not opened); they establish the criterion, not its application here.

**Alternatives.** A temperature-activated zone-folded mode and an amplitude mode both fade on warming; only the frequency softening distinguishes them, and that is in Fig. S2.

**Standard practice.** Amplitude-mode assignment normally shows ω(T) and Γ(T) with fits to an order-parameter form (P-48, P-50); this is in the missing figure.

**Strongest reading.** Two CDW-like modes appear at low temperature; their specific assignment cannot be judged from the material supplied.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2, Fig. S2 cited but not supplied
- **Would settle it:** Fig. S2 with fitted PA frequency and width versus temperature.

### A-03: TCDW ≈ 80 K from Raman

**Claim (verbatim).** "The softening and broadening of PA, together with the loss of PZ intensity upon warming, yield TCDW ≈ 80 K (Fig. S2)." (p. 2)

**Internal evidence.** The value is derived only in Fig. S2 (absent). In Fig. 1a, PA is no longer visible above about 50 K and PZ above about 70 K on the colour scale used, which neither confirms nor contradicts 80 K. No uncertainty is given (P-21). STM independently places the disappearance between 52 K and 78 K (A-06).

**Literature.** None cited for the value.

**Alternatives.** A crossover (fluctuating CDW) rather than a sharp transition would give a gradual loss of intensity; the data needed to tell are in S2.

**Standard practice.** A transition temperature normally carries a stated criterion and uncertainty (P-21, P-51).

**Strongest reading.** The CDW Raman features disappear somewhere between about 50 and 80 K (Fig. 1a, Fig. 1l); the stated value is not checkable.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a; Fig. S2 not supplied
- **Would settle it:** Fig. S2 with the PA and PZ parameters versus T and the criterion used for TCDW.

### A-04: graphene-capped STM sample preserves the CDW

**Claim (verbatim).** "We measured monolayer MoTe2 encapsulated between hBN and a single-layer graphene capping layer (Fig. 1d), which preserves the CDW Raman signatures (Fig. S3)." (p. 3)

**Internal evidence.** Fig. 1d shows a step of 770 pm at a tip-induced pit, consistent with a single MoTe2 layer (P-35). That the graphene cap preserves the Raman signatures is shown only in Fig. S3 (absent). The cap may dope the monolayer (P-38), which matters because the paper elsewhere emphasizes the "pristine" state.

**Alternatives.** A graphene cap could shift the chemical potential; if the CDW survived only with the cap, the STM sample would not represent the hBN-encapsulated transport devices.

**Strongest reading.** The STM sample is a single layer under graphene; whether its CDW is the same as in uncapped samples rests on S3.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; Fig. S3 not supplied
- **Would settle it:** Fig. S3 Raman spectra of capped and uncapped monolayers at low temperature, with PA and PZ.

### A-05: 5b modulation at 31 K, absent at 78 K

**Claim (verbatim).** "At 78 K, STM topography … show only the expected 1T′ lattice (Figs. 1e and g). At 31 K, a unidirectional modulation appears, producing additional FFT peaks corresponding to a periodicity of approximately 5b ≈ 17.5 Å [40] (Figs. 1f and h)." (p. 3)

**Internal evidence.** Fig. 1h (31 K) has a pair of orange-circled peaks close to the FFT centre, absent from Fig. 1g (78 K); the line profile Fig. 1k shows a sharp I5b peak; Fig. 1j shows the stripes after Fourier filtering. Using b ≈ 3.5 Å, 5b ≈ 17.5 Å, which matches. The raw topography Fig. 1f shows faint diagonal stripes, so the feature is visible before filtering (P-70). Limits: one sample (M2), one field of view per temperature, scan parameters "in Methods" (absent; P-42), no repeat with a different tip (P-40). The 78 K image (Fig. 1e) and its FFT (Fig. 1g) show scan streaks, so a weak 5b peak could be masked there.

**Literature.** The same 5b (wavevector (0, 0.4)·2π/b) unidirectional order has been seen by STM in epitaxial monolayer 1T′-MoTe2 on graphene/SiC [C-003], which supports the periodicity being intrinsic to the monolayer.

**Alternatives.** (i) Moiré between the graphene cap and MoTe2: would be temperature independent; it is absent at 78 K, which argues against it. (ii) Tip artefact: not excluded (single tip per image). (iii) Low-frequency scan noise near the FFT centre: the peaks are sharp and paired symmetrically, which argues against noise.

**Standard practice.** STM CDW claims normally show the modulation in several fields of view, with different tips and bias setpoints (P-40, P-42, P-55, P-71). These are good-to-have; the observation as stated is shown.

**Strongest reading.** In one graphene-capped monolayer, a unidirectional 5b modulation is present at 31 K and not detected at 78 K.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e–k; C-003

### A-06: STM intensity versus temperature

**Claim (verbatim).** "The CDW FFT intensity, normalized by the weakly temperature-dependent graphene signal (Fig. S4), decreases upon warming and vanishes by 78 K (Fig. 1k–l), consistent with the transition temperature inferred from Raman scattering." (p. 3)

**Internal evidence.** Fig. 1l has four points: I5b/IG ≈ 2.75, 1.9, 1.6 at 31, 43, 52 K, and 0 at 78 K, with error bars of about ±0.3–0.6. The decrease is resolved between 31 and 52 K; there are no data between 52 and 78 K, so the vanishing temperature is bracketed only to that interval. The normalization by the graphene peak depends on Fig. S4 (absent). Whether the four temperatures are the same area and tip is not stated.

**Alternatives.** Tip changes between temperatures would change I5b/IG; normalization by the graphene peak partly controls for this, if S4 shows it stable.

**Standard practice.** An order-parameter curve normally has enough points near the transition to locate it (P-51, P-52).

**Strongest reading.** The modulation weakens from 31 to 52 K and is absent at 78 K, which is compatible with (but does not pin) TCDW ≈ 80 K.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1l
- **Would settle it:** I5b/IG at several temperatures between 52 and 90 K on the same area with the same tip, plus Fig. S4.

### A-07: monolayer-specific stripe CDW in pristine monolayer

**Claim (verbatim).** "The modulation is absent in adjacent bilayer MoTe2 regions (Fig. S5), establishing a monolayer-specific unidirectional stripe CDW in pristine monolayer MoTe2." (p. 3)

**Internal evidence.** Two independent techniques point the same way (P-11): monolayer-only Raman lines that appear at low temperature (A-01, Fig. 1c) and a unidirectional 5b modulation by STM (A-05). The bilayer STM control is only in Fig. S5 (absent). The Raman (M1) and STM (M2) samples are different, and neither is a transport device (P-67). The STM sample is graphene-capped, so "pristine" depends on S3 (A-04). The ordering temperature is bracketed between about 52 and 78 K by STM and stated as 80 K from a missing figure (A-03, A-06).

**Literature.** STM on epitaxial monolayers found the same 5b unidirectional charge order [C-003], and a ~6 K superconductor with pair-density-wave modulations [C-003, C-004], but on electron-doped graphene/SiC; this paper's contribution is exfoliated, encapsulated monolayers. The prior transport study [C-002] reports a metal–insulator transition below about 100 K in low-density exfoliated monolayers attributed to a band gap, not a CDW; it states that "theoretical calculations … predict single band behavior without any signature of a density-wave" — so the CDW in exfoliated monolayers is new relative to that work.

**Alternatives.** (i) Raman lines from a structural distortion that is not electronic: the paper calls the order "electronically driven" elsewhere (F-09) but a zone-folded phonon is a lattice signature; a CDW always has a lattice component, so this does not undermine the existence of a CDW. (ii) Moiré or tip artefacts: discussed in A-05.

**Standard practice.** A density-wave claim normally shows the modulation over large areas, with its own transition, and distinguishes it from moiré and defects (P-55, P-58). Partly met.

**Strongest reading.** Exfoliated monolayer 1T′-MoTe2 shows a unidirectional 5b charge modulation (one graphene-capped sample, STM) and monolayer-only low-temperature Raman modes (one sample), disappearing between about 50 and 80 K; the bilayer STM control and the link to the transport devices are not available.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, 1e–l; Fig. S5 not supplied; C-003
- **Would settle it:** Fig. S5, and Raman (PA, PZ) on the transport devices themselves showing the CDW and its axis.

### A-08: 90° assigned to b by polarized Raman

**Claim (verbatim).** "The 90◦ direction is assigned to be approximately along the crystallographic b axis using polarization-resolved Raman measurements (Fig. 1b) [41]." (p. 3)

**Internal evidence.** Fig. 1b shows Ag-mode intensities maximal at 90° in parallel polarization, the standard signature used to find the b axis of 1T′-MoTe2 [41]. But Fig. 1b is labelled Sample M1 (Fig. 1 caption), while 90° refers to the contact directions of Device 1. The text does not say whether polarized Raman was done on Device 1 (or Device 2), nor how the polarization angle was registered to the contact pattern. The stripe direction in the devices is then assumed from STM on another sample, where the modulation wavevector is along b.

**Literature.** [41] not opened (record matches); the method is standard practice in 1T′ TMDs. In epitaxial monolayers the 5b order has its wavevector along b, the Mo-chain direction [C-003], consistent with the paper's assumption.

**Alternatives.** If the assignment in Device 1 were off by 90°, superconducting correlations would lie along the Mo chains (b) and the insulating direction along a, reversing the stated geometry.

**Standard practice.** Characterization data should be taken on the samples that show the effect (P-67).

**Strongest reading.** The method is sound and was demonstrated on Sample M1; its application to the transport devices is not documented in the PDF.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1 caption ("Sample M1"), Fig. 1b, p. 3
- **Would settle it:** Polarized Raman maps taken on Devices 1 and 2 with the contact directions marked.

## Group A summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: A-05, A-07, A-08
- Registry changes made in this phase: none
