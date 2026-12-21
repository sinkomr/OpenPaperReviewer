# Phase 5: Methods deep-dive

## Topic 1: The polarization-resolved photocurrent measurement

**What the paper does.** A 405 nm laser (2.412 mW) is focused at normal incidence through a ×50, 0.5 NA objective; a quarter-wave plate is rotated through φ; the beam is chopped at 133 Hz and the short-circuit current between two Pt strips is read by a current preamplifier and lock-in (p. 12). The current is recorded at 13 values of φ per scan (Figs. 2d, 3c) and decomposed into "I_CPGE" and "I_linear"; this is repeated for detection directions θ in 15° steps (Fig. 2e) and for poling fields (Fig. 3d).

**What standard practice requires.** A stated fit function separating the helicity-odd term (sin 2φ) from the linear-polarization terms (sin 4φ, cos 4φ) and the constant, one definition of the circular term, and the raw scans or their residuals. [C-001] extracts the circular part as proportional to sin 2φ and the linear part by subtraction; [C-005] defines I_CPGE as the difference between the two helicities.

**Assessment.** Sound in its instrumentation and in showing four raw φ scans with fitted curves, in which the helicity-odd term is evident by eye and far above the error bars. Gap in the description: the fit function is not given; I_CPGE is not defined, and Fig. 2e plots about twice the fitted amplitude while Fig. 3d plots the amplitude; "I_linear" is undefined; the error bars are unexplained; the spot size and its position relative to the electrodes are not given, and although the text speaks of scanning microscopy no map is shown; the text gives θ from 0° to 180° and the figure 0° to 360°. None of these changes the sign or direction of the effect; they limit how far the amplitudes can be compared between devices and figures.

**Claims affected.** D-02, D-03, D-04, E-04, E-07 (all stand); D-05 (precision of "exactly").

**What would close it.** The fit function with all fitted coefficients per scan, one definition of I_CPGE, the photocurrent maps, and the spot size.

## Topic 2: Controls that separate a magnetic from a lattice origin of the CPGE

**What the paper does.** None is reported. The CPGE is measured on one film type in its cycloid state at room temperature, and its direction and its reversal on poling are compared with expectations for p-wave spin polarization (pp. 4–5).

**What standard practice requires.** A comparison in which the claimed contribution is absent while everything else is kept. For the precedent in NiI2, [C-002] follows the signal through the magnetic transition and works in a single helix domain. For BiFeO3 the lattice is polar and gyrotropic by itself, and [C-001] shows that a helicity-dependent photovoltaic response of the same film type at the same wavelength is allowed by the crystal tensor, perpendicular to the polarization.

**Assessment.** Gap, and the one that matters most. The two observations offered as characteristic are both required by symmetry of any photocurrent tied to the film's structure: the direction ∓[010] by the average mirror symmetry of the two-domain pattern, the sign reversal by the 180° rotation that relates the two poled states. The design therefore cannot tell the claimed effect from the lattice effect. A cited source reports, for the cycloid state, a CPGE attributed to crystal gyrotropy [C-005].

**Claims affected.** D-01, D-05, D-06, E-06, E-09, F-02, F-03, F-04, F-05.

**What would close it.** Any of: the same measurement on a BiFeO3 film with the same domain pattern and no cycloid (larger strain or reduced thickness); the temperature dependence toward TN; tensor predictions for both mechanisms in a geometry where they differ (at normal incidence they share one axis, in the two-domain average and, through the mirror plane containing P and the film normal, within each domain); the photon-energy dependence against a calculated CPGE spectrum.

## Topic 3: The symmetry argument connecting the cycloid to a photocurrent direction

**What the paper does.** It assigns to each domain a vector σ⊥ normal to the cycloid plane, adds the two, and predicts the CPGE along the sum, [010] (pp. 3–4, Fig. 2b; Fig. 3a after poling).

**What standard practice requires.** A response tensor derived from the magnetic (or spin) point group of each domain, giving the current direction for each helicity; [C-002] states the required light and detection directions in those terms.

**Assessment.** Gap. The spin polarization is odd in k and has no net direction, the sign of σ⊥ depends on the arbitrary direction of q, and the signs drawn are not related to P and the labelled q by one rule (C-04). The axis obtained, ±[010], is nevertheless the one the mirror symmetry of the two-domain pattern requires, and its reversal on poling follows from the 180° rotation relating the poled states (E-03). The crystal directions in the text have lost their overbars, so the argument cannot be followed from the text alone. The spin-group argument for the existence of odd-parity polarization (B-01) is sound; it is the step from there to a photocurrent direction that is missing.

**Claims affected.** C-04, D-05, E-03.

**What would close it.** The tensor analysis, with the SOC needed to couple light helicity to spin stated explicitly, for a single domain and for the two-domain average.

## Topic 4: PFM and NV characterization of the sample

**What the paper does.** One lateral PFM image (Fig. 2a) and NV images of one region with a domain wall, before and after poling (Figs. 2b, 3a); NV stand-off 47.7 ± 1.3 nm, bias 2 mT, NV axis angles with uncertainties (p. 12).

**What standard practice requires.** PFM and NV on the same area, vertical PFM to fix the domain variants, the cycloid period from the image, and PFM again after poling; [C-006] does all of these for the same film type.

**Assessment.** Sound as far as it goes: the stand-off and NV orientation are quoted with uncertainties, the stripe pattern and the two cycloid orientations are those established for BiFeO3 on DyScO3, and the three NV panels are separate scans. Gaps: no scale bar or vertical PFM in Fig. 2a; no statement that PFM and NV are co-located; no period, line cut or Fourier transform; a colour scale labelled as a field in gauss in one figure and as an iso-B signal in the other; no PFM after poling; pixel sizes of 12 to 20 nm against a 63 nm period. The handedness of the cycloid is not measured by any of this.

**Claims affected.** C-01, C-02, C-03, E-01, E-02, E-03.

**What would close it.** Co-located PFM and NV with Fourier analysis, and a handedness-sensitive probe if the handedness is to be claimed.

## Topic 5: Poling, replication and uncertainties

**What the paper does.** An in-plane pulse of "∼ 300 kV/cm" from a source meter; one ± pair (Fig. 3c), one loop with seven fields per branch (Fig. 3d), one there-and-back NV sequence (Fig. 3a). Error bars are drawn in Figs. 2d, 2e and 3d.

**What standard practice requires.** The number of films, devices and cycles; what one error bar represents; the gap, voltage and pulse length; the ferroelectric loop of the device.

**Assessment.** Gap in reporting. The effect sizes are large relative to the drawn error bars (remanent I_CPGE ≈ +41 ± 6 and −44 ± 10 pA), so the sign reversal is not in doubt for the device shown. What is not known is how many devices and cycles behave this way, what the error bars mean, and what the coercive field is; the loop said to correlate with the CPGE loop is not shown. The guide curves in Figs. 2e and 3d are not fits and miss several points by more than the error bars.

**Claims affected.** E-01, E-05, E-07, E-08.

**What would close it.** Cycle and device counts with all loops overlaid, the definition of the error bars, and the polarization loop of the same device.

## Topic 6: The spin-spiral DFT

**What the paper does.** FLAPW calculations in FLEUR with the generalized Bloch theorem for q = (−0.0045, 0.0045, 0), cutoffs and k-meshes stated; SOC added to first order (p. 11); ⟨Sz⟩ maps and four valence bands shown (Fig. 1).

**What standard practice requires.** The exchange-correlation functional, any Hubbard U, the structure, the gap; convergence of the small quantities at issue; and a reference calculation without the spiral. The benchmark for the spin-spiral method is ref. 41 of the paper [C-012], whose record was confirmed but whose text was not opened, so this standard is the reviewer's unverified judgement.

**Assessment.** Sound in its choice of method: the generalized Bloch theorem is the appropriate way to treat a 63 nm spiral without a supercell, the stated q reproduces the known period, and the odd parity and its reversal with chirality come out as symmetry requires. Gaps: functional and U are not stated, and for BiFeO3 the valence-band energies depend on U; no q = 0 calculation isolates what the spiral contributes; the quoted 100 meV does not match the two highest bands of Fig. 1e; which of "the two spin-split top-most valence bands" Fig. 1c,d maps, and the units of ⟨Sz⟩, are not given; first-order SOC is applied to shifts (10 to 20 meV) comparable to the effects discussed.

**Claims affected.** B-03 (stands), B-05, B-06, B-07.

**What would close it.** Functional, U and structure; the q = 0 bands with spin character; band-difference and ⟨Sz⟩ plots with and without SOC.

## Topic 7: Consistency between theory and experiment

**What the paper does.** It places the DFT result (odd-parity ⟨Sz⟩ in valence bands 0.1 to 0.6 eV below the valence-band top) beside the CPGE at 405 nm (3.06 eV) and treats the second as a probe of the first.

**What standard practice requires.** A quantity computed and measured in common: a CPGE tensor or spectrum from the band structure, or at least an estimate of the expected photocurrent and its direction.

**Assessment.** Gap. No quantity is computed that the experiment measures, and none is measured that the theory computes. The spin splitting is not measured; the CPGE is not calculated; the photon energy excites transitions across the gap from many valence bands, and which transitions would carry the odd-parity spin information is not discussed. The abstract's "combining ... we find a ... spin splitting of approximately 100 meV" joins the two without a bridge.

**Claims affected.** B-06, F-03, F-05.

**What would close it.** A first-principles CPGE (injection-current) calculation with SOC for the cycloid and for the collinear polar state, compared in sign, direction and photon-energy dependence with the data.

## Topic 8: Availability

**What the paper does.** Data "available from the corresponding author on reasonable request" (p. 12); FLEUR is cited; no input files, analysis code or supplementary material.

**What standard practice requires.** Deposited data and inputs for the main results (C-AVAILABILITY card).

**Assessment.** Gap of the ordinary kind. It matters here more than usual because the fit function, the DFT settings and the raw maps are not in the paper either.

**Claims affected.** None directly.

**What would close it.** A repository with the φ scans, maps, NV images and DFT inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Code and analysis detail | departs | Topics 1, 6, 8; B-03 |
| P-3 | Uncertainty stated | departs | B-05, E-01; Topic 5 |
| P-4 | Uncertainty propagated | departs | D-05; Topic 1 |
| P-5 | Calibration described | not enough detail to tell | C-02; Topic 4 |
| P-6 | Control comparison | departs | D-06, E-06, B-06; Topic 2 |
| P-7 | Protection against expectation | not enough detail to tell | C-03; Topic 3 |
| P-8 | Alternatives tested | departs | D-05, D-06, E-06, F-03; Topic 2 |
| P-9 | Processing steps described | departs | D-03, D-04, C-02; Topic 1 |
| P-10 | Unprocessed data shown | complies | D-02, E-04 (four raw φ scans); Topic 1 |
| P-11 | Robustness to processing | not enough detail to tell | Topic 1 |
| P-12 | Evidence matches tier-3 claims | departs | D-05, D-06, E-06, F-02 to F-05 |
| P-13 | Independent lines of evidence | departs | D-06, F-02, E-08 |
| P-14 | Conclusions matched to results | departs | F-01, F-05, F-06, E-09 |
| P-15 | Values beyond established limits | departs | B-06 (100 meV against ≈ 20 meV for a 63 nm spiral, not discussed) |
| P-16 | Same samples and values everywhere | departs | A-01, C-04, E-03, D-03 |
| P-17 | Numbers recomputable | departs | A-07 (q agrees); B-05, C-04, E-07 (disagree) |
| P-18 | Figures show what the text says | departs | B-05, B-07, C-01, C-02, E-08 |
| P-19 | Separate panels, separate data | complies | D-02, E-02; Topic 4 |
| P-20 | Sample size stated | departs | E-05; Topic 5 |
| P-21 | Effect sizes with uncertainties | complies | D-02, E-04, E-07 |
| P-22 | Analysis choices disclosed | departs | E-05; Topic 5 |
| P-23 | Scatter fits the measurement | not enough detail to tell | D-04, E-07; Topic 5 |
| P-24 | Lattice CPGE separated | departs | D-01, D-05, D-06, E-06, F-03; Topic 2 |
| P-25 | Control without magnetic order | departs | D-06, E-06, F-03; Topic 2 |
| P-26 | φ decomposition defined | departs | D-03, D-04; Topic 1 |
| P-27 | Tensor prediction derived | departs | C-04, D-01, D-05, E-06; Topic 3 |
| P-28 | Co-located PFM and NV | not enough detail to tell | C-01, C-02, E-01, E-02; Topic 4 |
| P-29 | Period and handedness measured | departs | C-02, C-03, E-03, F-04; Topic 4 |
| P-30 | DFT settings and q = 0 reference | departs | B-03, B-05, B-06; Topic 6 |

## Effect on verdicts

No verdict changed in this phase. Phase 7 later changed C-04, D-05 and E-03 (see 07_verification.md); Topics 2, 3 and 6 above were updated to match.
