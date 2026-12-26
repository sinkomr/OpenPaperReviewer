# Phase 5: methods

## Topic 1: LED mapping and assignment

**What the paper does.** Differential sweeps per LED, two statistics, automated thresholded assignment, conflict checks, manual curation, design-frequency arbitration (Secs. 4.3-4.4).

**What standard practice requires.** An acceptance criterion and, ideally, an error estimate; Martsen et al. state a 10σ threshold [C-002].

**Assessment.** Gap. The spatial pattern in Figs. 7-8 shows the map is largely coherent, but thresholds, automatic fraction and any accuracy test are absent. Conflict checks prevent duplicates, not swaps.

**Claims affected.** C-01, C-02, C-05, F-06.

**What would close it.** Masked-LED or repeat-mapping error rate; automatic-pass statistics.

## Topic 2: hardware

**What the paper does.** Charlieplexed PCBs, aluminium collimator, 1 K heat sinking, cryostat integration (Secs. 3, 4.1).

**What standard practice requires.** One LED illuminating one element, checked [C-003].

**Assessment.** Sound as a demonstrated working design; the schematic, layout and hardware are shown. Gaps: alloy stated two ways, cross-talk not quantified, alignment not shown cold.

**Claims affected.** A-09, A-10, A-12, F-01.

**What would close it.** Cross-talk ratio and an alignment drawing.

## Topic 3: summary statistics

**What the paper does.** Table 1 per network; unweighted mean and population spread over 11 networks for scatter.

**What standard practice requires.** A defined statistic and a stated meaning for ±.

**Assessment.** Gap. "Scatter" is not defined as computed; ± 0.92% is between networks; measured mean and collision mean do not reproduce exactly (1052.4 not 1052.6; 11.2 ± 2.4 not 11.1 ± 2.6).

**Claims affected.** C-03, D-01, E-01.

**What would close it.** Formulae, and a script from the resonator list to Table 1.

## Topic 4: exclusions

**What the paper does.** Network 9 excluded for a scratch; pathological resonators removed, about 3 per network.

**What standard practice requires.** Disclosure with counts.

**Assessment.** Network exclusion is disclosed with its reason; the resonator accounting and network 9 numbers are not given.

**Claims affected.** C-01, C-04.

**What would close it.** A table of designed, found, removed, unassigned per network including network 9.

## Topic 5: collisions and quality factors

**What the paper does.** Dark collisions from baseline sweeps; loaded estimate from a witness-pixel Qi (Fig. 9); Qc described in words.

**What standard practice requires.** One criterion [C-001] and the inputs of a projection.

**Assessment.** Gap: criterion ambiguous, Fig. 9 recipe and all Qc data absent.

**Claims affected.** E-01 to E-05.

**What would close it.** Qc and Qi distributions and the collision code or its rule.

## Topic 6: availability

**What the paper does.** No data or code statement.

**What standard practice requires.** A statement of where data and code are.

**Assessment.** Gap.

**Claims affected.** none directly.

**What would close it.** Release the resonator-to-pixel table with designed and measured frequencies.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | uncertainties and their meaning | departs | Topic 3; D-01, E-02 |
| P-3 | control for assignment correctness | departs | Topic 1; B-01, C-05 |
| P-4 | alternative causes tested | departs | D-05, D-06, E-05 |
| P-5 | processing and manual steps | departs | Topic 1; C-02 |
| P-6 | statements trace to results | departs | E-04, F-02, F-03 |
| P-7 | agreement across sections | departs | A-03, A-06, A-09, E-01 |
| P-8 | numbers recompute | departs | C-03, E-01; C-01 complies |
| P-9 | exclusions disclosed | not enough detail to tell | Topic 4 |
| P-10 | yield definition and accuracy | departs | C-01, C-02 |
| P-11 | cross-talk measured | departs | A-12 |
| P-12 | collision criterion | departs | E-01 |

## Effect on verdicts

No verdict changed.
