# Methods deep-dive

## Topic 1: Synthesis, sampling and controls

**What the paper does.** One pooled multi-batch MASS sample carries all diffraction, AC and neutron data (p. 20); optimised samples give lab XRD, DC χ and SEM; a furnace sample made here is used for SEM only.

**What standard practice requires.** A route-to-property claim compares route products measured the same way, on more than one batch (checklist P-7, P-14).

**Assessment.** Gap. The furnace side comes from the literature. Sound: three optimised samples reproduce the 11 K cusp.

**Claims affected.** A-02, F-01, F-02, F-03.

**What would close it.** Low-temperature XRD and χ on further MASS batches and a furnace control from the same reagents, with ICP composition.

## Topic 2: Diffraction and Rietveld refinement

**What the paper does.** Joint X-ray and neutron refinement at 10 K; occupancy and mixing trials with displacement parameters fixed (Tables S2, S3).

**What standard practice requires.** Converged nested models, several starting points, displacement parameters refined with occupancies, independent composition (judgement; McCusker et al. [C-016], abstract only, unverified).

**Assessment.** Sound: high-resolution data, unsplit peaks at 4 K, complementary scattering contrast. Gap: mixing trial stuck in a local minimum, no Zn-excess model, 9.3 wt % VO2 leaves a Zn balance unexplained. Text says 400 and 511 reflections where Fig. 1c shows 511 and 440, and the caption gives 4-300 K where 4-60 K is shown.

**Claims affected.** B-01, B-02, B-03, B-04, E-06.

**What would close it.** Composition analysis and a converged Zn-on-V refinement.

## Topic 3: DC and AC susceptibility

**What the paper does.** 1 mT ZFC DC on 35.54 mg; AC at 3-990 Hz with drive of 1, 0.4 and 0.05 mT.

**What standard practice requires.** Equal drive for frequency comparison, a stated residual field, high-field data for Curie-Weiss analysis, and a physical dynamic-scaling law for freezing [C-014].

**Assessment.** Gap. Absolute values differ by up to about 1.5 times between DC and AC and between sample sets; the high-frequency χ'' is uncontrolled; the Arrhenius barrier is unphysical. Sound: the cusp and its frequency shift are clear.

**Claims affected.** C-01, C-02, C-03, C-04, C-05, A-05, A-06.

**What would close it.** Repeat on a phase-pure batch with one AC amplitude, empty-holder run, and DC data at a higher field.

## Topic 4: Inelastic neutron scattering and modelling

**What the paper does.** Three spectrometers; phonons from ZnGa2O4 with a scale factor; two relaxational components; Γ2 fixed in LET fits.

**What standard practice requires.** Stated shared and fixed parameters, systematic uncertainty from instrument and subtraction differences, elastic-channel analysis for order (judgement).

**Assessment.** Sound: the magnetic column is visible in raw maps and on two instruments; a non-magnetic reference was measured; MERLIN is a real cross-check. Gap: reduced χ2 up to 5, a model curve below the data at low energy at 1.5 K, Γ2 instrument differences up to a factor of 2 (Fig. S13), no elastic Q dependence, Γ1 and χ1 not given.

**Claims affected.** D-01, D-02, D-04, D-05, D-06, D-08, D-09, D-11, D-12.

**What would close it.** Elastic Q cuts, a parameter table, and a systematic error on Γ2.

## Topic 5: Availability

**What the paper does.** Raw-data DOIs for all five instruments and a Zenodo record for data and analysis files (p. 33).

**What standard practice requires.** Identified, accessible data.

**Assessment.** Sound as stated; the repositories were not opened.

**Claims affected.** none.

**What would close it.** Nothing needed.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | complies | Topic 5 |
| P-2 | Analysis reproducible | not enough detail to tell | Topic 5 (Zenodo not opened) |
| P-3 | Same samples and values | departs | A-02, A-05, D-05 |
| P-4 | Derived numbers recompute | departs | D-09, D-10 |
| P-5 | Figures match text | departs | A-05, A-08 |
| P-6 | Separate data separate | complies | no duplication noticed |
| P-7 | Comparison sample measured alike | departs | Topic 1 |
| P-8 | Alternatives tested | departs | A-04, B-04 |
| P-9 | Independent lines | complies | D-01, D-06 |
| P-10 | Conclusions match results | departs | F-02, E-07 |
| P-11 | Values beyond limits | departs | C-04 |
| P-12 | Processing described, robust | departs | D-05, D-11 |
| P-13 | Raw data | complies | Topic 5 |
| P-14 | Sample count | departs | Topic 1 |
| P-15 | Scatter and errors | departs | Fig. 5b, D-05 |
| P-16 | Uncertainty carried through | departs | C-05, D-11 |
| P-17 | Calibration | complies | Si standard, vanadium, Nb |
| P-18 | Frequency shift, physical fit | departs | C-02, C-04 |
| P-19 | Equal amplitude, instrumental χ'' | departs | C-03 |
| P-20 | Nested Rietveld models | departs | B-04 |
| P-21 | Elastic magnetic search | departs | D-02 |

## Effect on verdicts

No verdict changed.
