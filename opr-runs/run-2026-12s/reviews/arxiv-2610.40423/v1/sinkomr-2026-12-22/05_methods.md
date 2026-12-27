# Methods deep-dive

## Topic 1: dual-gate electrostatics
**What the paper does.** Maps R(VTG,VBG) at 0 and −3 T and transforms to (D,n) (pp.9–11).
**What standard practice requires.** D and n from the two gate charges with stated capacitances and offsets [C-010].
**Assessment.** Gap: formulas are only in the supplement; the plotted axes give the top gate full weight in D and about 8% in n; the two n definitions are not both shown. The raw two-gate maps are a sound, informative dataset.
**Claims affected.** A-02, D-04, D-11, D-12, D-13.
**What would close it.** Formulas, capacitances, offsets and a measured density.

## Topic 2: transport configuration
**What the paper does.** Source and drain under the flake; Keithley source-measure units (pp.3, 18); R of 1–7×10^7 Ω.
**What standard practice requires.** State two- or four-probe, bias, linearity and contact geometry (review judgement, not tied to a source).
**Assessment.** Gap: none are stated. Electrode widths differ tenfold between a and b, so current-direction comparisons mix crystal anisotropy with contact geometry. A two-probe reading would include contact resistance that may depend on gate and magnetic state.
**Claims affected.** B-03, B-04, E-04, E-05, G-04.
**What would close it.** Four-probe or transfer-length data with matched contacts.

## Topic 3: repeatability and consistency
**What the paper does.** One channel; several panels at nominally the same settings.
**What standard practice requires.** Stated sweep history and repeats (review judgement).
**Assessment.** Gap: MRRa,c near D = 0 ranges from 18 to 35% across Figs. 1b, 3a, 3b, 4a, 4c, 6b. At negative D the Fig. 4b map gives a far smaller NMR (about −17 to −22%) than Figs. 4a and 6b (about −53%). Hysteresis is shown in both sweep directions, which is sound.
**Claims affected.** D-03, D-04, D-12, D-13.
**What would close it.** Repeated traces, cooldown log, one data set per quantity.

## Topic 4: magnon calculation
**What the paper does.** DFT exchange, linear spin waves, Boltzmann transport (pp.6–8).
**What standard practice requires.** The gap checked against resonance data over the full field range [C-004].
**Assessment.** A parameter-light model that gives a PMR of the observed order below 2 T is a sound result. Gap: nothing above saturation, no temperature of Fig. 2b, no MRR(T), no overlay on data.
**Claims affected.** M-04 to M-07.
**What would close it.** MRR(H,T) to 3 T overlaid on measurement.

## Topic 5: circuit fit
**What the paper does.** 10-layer ladder, Eqs. (3), (4), parameters refitted at each D (p.14); form of Eq. (3) credited to spin-filter work [C-008].
**What standard practice requires.** Parameters, uncertainties, sensitivity and a competing model (review judgement).
**Assessment.** Gap: 10 layers for about 38; no uncertainties or sensitivity; flexibility high. The ladder is a useful qualitative picture of current spreading.
**Claims affected.** F-02 to F-06.
**What would close it.** Held-out prediction and layer-number study.

## Topic 6: availability
**What the paper does.** Data and input files on request (p.19).
**What standard practice requires.** A repository (core card C-AVAILABILITY).
**Assessment.** Gap: the supplement was not available to this review and no repository is given.
**Claims affected.** A-03, B-05, D-10, D-11, M-10, M-11, F-05.
**What would close it.** Deposit data, code and supplement.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | code and fit detail | not enough detail to tell | F-05 |
| P-3 | uncertainties on quantities | departs | D-02, D-12 |
| P-4 | gate calibration | not enough detail to tell | A-02 |
| P-5 | contact and geometry controls | departs | Topic 2 |
| P-6 | alternatives tested | departs | M-07, F-06 |
| P-7 | processing steps | not enough detail to tell | D-11, F-04 |
| P-8 | conclusions match results | departs | M-06, G-02 |
| P-9 | independent evidence | departs | M-07, E-05 |
| P-10 | one value per quantity | departs | D-03, D-13 |
| P-11 | numbers recompute | departs | D-02, D-13 |
| P-12 | figures match text | departs | D-08, F-03, B-03 |
| P-13 | replication | departs | Topic 3 |
| P-14 | D and n convention | departs | Topic 1 |
| P-15 | probe configuration | departs | Topic 2 |
| P-16 | gap over full field range | departs | M-04, M-05 |

## Effect on verdicts
No verdict changed.
