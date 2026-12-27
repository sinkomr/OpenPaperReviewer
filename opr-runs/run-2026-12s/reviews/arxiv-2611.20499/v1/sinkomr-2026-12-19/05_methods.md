# Phase 5: Methods deep-dive

## Topic 1: Extraction of the band gap from the PL line shape

**What the paper does.** Fits P(E) = a[I(E)*G(E)], a step-onset Boltzmann edge convolved with a Gaussian, with Eg, a and b free, carrier temperature set to the nominal T, emphasising the high-energy side (Sec. III A, p. 2-3; Figs. 2, SM S3).

**What standard practice requires.** A line-shape model whose assumptions are tested: thermalized free carriers at the lattice temperature, no localized or band-tail emission, and an edge that is resolved against the broadening. Emission from localized states gives S-shaped shifts with a width that narrows as the peak redshifts and broadens as it blueshifts [C-001]; band-tail emission has a Gaussian-tail description [C-002]. For an emission-derived gap, absorption or excitation spectra at several temperatures are the usual cross-check.

**Assessment.** Gap. The model is physically reasonable for a clean direct-gap emitter at high T and is a sound way of reading the 26 meV rise. At low T, kBT (0.5 meV at 6 K) is far below the ≈ 12-15 meV width, so Eg is set by b and by the peak, and the model offset peak − Eg grows from ≈ 0.5 to ≈ 2 meV between 6 and 30 K (calculation in B-05), which is half of the fitted dip. Carrier temperature is not fitted, b(T) is not reported, the low-energy shoulder (10-40 % of the peak) is not modelled and no alternative line shape is tried.

**Claims affected.** B-03, B-04, B-05.

**What would close it.** Report b(T), a(T) and the fit range; fit the carrier temperature; include the low-energy component; show Eg against T for two alternative line shapes; excitation spectra at several T.

## Topic 2: Diffuse reflectance as the check on the optical gap

**What the paper does.** Kubelka-Munk F(R) of the pellet at 6 and 300 K against an MgO reference; the edge is marked by a hand-drawn tangent and baseline (Sec. II A, III A; Fig. 2; SM S1).

**What standard practice requires.** An absorption edge from a scattering-corrected spectrum with a stated fitting rule; the Kubelka-Munk transform is used for powders but is a proxy for the absorption coefficient, with caveats about the baseline and the assumption of scattering independent of wavelength [C-007, metadata only, not read; unverified judgement].

**Assessment.** Gap for the dip, sound for the rise. The edge positions (≈ 1.272 and ≈ 1.298 eV, ± 5 meV) agree with the PL Eg at both temperatures and show the 26 meV shift. They are not precise enough for 3-4 meV, and no intermediate temperature was measured. The 6 K spectrum is very noisy below 1.28 eV.

**Claims affected.** B-04, B-05.

**What would close it.** DR or excitation spectra at 6, 20, 40, 60, 100 K with a stated edge fit.

## Topic 3: Sample, replication and temperature control

**What the paper does.** One powder route [16], one pressed pellet (number not stated), PL at 2.4 W/cm² (≈ 3 mW in a 400 µm spot) under vacuum, temperature from the cryostat; excitation dependence at 15 K only (Sec. II A; SM S1, S2).

**What standard practice requires.** An anomaly of a few meV in a fitted parameter is shown on more than one sample or run, with cooling and warming, with a stated sensor position and a check of laser heating.

**Assessment.** Gap. No replication, no cooling/warming comparison, no statement of the true sample temperature; the excitation test does not address heating and is at one temperature. Phase purity and composition are tested only by powder XRD.

**Claims affected.** A-01, A-02, B-05.

**What would close it.** A second pellet from a second batch, a power series at 30-50 K, and a comparison of cooling and warming runs.

## Topic 4: Powder XRD and the lattice parameters

**What the paper does.** Rietveld refinement at 11 temperatures from 5.7 to 300 K; lattice parameters with uncertainties in Table S1, under vacuum; averages below 40 K define the reference (Sec. III B; SM S4).

**What standard practice requires.** Lattice parameters with uncertainties from a refinement with stated agreement factors and a calibrated temperature; a check on phase transitions.

**Assessment.** Sound. Table S1 gives a, b, c, V with uncertainties, the volume change recomputes (0.84 %), the Appendix fit reproduces Fig. 4(a) (0.87 % at 300 K), and the zero-expansion below 40 K is shown within ± 0.05 %. Rietveld agreement factors are not given, and the 50 K point has a five- to eight-fold larger uncertainty than its neighbours.

**Claims affected.** A-03, A-04, C-01, C-02, C-04.

**What would close it.** Agreement factors for the refinements.

## Topic 5: Thermal-expansion test by DFT at measured lattices

**What the paper does.** PBE gap at the experimental lattice at each temperature, internal coordinates relaxed, offset to the experimental gap (Eq. 1; Fig. 3; Sec. II B, III B).

**What standard practice requires.** A comparison against the observed variation with an estimate of the uncertainty of the calculated change and some check of the functional's strain sensitivity.

**Assessment.** Sound for its purpose, with a gap in the uncertainty: the calculated change (−1.4 meV over 300 K, scatter ± 1-2 meV) is a factor of ≈ 19 smaller than the observed rise, and no expansion occurs below 40 K. The implied deformation potentials are small (≈ −0.17 eV per unit ln V), and the test uses PBE only. The conclusion tolerates a several-fold error.

**Claims affected.** C-03, C-04.

**What would close it.** Uncertainty on Eg^calc from the lattice-parameter errors; a hybrid-functional check at 5.7 and 300 K.

## Topic 6: Bose-Einstein fits and the mapping onto the phonon DOS

**What the paper does.** Two-oscillator BE fit of Eg(T) (Eq. 2, Table I) and a comparison of E1 and E2 with features of a PBE phonon DOS (Sec. III B-D, Figs. 6, 7); a one-oscillator fit of ΔV/V (Appendix).

**What standard practice requires.** Fit uncertainties and correlations; evidence that the data constrain the effective energies; a test of the mode assignment independent of the fit, such as isotope substitution [C-003], or a calculation of the mode-resolved renormalization [C-004 compares DOS peaks only].

**Assessment.** Gap. Table I has no uncertainties; the profile calculation in D-02 shows E1 ≈ 4-12 meV and E2 undetermined (up to ≈ 6 meV) at σ = 1 meV with Fig. 3-like coverage; the two terms nearly cancel at 300 K (+104 and −62 meV); the paper says E2 is an effective scale and states it as a phonon energy in the abstract. E1 = 8.93 meV against a DOS band at 10-11 meV; 10.6 meV in Table I is the minimum between two peaks; the 1.2 meV DOS "peak" is a spike 30 % above a continuum (Fig. 7b). The authors' limit (Fan and Debye-Waller evaluation left to future work) is stated.

**Claims affected.** D-01, D-02, D-04, D-05, D-06, E-04, E-05, F-02, F-03, F-04.

**What would close it.** Report the fit covariance; add points between 50 and 100 K; test the assignment with 35Cl/37Cl isotope substitution or a mode-resolved calculation; state the vdW treatment of the phonon calculation.

## Topic 7: First-principles phonon and band calculations

**What the paper does.** Quantum ESPRESSO, PBE, ONCV pseudopotentials, 100/400 Ry, 10³ k-mesh (relaxation), 16³ k and 8×8×3 q (DFPT); convergence of low-energy modes "carefully checked" (Sec. II B).

**What standard practice requires.** Stated settings, a structure compared with experiment, and a stated treatment of interlayer binding for a layered material, since modes near 1 meV depend on it (unverified judgement, P-30).

**Assessment.** Gap in reporting. Cutoffs and meshes are given; the relaxed lattice parameters, the vdW treatment and the convergence evidence are not. The gap 0.623 eV is a PBE underestimate of the 1.27 eV observed, with no hybrid or GW check.

**Claims affected.** E-01, E-03, E-05, F-04.

**What would close it.** The relaxed lattice, the stated dispersion correction, and the 1-2 meV modes recomputed with and without it.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** Supplies a six-page Supplemental Material as an arXiv ancillary file (optical setup, excitation dependence, fits at six temperatures, XRD with a table). No data or code statement; no spectra, fit outputs or DFT inputs.

**What standard practice requires.** A deposit or statement for the data behind the main figures and enough analysis detail to repeat the fits [C-AVAILABILITY card; Wilkinson 2016 and Munafò 2017 are cited there and were not opened in this run].

**Assessment.** Gap. The SM covers every item the main text refers to, which is complete. The spectra, the fitted Eg(T) values and the fit settings are not available, so the dip cannot be reanalysed.

**Claims affected.** B-05, D-02.

**What would close it.** A data deposit of the PL spectra and fitted parameters.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 8; B-05 |
| P-2 | Analysis repeatable | departs | Topics 1, 6; B-03 |
| P-3 | Uncertainty on headline values | departs | B-05; D-02; Topic 6 |
| P-4 | Uncertainty carried through | departs | C-03; D-02 |
| P-5 | Temperature and spectral calibration | departs | A-02; Topic 3 |
| P-6 | A comparison where the effect should be absent | departs | B-05; Topic 3 |
| P-7 | Protection against expectation | not enough detail to tell | B-03; Topic 1 |
| P-8 | Alternatives tested by measurement | departs | B-04; B-05; F-02 |
| P-9 | Every processing step described | departs | B-03; Topic 2 |
| P-10 | Raw and processed data side by side | complies | B-03 (raw PL shown beside the fit in Fig. 2 and SM S3) |
| P-11 | Robustness to processing choices | departs | B-05; Topic 1 |
| P-12 | Evidence against the size of tier-3 claims | departs | B-05; F-02 |
| P-13 | Independent lines of evidence | complies | A-03; B-04 (PL, DR, XRD and DFT all present; they agree on the rise) |
| P-14 | Conclusions matched to results | departs | F-02; D-02 (abstract states E2 = 1.2 meV as a characteristic phonon energy) |
| P-15 | Values beyond established limits | complies | E-01 (gap ratio 0.49 for PBE; BE coupling A1/E1 ≈ 4 noted in D-02) |
| P-16 | Same values everywhere | departs | E-04; E-05 (Table I ab initio E1 = 10.6 meV is a minimum; "near 50 K" against the fit's 41 K) |
| P-17 | Recomputable numbers | complies | A-04; C-02; D-01; D-03 |
| P-18 | Figures show what text says | departs | B-02 (guide lines only); E-07 |
| P-19 | Separate measurements, separate data | complies | Fig. 1 and 2 are different panels of the same 6 K and 300 K data, labelled as such; nothing is presented as independent that is not |
| P-20 | Number of independent samples | departs | B-05; Topic 3 |
| P-21 | Effect sizes with uncertainties | departs | B-05 |
| P-22 | Analysis choices disclosed | departs | B-03; Topic 1 |
| P-23 | Scatter fits the measurement | not enough detail to tell | B-05; D-01 (≈ 1 meV scatter, no stated noise level) |
| P-24 | PL model applies; Eg separable from b | departs | B-05; Topic 1 |
| P-25 | Linewidth/intensity distinguish localization | departs | B-05 |
| P-26 | Sample temperature; excitation test at relevant T | departs | A-02; B-05 |
| P-27 | Absorption edge by a stated rule and precision | departs | B-04; Topic 2 |
| P-28 | BE parameters with uncertainties, adequate coverage | departs | D-02; D-05 |
| P-29 | Mode assignment tested independently | departs | F-02; F-03 |
| P-30 | DFT interlayer treatment and functional check | not enough detail to tell | C-03; E-03; F-04 |

## Effect on verdicts

No verdict changed.
