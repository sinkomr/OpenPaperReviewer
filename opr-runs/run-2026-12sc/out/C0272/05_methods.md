# Methods

## Topic 1: Samples and doping

**What the paper does.** Three doping levels of alkali-doped CCOC, p from EDX, Tc = 14 K for the superconductor (SI Methods).

**What standard practice requires.** Uncertainty on p, number of crystals and cleaves.

**Assessment.** Gap: no uncertainty or sample count. The three dopings give a clear ordering, which is what the qualitative comparison needs.

**Claims affected.** A-02, D-06.

**What would close it.** EDX spread and dopant counts from topographs.

## Topic 2: Spectroscopic imaging

**What the paper does.** Constant-current topography, lock-in dI/dV, Lawler-Fujita correction; three dopings, several bias energies, two or more fields.

**What standard practice requires.** Setpoint and modulation stated; setpoint factor removed or bounded, for instance by ratio maps [C-004].

**Assessment.** The atomic-resolution maps are of high quality: the Bragg lattice, internal stripes and plaquettes are resolved, and mapping the same compound at three dopings is a real strength. Gap: no setpoint or modulation amplitude anywhere.

**Claims affected.** B-04, C-02, G-06.

**What would close it.** Setpoints and Z or R maps.

## Topic 3: Fourier analysis

**What the paper does.** Symmetrised FTs and line cuts along the Bragg direction (Figs. 1g, 2f, S1-S3).

**What standard practice requires.** Peak and background fit, width, q-resolution; unsymmetrised check (unverified judgement, P-11).

**Assessment.** Gap: the 1/8 structure is modest (clearest at 10 mV) on a steep background, differs between fields, has no fit or width, and no FT is shown for the large p = 0.05 maps. A reviewer FT of the figure images of Fig. 2(a,b) found no isolated maximum at 0.125; compressed pixels limit what this shows.

**Claims affected.** B-02, B-05, B-07, G-01.

**What would close it.** Fits on raw data for every field, with a randomised-arrangement null.

## Topic 4: Masking and filtering

**What the paper does.** Replaces dark-pit regions by the mean and compares FTs; band-pass filters at 1/8 (Fig. S2).

**What standard practice requires.** A control with random masks of the same area and shape; a stated selection rule.

**Assessment.** Gap: masked squares are about 5-16a0 on a side and cover at least 13 % of the field; at 10 mV the 1/8 region falls more than other features, but at 150 mV mainly the low-q background drops, and the FT scaling needed to compare with area loss is not stated; no control. The filtered images carry no overlap statistic.

**Claims affected.** D-01, D-02, D-03.

**What would close it.** Random-mask distribution and pit-amplitude cross-correlation.

## Topic 5: Representative regions and replication

**What the paper does.** Linecuts and small fields chosen to show the effect (Figs. 1h, 2a, 2e, 3f).

**What standard practice requires.** Selection rule and statistics of spacings over all chains or pits.

**Assessment.** Gap: no spacing histogram. Fig. S3 matches a field already in Ref. 20 [C-001].

**Claims affected.** B-03, B-06, B-07, D-05, E-01, B-05.

**What would close it.** Spacing distributions compared with random placement.

## Topic 6: Monte Carlo model

**What the paper does.** Classical plaquette model with dopant potential and orientation-dependent attraction; phase diagram in (gβ, W) (SI VI).

**What standard practice requires.** Lattice size, sweeps, rendering rule, and a non-interacting null.

**Assessment.** Largely sound as an illustration: interaction and energies are written out and the parameter dependence is shown. A reviewer re-implementation reproduced the enhancement near 0.1 and its absence for random placement. Lattice size, sweep number and decay factor are not stated. The 4a0 unit and the attraction are inputs, so the model shows sufficiency.

**Claims affected.** F-01, F-02, G-02.

**What would close it.** Code release and the unstated parameters.

## Topic 7: Pair-density evidence

**What the paper does.** H and D maps from the same dI/dV data (Fig. S1).

**What standard practice requires.** Separation from density-of-states modulation, or a condensate or gap-energy probe [C-005].

**Assessment.** Gap: unnormalised H and D follow any overall spectral modulation.

**Claims affected.** C-02, G-04.

**What would close it.** Normalised spectra, gap-energy maps or Josephson STM, several dopings.

## Topic 8: Availability

**What the paper does.** Data on request; no code statement; full supplement in the PDF.

**What standard practice requires.** Deposited data and analysis code.

**Assessment.** Gap.

**Claims affected.** none.

**What would close it.** A repository with raw maps and scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data, code availability | departs | Topic 8 |
| P-2 | Values and figures consistent | complies | D-06; Topic 2 |
| P-3 | Repeated data stated | departs | B-05 |
| P-4 | Null or control shown | departs | D-02, D-03; Topic 4 |
| P-5 | Alternatives tested | departs | G-02, G-04, G-05 |
| P-6 | Conclusions matched to results | departs | G-03, G-07 |
| P-7 | Processing described and robust | not enough detail to tell | Topics 3, 4 |
| P-8 | Sample size, region choice | departs | Topic 5 |
| P-9 | Uncertainties on quantities | departs | A-02, D-06 |
| P-10 | Setpoint stated and handled | departs | B-04; Topic 2 |
| P-11 | Resolved FT peak | departs | B-02; Topic 3 |
| P-12 | Pairing separated from DOS | departs | C-02; Topic 7 |

## Effect on verdicts

No verdict changed in Phase 5. (Phase 7 later changed D-02; see 07_verification.md.)
