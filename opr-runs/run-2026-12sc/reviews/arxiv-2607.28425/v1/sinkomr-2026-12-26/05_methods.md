# Phase 5: Methods deep-dive

## Topic 1: Thermometry, filtering and excitation

**What the paper does.** Nominal 11-14 mK from a RuOx sensor; 10 kΩ and 1 nF low-pass on the sample board; electron temperature below 20 mK asserted from other devices; 0.5-1 nA ac (Methods p. 7).

**What standard practice requires.** For a saturation claim: a demonstration that the plateau is not set by radiation or heating, usually by changing the filtering [C-002][C-001].

**Assessment.** Gap. Saturation starting near 110 mK argues well against a simple electron-temperature floor. Beyond the RC stage no microwave filtering is described, no excitation-dependence data are shown, and no filtered/unfiltered comparison exists.

**Claims affected.** A-01, E-01, E-02, E-09.

**What would close it.** R(T) at one SC and one AM point with added microwave filtering and at three excitations.

## Topic 2: Operational definition of the two states

**What the paper does.** "Zero" means below noise; AM means finite saturation (p. 2); Tc and critical fields are 90% of normal resistance (p. 7).

**What standard practice requires.** A stated resistance floor and a saturation shown at each point classified.

**Assessment.** Gap in part. The noise is about ±2 Ω on the Fig. 1b SC trace, so "zero" is an upper bound of that order (4 Ω is about 1% of the SC normal resistance but 13% of the Fig. 1 AM normal resistance). The boundary is a continuous ramp (ED Fig. 1b, ED Fig. 9c), and one analysed AM point does not saturate (Fig. 2e, 3f). The 90% threshold gives an onset field, while the SC field quoted as 4 mT is a loss-of-zero field.

**Claims affected.** B-02, C-05, D-01, D-03, D-04, F-04.

**What would close it.** Plot saturation resistance and fitted onset temperature against gate voltage across the boundary; use one field criterion.

## Topic 3: Sample geometry, contacts and replication

**What the paper does.** Two eight-layer devices, three probe pairs in the first, silicon gate to dope contacts (ED Figs. 1, 9-11).

**What standard practice requires.** Replication across probes and devices, with a common coordinate system.

**Assessment.** Sound for the existence of the pockets. Gaps: no (n, D) axes or capacitances for the second device; W/L not stated; resistance values in the second device vary strongly between pairs; no non-local or swapped-probe test of current redistribution.

**Claims affected.** E-03, E-06, E-07, E-08, C-02.

**What would close it.** (n, D) overlay of both devices and a non-local measurement at a two-step gate point.

## Topic 4: Derived field and length scales

**What the paper does.** ξ from Bc⊥; BP ratios from B∥c and Tc (p. 7).

**What standard practice requires.** Both inputs of a ratio from the same gate point, with uncertainties.

**Assessment.** Gap. Arithmetic recomputes. No uncertainties are given. The B∥c values quoted for the Fig. 1 pockets are not shown and the AM value conflicts with ED Fig. 7g at that gate point. The stated "four times" is about three.

**Claims affected.** D-02, D-04, D-06.

**What would close it.** A table of gate point, Tc, Bc⊥ and B∥c with criteria and uncertainties.

## Topic 5: BKT analysis

**What the paper does.** Power-law fits to integrated I-V at one SC and one AM point (ED Fig. 6).

**What standard practice requires.** Exponent jump and resistive-tail form; unverified judgement, since [C-007] was not opened.

**Assessment.** Gap for the SC, stated by the paper in Methods; sound for the negative AM result.

**Claims affected.** C-03, C-04.

**What would close it.** R(T) fit at the same point.

## Topic 6: Data availability

**What the paper does.** "Source data are available for this paper"; other data on request (p. 10). No files are attached to the arXiv listing.

**What standard practice requires.** A repository with an identifier. 

**Assessment.** Gap: no location is given in this version.

**Claims affected.** None directly.

**What would close it.** Deposit the maps and line cuts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Same values across sections | departs | D-01, D-06; Topic 4 |
| P-3 | Derived numbers recompute | complies | D-04, D-05, D-06 |
| P-4 | Figures show what text says | departs | B-02, C-05, D-02 |
| P-5 | Separate panels, separate data | complies | repeats in ED Figs. 1, 6 are stated or are the primary pair |
| P-6 | Controls and alternatives measured | departs | E-02, E-03, E-04; C-02 |
| P-7 | Independent kinds of measurement | departs | transport only; D-03, F-07 |
| P-8 | Conclusions matched to results | departs | B-02, D-03, E-09 |
| P-9 | Values beyond limits accounted for | not enough detail to tell | D-06; B-05 |
| P-10 | Processing steps described | not enough detail to tell | Topic 2; E-06 |
| P-11 | Uncertainty and calibration | departs | Topics 1, 4 |
| P-12 | Devices, probes, point selection | complies | two devices, three pairs; selection rule unstated |
| P-13 | Filtering or electron-temperature test | departs | E-02; Topic 1 |
| P-14 | Saturation at each AM point, linear response | departs | C-05, E-01 |
| P-15 | BKT beyond α = 3 | departs | C-03 (unverified benchmark) |

## Effect on verdicts

No verdict changed.
