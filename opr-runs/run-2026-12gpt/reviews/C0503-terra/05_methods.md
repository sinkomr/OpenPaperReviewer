# Phase 5: methods deep-dive

## Topic 1: Sample preparation and matching

**What the paper does.** Devices are exfoliated, patterned and capped; two Al/a-axis and one NbN/c-axis junction are shown (p. 9, Fig. 3). STM and Hall specimens are not clearly identified with those devices.

**What standard practice requires.** Device-level matching and independent replication determine generality; phase-dependent band structure requires sample matching [C-003].

**Assessment.** Gap. The displayed results can be assessed qualitatively; uncertainty or missing inputs limit the mechanistic inference.

**Claims affected.** A-07, C-05.

**What would close it.** Report crystal batch, matching and a crossed multi-device design.

## Topic 2: STM, spectroscopy and phase identification

**What the paper does.** UHV STM at 5.1 K, specified bias/current and a 1 mV modulation; Fig. 2g has a topographic step and conductance contrast.

**What standard practice requires.** Step-resolved energy dependence and side-surface characterization help separate edge contrast from a topological phase [C-003], [C-005], [C-006].

**Assessment.** Gap. The displayed results can be assessed qualitatively; uncertainty or missing inputs limit the mechanistic inference.

**Claims affected.** A-05, A-06, A-07.

**What would close it.** Provide full spatial spectroscopy and matched facet-resolved bands.

## Topic 3: Josephson current and temperature

**What the paper does.** Three IV families at several temperatures, Ic extracted and fitted at high T (Fig. 3).

**What standard practice requires.** A ballistic test should compare length and independently measured energy scales, as in graphene [C-001].

**Assessment.** Gap. The displayed results can be assessed qualitatively; uncertainty or missing inputs limit the mechanistic inference.

**Claims affected.** B-01, B-02, B-03, B-04.

**What would close it.** Release switching criteria, lengths, fits, residuals, velocity and mean-free-path calculation.

## Topic 4: Magnetic interference and inversion

**What the paper does.** Maps measured with vector field; Fig. 4 shows reconstructed profiles and Gaussian fits; finite-window broadening acknowledged (pp. 6–7).

**What standard practice requires.** Test current inversion under the range of CPR, flux focusing and field windows, because inverse problems need not be unique [C-002].

**Assessment.** Gap. The displayed results can be assessed qualitatively; uncertainty or missing inputs limit the mechanistic inference.

**Claims affected.** C-01, C-02, C-03, C-04, C-06, C-07.

**What would close it.** Release raw maps and inversion code, demonstrate stability and independently image currents.

## Topic 5: Geometry, scale and calibration

**What the paper does.** Fig. 4 devices show periods in field; Fig. 5 uses perpendicular and in-plane field on different field scales; geometrical dimensions are in missing Table S1.

**What standard practice requires.** Translate period to effective flux area with geometric and focusing uncertainty [C-002].

**Assessment.** Gap. The displayed results can be assessed qualitatively; uncertainty or missing inputs limit the mechanistic inference.

**Claims affected.** C-02, C-07.

**What would close it.** Provide dimensions, flux-focusing model, alignment calibration and field-dependent effective area.

## Topic 6: CPR and alternatives

**What the paper does.** Fig. 5 compares measurements to two CPR simulations and a small family of prescribed profiles.

**What standard practice requires.** Direct phase-sensitive CPR and broader models distinguish CPR shape from spatial and geometric effects [C-004].

**Assessment.** Gap. The displayed results can be assessed qualitatively; uncertainty or missing inputs limit the mechanistic inference.

**Claims affected.** D-01, D-02, C-08.

**What would close it.** Measure CPR and fit a family of realistic current distributions and field geometries.

## Topic 7: Availability and replication

**What the paper does.** Main text has no repository statement; supplementary notes and Table S1 were not supplied and arXiv source archive has no supplementary file.

**What standard practice requires.** The data and analysis must be available for independent replication.

**Assessment.** Gap. The displayed results can be assessed qualitatively; uncertainty or missing inputs limit the mechanistic inference.

**Claims affected.** A-02, B-03, C-02.

**What would close it.** Publish the full supplement, data, code and fit settings.

## Topic 8: Cross-figure consistency and physical scale

**What the paper does.** Figures are individually distinct by visual inspection; no raw noise model permits a numerical independence test. Field normal to the film is geometrically capable of producing flux interference.

**What standard practice requires.** Compute physical flux scale and state assumptions.

**Assessment.** Sound. The order of magnitude is plausible, but the stated physical area cannot be independently checked.

**Claims affected.** C-01, C-02.

**What would close it.** For Dev 1 ΔB≈0.7±0.1 mT gives Aeff=Φ0/ΔB≈3.0±0.4 µm²; Dev 2 ΔB≈1.0±0.1 mT gives ≈2.1±0.2 µm², using Φ0≈2.07×10⁻¹⁵ Wb. These are effective areas, not device-area confirmations; the geometrical area is unavailable.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Are the main data available? | departs | Topic 7 |
| P-2 | Is code or a reproducible analysis description available? | departs | Topic 7 |
| P-3 | Are measurement uncertainties stated and evaluated? | not enough detail to tell | Topic 5 |
| P-4 | Are uncertainties propagated for derived quantities? | not enough detail to tell | Topic 5 |
| P-5 | Is calibration of each instrument described? | not enough detail to tell | Topic 5 |
| P-6 | Is an appropriate null or control shown? | not enough detail to tell | Topic 6 |
| P-7 | Are expectation effects controlled or disclosed? | not enough detail to tell | Topic 6 |
| P-8 | Are ordinary alternatives directly tested? | departs | Topic 6 |
| P-9 | Are processing steps and settings reproducible? | not enough detail to tell | Topic 4 |
| P-10 | Are unprocessed headline data available? | departs | Topic 4 |
| P-11 | Are results robust to processing choices? | not enough detail to tell | Topic 4 |
| P-12 | Is evidence proportionate to exceptional claims? | not applicable | Topic 6 |
| P-13 | Are independent evidence types available? | complies | Topic 6 |
| P-14 | Are conclusions matched to results? | departs | Topic 6 |
| P-15 | Are claimed quantities consistent with physical bounds? | not enough detail to tell | Topic 5 |
| P-16 | Are samples and values consistent across sections? | not enough detail to tell | Topic 8 |
| P-17 | Can derived numbers be recomputed? | not enough detail to tell | Topic 5 |
| P-18 | Do figures show what captions claim? | complies | Topic 8 |
| P-19 | Do separately labeled measurements differ? | not enough detail to tell | Topic 8 |
| P-20 | Are independent samples and sample-size basis disclosed? | not enough detail to tell | Topic 3 |
| P-21 | Are effect sizes and uncertainty reported? | departs | Topic 3 |
| P-22 | Are selection and exclusions disclosed? | not enough detail to tell | Topic 3 |
| P-23 | Is scatter consistent with measurement noise? | not enough detail to tell | Topic 3 |
| P-24 | Do STM and spectroscopy distinguish a local step state from bulk topology? [C-003] | not enough detail to tell | Topic 2 |
| P-25 | Is the critical-current inversion stable under finite field range and unknown CPR? [C-002] | not enough detail to tell | Topic 4 |
| P-26 | Does Ic(T) distinguish long ballistic and alternative regimes using independently measured length and velocity? [C-001] | not enough detail to tell | Topic 3 |
| P-27 | Are non-sinusoidal CPR and transparency measured independently of field-map fits? [C-004] | not enough detail to tell | Topic 6 |
| P-28 | Are field alignment, flux focusing, geometry and self-field quantified in both orientations? [C-002] | not enough detail to tell | Topic 5 |

## Effect on verdicts

No verdict changed. The effective-area estimates are consistent with micrometre-scale devices but cannot establish the stated flux quantum without S1 geometry and focusing.
