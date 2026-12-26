# Phase 5: Methods deep-dive

## Topic 1: Samples and composition

**What the paper does.** Two commercial sheets, RB41 and DG41, with composition and Tg taken from the literature (pp.3).

**What standard practice requires.** The variable being studied, here plasticizer fraction, is measured or documented.

**Assessment.** Gap: no plasticizer fraction or Tg measurement on the tested sheets; the cited sources for the numbers were not reachable.

**Claims affected.** A-02, B-07, D-06.

**What would close it.** TGA or extraction, and DSC, on the two sheets as tested.

## Topic 2: Rheology and time-temperature superposition

**What the paper does.** Frequency sweeps, horizontal shifts by least squares, van Gurp-Palmen check (pp.3-7).

**What standard practice requires.** Validity check of TTS; residuals and stated shift factors for any cross-material collapse (the paper's ref. [9], not opened: unverified judgement).

**Assessment.** Sound: raw data shown, automated shifting, van Gurp-Palmen plots shown and their failure at low frequency reported. Gap: no residuals, no tan δ overlay between materials, no value of the cross-material horizontal shift, one specimen as far as stated.

**Claims affected.** B-02, B-03, C-01, C-03.

**What would close it.** Ratio and residual plots of the collapsed G', G'' and tan δ, with replicate specimens.

## Topic 3: Sorption and diffusion

**What the paper does.** DVS on S-PVB at 25 °C; C-PVB data from [24]; ENSIC, Zimm-Lundberg, exponential diffusion model (pp.4, 9-12).

**What standard practice requires.** Common protocol for compared materials; uptake referred to the sorbing phase when a non-sorbing additive differs; specimen thickness stated for D (reviewer judgement).

**Assessment.** Sound: equilibrium steps and transient fits, raw trace shown. Gaps: cross-study comparison; thickness and uptake geometry not given; no uncertainty; dilution not considered; eq. 5 constants as printed do not reproduce Fig. 10.

**Claims affected.** A-03, D-04, D-05, D-06, E-03.

**What would close it.** Both sheets measured under one protocol with replicates, normalized to resin mass, constants quoted in φs.

## Topic 4: Bubble imaging and the cavitation argument

**What the paper does.** Image area ratio on three regions of one Hele-Shaw sample per material, identical ramp (pp.4-5, 12-13).

**What standard practice requires.** Independent specimens; a growth model with every gas that drives growth (arXiv:2412.04617, C-014).

**Assessment.** Sound: identical ramps, the overlap limitation of the two interfaces is stated. Gaps: error bars are spatial, no specimen replicates stated; TB has no criterion; top inset's abscissa undefined; rate law and ΔTB relation not derived; air transport omitted.

**Claims affected.** F-02, F-05, F-06, F-07, F-08.

**What would close it.** Replicate ramps, a stated onset rule, A/A0 against T − ΔTB, and a model solved for both materials.

## Topic 5: Uncertainty and replication

**What the paper does.** No uncertainty on any fitted constant or derived value; error bars only in Fig. 12.

**What standard practice requires.** Uncertainty on reported quantities, propagated to derived ones (JCGM 100:2008, not opened: unverified judgement).

**Assessment.** Gap: the collapses and the 3 % cluster-size difference cannot be weighed against scatter.

**Claims affected.** B-04, B-08, D-04, D-07, E-03.

**What would close it.** Replicates and fit uncertainties.

## Topic 6: Data and code availability

**What the paper does.** Data on reasonable request; a Python TTS routine mentioned, not provided; SI referred to and not in the arXiv version.

**What standard practice requires.** Data and code accessible (FAIR principles, C-012, abstract).

**Assessment.** Gap.

**Claims affected.** C-01, C-03.

**What would close it.** Deposit of raw sweeps, DVS traces, image ratios and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties on derived values | departs | Topic 5 |
| P-3 | Controls and alternative explanations | departs | D-06, G-04 |
| P-4 | Processing steps described | departs | Topic 4; F-02, F-08 |
| P-5 | Conclusions no stronger than results | departs | G-02, G-04, F-06 |
| P-6 | Values agree and recompute | departs | C-02, D-05, F-02 |
| P-7 | Independent specimens stated | not enough detail to tell | Topics 2-4 |
| P-8 | Collapse tested with residuals | departs | Topic 2 |
| P-9 | Sorption constants in same variable | departs | D-05 |
| P-10 | Rate law follows from theory | departs | F-05 |

## Effect on verdicts

No verdict changed.
