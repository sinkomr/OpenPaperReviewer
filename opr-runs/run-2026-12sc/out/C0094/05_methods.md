# Methods deep-dive

## Topic 1: Growth and phase identification

**What the paper does.** Sputtering in two systems, coupled θ-2θ XRD and AFM (Secs. 2, 6.1, 6.2; Table S1).

**What standard practice requires.** Phase purity of textured films is usually backed by a second probe such as transport, microscopy or off-axis diffraction, as in Alegria et al. [C-007].

**Assessment.** Sound for the main result: the β-to-α change is large and seen in both XRD and AFM, and Tc values near 4.2 K agree. Gaps: no transport beyond Tc, phase for some films assigned by AFM alone without saying which, no Ta thickness, no base pressure.

**Claims affected.** A-02, A-05, A-07, A-13, D-06

**What would close it.** State Ta thickness, list the evidence per film, add RRR.

## Topic 2: Design of the growth-window comparison

**What the paper does.** Ar flow and Ti thickness are varied in one system; the second is used for reproduction.

**What standard practice requires.** A claim about a wider window compares seeded and unseeded films over several matched settings; Bu et al. show unseeded room-temperature α-Ta is reachable by tuning [C-008].

**Assessment.** Gap: one swept variable for the comparison, no unseeded room-temperature control in the AJA system.

**Claims affected.** A-03

**What would close it.** Matched seeded and unseeded grid over power, pressure and flow, in both systems.

## Topic 3: Resonator fits and participation analysis

**What the paper does.** Per-resonator fits of Eq. 1, then a weighted one-parameter fit per device against pMS (Secs. 6.4, S8).

**What standard practice requires.** Treatment effects are read from fits that describe their data, with many devices per treatment, as in Crowley et al. [C-001].

**Assessment.** Sound: power and temperature sweeps, a geometry series, several fit methods shown side by side, and correlated parameters disclosed. Gap: the D5 device fit does not describe its data (reduced χ² about 4-7 depending on weighting, from values read off the drawing), and method-to-method spread is not carried into the errors.

**Claims affected.** B-01, B-02, B-03, B-06, B-07, D-03

**What would close it.** Include the method spread as an uncertainty, report χ² per device, and repeat D5.

## Topic 4: Device sampling and confounds

**What the paper does.** Ten chips; one per treatment for seeded films (Table S2).

**What standard practice requires.** One factor varied at a time, with replicate chips [C-001].

**Assessment.** Gap: the optimized-clean seeded chip is the only seeded AJA chip and was cooled with a different wiring; the long-BOE seeded result is one chip. The high-temperature result is replicated over four chips.

**Claims affected.** B-03, C-03, C-04, C-10

**What would close it.** Replicate chips from one wafer for each treatment.

## Topic 5: Temperature-dependent modelling

**What the paper does.** TLS plus Mattis-Bardeen quasiparticles for films without activation; Arrhenius loss with the same Tact reused for the shift (Sec. 6.5).

**What standard practice requires.** A shared energy scale is tested by fitting loss and shift independently; Bahrami et al. report activation temperatures from both channels [C-003].

**Assessment.** Sound for the quasiparticle part: αk from loss and shift agree within about 10% and the magnitudes recompute. Gap for the activated part: Tact is imposed on the shift, so the common scale is not tested; the highest shift points exceed the curves (as do the D4 and D6 loss points).

**Claims affected.** C-02, C-07, C-08

**What would close it.** Free Tact in the shift fit; field-cooled measurements.

## Topic 6: Calibration and uncertainty

**What the paper does.** Ti rate from AFM step height; photon number from input-line calibration with stated systematic limits (Sec. S4); fit covariance errors.

**What standard practice requires.** Uncertainties carried into derived values and calibration shown.

**Assessment.** Sound: the photon-number systematics are described and do not move QTLS,0. Gaps: Ti calibration data not shown; T1 spreads and roughness lack sample statistics; tan δ interval does not reflect the scatter.

**Claims affected.** A-08, A-12, B-07

**What would close it.** Show the step-height calibration.

## Topic 7: Data and code availability

**What the paper does.** A 4TU repository is cited for raw data and code (p. 11).

**What standard practice requires.** Data and code with a persistent identifier.

**Assessment.** Sound as stated. The repository host was not reachable from this session, so its contents were not checked.

**Claims affected.** none

**What would close it.** Nothing needed from the paper.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data deposit identifier | complies | Topic 7 (contents not opened) |
| P-2 | code and analysis choices | complies | Topic 7 |
| P-3 | same samples and values | departs | B-02, B-05, C-05, C-11 |
| P-4 | derived numbers recompute | departs | B-02, B-06; C-02 and D-01 recompute |
| P-5 | figures match text | departs | B-05, C-07 |
| P-6 | separate data are separate | complies | A-06; Fig. 1 and S10 traces differ |
| P-7 | controls present | departs | A-03, B-03; C-09 has one |
| P-8 | blinding or fixed analysis | not enough detail to tell | none stated; fits are automated |
| P-9 | alternatives tested | departs | A-09, C-04, C-08 |
| P-10 | exceptional claims | not applicable | no tier-3 claim |
| P-11 | independent lines of evidence | complies | A-02 (XRD, AFM, Tc); Topic 1 |
| P-12 | conclusions match results | departs | A-03, D-04 |
| P-13 | values beyond limits | complies | B-01; T1 and Q are not beyond best reports |
| P-14 | processing described | complies | Methods 6.4, 6.5; C-02 note |
| P-15 | raw data available | complies | Topic 7 (not opened) |
| P-16 | robust to processing choices | departs | B-06, B-07, C-07 |
| P-17 | independent samples | departs | C-03, C-10; Topic 4 |
| P-18 | effect sizes with uncertainty | complies | B-04 |
| P-19 | exclusions disclosed | departs | B-05, A-15; Fig. S13 exclusions are stated |
| P-20 | scatter fits error bars | departs | B-07 |
| P-21 | uncertainty on headline values | departs | A-12, B-01, B-02 |
| P-22 | uncertainty propagated | departs | B-07, B-08, D-03 |
| P-23 | calibration described | not enough detail to tell | Topic 6 |
| P-24 | phase purity beyond θ-2θ | departs | A-05, D-06; Topic 1 |
| P-25 | matched participation comparison | departs | B-01 |
| P-26 | device spread measured | departs | B-03, C-03; Topic 4 |
| P-27 | participation fit describes data | departs | B-07 |

## Effect on verdicts

No verdict changed.
