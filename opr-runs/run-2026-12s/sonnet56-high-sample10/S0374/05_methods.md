# Phase 5: Methods deep-dive

## Topic 1: One mode, two polarization geometries

**What the paper does.** Fits N3 and N6 separately for E ∥ b (HO) and E ∥ c (VO) and reads the two sets of constants as coupling and anharmonicity along b and along c (Sec. 2.6, Tables S2, S3).

**What standard practice requires.** Polarization selects Raman tensor components, so intensity depends on geometry [C-019]. Frequency and linewidth are properties of the mode. The two geometries should therefore give the same ω(T) and γ(T) for one non-degenerate zone-centre mode, and this is the natural internal check.

**Assessment.** Gap, and the largest one in the paper. N14, N16 and N19 pass the check: their HO and VO ω0 agree to within 0.8 cm⁻¹. N3 fails it, with ω0 differing by 10 cm⁻¹ (48 against 58 cm⁻¹). The simplest readings are that the HO and VO "N3" are different features, or that the HO band contains two (speculation; see Topic 2). Either way their fit constants cannot be compared as one mode seen in two directions.

**Claims affected.** F-02, F-04, F-05, F-06, G-02, G-04, G-05.

**What would close it.** A global fit of both geometries with shared frequencies and widths and free intensities. To test direction dependence of coupling: q-resolved linewidths, measured or computed.

## Topic 2: Raman peak fitting and line shapes

**What the paper does.** Lorentzian fits, and a Breit–Wigner–Fano form for the HO low-frequency band (Figs 4, S3–S5).

**What standard practice requires.** A stated background, stated fit windows, shown residuals, and a test of one asymmetric peak against two overlapping ones before asymmetry is read as interference [C-021] (the overlap test is the reviewer's judgement).

**Assessment.** Gap. The baseline treatment is not described. The Fano fit window changes between 80 and 100 K. At 3.5 K the HO band sits at 48 cm⁻¹ and at 300 K at 56 cm⁻¹, with a 12 cm⁻¹ width maximum between. A single peak was assumed throughout. Sound: raw points with fitted curves are shown at many temperatures, so a reader can see the band shapes.

**Claims affected.** E-02, F-10, F-12, F-14.

**What would close it.** Release the spectra; give the background model, windows and residuals; report the two-peak alternative.

## Topic 3: Anharmonic and coupling model

**What the paper does.** ω(T) = ω0 − δ(·) − λh(T) below T_CDW for N3 and N6, and two-phonon decay above it for N14, N16 and N19 (p. 9, Tables S2, S3).

**What standard practice requires.** One baseline, ω0 − A(1 + 2n), with n at ω0/2, plus a stated coupling term [C-010, C-020].

**Assessment.** Gap. The printed width equation has a sign error and the two groups of modes were evaluated with n and with 1 + 2n respectively (E-07). The extra term has the fixed shape tanh(ħω0/4k_BT), which changes monotonically with temperature, and it is a frequency term only, so nothing fitted accounts for the width maximum near T_CDW; no order-parameter term is included. λ is a frequency shift in cm⁻¹. Sound: the tabulated parameters reproduce the plotted curves (reviewer check), so the fits can be audited.

**Claims affected.** E-06, E-07, F-02, F-03.

**What would close it.** State one model, include an order-parameter term, refit all modes and give covariances.

## Topic 4: First-principles lattice dynamics and the missing coupling calculation

**What the paper does.** PBE relaxation, bands on a 4×16×3 mesh, DFPT phonons with a 1×2×1 supercell (SI, Computational details; Fig. 3).

**What standard practice requires.** Stated q-point coordinates (path conventions as in [C-016]), a path and supercell able to sample the wavevector of interest, convergence tests before interpreting imaginary modes, and, for coupling claims, computed electron–phonon linewidths or matrix elements (the last three are the reviewer's judgement).

**Assessment.** Gap. A 1×2×1 supercell samples only multiples of b*/2 along the chain exactly, so 0.483 b* is interpolated at best. Coordinates of Y2 and M2 are not given. No van der Waals or spin–orbit choice and no convergence test is reported. No electron–phonon calculation exists, although the abstract attributes coupling channels to the calculations. Sound: a full mode table with symmetries is given (Table S1), and most Raman frequencies lie close to calculated ones.

**Claims affected.** B-07, C-02, C-03, C-04, G-01, G-02.

**What would close it.** DFPT electron–phonon calculation on a q mesh containing wavevectors near (0, 0.483, 0), with convergence tests.

## Topic 5: Temperature, laser heating and transition markers

**What the paper does.** 633 nm excitation, backscattering, closed-cycle cryostat, 3.5–300 K (SI, Raman spectroscopy, p. 16).

**What standard practice requires.** Laser power at the sample and a test of local heating (reviewer's judgement).

**Assessment.** Gap. No power is stated. Separately, the dashed lines labelled T_ICDW ~ 61 K in Fig. 7a–d are drawn at about 83, 122, 56 and 53 K (± 3 K), so the figures do not locate the anomalies relative to the transition reliably.

**Claims affected.** F-01, F-09, F-11, F-14.

**What would close it.** State the power, show a power series or anti-Stokes/Stokes ratios, and redraw the markers.

## Topic 6: Thermodynamic and transport characterization

**What the paper does.** Cp (about 3.5–150 K) and four-probe resistance (Fig. 2a,b); PXRD with Rietveld refinement and EDX (Fig. S1).

**What standard practice requires.** Sample mass or molar units, composition, and number of crystals.

**Assessment.** Sound for locating the transition at 61 K. Minor gaps: Cp in µJ/K with no mass, no EDX composition, no crystal count, and the SI's transport range (to 150 K) differs from the plot (to about 315 K).

**Claims affected.** B-01, B-02, B-03.

**What would close it.** Molar heat capacity, composition with uncertainty, sample list.

## Topic 7: Availability and reproducibility

**What the paper does.** Supplementary figures and tables are included. No data or code availability statement was found.

**What standard practice requires.** Spectra, DFT input files and relaxed structure available or on request (reviewer's judgement).

**Assessment.** Gap. The decisive tests (two-peak refits, path coordinates) need the spectra and inputs.

**Claims affected.** E-02, F-02, C-02.

**What would close it.** Deposit spectra, fit scripts and DFT inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Code and analysis description | departs | Topics 3, 7 |
| P-3 | Uncertainties on quantities | departs | Topics 3, 6; B-01 |
| P-4 | Uncertainties carried into ratios | departs | F-04, F-05 |
| P-5 | Shift and temperature calibration | not enough detail to tell | Topic 5 |
| P-6 | Comparison lacking the effect | departs | Topic 1; G-02 |
| P-7 | Analysis choices protected | not enough detail to tell | Topic 2 |
| P-8 | Ordinary alternatives tested | departs | Topic 2; G-02, G-03 |
| P-9 | Evidence proportionate to tier 3 | departs | G-02, G-03 |
| P-10 | Independent support for headlines | departs | complies for B-03; departs for F-04, G-02 |
| P-11 | Abstract matches results | departs | G-01, F-04 |
| P-12 | Values against established limits | departs | A-07, F-03 |
| P-13 | Processing steps described | departs | Topic 2 |
| P-14 | Unprocessed data shown or available | departs | Topics 2, 7 |
| P-15 | Robust to fit choices | not enough detail to tell | Topic 2 |
| P-16 | Same values everywhere | departs | D-02, F-04 |
| P-17 | Numbers recomputable | departs | D-01, E-07; fit curves recompute |
| P-18 | Figures show what text says | departs | F-01, F-11, F-14, C-02 |
| P-19 | Separate data for separate measurements | complies | HO and VO spectra differ (D-04) |
| P-20 | Number of samples stated | departs | Topic 6 |
| P-21 | Effect sizes with uncertainty | departs | F-05 |
| P-22 | Mode and window selection disclosed | departs | F-05; Topic 2 |
| P-23 | Scatter consistent with error bars | not enough detail to tell | F-11 |
| P-24 | Same mode, same frequency and width | departs | Topic 1 |
| P-25 | Selection rules obeyed | departs | D-03 |
| P-26 | One correct anharmonic baseline | departs | Topic 3 |
| P-27 | Asymmetry separated from overlap | departs | Topic 2 |
| P-28 | Path samples the CDW vector | departs | Topic 4; C-02 |
| P-29 | Coupling calculation behind coupling claim | departs | Topic 4; G-01 |
| P-30 | Laser heating excluded | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
