# Phase 5: Methods deep-dive

## Topic 1: CFS-YS measurement and energy reference

**What the paper does.** A 100-nm thermal oxide on p⁺-Si is measured by HS-UPS at 7.7 eV (Fig. 2) and by CFS-YS with photon energies of 1.5–8.3 eV at a fixed final kinetic energy of 0.54 eV and a sample bias of −50 V (SM p. 1). Binding energies are quoted from the vacuum level (A-05). The substrate Fermi level is shown by arrows (Fig. 3).

**What standard practice requires.** The vacuum-level reference of an insulating film should be established independently of its charging; Ref. 10 (C-001, abstract) reports that charging shifts a whole UPS spectrum in parallel. Photoemission through a thin oxide should be checked for substrate contribution, for instance by varying the oxide thickness or photon energy (Ref. 9, C-002, uses variable photon energy for that kind of depth information).

**Assessment.** Gap. The principle is sound and the annealed, 100 V and 200 V spectra share an edge at 2.1 eV to about 0.1 eV, which argues against a rigid shift between them. Not given: how the vacuum level and the Fermi-level arrows were determined, photon flux, step and dwell time, resolution, the number of scans, and any thickness or photon-energy test for substrate emission. The HS-UPS peak at 7.1 eV, a kinetic energy of 0.6 eV, equals the fixed CFS-YS final energy, so a secondary-electron origin has to be excluded (Q-12).

**Claims affected.** A-03, A-05, A-06, B-01, B-06.

**What would close it.** Two photon energies for the HS-UPS peak; a film-thickness series (e.g. 20, 50, 100 nm) at fixed treatment; the vacuum level from the secondary cutoff.

## Topic 2: Conversion of yield spectra to an absolute DOS

**What the paper does.** SM p. 2 and Fig. S1: MAES of 0.6-nm SiOₓ/Si(111) scaled by its integral to the calculated α-quartz DOS; a digitised and differentiated PYS curve of a 40-nm oxide from another laboratory; CFS-YS scaled to that curve, which is scaled to MAES. The result is shown in cm⁻³ eV⁻¹ in Figs. 3, 4 and S3.

**What standard practice requires.** An absolute scale with a propagated uncertainty; the effect of the processing choices (window, smoothing, alignment) shown; no reliance on a method the authors themselves call qualitative. The abstract of Ref. 13 (C-003) says that derivative PYS can misestimate in-gap DOS in organic semiconductors.

**Assessment.** Gap. The spectral shapes and the ratios between spectra do not depend on the scale; the absolute values do. The visible shape mismatch in the overlap alone gives a factor of about 2–3; other contributions (crystalline against amorphous reference, a surface-sensitive layer taken as bulk, film thickness, probing depth, spline differentiation) have not been estimated. No uncertainty is given.

**Claims affected.** A-07, A-08, B-07, D-02 (absolute value only), E-01, E-02, E-05, F-06.

**What would close it.** An uncertainty analysis of the stitching and an independent absolute calibration.

## Topic 3: Samples, replication and the unit of replication

**What the paper does.** One kind of sample (100 nm SiO₂ on p⁺-Si) and a particle preparation. Pristine, annealed, 100 V and 200 V spectra are shown (Fig. 3). Fig. 4(b) uses a pristine curve that differs from that of Fig. 4(a).

**What standard practice requires.** The number of independent samples and runs per condition and the order of treatments (C-STATISTICS 1), with run-to-run variation shown.

**Assessment.** Gap. The paper does not say whether the spectra come from the same piece in sequence, nor how many pieces and runs there are. Fig. S3 shows the DOS of a treated film changing by factors of 2–4 within two days, which is the size of several reported effects (annealing excepted, which is 50×). The comparison of Fig. 4 is internally consistent at the plotted level (the curves coincide at 5–7 eV in 4(b)) but has no replicate.

**Claims affected.** C-01, C-02, C-03, D-01, D-02.

**What would close it.** At least three independent films per condition with a stated order and elapsed times.

## Topic 4: Electron injection

**What the paper does.** A hot-filament ion gauge is operated for 10 min with a positive sample bias of 100 or 200 V (p. 3). Spectra are measured after irradiation; three repeated spectra after 9, 28 and 48 h (Fig. S3).

**What standard practice requires.** Measured injected charge or surface potential; the dose; a control irradiation without bias or with the beam blocked; ruling out damage and contamination (P-27, no source opened).

**Assessment.** Gap. No dose or charge, and the Kelvin-probe check is before the measurement only. Thermal detrapping to the conduction band is energetically excluded for the deep levels seen (C-04: E_max ≈ 1.1 eV in 48 h at 300 K, for ν = 10¹³ s⁻¹, against at least 1.2 eV below the CBM for the data), so the decay of Fig. S3 is not the process its text names. Sound: the dependence on the bias (100 V < 200 V) and the partial decay give the increase a plausible link to electron deposition.

**Claims affected.** C-01–C-04, C-08, D-02.

**What would close it.** Surface potential before and after irradiation; a no-bias control; the same time series for an annealed film without irradiation.

## Topic 5: Annealing and the water explanation

**What the paper does.** 300 °C for 1 h at 10⁻⁵ Pa with an infrared heater (p. 3); the change is attributed (hedged) to water removal and dehydroxylation (Ref. 21).

**What standard practice requires.** Some direct evidence of the proposed cause and a test that separates it from other thermal effects (P-29; Ref. 21 record only, C-014).

**Assessment.** Gap, though the paper hedges it. Nothing measures water or hydroxyl; other thermal effects (carbon and solvent residue, the interface, vacuum-level shift of 0.4 eV) are not separated.

**Claims affected.** D-03, D-04, F-02, F-03.

**What would close it.** Re-hydration of the annealed film and a temperature series.

## Topic 6: Charging simulation

**What the paper does.** A Poisson and Fermi–Dirac equilibrium calculation with the measured occupied DOS and a CNL correction term (SM p. 1); inputs: the DOS after 200 V irradiation, CNL = 5.5 eV; output compared with eight points multiplied by seven (Fig. 5).

**What standard practice requires.** All inputs stated (ε_r, ρ_CNL, which DOS), a test of sensitivity to them, comparison without free scaling or with the scaling justified, and data on both sides of the CNL.

**Assessment.** Gap. Sound: the two panels of Fig. 5 are consistent with each other (∫ρ dz matches σ within about 10 % for φ = 5.3 and 5.7 eV). Not shown: sensitivity to the chosen DOS (an estimate in E-02 gives a spread of about 3–22 in σ for the paper's own spectra), ε_r and ρ_CNL, the source of the CNL value (Ref. 25 abstract does not give it, C-007), the conditions of the literature data (Ref. 26 unread, C-012), and the framework itself (Ref. 15 unreachable, C-013).

**Claims affected.** E-01–E-05, F-02–F-04, F-06.

**What would close it.** The simulation with all four spectra and no rescaling; the CNL derivation.

## Topic 7: Availability

**What the paper does.** Data "available from the corresponding author upon reasonable request" (p. 6); no code statement; the DOS conversion and the simulation are described in the SM (pp. 1–2) without parameter values.

**Assessment.** Gap. The yield spectra, digitised Ohta curve, spline parameters and simulation code are not available, so the conversion and simulation cannot be repeated by a reader.

**Claims affected.** A-07, E-01, E-02.

**What would close it.** Deposition of the raw spectra, the digitised curve and the simulation script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis repeatable | departs | Topics 2, 6, 7; A-07, E-01 |
| P-3 | Uncertainty on quantities | departs | A-07, D-02; Topic 2 |
| P-4 | Uncertainty carried through | departs | A-07; Topic 2 |
| P-5 | Calibration described | departs | A-05, B-06; Topic 1 |
| P-6 | Control where effect absent | departs | C-01, C-03; Topic 4 |
| P-7 | Randomisation, blinding | not applicable | Instrumental measurement; no allocation |
| P-8 | Alternatives tested | departs | C-03, D-03, F-02; Topics 4, 5 |
| P-9 | Processing steps described | departs | A-07; Topic 2 (described but parameters missing) |
| P-10 | Unprocessed data shown | departs | Fig. S2 shows arbitrary-unit yield only for DPYS; Topic 2 |
| P-11 | Robustness to processing choices | departs | A-07, A-08; Topic 2 |
| P-12 | Evidence matches tier-3 claims | departs | F-02, F-03 |
| P-13 | Independent lines of evidence | departs | A-06 (two techniques, complies), F-02, F-03 (departs) |
| P-14 | Conclusions match results | departs | C-07, D-04, F-02–F-07 |
| P-15 | Values beyond limits | complies | Fig. 3 DOS of 10¹⁸–10¹⁹ is below the molecular density of about 2 × 10²²; trapped density 10¹⁶ is below the 5 × 10¹⁹ cm⁻³ of precursor sites in Ref. 24 (C-005 abstract) |
| P-16 | Same samples and values everywhere | complies | Abstract, text and SM give the same sample and treatments; F-05 notes an earlier-work wording issue |
| P-17 | Numbers recomputable | complies | B-03, D-02, E-04 recomputed from the figures; Fig. 5 panels agree |
| P-18 | Figures show what the text says | departs | A-03 (linear, arbitrary Fig. 2), C-02 (3–8 eV against about 3–7 eV visible) |
| P-19 | Separate measurements, separate data | complies | Figs. 4(a) and 4(b) pristine curves differ, so they are not one measurement; no duplicated trace seen |
| P-20 | Sample numbers stated | departs | Topic 3 |
| P-21 | Effect sizes with uncertainties | departs | D-02, E-02 |
| P-22 | Analysis choices disclosed | departs | D-02 (2–5 eV window), A-07, E-02 (DOS choice) |
| P-23 | Scatter fits the measurement | complies | Fig. 3 and 4(b) scatter grows towards the floor as expected; no sign of over-smooth data; Fig. 4(a) differences exceed the scatter |
| P-24 | Energy axis independent of charging | departs | A-03, A-05; Topic 1 |
| P-25 | Substrate emission excluded | departs | A-06, B-01; Topic 1 |
| P-26 | Absolute DOS without DPYS | departs | A-07; Topic 2 |
| P-27 | Increase shown to be trapped charge | departs | C-03, C-04; Topic 4 |
| P-28 | Simulation parameters disclosed and test discriminating | departs | E-01, E-02; Topic 6 |
| P-29 | DOS input matches experimental surface state | departs | E-02, D-03; Topic 5 |

## Effect on verdicts

No verdict changed.
