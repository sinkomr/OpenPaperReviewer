# Phase 5: Methods deep-dive

## Topic 1: Sample preparation and characterization

**What the paper does.** Four films by "magnetron sputtering" (p. 4), thickness by SEM cross-section (Fig. 1), a qualitative Sn and S map of the 199 nm film (Fig. 2). No deposition parameters, substrate, structure, phase, orientation, grain size or quantitative composition; no Hall data (p. 4–5).

**What standard practice requires.** A transport study on thin films reports growth conditions, substrate and structure, and measures carrier concentration, since S and σ are functions of it [general practice; C-001's abstract itself centres on effective mass and mobility].

**Assessment.** Gap. Thickness is sound: Fig. 1 labels the four SEM values. Everything that would connect the transport numbers to a cause is missing.

**Claims affected.** A-01, B-05, B-06, B-11, D-05, E-01, E-02, E-03.

**What would close it.** XRD (and Raman) for all films, quantitative composition, Hall concentration and mobility, grain size, the deposition table.

## Topic 2: Seebeck and electrical conductivity in a film on a substrate (ZEM-3)

**What the paper does.** A general description of the ZEM-3 operation (static DC method, four-probe, helium) on p. 5, then data without error bars (Figs. 3, 4). No film geometry, substrate, probe spacing, ΔT, measurement direction, repetition or uncertainty.

**What standard practice requires.** The geometry used for σ, the substrate and its contribution, the direction and an uncertainty [reviewer's reasoning; benchmark C-007, abstract only, does not give film specifics].

**Assessment.** Gap. The instrument is routinely used for S and σ; the data are internally consistent (PF recomputed from Figs. 3–4 matches Fig. 5 to ±0.5 μW cm⁻¹ K⁻², P-17). Their absolute accuracy for these films is unknown.

**Claims affected.** A-04, B-03, B-09, B-14, D-02, D-03, D-04.

**What would close it.** Substrate, geometry, uncertainty and a validation measurement.

## Topic 3: Thermal conductivity by TDTR on 82–813 nm films

**What the paper does.** Pump–probe description and Eq. (3) for error propagation (p. 5–6); raw data and fits (Fig. 6); κ with error bars of 6–11% (Fig. 7). Al transducer thicknesses 82.7–141.5 nm from SEM (Fig. 1) differ per film. Not given: modulation frequency, spot sizes, film heat capacity, interface conductances, which parameters were fitted, sensitivities.

**What standard practice requires.** A layered-structure model with the film κ, the interface conductances and the heat capacities specified and the sensitivities shown [C-006 abstract: the model is for heat flow in layered structures; the interface point is reviewer's reasoning].

**Assessment.** Gap for the thinnest films. TDTR is the appropriate technique and the error bars are present, which is better than for S and σ. For 82–199 nm films the film resistance t/κ is comparable to plausible interface resistances (C-04 calculation), so the apparent κ(thickness) could carry the interface; the paper does not say how this was handled.

**Claims affected.** A-05, C-01, C-03, C-04, C-07, D-03, D-04.

**What would close it.** Fit table with sensitivities and a fit with free interface conductances for the 82 nm film.

## Topic 4: ZT assembled from three separately measured quantities

**What the paper does.** ZT from S and σ (ZEM-3) and κ (TDTR); no uncertainty; no statement that the three were measured in the same direction, on the same pieces, at the same temperatures.

**What standard practice requires.** The same direction and sample, and a combined uncertainty [C-007, abstract only; no point rests on it beyond the stated aim of the review].

**Assessment.** Mixed. Arithmetic is sound: ZT recomputed from Figs. 5 and 7 agrees with Fig. 8 within ±0.04 at four checked points (616 nm 550 K: 1.02; 82 nm 600 K: 0.83; 813 nm 500 K: 0.93; 199 nm 550 K: 0.69). Gaps: direction (ZEM-3 on a film is in-plane; standard TDTR is through-plane; neither is stated), and no uncertainty (calculation: 10–20% under stated assumptions, D-02).

**Claims affected.** C-03, D-02, D-03, D-04, D-08.

**What would close it.** State directions; measure κ in the same direction as σ, or give the anisotropy; propagate uncertainty.

## Topic 5: The "bulk" comparator and the absence of an internal control

**What the paper does.** All "bulk" comparisons use curves labelled "He et al." from [32], called undoped bulk SnS. No bulk or thick-reference sample was made and measured the same way. The 813 nm film could serve as an internal near-bulk control, and the paper itself describes the 616 and 813 nm films as bulk-like; they show the largest gain.

**What standard practice requires.** A reference that matches composition, doping and direction [C-001: the source's abstract reports the unalloyed SnS crystals at PF ~30 at 300 K, which matches the comparator, but not their carrier concentration or direction].

**Assessment.** Gap with consequences for the headline claims.

**Claims affected.** B-03, B-09, B-14, B-16, C-03, D-01 (Minor), D-03, D-04, D-05.

**What would close it.** A control of known carrier concentration made and measured by the authors, and the source's doping stated.

## Topic 6: Uncertainty, replication and statistics

**What the paper does.** One film per thickness; one run per film; error bars on κ only; no uncertainty on S, σ, PF or ZT; text and abstract describe small differences as pronounced or marked.

**What standard practice requires.** Uncertainty on each quantity and replicate samples for a claimed thickness dependence [general measurement practice].

**Assessment.** Gap. ZT differences of 5–15% between films and the comparator (82 nm; 199 nm at 550–600 K) are inside the 10–20% uncertainty calculated in D-02. κ error bars 6–11% are given.

**Claims affected.** D-02, D-03, D-04, B-04, B-07, E-04.

**What would close it.** Replicates and a propagated ZT uncertainty.

## Topic 7: Consistency between figures, text and numbers

**What the paper does.** Text values (406 μV/K; 34.2→11.8 and 10.9×10³ S/m; PF minima 13.8 and 15.2; 29.8 at 500 K; ZT 1.01 at 550 K; "1.5-fold") match the figures within reading uncertainty. PF and ZT recompute from S, σ and κ (Topic 4).

**What standard practice requires.** Agreement of the text with the figures.

**Assessment.** Sound, with these exceptions: "decline after 550 K" for the 199 nm film (B-07: Fig. 3 shows a dip at 550 K and a rise at 600 K); "800 nm" against "813 nm" (B-15); the S, κ and PF statements that read "generally higher/lower" without the high-temperature exceptions (B-03, B-14, C-03). PF values are consistent between Figs. 3–5.

**Claims affected.** B-07, B-15, B-03, B-14, C-03.

**What would close it.** Correct the text against the figures.

## Topic 8: Mechanism evidence

**What the paper does.** Quantum confinement, energy filtering and phonon boundary scattering are argued from literature with no measurement of density of states, barriers, carrier concentration, mobility, grain size or phonons (p. 6–8, 11–13).

**What standard practice requires.** One direct test per mechanism, and exclusion of the ordinary alternatives, in particular a carrier-concentration change (Pisarenko analysis) and, for κ(thickness), the interface resistance [C-005 for the scale at which confinement operates].

**Assessment.** Gap. The calculations in this review (B-11, C-04, E-01) show that each alternative is consistent with the plotted values, under the stated assumptions; the paper excludes none.

**Claims affected.** B-05, B-11, B-16, C-04, D-05, E-01, E-02, E-03, E-04.

**What would close it.** Hall series, S–n analysis, grain-size series, TDTR with determined interfaces.

## Topic 9: Availability

**What the paper does.** No data or code statement; values in figures only; TDTR fitting procedure not described beyond Eq. (3).

**What standard practice requires.** A data availability statement and enough processing detail to repeat the analysis.

**Assessment.** Gap (minor): the tabulated values would let a reader check ZT and the comparator curves.

**Claims affected.** none directly.

**What would close it.** Data table of S, σ, κ, ZT with uncertainties, and the digitised comparator values.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9 |
| P-2 | Analysis described to repeat | departs | A-05, C-01; Topic 3 |
| P-3 | Uncertainty on each quantity | departs | A-02, A-04, D-02; Topic 6 |
| P-4 | Uncertainty carried to PF and ZT | departs | D-02, D-04; Topic 4 |
| P-5 | Calibration of instruments | departs | A-04, A-05; Topics 2, 3 |
| P-6 | Comparison where effect absent | departs | D-03, D-05; Topic 5 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 6 |
| P-8 | Alternatives tested by measurement | departs | E-01, E-03, B-05, C-04; Topic 8 |
| P-9 | Processing steps described | departs | C-01; Topics 2, 3 |
| P-10 | Unprocessed data shown | complies in part (Fig. 6 raw TDTR signals shown; none for ZEM-3) | C-01 |
| P-11 | Features robust to processing | not enough detail to tell | B-07, E-04 |
| P-12 | Tier-3 evidence adequate | departs | E-01, E-02 |
| P-13 | Independent lines of evidence | departs | E-01, B-05, D-05 |
| P-14 | Conclusions matched to results | departs | D-03, D-05, F-01, F-02 |
| P-15 | Values beyond established limits | complies (ZT ≈ 1.0 at 550 K is within reported SnS values at higher T [C-001]) | D-04 |
| P-16 | Same samples and values everywhere | departs (minor) | B-15, D-01 |
| P-17 | Numbers recomputable | complies | B-12, B-15, D-04; Topic 4 |
| P-18 | Figures show what text says | departs | B-07; Topic 7 |
| P-19 | Separate panels show different data | complies | Fig. 6 panels distinct |
| P-20 | Sample size and unit of replication | departs | D-02, D-04 |
| P-21 | Effect sizes with uncertainties | departs | D-02, D-03, C-03 |
| P-22 | Analysis choices disclosed | departs | D-01 |
| P-23 | Scatter fits the measurement | not enough detail to tell | B-07, E-04, Fig. 6a–b |
| P-24 | TDTR interface and heat capacity treatment | departs | A-05, C-01, C-04; Topic 3 |
| P-25 | Measurement directions stated and matched | departs | C-03, D-03; Topic 4 |
| P-26 | ZEM-3 on a film: substrate, geometry | departs | A-04; Topic 2 |
| P-27 | ZT from three quantities: same sample, direction, uncertainty | departs | D-02, D-04; Topic 4 |
| P-28 | Like-for-like bulk comparator | departs | D-01; Topic 5 |
| P-29 | Confinement scale against thickness | departs | E-01, E-02 |

## Effect on verdicts

No verdict changed.
