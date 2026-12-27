# Phase 5: Methods deep-dive

## Topic 1: Film identity, composition and sample set

**What the paper does.** Grows films by PLD in vacuum from a three-phase target (Eu3TaO7, EuTaO4, Ta2O5; Fig. S1) at 6.8-9.0 J/cm² (p. 2-3). Characterises structure by XRD/RSM and Eu/Ta valence by XPS. Uses at least nine distinct films: XRD/AFM on 25 nm GSO and 57 nm LSAT; transport and AHE on 58 nm GSO and 57 nm LSAT; magnetometry on 57 nm STO (700 °C); XPS on 19.2 nm LSAT (7.8 J/cm²); fluence comparison on 7.5, 9.0 and 1.5 J/cm² LSAT films.

**What standard practice requires.** For a new compound grown by PLD, the cation ratio and oxygen content are measured on the film (thin-film card item 4); the characterisation that supports a claim is taken on the sample that shows the effect (reproducibility card item 3). The cited EuMoO3 work measured film composition by EDX [C-004].

**Assessment.** Gap. No composition measurement on any film. The "ferromagnetic metal" combines magnetisation from one film and transport from others, grown at different substrate temperatures. One film per condition; no statement of how many were grown.

**Claims affected.** A-02, B-05, D-01, D-05, E-02, F-01.

**What would close it.** RBS or calibrated EDX on the transport and magnetometry films; magnetisation and transport on the same film (e.g. a film on a non-magnetic insulating substrate such as LSAT, measured in both); yield of films per condition.

## Topic 2: X-ray diffraction and strain

**What the paper does.** 2θ/ω scans, rocking curves, wide-range scans and RSMs (Fig. 1, S2-S4); lattice constants read from RSMs (p. 4).

**What standard practice requires.** Peak positions referenced to the substrate as an internal standard; strain state from in-plane and out-of-plane constants; symmetry tested beyond (00l) and one asymmetric peak (XRD card items 4, 8; thin-film card item 5).

**Assessment.** Sound for epitaxy and phase content on the scale of a symmetric scan; good crystalline order of the thin GSO film is well shown (fringes, 0.077° rocking curve). Gap: the GSO RSM is not referenced to the substrate peak, so the stated in-plane constant (0.403 nm) is inconsistent with the coherent strain the map shows (A-09); the "cubic" assignment is untested (A-11).

**Claims affected.** A-09, A-10, A-11.

**What would close it.** RSM corrected to the substrate peak; half-order reflections.

## Topic 3: Transport and Hall processing

**What the paper does.** Four-probe ρxx(T) 2-300 K; Ryx(B) with the ordinary term removed by a linear fit "in the high-B region" at each T (p. 7-8); σAHE from ρAHE and ρxx; carrier densities quoted at 2 K.

**What standard practice requires.** Contact geometry and conversion stated; antisymmetrisation; raw Ryx shown; ordinary and anomalous terms separated using measured M(B) when M is not saturated (transport card items 1-4; topological-semimetals card item 5).

**Assessment.** Gap. The linear subtraction removes any AHE that is linear in B, which is the whole AHE wherever M is linear in B (T ≳ 20 K, Fig. 4c). This produces the apparent 20 K onset (E-01) and the M-offset in Fig. S8, and leaves the small GSO "hump" (E-07) as a feature of processed data only. Geometry, current, antisymmetrisation and the field range of the fit are not stated. My recomputation of σAHE and σxx from the stated R_AHE, t and ρxx agrees with the plotted values, so the conversions are internally consistent.

**Claims affected.** E-01, E-02 (confidence), E-04, E-07, E-08.

**What would close it.** Raw antisymmetrised ρyx(B); fit of ρyx = R0B + RsM(B) with M measured on a matched film.

## Topic 4: Magnetometry

**What the paper does.** Out-of-plane M(B) at 2-50 K and 1/M(T) at 0.1 T on the STO film (Fig. 4c,d); per-Eu normalisation using stylus thickness; Tc from the Curie-Weiss intercept.

**What standard practice requires.** Substrate (diamagnetic STO) and holder background subtraction described, with the film-to-background ratio; normalisation uncertainty; Curie-Weiss fit range, residuals, demagnetising correction; a direct ordering signature (magnetometry card items 2, 5-7; exotic-ground-states card item 1).

**Assessment.** Gap. No background procedure; no uncertainty; no demagnetising correction (I estimate the apparent intercept of out-of-plane thin-film data lies ≈2.5 K below the intrinsic θ, see group_D preamble); measurements stop at 2 K, 1 K below the claimed Tc; no remanence, no ZFC/FC, no in-plane data. Sound in part: the slope of 1/M agrees with a full Eu2+ Curie constant and the saturation is of the Eu2+ scale, which together support divalent Eu and net ferromagnetic exchange.

**Claims affected.** D-01, D-02, D-04, D-05, B-07, F-01.

**What would close it.** In-plane low-field M(T) (ZFC/FC) and M(B) to ≈0.5 K; stated background subtraction; demagnetisation-corrected Curie-Weiss fit with range and uncertainty.

## Topic 5: XPS depth profiling

**What the paper does.** Al Kα XPS of Eu 4d and Ta 4f before and after Ar+ sputtering on a 19.2 nm LSAT film; binding energies referenced to the LSAT Ta5+ 4f7/2 peak; valences assigned by dashed lines, no peak fitting (Fig. 3, S6b).

**What standard practice requires.** Charge control and referencing stated; constrained doublet fits with background; assignment by references; for depth profiles, evidence that the reduced states are not created by sputtering (photoelectron card items 1-4, 6). Ar+ sputtering of Ta2O5 alone creates Ta1+-Ta4+ components [C-010].

**Assessment.** Gap for Ta; acceptable for Eu. The Eu2+ assignment is corroborated by magnetometry. For Ta, the reduced weight grows with sputtered depth and the two low-energy features are separated by the 4f spin-orbit splitting, so neither the range "2+ to 4+" nor the presence of those states in the as-grown film is established. The insulating-film comparison (Fig. S6b) is a useful partial control showing that the metallic film is more reduced. The referencing to the substrate Ta5+ peak before the substrate is exposed is not explained; ion energy and dose are not given.

**Claims affected.** C-03, C-04, C-07, F-01 (framing).

**What would close it.** HAXPES or angle-resolved XPS without sputtering, or Ta L-edge XAS; constrained doublet fits; sputter conditions stated.

## Topic 6: Substrate contributions

**What the paper does.** Excludes the STO film from transport because of substrate conduction (p. 4-5); attributes the GSO resistivity drop to the film's ferromagnetic transition (p. 5).

**What standard practice requires.** Show that a signal comes from the film and not from the substrate, e.g. with a bare substrate or a non-magnetic substrate (thin-film card item 7). GdScO3 orders antiferromagnetically near 2.6 K and is magnetocaloric; these properties have produced transport anomalies in non-magnetic films on GSO [C-009]. The EuMoO3 work cited notes that "GSO itself is magnetic" [C-004].

**Assessment.** Sound for STO (correctly excluded). Gap for GSO: the anomaly appears only on GSO, not on LSAT, and its field dependence is not shown.

**Claims affected.** B-07, D-05, E-07.

**What would close it.** Field-dependent ρ(T) below 4 K on GSO and on a non-magnetic substrate; slow-sweep checks.

## Topic 7: Uncertainty, statistics and availability

**What the paper does.** Reports single values with no uncertainties except thickness error bars in Fig. S7; one film per condition; no data or code statement.

**What standard practice requires.** Uncertainties on headline quantities (Tc, Ms, lattice constants, n, σAHE); number of samples; data availability (core cards).

**Assessment.** Gap, common in letters of this kind; it limits how far any number can be compared with literature (e.g. Tc against the 3.5 K drop, Ms against 7 μB).

**Claims affected.** D-01, D-04, B-07, E-06, E-08.

**What would close it.** Uncertainties with their sources; a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis repeatable | departs | Topics 3, 4, 5 |
| P-3 | Uncertainties stated | departs | Topic 7; D-04, E-08 |
| P-4 | Thickness calibration and propagation | departs | D-02; Topic 4 |
| P-5 | Control where effect absent | complies | C-06, B-08 (insulating film); B-02 |
| P-6 | Alternatives tested by measurement | departs | B-03, B-07, C-03, E-07; Topics 5, 6 |
| P-7 | Processing steps described | departs | E-01; Topic 3 |
| P-8 | Raw Hall data shown | departs | E-01; Topic 3 |
| P-9 | Robust to fit range | not enough detail to tell | E-01, E-07 |
| P-10 | Independent lines for valence and FM | complies | C-01 (Eu: XPS + magnetometry); D-05 partly |
| P-11 | Conclusions matched to results | departs | D-05, E-03, F-01, F-05 |
| P-12 | Values beyond limits acknowledged | complies | D-01, D-02 |
| P-13 | Same value throughout | departs | A-01 (EuTa3O7 vs Eu3TaO7); D-02 (57 vs 58 nm); Fig. S3 caption refers to Fig. 1(a) |
| P-14 | Derived numbers recompute | departs | A-10 (1.8%); E-04; σAHE recomputes (group_E preamble) |
| P-15 | Figures show what text says | departs | A-09 (RSM), E-04 (Fig. 4f line) |
| P-16 | Separate panels distinct | complies | Fig. 4(e) and S9 left stated as identical |
| P-17 | Number of samples | departs | B-05, C-07; Topic 1 |
| P-18 | Scatter consistent | complies | Figs. S7, S8 show plausible scatter |
| P-19 | Long-range order shown | departs | D-04, D-05 |
| P-20 | Signal from main phase | not enough detail to tell | A-02, A-07 |
| P-21 | Transition sharp and intrinsic | departs | B-07 |
| P-22 | Moment normalisation | departs | D-01, D-02 |
| P-23 | Substrate background | not enough detail to tell | D-01; Topic 4 |
| P-24 | Curie-Weiss fit details | departs | D-04 |
| P-25 | Contact geometry, conversion | not enough detail to tell | B-01; Topic 3 |
| P-26 | Hall offsets, antisymmetrisation | not enough detail to tell | E-01 |
| P-27 | Single-band carrier model | not enough detail to tell | E-08 |
| P-28 | XPS charging, referencing, fitting | departs | C-03; Topic 5 |
| P-29 | Sputter artefacts excluded | departs | C-03; Topic 5 |
| P-30 | Growth conditions repeatable | departs | spot size, target distance, cooling not stated (00_extraction §5) |
| P-31 | Thickness measured on measured films | departs | D-02; Fig. S7 (stylus only for 57-58 nm films) |
| P-32 | Film composition measured | departs | A-02, C-04; Topic 1 |
| P-33 | Strain state consistent with RSM | departs | A-09 |
| P-34 | Substrate contributions excluded | departs | B-07 (GSO); complies for STO (B-02) |
| P-35 | XRD peaks assigned, detection limit | complies | A-07 (peaks assigned; detection limit not stated, noted) |
| P-36 | Cubic symmetry tested | departs | A-11 |
| P-37 | Target refinement quality | departs | A-01 |
| P-38 | AHE mechanism by scaling | departs | E-04 |
| P-39 | Characterisation on effect-bearing samples | departs | B-05, B-07, D-05, E-02 |
| P-40 | Comparison with other labs | complies | E-06 (values as plotted; conditions differ and are named) |
| P-41 | R_AHE-M fit justified | departs | E-01, E-02 |

## Effect on verdicts

No verdict changed.
