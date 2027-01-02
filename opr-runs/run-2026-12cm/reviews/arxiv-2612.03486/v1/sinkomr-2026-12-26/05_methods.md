# Phase 5: Methods deep-dive

## Topic 1: Specimens and dimensions

**What the paper does.** Three silicones, one width (45 mm) and thickness (1.4 mm), H = 4 or 5 mm (p. 7). Cure schedules are stated.

**What standard practice requires.** Dimensions in text should match the data.

**Assessment.** Sound for preparation; gap for PDMS: Fig. S1 implies H = 4.0 mm against the stated 5 mm.

**Claims affected.** B-01, B-03

**What would close it.** Raw files and measured grip separation; how H and t were measured.

## Topic 2: Mechanical testing and onset

**What the paper does.** Displacement control at 0.05 mm/s; λc at the force peak (pp. 3, 7). One rate.

**What standard practice requires.** Onset confirmed by observation; rate stated.

**Assessment.** Sound rate statement; gap: no imaging of onset, no load-cell range or calibration.

**Claims affected.** A-01

**What would close it.** Video of the notch; load-cell specification.

## Topic 3: Replication and uncertainty

**What the paper does.** Fig. 3 has error bars on method (0) only; SD is over three notch-length means.

**What standard practice requires.** Number of independent specimens and meaning of error bars stated [checklist C-STATISTICS].

**Assessment.** Gap: no specimen count, error bars undefined, no uncertainty on methods (1)-(4). PDMS bars (about ±7.5 %) are as large as the method differences.

**Claims affected.** B-02, C-01, C-08

**What would close it.** State n per condition and propagate to each method.

## Topic 4: Constitutive fitting

**What the paper does.** One-term Ogden, least squares to 50 % of δc (p. 3).

**What standard practice requires.** Show sensitivity to the window and report fitted values per specimen.

**Assessment.** Sound model choice; recomputation of Eq. (11) with Table S1 values reproduces plotted diamonds. Gap: no window scan, toe treatment unstated, α source for methods (3)-(4) unstated.

**Claims affected.** C-10, C-11

**What would close it.** Window scan; state α.

## Topic 5: Design of the comparison

**What the paper does.** Each notched-specimen method is compared with the pristine-integral result at the same λc.

**What standard practice requires.** A reference for each method.

**Assessment.** Sound and informative: the reference is computed for every notch length. The shared λc means the deviations measure reconstruction of ψ only.

**Claims affected.** C-01, C-04, C-05

**What would close it.** Report absolute toughness scatter across replicate specimens.

## Topic 6: Data and code availability

**What the paper does.** No statement. Analysis scripts were developed with AI assistance (p. 9) and are not shared.

**What standard practice requires.** Data and code in a repository.

**Assessment.** Gap.

**Claims affected.** B-01, B-03

**What would close it.** Deposit raw force-displacement files and scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | raw data availability | departs | Topic 6 |
| P-2 | analysis reproducible | departs | C-10; Topic 4 |
| P-3 | uncertainties carried through | departs | Topic 3 |
| P-4 | calibration described | departs | Topic 2 |
| P-5 | reference for each method | complies | Topic 5 |
| P-6 | alternatives tested | not enough detail to tell | C-02, C-06 |
| P-7 | fit range robustness | departs | C-11 |
| P-8 | conclusions match evidence | complies | E-05, E-06; C-10 departs |
| P-9 | values agree across paper | departs | B-01, B-03 |
| P-10 | derived numbers recompute | departs | B-03 |
| P-11 | specimen number stated | departs | Topic 3 |
| P-12 | onset independently identified | departs | A-01 |
| P-13 | pure-shear geometry adequate | not enough detail to tell | E-04; H/W about 0.09 to 0.11, one thickness |
| P-14 | rate and dissipation | not enough detail to tell | E-05 |
| P-15 | parameter identifiability | complies | A-06, C-08 |
| P-16 | comparable literature material | departs | D-03 |

## Effect on verdicts

No verdict changed.
