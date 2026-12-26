# Group A: Method and measurement

### A-01: Fluctuation spectrum used for fitting

**Claim (verbatim).** "Each Fourier mode at wavevector q fluctuates independently, with a time-averaged amplitude set by thermal equipartition. In Fourier space, the mean-squared fluctuation spectrum takes the form" (p.17, Eq. 2 (also Eq. 3, S3, S5))

**Internal evidence.** The expression is kBT/(σq² + κq⁴) for the amplitude of a 1D contour with q = n/R. As written it has units of m⁴ (kBT in J, σq² in J m⁻⁴), but the plots are in nm². The plotted numbers for PC follow it with no area or length factor: with κ = 10.8 kBT and σ = 181 mN/m it gives 1.9×10⁻² nm⁻² at q = 1 nm⁻¹, matching the 2×10⁻² read from Fig. 2B. The PC spectrum follows this expression closely from 0.3 to 6 nm⁻¹; a good fit does not make it the spectrum of a contour.

**Literature.** For a contour taken from a closed 3D interface the spectrum is obtained by summing out the transverse direction. Faizi et al. [C-001], which the paper cites, state that it scales as q⁻¹ where tension dominates and q⁻³ where bending dominates, not q⁻² and q⁻⁴. For a planar sheet: (1/L)∫dq_y/2π kBT/(σ(q²+q_y²)+κ(q²+q_y²)²) = (kBT/2σL)[1/q − 1/√(q²+σ/κ)], whose limits are kBT/(2σLq) and kBT/(4κLq³).

**Alternatives.** A TEM image is a projection through the object, not a thin focal section. Rautu et al. [C-002] show that projecting over a finite depth changes the inferred κ (27 to 19 kBT for DOPC). Neither the 1D reduction nor the projection is modelled.

**Standard practice.** Contour analysis normally uses the contour form (or the spherical-harmonic sum) and states the normalisation (P-24). This is needed, not optional: κ and σ are the fit coefficients of this expression. (P-24, P-25)

**Strongest reading.** Eq. 2 is the form for the 2D height field of a flat sheet, up to a missing area factor. It does not describe the measured 1D contour.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p.17 Eq. 2, Figs. 2B, S4; C-001; C-002
- **Would settle it:** Refit every spectrum with the contour (or spherical-harmonic projection) expression with its length factor, in nm².
- **Summary:** The fitted formula is dimensionally wrong and has the exponents of a 2D surface, so the fitted κ and σ are not defined.

### A-02: Wavevector reach gives direct access to κ

**Claim (verbatim).** "Access to wavevectors up to about 6 nm−1, approximately 200-fold beyond the optical diffraction limit, enables direct extraction of bending rigidity κ from short-wavelength shape fluctuations." (Abstract; p.3, p.17)

**Internal evidence.** The upper limit is set by an assumed resolution of about 1 nm (p.17). Frames are blurred with a 1.5 nm Gaussian (p.4, S1). That filter passes a fraction exp(−q²s²) of the power: 0.11 at q = 1 nm⁻¹, 1×10⁻⁴ at 2, 7×10⁻³⁶ at 6. This assumes an untruncated Gaussian followed by a linear edge. S1 gives a 5×5-pixel kernel and no pixel size; a truncated kernel would attenuate less, and thresholding is nonlinear. Doses are 0.46 to 17.5 e⁻/Å² for whole videos (Table S1). For Aβ42 (0.46), 32 frames would give 1.4 e⁻/nm² per frame; the Rose estimate d = 5/(C√n) is 14 to 40 nm for contrast C = 0.3 to 0.1. The frame count is not stated; even with the whole dose in one frame the estimate is about 2.5 to 7 nm.

**Literature.** Keskin and de Jonge report radiation-sensitive proteins in graphene cells keeping features to 0.20 nm⁻¹ (5 nm) [C-009, abstract]. No resolution measurement is offered here.

**Alternatives.** Contour structure at high q can come from shot noise and pixel-scale threshold jitter; Fig. S1 shows the contour running through the grainy halo outside the particle. Nothing excludes this.

**Standard practice.** A measured resolution at the dose per frame, and a noise-only or rigid-particle spectrum (P-7, P-27). Needed for the claim. (P-10, P-16, P-27)

**Strongest reading.** The pipeline computes contour Fourier modes up to 6 nm⁻¹; it does not show that they carry information about the interface.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p.4, p.17, Table S1, Fig. S1
- **Would settle it:** Spectra of a rigid particle of similar size and contrast under the same dose and processing.
- **Summary:** No resolution is measured, and dose and blur estimates indicate information is lost well before 6 nm⁻¹.

### A-03: Size of the gain over optics

**Claim (verbatim).** "approximately 200-fold beyond the optical diffraction limit" (Abstract; p.3 ("two orders of magnitude"))

**Internal evidence.** 6 nm⁻¹ = 6000 µm⁻¹, and 6000/3 = 2000 using the paper's own optical limit of 3 µm⁻¹ (p.3).

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** Recomputation (P-4). (P-4)

**Strongest reading.** The stated limits differ by about 2000-fold.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: abstract, p.3
- **Would settle it:** Correct the factor.
- **Summary:** The paper's two limits give 2000-fold, not 200-fold.

### A-04: Planar modes equal spherical harmonics

**Claim (verbatim).** "In LTEM, by contrast, the accessible wavevectors satisfy qR ≫ 1 for typical particle radii R ∼ 5–100 nm and q ≳ 0.1 nm⁻¹" (p.18)

**Internal evidence.** At the stated lower ends qR = 0.1 × 5 = 0.5. With q = n/R and n ≥ 2 the lowest modes have qR = 2. Particles down to 3 to 4 nm diameter are plotted (Fig. 5a), R ≈ 2 nm.

**Literature.** Faizi et al. [C-001] keep the spherical-harmonic sum for contour spectra (and, for decay rates, call it more accurate than the planar form for all modes); Williamson et al. [C-004] fit the same kind of sum.

**Alternatives.** Low modes, which carry the tension information, are where the sphere and the plane differ.

**Standard practice.** A spherical-harmonic fit, or a stated minimum n for the planar form. (P-4, P-24)

**Strongest reading.** The planar limit holds for mode numbers well above 1, not for the whole range stated.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.17-18, Fig. 5a; C-001
- **Would settle it:** Show κ and σ from spherical-harmonic and planar fits side by side.
- **Summary:** qR is not much larger than 1 for the smallest particles and lowest modes.

### A-05: Surface viscosity negligible

**Claim (verbatim).** "Surface-viscosity contributions, which enter at order ηₛ·q relative to the bulk contribution ∼η, are negligible at large q" (p.18)

**Internal evidence.** A term of order ηₛq compared with η has ratio ηₛq/η, which grows with q; the sentence draws the opposite conclusion from its own scaling.

**Literature.** Faizi, Granek and Vlahovska [C-003], cited by the paper on p.3, report that in-membrane viscous flow dominates bending relaxation for curvature radii below the Saffman-Delbrück length, including submicron vesicles.

**Alternatives.** None needed.

**Standard practice.** None. (P-4)

**Strongest reading.** Static equipartition amplitudes do not depend on viscosity, so κ from amplitudes is unaffected; the dynamic statement is wrong.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.18; C-003
- **Would settle it:** Remove the statement or include membrane viscosity in any dynamic analysis.
- **Summary:** Surface dissipation grows in relative weight with q.

### A-06: Fluctuations are genuine thermal motion

**Claim (verbatim).** "This confirms that measured fluctuations arise from genuine thermal motion rather than instrument noise or beam-induced artefacts." (p.5; premise also p.3)

**Internal evidence.** Each analysed frame averages 0.25 s (p.4). Using the paper's τ ∝ η/(σq+κq³) with prefactor 4, water viscosity, σ = 0.18 N/m and κ = 10 kBT gives τ ≈ 2×10⁻¹⁰ s at q = 0.1 nm⁻¹ and 2×10⁻¹¹ s at 1 nm⁻¹; with σ = 0.012 N/m, κ = 5 kBT, about 1×10⁻¹⁰ s at 1 nm⁻¹. Exposure exceeds τ by about 10⁹, so thermal undulations would average to their mean shape. Viscosity near the windows would have to be about 10⁹ times that of water to change this. Particle motion in liquid cells is often reported to be far slower than in bulk (recollection, not checked here); the paper neither invokes this nor measures a mode relaxation time. Agreement of one κ value does not identify the source of the scatter.

**Literature.** The relaxation law is the standard one [C-003]. Low dose rate is cited as preserving samples [26, 27]; that does not show the recorded frame-to-frame variation is thermal.

**Alternatives.** Shot noise in each frame, threshold jitter at a fixed grey level of 40, specimen motion or rotation changing the projection, and beam-driven motion each produce frame-to-frame contour changes. None is tested by measurement.

**Standard practice.** A rigid-particle control, a dose-rate and exposure series, and temporal autocorrelations (which the paper says are available, p.17) are the normal tests (P-7, P-26). Needed. (P-7, P-9, P-26, P-27)

**Strongest reading.** Contours vary from frame to frame. Their origin is not established, and the timescales argue against thermal equilibrium undulations.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p.4, p.5, p.17 relaxation law; C-003
- **Would settle it:** Spectra of a rigid particle under identical conditions, and amplitude versus exposure time and dose rate.
- **Summary:** Frame averaging is many orders longer than the relaxation times, and noise is not excluded.

### A-07: Liquid thickness at imaged regions

**Claim (verbatim).** "imaging for fluctuation analysis was restricted to regions where t/λ was in the range 0.9–1.1" (p.16)

**Internal evidence.** Fig. S5, the only thickness map, has a colour scale from 2.687 to 3.407 across the whole window: every pixel is above the 1.3 limit the paper uses to exclude thick regions. The supplement says imaging used the blue, thin areas of this map (about 2.8 to 3.0).

**Literature.** Not needed.

**Alternatives.** The map may be from a session not used for analysis; the paper does not say so and shows no other.

**Standard practice.** A map for each analysed region, or the measured values (P-28). (P-5, P-28)

**Strongest reading.** A thickness criterion is stated; the map shown does not meet it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.16, Fig. S5, supplement p.S7
- **Would settle it:** Give t/λ at each analysed particle.
- **Summary:** The only thickness map shown is far above the stated acceptance range.

### A-08: Contour follows the assembly-liquid interface

**Claim (verbatim).** "From each sequence, the assembly-liquid interface was extracted as a closed contour" (p.4; Fig. 1; S1)

**Internal evidence.** A fixed global threshold of 40 on a blurred 8-bit-style frame defines the edge (S1). In Fig. S1 and Fig. S4a the contour runs well outside the dark body, through speckle, with fine spurs; Fig. 3B shows the same roughness. u(θ) reaches about ±12 nm (Fig. S1), comparable to a third of the radius, although Eq. 1 assumes small deformations (p.17). Contrast enhancement, pixel size and how the threshold relates to 32-bit camera data are not stated.

**Literature.** Not needed.

**Alternatives.** A threshold contour of a noisy low-contrast halo records the noise around the grey level.

**Standard practice.** Threshold and blur robustness, and a static-noise test (P-16). Needed. (P-14, P-15, P-16, P-23)

**Strongest reading.** A closed contour is extracted from each frame; that it is the physical interface is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.4, S1, Figs. S1, S4a
- **Would settle it:** Repeat the analysis over a range of thresholds and blur widths and on simulated noisy images of a rigid disc.
- **Summary:** The edge is a fixed-threshold contour in speckle with no robustness test.

### A-09: Species imaged

**Claim (verbatim).** "We imaged PC liposomes, Aβ42, Aβ40, tau oligomers, and PEG-PLA micelles in phosphate-buffered saline using a Liquid Transmission Electron Microscope operated under low-electron-dose conditions" (p.4)

**Internal evidence.** Micrographs are shown for PC, Aβ42 and DOPC only. Aβ40, tau and micelles appear only as fitted values (Figs. 5-7), though Table S1 lists a video and dose for each.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** At least one raw frame and contour per species (P-15). (P-5)

**Strongest reading.** Imaging of PC and Aβ42 is shown; the other three are stated with a dose record.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 1-4, Table S1
- **Would settle it:** Show frames and contours for Aβ40, tau and micelles.
- **Summary:** No micrograph is shown for three of the five species.

### A-10: Identity of the imaged protein objects

**Claim (verbatim).** "Fig. 3A shows an oligomeric Aβ42 assembly imaged by LTEM, with its liquid interface extracted in Fig. 3B." (p.7; Methods p.16)

**Internal evidence.** No independent characterisation of any preparation (size distribution, cryo or negative-stain EM, scattering, spectroscopy) is reported. Objects range from about 4 to 95 nm. Samples are drop-cast on a chip with 0 nm spacers, which can concentrate solutes and salt. The protocol as written dissolves 0.1 mg in 10 µL DMSO and dilutes to 50 µM in PBS.

**Literature.** Stine et al. [56] was opened only as an abstract [C-012], which says assembly state depends on concentration, temperature, pH and ionic strength.

**Alternatives.** Salt or drying aggregates, clusters of smaller species or contaminants could give dark objects of these sizes.

**Standard practice.** Characterisation of the same batch. (P-17, P-23)

**Strongest reading.** A dark object consistent with an assembly is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.16, Fig. 3A
- **Would settle it:** Characterise the batches independently and show blank-buffer images.
- **Summary:** Nothing independent shows the objects are the named oligomers.

## Group A summary

- Verdicts: 0 Supported, 1 Partially Supported, 4 Unsupported, 5 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02, A-06
- Registry changes made in this phase: splits or merges, none
