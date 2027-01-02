# Methods deep-dive

## Topic 1: Samples, films and devices

**What the paper does.** Six MBE samples and two lithographic devices cut from S5 and S6 (Table 1, pp. 7-8).

**What standard practice requires.** Controls matched to the heterostructures, and devices shown to share the parent film's properties.

**Assessment.** Sound: single-layer controls for InMnAs and Cd3As2 are included. Gap: no 17 nm InMnAs or buffer-only control; no measured Mn content; S6-F differs strongly from S6 (electron density 5.1e12 against 9.9e13 cm^-2, sheet resistance about 2800 against 140 Ω, AHE present against absent) with no explanation.

**Claims affected.** B-05, B-07, C-09, C-13, E-05.

**What would close it.** Transport of S6-F before and after lithography, a buffer control and composition analysis.

## Topic 2: Hall analysis and shunting

**What the paper does.** Antisymmetrized ρxy is read directly as an AHE amplitude; σxy is discussed only for ungated samples, in missing SI.

**What standard practice requires.** In a parallel-channel stack, compare σxy (or ρxy/ρxx²), because ρxy depends on the total conductance [derivation in E-03].

**Assessment.** Gap. ρxx changes by 1.7-2.6 times over the gate range, so the resistance signal mixes channel conductance with magnetic response.

**Claims affected.** C-03, C-04, E-03, E-04.

**What would close it.** σxy(H, Vg) from ρxx and ρxy taken at the same temperature.

## Topic 3: Curie temperature extraction

**What the paper does.** Arrott plots at 1 K steps; one panel shown (Fig. 4e).

**What standard practice requires.** Extrapolated intercepts with positive slope that cross zero at TC [C-014].

**Assessment.** Gap: see C-05. No S6-F data, no fit window, Vg of the panel not among the plotted points, the legend lists 7 K with no distinguishable curve, and 11 K is absent.

**Claims affected.** C-05 to C-08, C-11, C-12, E-02.

**What would close it.** Show all isotherms and fits; add remanence-based or magnetometric TC.

## Topic 4: Electrostatics

**What the paper does.** 30 nm Al2O3 gate; CNP from the ρxx maximum; 1D Poisson model.

**What standard practice requires.** Gate capacitance, Hall sign across neutrality and model inputs equal to measured densities.

**Assessment.** Gap: field conversion inconsistent (C-10); CNP not confirmed (C-02); model hole density ten times the measured value (D-02).

**Claims affected.** C-02, C-10, C-11, D-02.

**What would close it.** C-V or Hall data versus Vg and a rerun of the model.

## Topic 5: Statistics, replication and uncertainty

**What the paper does.** One device per thickness; ±1 K bars from the temperature step; no repeat sweeps.

**What standard practice requires.** Repeatability for an effect near the resolution.

**Assessment.** Gap for the non-monotonic reading, whose amplitude is one to two temperature steps.

**Claims affected.** C-07, C-08, E-02.

**What would close it.** Repeat cooldowns, a second device and finer temperature steps.

## Topic 6: Supplementary material and data

**What the paper does.** Refers to SI I-V; data on request with a placeholder link.

**What standard practice requires.** Supplied supplement and deposited data.

**Assessment.** Gap: the SI is not in the arXiv record.

**Claims affected.** A-03, B-07, E-05, E-07.

**What would close it.** Post the SI and data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Uncertainties on derived values | departs | C-06, C-11 |
| P-3 | Control with effect absent | departs | E-02, Topic 1 |
| P-4 | Alternatives tested | departs | E-02, E-03 |
| P-5 | Processing stated and shown | not enough detail to tell | C-05, Topic 2 |
| P-6 | Evidence matches claim size | departs | E-02, E-06 |
| P-7 | Internal consistency | departs | C-09, C-10, E-04 |
| P-8 | Replication | departs | Topic 5 |
| P-9 | AHE separated from shunting | departs | E-03, Topic 2 |
| P-10 | Arrott criterion met | departs | C-05 |
| P-11 | Gate field conversion | departs | C-10 |
| P-12 | CNP confirmed by Hall sign | departs | C-02 |

## Effect on verdicts

No verdict changed.
