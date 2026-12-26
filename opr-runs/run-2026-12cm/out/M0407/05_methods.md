# Phase 5: Methods deep-dive

## Topic 1: AFM acquisition

**What the paper does.** Force-distance curve at each pixel; height from Z-sensor data "at specific points of FDC"; HAR probes; FFTP approach (Sec. 2).

**What standard practice requires.** Stated pixel size, trigger force, height definition and scan size (unverified judgement).

**Assessment.** Gap. Per-pixel approach suits deep trenches, and Figs. 2 and 4 show floors reached; none of the parameters is given.

**Claims affected.** A-06, A-07, B-03.

**What would close it.** A settings table.

## Topic 2: tip shape and deconvolution

**What the paper does.** Applies a custom deconvolution (Sec. 2, Fig. 2) and shows raw beside corrected profiles, which is good practice.

**What standard practice requires.** A known or estimated tip shape; the reconstruction is an upper bound and is undetermined where the tip did not touch [C-001].

**Assessment.** Gap. Only a representative probe is shown (Fig. 1); the algorithm, the tip shape used, wear check and undetermined regions are not reported. The correction (5.5-7 nm) is large against the reported regional differences.

**Claims affected.** A-07, B-01, B-02, D-03.

**What would close it.** Tip characterization before and after the scan; reference cross-sections.

## Topic 3: statistics and replication

**What the paper does.** Mean and sigma per line (Fig. 5), CD mean and standard deviation against depth (Fig. 6).

**What standard practice requires.** Counts, independent units and repeatability (core card C-STATISTICS).

**Assessment.** Gap. One region; dummy is one line; no counts; sigma not decomposed into noise, roughness and line-to-line terms.

**Claims affected.** A-03, C-05, D-02.

**What would close it.** Per-line values, counts, repeat scans, several fields.

## Topic 4: calibration and traceability

**What the paper does.** Nothing stated for X, Y or Z.

**What standard practice requires.** Calibration references and an uncertainty budget (GUM practice, unverified judgement here).

**Assessment.** Gap. Sigma values are spreads, not measurement uncertainties.

**Claims affected.** B-02, B-04, B-06.

**What would close it.** Step-height and pitch calibration with an uncertainty budget.

## Topic 5: consistency and availability

**What the paper does.** Text, Fig. 5 and Fig. 6 mostly agree. No data or code statement.

**Assessment.** Gap: gate-only sigma differs between text and figure; Fig. 6c omits gate-only; Fig. 6d has on-NS points at -220 nm, below the 206 nm nanosheet top.

**Claims affected.** B-05, C-03, D-02.

**What would close it.** Corrected values; deposited height maps and tip model.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 5 |
| P-2 | analysis reproducible | departs | B-02; Topic 2 |
| P-3 | uncertainties and origin | departs | Topic 4 |
| P-4 | tip uncertainty propagated | departs | B-02; Topic 2 |
| P-5 | axis calibration described | departs | Topic 4 |
| P-6 | control or reference | departs | B-02 |
| P-7 | tip and drift alternatives | departs | B-02 |
| P-8 | processing described | departs | Topic 2 |
| P-9 | raw data shown | complies | Fig. 2; Topic 2 |
| P-10 | robustness to processing | not enough detail to tell | Topic 2 |
| P-11 | independent measurement types | departs | B-02, D-03 |
| P-12 | conclusions match results | departs | A-11, D-02, D-03 |
| P-13 | values consistent | departs | B-05, C-03 |
| P-14 | independent units stated | departs | Topic 3 |
| P-15 | effect sizes with uncertainty | departs | C-05 |
| P-16 | scatter fits noise | not enough detail to tell | Topic 3 |
| P-17 | tip shape and reachable surface | departs | Topic 2 |
| P-18 | force, height definition, pixels | departs | Topic 1 |
| P-19 | reference metrology | departs | B-02, D-03 |
| P-20 | repeatability and wear | departs | A-03, Topic 3 |

## Effect on verdicts

No verdict changed.
