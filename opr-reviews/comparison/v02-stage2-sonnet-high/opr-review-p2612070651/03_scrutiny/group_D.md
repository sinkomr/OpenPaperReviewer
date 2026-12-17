# Group D: Coherent oscillation and mode assignment

### D-01: fitted period, decay time and phase

**Check.** Fig. 3a (p. 16, viewed at 300 dpi): the residual shows a first positive lobe of about +0.04 at ~0.03 ps, a minimum of about -0.03 at ~0.27 ps, a maximum of about +0.012 at ~0.65 ps, a minimum near 1.0 ps and weak structure to ~2 ps, i.e. about 1.5-2 resolvable cycles. Recomputed: 1/0.7159 ps = 1.397 THz = 46.6 cm^-1. The period is clearly visible in the raw trace (Fig. 2b, and in the three fluence traces of Supp. Fig. 7a), so ~0.7 ps is established. The decay time and especially the phase come from a model with a stated background Abg[1 − exp(−t/τbg)] but with τbg, A and the definition of time zero unstated (Methods p. 27-28); the fitted background in Fig. 3a drops to about -0.065 within the response time and then declines slowly to -0.08 at 3 ps, which a single exponential plus constant does not obviously describe; the quoted uncertainties are statistical fit errors only. The background step is assumed to be as fast as the 30-fs response; the data themselves rise over ~0.1-0.25 ps, and the residual's first lobe (which sets φ) exists only because of that assumption. With 1.5-2 cycles and this model dependence, a ±4.6° phase error is optimistic.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** τbg, A, t0, the fit for a finite background rise time, and the phase obtained for several background models and fit windows.
- **Basis:** paper: Fig. 3a, Methods p. 27-28, Supp. Fig. 7a
- **Summary:** A ~0.7 ps oscillation is visible; τ and φ depend on an unreported, fast-step background model.

### D-02: FFT shows a single well-defined frequency

**Check.** Fig. 3b: peak amplitude about 0.35 at 1.4-1.5 THz (±0.1 read), with secondary features of 0.2 at about 0.5, 1.0 and 2.0 THz and a broad base from 0.5 to 3 THz. The window is 3 ps, giving a frequency resolution of about 0.33 THz (1/3 ps), so the line width of ~1 THz is essentially set by the damping (τ ≈ 0.4 ps gives ~0.8 THz) and the window; the spectrum is of the residual after subtracting a fit, not of raw data, and cannot independently confirm the fit. "A single, well-defined frequency" overstates a broad peak with comparable shoulders; the dominant component near 1.4-1.5 THz is real.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; Methods p. 27
- **Summary:** The FFT peaks at ~1.4-1.5 THz but is broad (resolution ~0.33 THz) with 0.2-amplitude shoulders.

### D-03: acoustic deformations cannot account for 1.4 THz

**Check.** The argument considers q → 0 strain only (longitudinal strain wave, macroscopic shear), whose frequencies are in the GHz range: for a 100 nm film, v/(2d) = 5880 m/s / 200 nm ≈ 29 GHz (calculated here), so that part is correct. It does not consider acoustic phonons at finite wavevector that become zone-centre modes of the charge-ordered supercell: the superlattice reflections at half-integer L show a doubled periodicity along c, and with the paper's own velocity and c = 25.11 Å the zone-boundary scale is v/(2c) ≈ 1.17 THz (linear-dispersion upper bound, calculated here), the same range as 1.4 THz. Zone-folded acoustic modes are therefore not excluded by the frequency argument; whether they modulate the superlattice intensity is a symmetry and structure-factor question the paper does not address.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** a phonon dispersion (calculation or inelastic data) for YbFe2O4 in the charge-ordered state.
- **Basis:** paper: pp. 16-17; calculation v/(2d), v/(2c) from the paper's Vs, c
- **Summary:** q→0 acoustic modes are GHz as stated; zone-folded acoustic modes near 1 THz are not considered.

### D-04: in-plane anti-phase shear of the Fe sheets, by analogy with van der Waals shear modes

**Claim (verbatim).** "This frequency correspondence suggests an optical-phonon-like shear motion within the W layer, involving coherent, time-dependent, anti-phase displacements of the Fe2+-rich and Fe3+-rich sheets away from their static, charge-ordered registration, δ." (p. 17)

**Internal evidence.** The identification rests on one coincidence of frequency (46.6 cm^-1) with interlayer shear modes of graphite (43 cm^-1) and MoS2 (32 cm^-1). No Raman, infrared, inelastic or calculated spectrum for YbFe2O4 is given, and no structure-factor calculation shows that this displacement pattern modulates the (1/3 1/3 14.5) intensity as observed.

**Literature.** I read the comparison sources. [C-008] reports ~43 cm^-1 in bulk graphite and [C-007] reports ~32 cm^-1 in bulk MoS2: the numbers are right. Both are rigid-layer shear modes between layers held by weak van der Waals forces ([C-007]: "weak interlayer restoring vdW force"; [C-012], from which the 100 cm^-1 boundary is taken, treats "layers move essentially as rigid units as a consequence of the strong covalent bonds ... as opposed to the weak van-der-Waals interactions keeping layers together"). In YbFe2O4 the Fe3+-rich and Fe2+-rich sheets are the two halves of one W layer of edge-sharing FeO5 bipyramids (the paper, p. 5-6); the restoring force between them is covalent and not weak, so a frequency match with vdW shear modes has no mechanical basis. The paper's other reference for the frequency, [C-005] (abstract), reports a "charge-density-wave collective excitation" at 0.85-1.15 THz in LuFe2O4 (hardening on cooling); the paper cites it as consistent with coupling to charge order, but it is also a candidate for the origin of the mode itself, an electronic collective mode rather than a phonon.

**Alternatives.** (i) A collective mode of the charge-ordered state (the 0.85-1.15 THz excitation of [C-005]); (ii) a zone-folded acoustic phonon (D-03); (iii) a c-axis breathing-type motion (D-07); (iv) an optical phonon of the Yb-O spacer layers. The paper tests none of these against the data.

**Standard practice.** Mode assignment in coherent-phonon work uses a measured or calculated phonon spectrum and the symmetry of the mode (P-26), here a Raman or terahertz spectrum of the film or the structure's A'-symmetry shear modes from a lattice-dynamics calculation. None is supplied. The phrase "suggests" is hedged, but the following paragraphs use the assignment as established ("therefore reflects uIS alone", D-09).

**Strongest reading.** A damped ~1.4 THz oscillation of the superlattice intensity exists; its frequency is in the range of low-frequency modes of layered solids and of the THz excitation of LuFe2O4; the in-plane shear identification is a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Would settle it:** a Raman or THz spectrum of the film at 300 K together with a lattice-dynamics calculation of the A'-symmetry modes and the structure-factor change of (1/3 1/3 14.5) for each.
- **Basis:** paper: p. 17; C-007; C-008; C-012; C-005
- **Summary:** The vdW shear-mode comparison has frequency but no mechanical or spectral basis for sheets bonded in one W layer; a THz CDW mode of LuFe2O4 is a rival candidate.

### D-05: the 1.4 THz oscillation is consistent with a phonon that follows, not drives, charge-order melting

**Claim (verbatim).** "A coherent oscillation at ~1.4 THz in the … reflection is consistent with a phonon mode that follows, not drives, charge-order melting." (Abstract)

**Internal evidence.** Shown: a damped oscillation of the superlattice intensity at 1.40 ± 0.03 THz (the uncertainty is ±13.2 fs of 715.9 fs, i.e. ±1.8%) starting at pump arrival, in the raw and in the fluence-dependent data (Supp. Fig. 7). Not shown: the identity of the mode (D-04), the exclusion of a c-axis breathing motion (D-07), that η does not itself oscillate (D-09), and the model-independence of the phase (D-10). "Follows, not drives" rests on the order of events: the fast change of the in-plane SHG (taken as η, C-04) precedes the oscillation, whose first lobe starts within the response time. Because the oscillation is present in the same intensity that is also taken to measure η, it is not independently shown to follow rather than accompany it.

**Literature.** DECP theory [C-004] (abstract): after fast excitation the nuclear coordinates of A1 modes are displaced and oscillate about the new equilibrium with cos ω0t dependence; the paper's use is in line with it for a mode of the right symmetry. A coherent mode launched by charge-order melting and not modulating the charge order has precedent in a manganite, shown with resonant diffraction [C-006]; that work needed a resonant measurement to separate the two contributions, which this paper does not have (C-04).

**Alternatives.** An amplitude-type collective mode of the charge order itself (the 0.85-1.15 THz excitation of LuFe2O4 [C-005]) would oscillate the order, so would "drive" in the sense of being part of it; zone-folded acoustic or optical phonons launched by lattice heating would "follow" but are not in-plane shear; both fit "a phonon that follows" only for the second.

**Standard practice.** Mode identity, symmetry, a second observable (for example the SHG spectrum at 1.4 THz, D-09) and the dependence of the phase on t0 and background (D-10).

**Strongest reading.** A damped ~1.4 THz coherent oscillation of the superlattice intensity is excited promptly with a cosine-like phase, consistent with displacive excitation of a mode by a sudden change of the electronic state; the oscillating coordinate and its relation to the charge order are not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Would settle it:** a calculated or measured spectrum of the candidate modes, the structure-factor response of (0 0 9) and (1/3 1/3 14.5) to each, and a spectral analysis of the SHG trace at 1.4 THz.
- **Basis:** paper: Fig. 3a-b, Supp. Fig. 7a; C-004; C-006; C-005
- **Summary:** A prompt ~1.4 THz, cosine-like oscillation is shown; that it is a shear phonon that follows rather than drives the order is inferred, not established.

### D-06: no oscillation in the (0 0 9) reflection

**Check.** Position: Fig. 2a samples the first 3 ps at ~0.12 ps steps (reading ±0.03 ps) and shows no oscillation within the ±0.3e-3 Å^-1 band; but the peak position responds to the average c-axis lattice constant, not to the displacement of Fe sheets within the cell, so it is the wrong channel for a breathing motion. Intensity and width: they are shown in Supp. Fig. 4b,d only from -5 to 50 ps at a spacing of about 1 ps up to 10 ps and about 2 ps beyond (reading ±0.3 ps), per-point uncertainties of about ±2.5% (Supp. Fig. 4b, text: 2-3%), mean magnitudes <0.3%. A 0.716 ps period cannot be resolved with 1 ps sampling (Nyquist limit 0.5 THz), and with a decay time of about 0.4 ps only one or two points would fall inside the oscillating window; the statement "over the same time window" is therefore supported only for the position channel. If finer-step intensity data exist they are not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** the (0 0 9) intensity and width at ≤0.1 ps steps over 0-3 ps, with error bars.
- **Basis:** paper: Fig. 2a; Supp. Fig. 4b-d; Supp. Note 3 (p. 9)
- **Summary:** Position shows no oscillation; intensity and width are shown only at ~1-2 ps spacing, which cannot resolve 0.72 ps.

### D-07: (0 0 9) excludes breathing and identifies in-plane shear

**Claim (verbatim).** "This excludes breathing-type motion of comparable amplitude and identifies in-plane shear as the oscillating coordinate." (p. 17)

**Internal evidence.** Argument: (0 0 9) has h = k = 0 so it is blind to in-plane displacement, and l = 9 makes it "appreciably sensitive" to a breathing motion along c, so the absence of change in it excludes breathing. No structure-factor calculation is shown for either reflection. Order-of-magnitude estimate, mine: for (1/3 1/3 14.5), |q∥| = (4π/√3a)·(1/√3) = 1.22 Å^-1 and q_z = 2π × 14.5/25.11 = 3.63 Å^-1; the oscillation amplitude is ΔI/I ≈ ±0.03 to ±0.04 (Fig. 3a). If ΔI/I ≈ 2 q·u (maximum phase sensitivity), the displacement is u_z ≈ 0.03/(2 × 3.63) = 0.004 Å for a c-axis motion, or u∥ ≈ 0.012 Å for an in-plane one. The same c-axis displacement acting on (0 0 9) (q_z = 2π × 9/25.11 = 2.25 Å^-1) would give at most ΔI/I ≈ 2 × 2.25 × 0.004 ≈ 1.9%, below the per-point uncertainty of ±2.5% and not resolvable at 1 ps spacing (D-06). A breathing motion of the displacement needed to explain the superlattice signal is therefore not excluded by (0 0 9). This is an order-of-magnitude estimate under equal structure-factor phase sensitivity, not a bound; the real sensitivity could be lower or higher, which is why a calculation is needed. The "comparable amplitude" wording hides that comparable displacement gives a smaller relative signal in (0 0 9).

**Literature.** None.

**Alternatives.** A c-axis breathing-type or Yb-O spacer motion of ~0.004 Å, invisible in (0 0 9); an in-plane motion is one of the two options, not the only one.

**Standard practice.** A structure-factor calculation of both reflections for each candidate eigenvector, with the detection limit stated (P-26).

**Strongest reading.** The (0 0 9) position shows no oscillation, as expected for any motion that does not change the average c lattice constant; this does not discriminate in-plane shear from breathing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Would settle it:** structure-factor calculations for (0 0 9) and (1/3 1/3 14.5) for shear and breathing displacements, and (0 0 9) intensity data with sub-100-fs steps.
- **Basis:** paper: p. 17, Fig. 3a, Supp. Fig. 4b; reviewer estimate shown above
- **Summary:** (0 0 9) sensitivity is asserted, not computed; a c-axis displacement large enough for the superlattice signal gives under 2% in (0 0 9), below its error bar.

### D-08: displacive excitation model

**Check.** From F = ½aη² + ½KuIS² + g(η0 − η)uIS, setting ∂F/∂uIS = KuIS + g(η0 − η) = 0 gives uexc = −g(η0 − η)/K, as stated; at η = η0 the coupling vanishes and uIS = 0, consistent with the text. The construction is the standard DECP picture [C-004] with a bilinear coupling to the electronic order parameter. It is a phenomenological scheme: g, K and the size of η0 − η are not estimated, and the model is not fitted to the data; it is accurate as a derivation and qualitative as an explanation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The stated uexc follows from the given free energy; the model is qualitative and unparametrized.

### D-09: the oscillation is uIS alone, with no η oscillation

**Claim (verbatim).** "The oscillation observed in the (1/3 1/3 14.5) reflection therefore reflects uIS(t) alone, without any accompanying oscillation of η." (p. 18)

**Internal evidence.** Support: the SHG trace (Fig. 2c) is smooth after ~1 ps with wiggles of about ±0.02 against a step of 0.25-0.35, so a 1.4 THz oscillation of the SHG intensity of the same relative size as in the superlattice (±0.03-0.04 on a 0.065-0.08 step, i.e. roughly half the step) would be about ±0.12 and is not seen; the 100-fs response reduces a 1.4 THz signal by only ~7% (exp[-2(π f σ)²] with σ = 42 fs, calculated here). No spectrum or fit of the SHG trace is given. The inference then needs that the SHG measures η (C-04), that the oscillating quantity in the superlattice is a displacement (D-04, D-07) and that η has no component the SHG d11 is blind to (the paper itself says the superlattice and SHG are "not equally sensitive", p. 20). The paper's own picture (Fig. 3c) has the oppositely charged sheets laterally offset by the registration δ in the ordered state, and the polarization is tilted from c (p. 7); a relative lateral shift of the sheets would be expected to change the in-plane dipole component and so the d11 SHG at 1.4 THz as well. The claim that SHG is "comparatively insensitive to uIS(t)" (p. 21) is asserted and not tested (no calculation, no spectrum).

**Literature.** [C-006] separated charge-order and lattice contributions with resonant diffraction and a statistical comparison (fit with adjusted R² of 0.66 and 0.07, FFT of each); the present paper has no equivalent for its two probes.

**Alternatives.** An oscillation of an electronic coordinate invisible to d11 SHG, such as the inter-sheet correlation, the very quantity the paper later says decays on its own (E-04/E-07), or the collective mode of [C-005].

**Standard practice.** A Fourier analysis of the SHG trace with a noise estimate, and a resonant-energy diffraction measurement (P-9, P-23).

**Strongest reading.** The in-plane SHG shows no 1.4 THz oscillation larger than about ±0.02 of ΔI/I (visual); the superlattice oscillation is therefore not accompanied by a comparably large relative oscillation of d11. That it is a pure displacement is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Would settle it:** a quantitative spectrum of the SHG residual with its noise level, and resonant and off-resonant diffraction at the Fe K edge.
- **Basis:** paper: Fig. 2c, Fig. 3a, p. 18-21; C-006
- **Summary:** SHG shows no comparable oscillation by eye; pure-displacement identification depends on SHG being the η probe and on unquantified insensitivity.

### D-10: phase close to the cosine limit supports the displacive assignment

**Claim (verbatim).** "The phase obtained from fitting the oscillation residual, φ = 26.6 ± 4.6° (Methods), lies close to the cosine limit (φ = 0°) and well away from the sine limit expected for an impulsively driven mode (φ = 90°), providing independent support for the displacive assignment." (p. 19)

**Internal evidence.** φ = 26.6° corresponds to a time shift of 26.6/360 × 715.9 fs = 53 ± 9 fs, comparable to the 30-fs response and to the ~100-fs SHG rise (sizes of the background step the model assumes; D-01). A driving force with a finite exponential rise time τr gives a lag φ ≈ arctan(ωτr): with ω = 8.78 rad ps^-1, φ = 26.6° corresponds to τr ≈ 57 fs, so the phase can arise from a displacive force with a ~60 fs rise and moves toward 40-45° for the ~100-fs rise implied by the SHG; it also depends on where t0 is set (XFEL jitter is quoted at ~7 fs, t0 is not defined) and on the assumed background (D-01). The statistical ±4.6° covers none of this.

**Literature.** [C-004] (abstract): DECP gives cos(ω0t) with t = 0 at the pump peak for A1 modes in absorbing solids; [C-009] (abstract): coherent-phonon generation is described by two Raman tensors with a shared real impulsive part and different imaginary parts, so a mixture of the two contributions gives an intermediate phase (the reviewer's reading of the abstract; the abstract does not state a phase for resonant excitation), which would apply here with 1.55 eV light into an absorption band; a cosine-like phase alone then does not identify a displacive process.

**Alternatives.** Impulsive excitation by resonant Raman processes (intermediate phase); finite-rise displacive excitation.

**Standard practice.** Report the phase with its dependence on t0 and on the background model, and a mode symmetry consistent with DECP (P-25).

**Strongest reading.** A cosine-like phase (about 27°, model-dependent) is what displacive excitation by a fast electronic change predicts; it adds some support for a displacive process but is not independent of the background model and does not exclude a resonant impulsive component.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** the phase for different background models and a t0 determined independently, ideally for a second reflection or a different fluence.
- **Basis:** paper: Fig. 3a, p. 19; C-004; C-009
- **Summary:** A ~27° phase is consistent with displacive excitation with a ~57 fs rise, but depends on t0 and background and does not exclude resonant impulsive excitation.

## Group D summary

- Verdicts: 1 Supported, 7 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-07, D-09 (D-05), D-05 (F-01)
- Registry changes made in this phase: none
