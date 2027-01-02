# Methods deep-dive

## Topic 1: Harmonic measurement and coefficient extraction

**What the paper does.** Records charge and end displacement at 1 Hz, Fourier-separates 1f and 2f (S10), plots them against G (Fig. 3D, S11) and tabulates w (Table S1).

**What standard practice requires.** A stated extraction rule, fit, residuals and uncertainties [checklist cards C-PROCESSING, C-UNCERTAINTY].

**Assessment.** Gap. Frequency separation is sound and the traces agree with the plotted amplitudes. The step from amplitudes to w is not described and does not reproduce: the 2f amplitude scales as about G^2.7 to G^3, the drawn fit curves are not pure parabolas, and no constant w follows. For G = G0 sin ωt, P = µG + wG² gives a 2f amplitude wG0²/2, a factor the paper does not address. The 1f points also depart from a straight line in places.

**Claims affected.** A-04, A-05, D-03, D-04, D-05, E-07.

**What would close it.** Raw records, the extraction script, per-sample power-law fits with exponents and uncertainties.

## Topic 2: Gradient, charge and phase calibration

**What the paper does.** G = 3w(L)/L² (1 - x/L) (M7.1), laser displacement, charge amplifier, P = Q/S.

**What standard practice requires.** Geometry, electrode position, amplifier settings and calibration stated [checklist card C-UNCERTAINTY].

**Assessment.** Gap. L, width, electrode position, S and amplifier time constants are not given. From the quoted displacements (about 10 µm at G0 = 0.14, 100 µm at 1.43) L would be about 14.5 mm if G is quoted at the clamp (inference: x = 0); the electrode-average gradient would then be lower and µ and w correspondingly higher. In digitized traces the 1f charge leads displacement (or its inverse) by about 23-39°, where a quasi-static response is at 0° or 180°; a charge-amplifier high-pass near 1 Hz would do this and would attenuate 1f more than 2f (hypothesis; falsified if a frequency sweep shows flat amplitude and phase around 1 Hz).

**Claims affected.** B-06, D-03, D-04.

**What would close it.** Stated geometry and filter settings; calibration on a reference piezoelectric or capacitor; frequency sweep.

## Topic 3: Mechanical boundary conditions and stretching

**What the paper does.** DMA850 cantilever with one end clamped and the other driven (S8); assumes a neutral plane at mid-thickness.

**What standard practice requires.** Showing that the fixture does not put the beam in tension at the drive used; this is unverified judgement (P-19).

**Assessment.** Gap (hypothesis). If the driven clamp restrains axial motion, the mean axial strain is about 0.6 (δ/L)². Derivation: deflection w(ξ) = δ(3ξ² - ξ³)/2, strain = (1/2L)∫w_x² dx = (δ²/2L²)∫0..1 (3ξ - 1.5ξ²)² dξ = 0.6 (δ/L)². With δ = 100 µm, L = 14.5 mm: 2.9e-5. With E = 150 GPa and |d31| = 60-80 pC/N (assumed, not reported): peak charge density E d31 ε = 260-340 µC/m², which is a 2f amplitude of about 130-170 µC/m² (half the peak), against 175 measured. It scales with δ², flips with poling and vanishes above Tc, so the ac-bd / ad-bc test cannot separate it from the claimed term. It does not by itself give the observed G^3 or thickness dependence, and it scales down with any axial compliance of the clamps. Falsified if the 2f signal is unchanged on an axially free fixture or with a bonded strain gauge showing no 2f mid-plane strain.

**Claims affected.** A-04, B-03, D-04, D-09.

**What would close it.** Axially free support; strain gauges on both faces.

## Topic 4: Samples, poling and controls

**What the paper does.** Ceramics of four thicknesses, poled upward; topology slabs; PMN-PT.

**What standard practice requires.** Poling conditions, d33, number of specimens, and a null control [checklist cards C-CONTROLS, C-STATISTICS].

**Assessment.** Gap. Poling field and d33 are not given, one specimen per thickness appears to be used, and no unpoled specimen is shown. The above-Tc measurement is a good control and is shown.

**Claims affected.** D-06, D-09, E-06.

**What would close it.** Unpoled and reverse-poled controls; replicates.

## Topic 5: Model and electrostatics

**What the paper does.** Minimizes Eq. 1 with P(z) free and no electric energy.

**What standard practice requires.** Gauss's law and electrode boundary conditions [C-004].

**Assessment.** Gap: see B-02 (with D continuity the h² term is multiplied by about -2ε0εb/χ). The algebra within the paper's assumptions is correct (B-01).

**Claims affected.** B-02, B-03, D-05.

**What would close it.** Solve with D continuity; if screening is invoked, include its time scale.

## Topic 6: Film, AFM and DFT

**What the paper does.** SS-PFM at one site; COMSOL gradient; VASP supercell.

**What standard practice requires.** Repeats, contact-model uncertainty, convergence.

**Assessment.** Gap for quantitative G'; structural characterization of the film (S3-S5) is adequately shown. The elastic constant is taken from AFM force curves with a 72 N/m lever on a ~150 GPa ceramic; contact stiffness there far exceeds the lever stiffness, so such curves have little sensitivity to modulus (order-of-magnitude judgement: 2E a ≈ 1.5 kN/m for a ≈ 5 nm). The value is nevertheless typical.

**Claims affected.** C-01, C-03, C-06, C-07.

**What would close it.** Repeats and randomized loads; DFT strain amplitudes; ultrasonic modulus.

## Topic 7: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** A statement and access to data [checklist card C-AVAILABILITY].

**Assessment.** Gap.

**Claims affected.** D-04.

**What would close it.** Deposit raw waveforms.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 7 |
| P-2 | extraction described | departs | Topic 1 |
| P-3 | uncertainties stated | departs | D-03, D-04 |
| P-4 | uncertainty propagated | departs | B-06, D-05 |
| P-5 | calibration described | departs | Topic 2 |
| P-6 | null control | departs (above-Tc only) | Topic 4, D-08 |
| P-7 | blinding, fixed analysis | not enough detail to tell | Topic 4 |
| P-8 | alternatives tested | departs | A-04, Topic 3 |
| P-9 | processing described | departs | Topic 1 |
| P-10 | robust to fit choices | departs | D-03, D-04 |
| P-11 | evidence in proportion | departs | A-04, C-07 |
| P-12 | conclusions match | departs | A-02, D-10, E-07 |
| P-13 | values consistent | departs | D-03, D-07, C-01 |
| P-14 | numbers recompute | departs | B-04, B-06, E-03 |
| P-15 | specimen numbers | not enough detail to tell | Topic 4 |
| P-16 | scatter plausible | not enough detail to tell (four w values within 7% of 60h², no error bars) | D-04 |
| P-17 | piezoelectric contribution separated | departs | D-03 |
| P-18 | surface piezoelectric scaling | complies (discussed) | B-03 |
| P-19 | clamp stretch excluded | departs | Topic 3 |
| P-20 | power-law test | departs | D-04 |
| P-21 | electrostatics | departs | B-02 |
| P-22 | tip-load alternatives | departs | C-06 |
| P-23 | DFT noise and boundary condition | not enough detail to tell | C-01, C-02 |

## Effect on verdicts

Phase 7 changed several verdicts and severities; see 07_verification.md.
