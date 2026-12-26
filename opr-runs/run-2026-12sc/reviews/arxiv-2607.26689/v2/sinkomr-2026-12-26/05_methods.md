# Phase 5: Methods

## Topic 1: Switching-current extraction

**What the paper does.** One upward DC sweep per setting from zero, Isw at a 1.5 µV threshold (p. 3-4).

**What standard practice requires.** Sweep count, rate and spread of switching values, since switching is stochastic (unverified judgement).

**Assessment.** Gap. No repeat count or noise is given. From colour digitization the 0 V maps scatter by about 7 nA; Fig. S2a transitions are rounded at negative Vtip. Conclusions about hundreds of nA are unaffected.

**Claims affected.** B-04, B-08.

**What would close it.** Report sweeps per point, rate and repeatability; show a threshold variation.

## Topic 2: Reduction of maps to numbers

**What the paper does.** Fig. 2f takes the extreme of each biased map and the mean of the 0 V map (p. 5); Fig. S4h appears to use the extreme at 0 V too; Fig. 3 "from grids" uses a "junction center" value not defined.

**What standard practice requires.** One estimator for all settings, stated.

**Assessment.** Gap. Selecting an extreme among noisy pixels enlarges the apparent modulation and the slope. The fixed-position sweep is free of this.

**Claims affected.** B-04, B-05, B-08.

**What would close it.** Fit a smooth profile per map.

## Topic 3: Reference state across datasets

**What the paper does.** Gate calibration (Fig. 1d), maps (Fig. 2), centre sweeps (Fig. S2) and distance sweeps (Figs 3, S7) are combined at nominal VBG = -3 V.

**What standard practice requires.** A reference measurement with the tip retracted in each session, or a statement of drift.

**Assessment.** Gap. J1 zero-tip Isw is about 420 nA in Fig. 1d and 283 nA in Figs 2 and S2; far-tip values in Fig. S7 are 240-247 nA; the d = 100 nm centre points are 123/405 (S2b) and 101/370 nA (S7). In J2, d = 100 nm at -10 V is 97 nA in Fig. S4h and 172-180 nA in Fig. 3b. The signs and sizes of the effects survive; ratios and fitted offsets are affected.

**Claims affected.** B-05, D-04, D-05.

**What would close it.** Dates and order of datasets, reference Isw for each.

## Topic 4: Position and height

**What the paper does.** Says no topography of the junctions was acquired (p. 2) and that position relies on topography, with markers provided (p. 8).

**What standard practice requires.** Registry and height referenced to a topography scan, as in Ref. [61] [C-001].

**Assessment.** Gap. The basis of dvac = 70 nm and of the map outlines is undocumented. A d offset would change fitted A and δ.

**Claims affected.** A-06, B-03, B-10, D-02.

**What would close it.** Describe the approach and registration procedure.

## Topic 5: Controls

**What the paper does.** 0 V maps, both tip signs, hole-side reversal, two junctions, normal-state conductance maps.

**What standard practice requires.** An effect-off and sign-reversal control.

**Assessment.** Sound. These establish that the tip acts as a local gate on both Isw and G.

**Claims affected.** B-01, B-02, B-06, B-11.

**What would close it.** Nothing needed for the sign and size.

## Topic 6: Modelling

**What the paper does.** Kwant BdG with chosen parameters (Table S2); two-parameter fit of Eq. (1).

**What standard practice requires.** State which parameters are fitted; test against independent data; constrain the tip profile [C-003].

**Assessment.** Gap. No fitting procedure; a t inconsistent with the scaling rule [C-004]; simulated maps cover part of the window; Eq. (1) fits well but its density kernel omits the background doping; the two tip models imply widths differing about four-fold.

**Claims affected.** C-01 to C-05, D-02, D-03, D-06.

**What would close it.** Parameter table with origins; electrostatic calculation of the tip potential; code.

## Topic 7: Availability

**What the paper does.** "available within the article and its supplementary material" (p. 7); no code.

**What standard practice requires.** Numerical data and analysis or simulation code in a repository.

**Assessment.** Gap. The maps and sweeps exist only as images.

**Claims affected.** C-01, D-02.

**What would close it.** Deposit data and Kwant script.

## Note on digitization used by this review

Map values were obtained by matching the centre colour of each pixel, from 600 dpi renders, to the figure's colour bar; pixels under dashed outlines were skipped and values clip at the colour-bar ends. Fig. 3 red points were located by colour, with two stray points removed for -10 V, and fitted by linear least squares in amplitude and offset with εhBN = 3.5 (assumed). Treat digitized values as about ±10 nA (±15 nA for the small insets, which have their own colour bar).

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Processing steps described | departs | B-04; Topic 2 |
| P-3 | Complete uncertainties on β | departs | B-04, B-05 |
| P-4 | Absence and reversal controls | complies | B-01; Topic 5 |
| P-5 | Alternatives tested | departs | B-10, C-03 |
| P-6 | Conclusions match results | departs | E-06, E-07 |
| P-7 | Independent lines of evidence | complies | B-11 |
| P-8 | One value per quantity | departs | D-05; Topic 3 |
| P-9 | Derived numbers recompute | complies | B-05, B-06, B-12; exceptions C-05, D-06 |
| P-10 | Separate panels, separate data | complies | Figs S1f-j repeat Fig. 2a-e, as stated |
| P-11 | Sample and repeat numbers | not enough detail to tell | Topic 1 |
| P-12 | Scatter fits noise | not enough detail to tell | Topic 1 |
| P-13 | Sweeps and switching spread | departs | Topic 1 |
| P-14 | Tip profile constrained | departs | C-01, D-02, D-06 |
| P-15 | Registry by topography | departs | A-06; Topic 4 |
| P-16 | Transparency by cited definition | complies | A-04 |

## Effect on verdicts

Phase 5 changed no verdict. Changes made in Phase 7 are logged in 07_verification.md.
