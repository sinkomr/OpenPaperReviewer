# Phase 5: Methods deep-dive

## Topic 1: Pressure scales, media and cross-probe comparison

**What the paper does.** Neutron: Pb marker and its equation of state, ethanol-methanol, 10-20 K (Methods). XRD: ruby (±5%) cross-checked with Au, helium, 15 K. XES: ruby, ethanol-methanol, 300 K. Transport: ruby at room temperature, Daphne 7373, which the paper says freezes near 2.2 GPa.

**What standard practice requires.** A common pressure scale where probes are compared, and a gauge used within its calibrated range [C-008]; a medium whose hydrostatic limit is documented for the pressures used [C-009].

**Assessment.** Gap. The cell volumes from Tables S1 and S2 imply that the neutron "5.5" and "7.7 GPa" samples sit about 1.5 GPa below the same volumes in the helium x-ray run; the 9.9 GPa neutron point is beyond the Pb calibration to 8.9 GPa; the transport medium is solid at 7.5-8.2 GPa, and the cited source for its properties covers a different oil. The coexistence window is about 1 GPa wide.

**Claims affected.** A-03, A-04, F-01, E-04.

**What would close it.** A single gauge in all cells (ruby in the neutron cell, same-pressure x-ray and transport run) and ruby line widths at each point.

## Topic 2: Neutron magnetic refinement

**What the paper does.** Nuclear Rietveld to 120°, then a magnetic phase with fixed atomic positions to 2θ = 35°, from one reflection (1/2 1/2 1), using the collinear stripe model; two instruments (D1B at 2 and 5.5 GPa, D20 at 7.7 and 9.9 GPa) (SI Note 2).

**What standard practice requires.** More than one magnetic reflection or a comparison of candidate models [C-003 did this for BaFe2Se3], and the same instrument and intensity scale across a series.

**Assessment.** Gap. R(mag) is 46% at 2 GPa; the instrument changes between 5.5 and 7.7 GPa, exactly where the series approaches the transition; the authors' own ambient-pressure work finds a non-collinear model [C-010, abstract]. The data do show a magnetic peak at the stripe position up to 7.7 GPa and none at 9.9 GPa, which is the finding the paper rests on and which is sound.

**Claims affected.** C-01, C-02, C-03, F-01.

**What would close it.** Model comparison and a finer pressure series on one instrument.

## Topic 3: XES and the IAD analysis

**What the paper does.** Fe Kβ spectra at 300 K, ten pressures, IAD between 7050 and 7060 eV, FeS2 reference, normalised to S0. Error bars from photon statistics.

**What standard practice requires.** Calibration of Kβ' against references of known spin and similar bonding, an error that includes normalisation and window, and separation of spin-state change from covalency [C-004, C-005, C-012].

**Assessment.** Gap with sound parts. The spectrometer, energy resolution and the reference scheme are described; the spectra in Fig. 3a show a monotonic loss of Kβ' weight. Missing: absolute S0, the IAD window sensitivity, any reference with S > 0 in a sulphide, and spectra below 300 K (the neutron moments are at 10-20 K).

**Claims affected.** D-02, D-03, D-04, D-05, D-06.

**What would close it.** Tabulated IAD values with window variation, low-T spectra and a spectral simulation with covalency and a spin-state change.

## Topic 4: Transport and the superconducting criterion

**What the paper does.** Four-probe DC in a DAC, seven pressures, A from a fit over 2-40 K, resistive onset taken from the maximum in ρ(T).

**What standard practice requires.** Zero resistance, field or current dependence, or diamagnetic shielding, and the lowest temperature reached [C-001].

**Assessment.** Gap. At 8.2 GPa the drop is large (58%) but not to zero; at 7.5 GPa it is about 3%; no further test is given. Sample size, contact arrangement and current are absent. The resistivity values, the metallic curves and the insulating curves are shown and the Fermi-liquid slopes agree with the plotted data.

**Claims affected.** E-01 to E-06, F-01.

**What would close it.** Zero resistance, field dependence and susceptibility on the same cell.

## Topic 5: Structure under pressure

**What the paper does.** Six pressures from 0.3 to 16.5 GPa, 15 K, helium, JANA2020, CIFs deposited; Table S1 with R(F2) between 0.035 and 0.074.

**What standard practice requires.** Enough pressures to locate a transition and consistent uncertainties.

**Assessment.** Mostly sound. The refinements, the Pb21m to Cmcm change, and the data deposit are well documented; the transition is bracketed by one interval (0.3-1.5 GPa); the volume errors for 0.3 and 10 GPa do not follow from the lattice-parameter errors (1.2 and 0.8 Å3 by propagation against 0.03 and 0.13 reported).

**Claims affected.** B-01, B-02, B-03.

**What would close it.** Corrected Table S1 and two or three extra pressures between 0.3 and 1.5 GPa.

## Topic 6: Sample provenance and characterization

**What the paper does.** Self-flux growth, one batch, characterization by powder XRD, SEM/EDX and STEM/EDX cited to ref 23.

**What standard practice requires.** The measured composition of the crystals used, given that BaFe2S3 properties depend on synthesis [C-001].

**Assessment.** Gap. No composition, no ambient-pressure TN or resistivity of the pressurised pieces; the cited characterisation was reachable only as an abstract [C-010].

**Claims affected.** A-01, A-02, G-02.

**What would close it.** A one-line table of the composition and the ambient transport of each piece.

## Topic 7: Consistency between techniques

**What the paper does.** Places the ordered moment (µB) and S/S0 on one plot (Fig. 3b) and compares transport, neutron and XES at nominally equal pressures.

**What standard practice requires.** An explicit common scale for quantities compared, and temperatures matched or the T dependence shown.

**Assessment.** Gap. The mapping of S/S0 to µB is not given; the XES (300 K) and neutron (10-20 K) temperatures differ; the ambient moment is unsourced. On the scale used by the same group for the selenide (S0 = 4 µB [C-003]), the local moment at 7.1 GPa (about 1.2 µB) is close to the ordered one (1.3 µB at 7.7 GPa).

**Claims affected.** C-02, D-05, D-06.

**What would close it.** State S0 and show the XES temperature dependence.

## Topic 8: Statistics and replication

**What the paper does.** One sample per pressure point and per probe, errors from refinements and photon counting.

**What standard practice requires.** The unit of replication stated and uncertainties on each derived quantity.

**Assessment.** Gap, mild. No replicate pressure runs; no error on A; error bars on S/S0 omit normalisation. The moments carry refinement errors, which are stated.

**Claims affected.** C-02, D-05, E-06.

**What would close it.** A repeat run and error budgets.

## Topic 9: Availability of data and code

**What the paper does.** CIFs at the CCDC; neutron raw data at the ILL under two DOIs; "other data ... upon reasonable request"; no code.

**What standard practice requires.** A repository for the data behind each main result.

**Assessment.** Partly sound. Structural and neutron data are deposited, which allows reanalysis of the magnetic moment; XES, transport and the derived values are on request only.

**Claims affected.** C-02, D-05, E-02, E-03.

**What would close it.** Deposit the XES spectra and resistivity curves.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 9 |
| P-2 | Analysis redoable | departs | Topic 2, 3; C-01 |
| P-3 | Uncertainties stated | departs | A-03, C-02, E-06; Topic 8 |
| P-4 | Uncertainty propagated | departs | D-05, E-04 |
| P-5 | Calibrations described | departs | A-03, D-02; Topic 1, 3 |
| P-6 | Control comparison | complies | E-02 (non-SC pressures), D-01 (FeS2); Topic 4 |
| P-7 | Protection against expectation | not applicable | none |
| P-8 | Alternatives tested | departs | D-06, F-03, C-04 |
| P-9 | Processing steps described | departs | C-03; Topic 2 |
| P-10 | Unprocessed data available | not enough detail to tell | C-03; Topic 9 |
| P-11 | Robust to processing choices | not enough detail to tell | D-05, E-06; Topic 3 |
| P-12 | Evidence proportional to tier-3 claim | departs | F-01 |
| P-13 | Independent lines of evidence | complies in part | F-01 (four probes, but not on one sample) |
| P-14 | Conclusions match results | departs | F-01, F-05, B-05 |
| P-15 | Values beyond limits | not applicable | E-05 (SC pressure window differs from earlier work) |
| P-16 | Same quantity, same value | departs | G-01, G-02, G-03, F-04 |
| P-17 | Numbers recomputable | departs | B-01 (Table S1 volumes), D-03, E-04 |
| P-18 | Figures show what text says | departs | C-03, D-04, E-01 |
| P-19 | Separate measurements, separate data | complies | Figs. 3a, 4a, S3 show different curves; no duplication seen |
| P-20 | Number of independent samples | departs | A-02, C-01; Topic 8 |
| P-21 | Effect sizes with uncertainties | departs | C-02, E-06 |
| P-22 | Analysis choices disclosed | departs | B-03, E-04 |
| P-23 | Scatter fits measurement | not enough detail to tell | C-02, D-03, E-06 |
| P-24 | XES calibration and alternatives | departs | D-02, D-05, D-06 |
| P-25 | Superconductivity criterion | departs | E-02, E-03 |
| P-26 | Pressure cross-calibration | departs | A-03, A-04, F-01 |
| P-27 | Magnetic model tested | departs | C-01, C-02 |
| P-28 | Same-sample coexistence or phase separation tested | departs | F-01, F-03 |

## Effect on verdicts

No verdict changed.
