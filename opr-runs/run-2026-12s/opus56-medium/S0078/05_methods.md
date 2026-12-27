# 05 Methods deep-dive

## Topic 1: Data set and unit of replication

**What the paper does.** More than 50,000 devices on 50 wafers from three years of process optimisation (p. 19); up to eight process variables analysed (p. 23).

**What standard practice requires.** Process settings are applied to whole wafers, so the wafer or run is the replicate for power, time and gas ratio. Statistics should be reported with that unit. (Unverified judgement; C-011 is a general benchmark, read as an abstract.)

**Assessment.** The size is a real strength for within-wafer patterns. Gap: no count of wafers per setting, no wafer-level uncertainty, and Cu deposition time is varied (1.3–1.9 s) but not analysed.

**Claims affected.** B-02, B-03, B-04, B-07, D-06.

**What would close it.** A table of wafers with all settings, and yields with wafer-to-wafer spread.

## Topic 2: Curve processing and clustering

**What the paper does.** Drops |V| < 0.1 V, takes log|I|, min-max normalises each curve, trains a 34 × 34 SOM, aggregates to seven regimes by hand-made features (pp. 21–22).

**What standard practice requires.** Test for structure beyond that imposed by the map, stability, and disclosure of the aggregation rules (P-14, P-15).

**Assessment.** Preprocessing and hyperparameters are described clearly, and the failure of other algorithms is reported. Gap: the aggregation rules, the null test and the results of the other algorithms are missing. Per-curve normalisation removes absolute current, the quantity most useful for the later inversion.

**Claims affected.** A-03, A-04, A-05, C-06.

**What would close it.** The aggregation features and thresholds, a null data set, and absolute current levels per regime.

## Topic 3: Yield estimation and wafer re-centring

**What the paper does.** Ratio of kernel density estimates in eight dimensions, with cross-validated bandwidths; wafers re-centred to minimise azimuthal variance (p. 23; SI p. 2).

**What standard practice requires.** Folds split by wafer, because neighbouring devices on one wafer are not independent (P-16). An alignment chosen from the outcome data should be checked against a fixed centre (P-11).

**Assessment.** Correcting for uneven sampling is sound and well motivated. Gap: the fold split is not stated, and the effect of re-centring is not shown. The maps in Fig. S2 are filled on a grid of about 0.8 mm, roughly 7,000 or more cells against about 1,000 devices per wafer on average, so they seem to be interpolated; this is not said.

**Claims affected.** B-05 (size of the effect), C-03.

**What would close it.** Leave-one-wafer-out validation, yields without re-centring, and a note on how Fig. S2 was drawn.

## Topic 4: Inversion with the device model

**What the paper does.** One simulated curve per regime, whose (nVO, nCu) are then treated as reconstructed state variables (pp. 9–10, 25–26).

**What standard practice requires.** Free parameters, misfit and uniqueness (P-17).

**Assessment.** Gap, and the most serious one. Ref. [32] states that the Cu trend is an assumption and that vacancy values were chosen per class [C-001]. At least six other parameters vary between the sets, several through assumed functions of the defect density. The map in Fig. 6b also uses a geometric mean without saying so (C-03).

**Claims affected.** A-05, C-01, C-03, C-04, C-06, C-07, C-08, C-09, E-05, F-01, F-02.

**What would close it.** A global fit with uncertainties, to curves with absolute current.

## Topic 5: Plasma simulation

**What the paper does.** 2D/3V PIC-MCC with metastables, surface coverage, secondary electrons and a learned sputter-yield model, at one condition (pp. 26–27).

**What standard practice requires.** At least one comparison with measured rate and composition, and runs at the conditions compared (P-19).

**Assessment.** The model is detailed, and the tenfold rate error is disclosed. Gap: that error affects x directly (D-02); no composition or thickness is measured; the two powers compared in the experiments were not simulated.

**Claims affected.** D-02, D-04, D-06, E-06.

**What would close it.** Rate-corrected runs at 125 and 200 W, and measured x and thickness against radius.

## Topic 6: Molecular dynamics

**What the paper does.** ReaxFF/ZBL bombardment of a 3450-atom cell at 11 compositions, with strict vacancy criteria and an equilibration check (pp. 28–30; SI pp. S9–S10).

**What standard practice requires.** Replicates, and validation across the composition range (P-20).

**Assessment.** Definitions of defects are explicit, and the equilibration test is reported in full. The cell density for SiO2 recomputes to 2.24 g cm⁻³, as expected. Gap: no replicate count; the density trend below x = 1.7 is opposite to the cited experiment; a fixed 35 eV is used although Fig. 7c gives 17–27 eV.

**Claims affected.** E-01, E-02, E-04, E-06.

**What would close it.** Replicates, runs at 17–27 eV, and a density check for sub-oxides.

## Topic 7: Consistency between the two chains

**What the paper does.** States that the vacancy ranges are comparable (p. 14).

**What standard practice requires.** Comparison at the same wafer position and condition (P-7).

**Assessment.** Gap. The comparison can be made from the paper's own figures. At the wafer centre MD is 5–6 times higher; from centre to edge MD is nearly flat, where the reconstruction rises 5- to 8-fold (E-05, E-06).

**Claims affected.** E-05, E-06, F-01, F-02.

**What would close it.** An overlay of the forward prediction on Fig. 6b.

## Topic 8: Availability

**What the paper does.** Data on request; nothing on code (p. 30).

**What standard practice requires.** A repository or a reason (P-1, P-2).

**Assessment.** Gap. Regime labels, coordinates and process settings per device would let others test B-02, B-05 and F-04 directly.

**Claims affected.** None directly.

**What would close it.** Deposit the normalised and raw curves with metadata.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Code and analysis detail | not enough detail to tell | Topics 2, 4, 8 |
| P-3 | Same samples and values throughout | departs (density trend between text, Fig. 8c and Table S1) | E-02; A-01 |
| P-4 | Numbers recompute | departs (Eq. (1), Fig. 6b); complies (map size, MD cell) | C-02, C-03, A-02 |
| P-5 | Figures show what text says | departs in part | B-04, E-01, E-02, E-04 |
| P-6 | Separate panels, separate data | complies | Figs. 5 and S2 panels differ |
| P-7 | Comparison that could fail | departs | E-05, E-06; Topic 7 |
| P-8 | Alternatives tested by measurement | departs | B-02, D-04, D-06 |
| P-9 | Independent lines of evidence | departs | C-04, C-06, C-07 |
| P-10 | Conclusions match results | departs | F-01, F-02, F-07 |
| P-11 | Processing described and robust | departs in part | A-04, B-05, C-03; Topics 2, 3 |
| P-12 | Unit of replication | departs | A-01, B-02; Topic 1 |
| P-13 | Effect sizes with uncertainty | departs | B-03, B-04 |
| P-14 | Analysis choices disclosed | departs in part | A-04 |
| P-15 | Structure beyond the SOM's | departs | A-04, A-05 |
| P-16 | Folds split by wafer | not enough detail to tell | Topic 3 |
| P-17 | Unique device-model parameters | departs | C-06, C-08; Topic 4 |
| P-18 | Reporting for switching studies | not enough detail to tell (the benchmark was read as an abstract only) | Topic 1 |
| P-19 | Plasma model checked | departs | D-02, D-04; Topic 5 |
| P-20 | MD convergence and validation | complies on equilibration; departs on replicates and sub-oxide density | E-02, E-07; Topic 6 |

## Effect on verdicts

No verdict changed.
