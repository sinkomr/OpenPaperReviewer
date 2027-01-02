# Phase 5: Methods deep-dive

## Topic 1: Growth and thickness
**What the paper does.** Compound-source MBE at 200 °C; thickness set by deposition time in two separate systems (SM p.7).
**What standard practice requires.** A thickness or coverage measure independent of the model under test. STM work on the same system finds that coverage and phase depend on growth conditions [C-001].
**Assessment.** Gap: no rate, coverage or step height; "monolayer" is confirmed by the DFT comparison the paper then interprets. Substrate spots stay sharp in Fig. 2(e); with a 74 eV electron escape depth of order 0.5 nm (recollection, not verified) this suggests the "multilayer" is not a continuous thick film.
**Claims affected.** A-01, D-03, E-03.
**What would close it.** STM/AFM or flux-calibrated thickness on both systems.

## Topic 2: LEED
**What the paper does.** 74 eV patterns; lattice constants ±0.02 Å.
**Assessment.** Sound for symmetry and orientation, with graphene and SiC spots as an internal scale. Gap: the fit and error method are not described; the "relaxation toward bulk" reading does not follow from the numbers.
**Claims affected.** A-03, A-04, A-05.
**What would close it.** Spot profiles, azimuthal intensity and a stated calibration.

## Topic 3: ARPES, momentum microscopy and polarization
**What the paper does.** 65 eV p and s spectra at 9 K; 10.9 eV laser constant-energy maps.
**What standard practice requires.** Extracted peak positions with uncertainties, stated resolution, and parity arguments that respect the geometry [C-005].
**Assessment.** Sound: two polarizations, replica features used as a momentum reference, clear bands. Gaps: no resolution, no EDCs for the thin film, no visible valence-band maximum there, half of the pockets overlap replicas, the s-polarization argument does not discuss the mirror-plane rule (domain mixing can lift it), and no matrix elements are computed.
**Claims affected.** C-01, C-02, C-05, C-06.
**What would close it.** EDC/MDC analysis with dispersion along each domain direction; matrix-element simulation.

## Topic 4: Core levels and the graphene cone
**What the paper does.** Te 4d and Sn 4d at 175 eV; graphene at K before and after growth.
**Assessment.** The cone data are sound: reviewer MDC fits agree with no shift above about 0.05 eV, though the marked EDC maxima are not the Dirac point [C-010]. Core levels have no fits, background or energy reference; the Te shift has the opposite sign to a rigid hole-doping shift [C-007]; the Sn difference looks like a baseline.
**Claims affected.** E-02, E-03, E-04, E-07.
**What would close it.** Component fits with backgrounds and a stated E_F reference.

## Topic 5: DFT and model selection
**What the paper does.** PBE with spin–orbit coupling, freestanding slabs; Δz chosen from four points to match the width.
**Assessment.** Sound: parameters are listed and the no-SOC check isolates the gap. Gaps: the rejected model is not run at the measured lattice constant, no substrate is included, a single number selects Δz, and PBE bandwidth error is not estimated.
**Claims affected.** C-04, C-05, C-08, C-09, E-08.
**What would close it.** Both structures at a = 4.49 Å, with and without graphene, compared with all extracted peaks.

## Topic 6: Availability and replication
**What the paper does.** Data on request; no code; number of samples not stated.
**Assessment.** Gap: a reader cannot redo the width, core-level or cone analysis except from figure images.
**Claims affected.** All quantitative claims.
**What would close it.** Deposit spectra and DFT inputs; state sample numbers.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis reproducible | departs | Topic 6; Topic 4 |
| P-3 | Samples consistent across paper | not enough detail to tell | Topic 1 |
| P-4 | Derived numbers recompute | complies | A-04, C-04 |
| P-5 | Figures match text | departs | C-02, E-04 |
| P-6 | Separate data in panels | complies | Fig. 3 panels differ |
| P-7 | Control comparisons | departs | Topic 1, E-08 |
| P-8 | Expectation bias guarded | departs | A-01, C-04 |
| P-9 | Alternatives tested | departs | C-08, C-09, E-07 |
| P-10 | Evidence proportionate | departs | C-05 |
| P-11 | Independent lines of evidence | departs | C-09, E-07 |
| P-12 | Conclusions match results | departs | E-07, E-08, D-03 |
| P-13 | Agreement with prior work | departs | A-05, C-02 |
| P-14 | Processing described | departs | Topic 4 |
| P-15 | Unprocessed data shown | complies | Fig. 3 intensity maps |
| P-16 | Robust to processing | not enough detail to tell | E-04 |
| P-17 | Number of samples | departs | Topic 6 |
| P-18 | Effect sizes with uncertainty | departs | C-02, E-01 |
| P-19 | Analysis choices disclosed | departs | C-02 |
| P-20 | Scatter fits measurement | complies | Fig. 4a,b |
| P-21 | Uncertainty stated | departs | A-03, C-02 |
| P-22 | Uncertainty propagated | departs | C-04 |
| P-23 | Calibrations described | departs | Topic 2, Topic 4 |
| P-24 | Independent thickness | departs | A-01 |
| P-25 | Selection rules | departs | C-06 |
| P-26 | Replicas separated | departs | C-01 |
| P-27 | Core-level analysis | departs | E-02, E-04 |
| P-28 | Models under equal constraints | departs | C-08 |
| P-29 | Doping from Dirac crossing | departs | E-05 |

## Effect on verdicts
No verdict changed.
