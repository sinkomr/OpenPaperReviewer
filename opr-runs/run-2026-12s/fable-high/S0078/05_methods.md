# Phase 5: Methods deep-dive

## Topic 1: Electrical measurement and preparation of the I-V curves

**What the paper does.** Wafer-level bipolar sweeps with an HP 4156A on a semi-automated probe station; step time 0.1-1 s, amplitude 1-1.8 V, chosen "depending on device behavior and measurement protocol" (p. 20). Curves are interpolated to a common length, the voltage is scaled by the sweep range, points with |V| < 0.1 V are dropped, the logarithm of |I| is taken, and each curve is min-max scaled to 0-1 (p. 21). The stated purpose is that clustering be "governed by functional curve shape rather than absolute current magnitude".

**What standard practice requires.** Device studies are expected to show I-V data in absolute units, with device-to-device and cycle-to-cycle statistics and the measurement limits (the benchmark describes "the proper methods to display the data obtained") [C-012].

**Assessment.** Gap. The processing is described well enough to repeat, which is sound. But every curve in the paper is shown only after per-curve scaling: no current in amperes appears for any class, the analyzer's noise floor is not given, and repeated sweeps of one device are not reported. Per-curve scaling turns a curve at the noise floor into a full-range noise trace, which is what the "capacitive" panel of Fig. 4c looks like, and it removes the scaling of current with device area. Sweep amplitude and step time were adapted to device behaviour, so they are not independent of the class they are later used to explain.

**Claims affected.** A-04, A-07, B-03, B-09.

**What would close it.** Per class, the curves in amperes with the instrument floor marked; current against device area; class agreement between repeated sweeps of the same device.

## Topic 2: Clustering and aggregation into seven classes

**What the paper does.** A 34 x 34 self-organizing map (MiniSom), hyperparameters from "five consecutive 5-fold cross-validated grid searches" (p. 22, Table I); k-means, spectral clustering and HDBSCAN were tried and set aside because they "failed to produce physically interpretable and functionally coherent cluster representations" (p. 21); the 1156 nodes were merged into seven classes "guided by feature engineering" (p. 22).

**What standard practice requires.** Map quality measures and node occupancy, a stated criterion for the number of classes, and a stability test under resampling [C-017, record only: unverified judgement].

**Assessment.** Gap, of limited consequence. Reporting the methods that were tried and dropped is good practice, and the convergence check at half the iterations is sound. The cross-validation objective, the merging rule and the features are not stated, so the seven classes cannot be reproduced; the method and class number were selected by interpretability. For the paper's use of the classes as operational labels this matters little; it matters for the words "emergent" and "manifold-like".

**Claims affected.** A-02, A-03, A-05, A-06.

**What would close it.** The merging rule and features; a node-occupancy map; class assignments under bootstrap resampling.

## Topic 3: Yield estimation, wafer re-centring and the unit of replication

**What the paper does.** Class yields are ratios of class-specific to total kernel density estimates in an eight-parameter space, with bandwidths chosen by cross-validated grid search (p. 23-24, Table II); sensitivity is the maximum yield change along one parameter with the others marginalized (Fig. 9). For wafers "processed off-center" the radial origin is fitted per wafer by minimizing the azimuthal variance of the cluster map (SI p. 2-3).

**What standard practice requires.** The number of independent units behind each result, and effect sizes with uncertainties (C-STATISTICS cards).

**Assessment.** Gap. The density-ratio construction is a sensible way to correct for uneven sampling, and the bandwidth selection on held-out data is sound. Three things are missing. (1) Power, deposition time, gas ratio and time since fabrication are properties of a wafer, so their effects rest on at most 50 independent units collected over three years without randomization; the number of wafers per condition is not given, and Fig. S2 shows two wafers at one setting differing strongly. (2) No yield in Fig. 5, and no sensitivity in Fig. 9, carries an uncertainty; the bars in Fig. 9 are spreads across classes. (3) Fitting the radial origin to the cluster map uses the outcome to define the predictor, which can only strengthen the radial dependence; and the device field (an octagon with flats near 38 mm, read from Fig. S2) means that radii beyond about 40 mm are populated only by corner devices and by wafers with shifted origins, so the outermost part of Fig. 5 and Fig. 6b rests on few devices. The eight parameters omit the Cu deposition time and any measure of film thickness.

**Claims affected.** B-01, B-04, B-05, C-06, F-08.

**What would close it.** A table of wafers by setting; yields and sensitivities with wafer-bootstrap intervals; the radial analysis repeated with geometric wafer centres; the device count against radius.

## Topic 4: The device model used as an inverse model, and the "expected value"

**What the paper does.** Each class is "assigned" a defect-state representation "retrieved from device-level simulations" (p. 9), with details deferred to Ref. [32]. The map of Fig. 6b is described as an "ensemble averaged defect state expectation value" obtained by "weighting the regime-specific defect states (densities) with the experimentally observed cluster yield distributions" (p. 9-10).

**What standard practice requires.** For simulation of resistive-switching devices, recommended practice covers how model parameters are obtained and displayed [C-012]; an inverse problem needs an objective, uncertainties and an identifiability check.

**Assessment.** Gap, central to the paper. Ref. [32], read in full, shows one hand-chosen parameter set per class, with nine quantities changing together, the Cu density fixed by assumption for four classes, and the vacancy values chosen with reference to the trend that the present paper reports [C-001]. The two manuscripts cite each other for that trend. The paper's own caveat that the variables are effective, not physical concentrations (p. 26), is appropriate, but the Results and the abstract then treat the map as a reconstructed defect density. The reviewer reproduced Fig. 6b from Fig. 5 and Fig. 6a at 32 points: it is the yield-weighted mean of the logarithm of seven constants. It therefore contains exactly the information in Fig. 5, and the kind of mean, which the paper does not state, changes the centre-to-edge contrast from a factor of 1.7-3.2 (arithmetic) to 3-9 (logarithmic).

**Claims affected.** C-01, C-02, C-03, C-04, C-05, C-07, C-09, A-04, F-01, F-02.

**What would close it.** A documented fit with intervals and a test of alternative parameter sets; the averaging rule stated; an independent measurement of any defect-related quantity against radius.

## Topic 5: Plasma simulation

**What the paper does.** A 2D/3V particle-in-cell/Monte Carlo collision simulation with an Ar/O2 chemistry, a surface-coverage model and a machine-learned sputter-yield surrogate, at one condition (p. 26-27; Fig. 7 caption). It reports that the deposition rate comes out about ten times too low and argues that ion flux and stoichiometry are less affected (p. 13).

**What standard practice requires.** Verification against benchmarks and results "accompanied by estimates of relevant errors" [C-013]; for reactive sputtering, the working point established and the film composition measured [C-016, record only: unverified judgement].

**Assessment.** Gap. The model is a serious kinetic treatment and the paper is open about the rate mismatch, which is to its credit. But there is no numerical-convergence statement, no error estimate, no comparison of any output with a measurement other than the failed rate comparison, and no measured film composition. The domain ends at the wafer radius (Fig. S4). The mean ion energy shows unexplained steps at r = 10 and 20 mm (Fig. 7c). Only one condition was simulated, so the model says nothing about the power and time dependence that the experimental analysis resolves. The paper describes the experiments as a poisoned-mode window insensitive to oxygen fraction (p. 25), which sits uneasily with a simulated film whose composition is set by a flux balance.

**Claims affected.** D-01, D-02, D-03, F-01, F-03, F-08.

**What would close it.** A run with the sputter yield rescaled to the measured rate; runs at the 125 W and 200 W conditions; the simulated Si flux profile; measured thickness and composition at centre and edge.

## Topic 6: Molecular dynamics

**What the paper does.** ReaxFF cells of 3450 atoms at x = 2, reduced in steps of 0.1 by random oxygen removal and re-relaxed; Ar impacts at about 35 eV, 1 ps impact and 1 ps relaxation each; defects counted with distance cutoffs and a geometric vacancy test; maps smoothed with a Gaussian kernel (p. 28-30). A test with 100 ps of extra equilibration is reported (SI p. 9-10), as is a justification of the bulk/surface hybrid setup.

**What standard practice requires.** Validation of the force field and structures against measured structure [C-018: the cited ReaxFF work was "first validated on structural properties of pure silica"], and uncertainties from independent realizations.

**Assessment.** Gap. Sound points: the equilibration test with its numbers, the exclusion of stress from the main maps once it proved protocol-dependent, and the explicit statement of cutoffs. Gaps: (1) the ion energy exceeds the plasma simulation's 16-28 eV and its fall with radius is ignored (E-08); (2) one chain of cells with no independent realizations, smoothed with a kernel as wide as the sampling step, and no error bars; (3) the Si-rich cells are validated only by a density comparison whose sign is opposite to the experiment cited (E-06), and their bond ratio is about twice the bond-counting value; (4) about 10 % of Si in the unbombarded x = 2 cell counts as under-coordinated, and no sensitivity to the cutoffs is given; (5) the vacancy count, the descriptor carried into the argument, is the least robust (19 % change on equilibration) and depends on a definition in which closer Si pairs count as bonds.

**Claims affected.** E-01 to E-08, F-04.

**What would close it.** Maps at 17 and 27 eV; three or more independent cells per composition with error bars; unsmoothed line plots; density and coordination statistics of the Si-rich cells against experiment.

## Topic 7: Consistency between the forward and reverse results

**What the paper does.** It compares the range of MD vacancy densities with the range of device-model values and calls the overlap "qualitative cross-scale consistency" (p. 14).

**What standard practice requires.** Quantities obtained in different ways compared at the same conditions, in the same units (the consistency and evidence cards).

**Assessment.** Gap. The paper has x(r), ion flux(r) and the MD map, so the forward prediction of defect density against radius can be formed; it is not shown. The reviewer's reading of Fig. 7 and Fig. 8a gives 0.61-0.73 nm^-3 at the centre and 0.49-0.90 nm^-3 at the edge, flat within reading, against a three- to ninefold rise in Fig. 6b. Film thickness, which the companion model and earlier work on this stack identify as controlling the response [C-001], [C-002], changes with deposition time and probably with radius, and enters neither the forward nor the reverse analysis.

**Claims affected.** E-03, F-01, F-03, F-04, C-08.

**What would close it.** The forward-predicted profile overlaid on Fig. 6b for each power; thickness included as a variable in both analyses.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** "The data that support the findings of this study are available from the corresponding author upon reasonable request" (p. 30). No code statement. The Supplementary Information is included in the preprint.

**What standard practice requires.** Data for the main results in a repository with an identifier, and code or a description sufficient to reimplement (C-AVAILABILITY card).

**Assessment.** Gap. A data set of 50,000 curves with process metadata is the paper's most valuable asset and is not deposited. The class labels, the merging rule, the KDE code and the device-model parameter sets are needed to repeat any figure. The complete SI in the preprint is sound practice.

**Claims affected.** None directly; it limits what a reader can check for Groups A to C.

**What would close it.** Deposit the curves with metadata and class labels, and the analysis scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Code or reproducible analysis | departs | Topics 2, 4, 8 |
| P-3 | Uncertainty stated | departs | B-04, C-03, C-06, E-01, E-04; Topics 3, 6 |
| P-4 | Uncertainty carried through | departs | D-03, E-08; Topics 4, 5 |
| P-5 | Instrument calibration, noise floor | not enough detail to tell | A-07; Topic 1 |
| P-6 | Control comparison | departs | B-01, F-07; Topic 3 |
| P-7 | Protection against expectation | departs | A-03, C-01; Topics 2, 4 |
| P-8 | Alternatives tested by measurement | departs | C-08, F-03, F-05, B-03 |
| P-9 | Processing steps described | complies in part: curve preparation and KDE yes; merging rule, averaging rule no | A-02, A-03, C-05; Topics 1, 2, 4 |
| P-10 | Unprocessed data shown | departs | A-04, A-07; Topic 1 |
| P-11 | Robustness to processing choices | departs, except the MD equilibration test | A-03, E-04, E-07; Topics 2, 6 |
| P-12 | Independent lines of evidence | departs | C-01, C-04, D-01, E-03, F-01, F-03 |
| P-13 | Conclusions matched to results | departs | C-04, F-01, F-02, F-07 |
| P-14 | Values beyond established limits | not enough detail to tell (defect fractions, bond ratio); density trend departs | E-02, E-04, E-06 |
| P-15 | Same values everywhere | departs in places: ion energy 35 eV against 16-28 eV; captions "x ∈ [0, 1]"; "203-dimensional" | E-08, A-01, A-02 |
| P-16 | Numbers recomputable | complies for map size and flux ratio; departs for Eq. (1) | A-02, D-04, C-03, C-05 |
| P-17 | Figures show what the text says | complies in most cases; departs for B-04, B-05, E-02, E-06 | B-04, B-05, D-02, E-02, E-06 |
| P-18 | Separate results, separate data | departs: Fig. 6b is Fig. 5 re-encoded (Fig. S3 is declared redundant by the paper) | C-05, C-07 |
| P-19 | Unit of replication | departs | B-01, B-05, C-06; Topic 3 |
| P-20 | Effect sizes with uncertainties | departs | B-04, B-05, C-06 |
| P-21 | Analysis choices disclosed | complies in part: discarded clustering methods disclosed; exclusions and choice of shown conditions not | Topics 2, 3 |
| P-22 | Scatter fits the measurement | not applicable to the smoothed KDE and MD maps as such; the exactly equal Cu values of four classes are explained by C-02 | C-02; Topics 3, 6 |
| P-23 | Variability and absolute I-V reported | departs | A-04, B-03; Topic 1 |
| P-24 | Current against area | departs | B-09, F-05, A-07 |
| P-25 | Cluster validation | departs | A-02, A-03, A-05, A-06; Topic 2 |
| P-26 | Model parameters identified, not chosen | departs | C-01, C-02, C-04; Topic 4 |
| P-27 | Plasma simulation benchmarked and validated | departs | D-01, D-03; Topic 5 |
| P-28 | Sputtering working point and composition measured | departs | D-01, B-08; Topic 5 |
| P-29 | MD structures validated, with statistics | departs, except the equilibration test and the x = 2 density | E-04, E-05, E-06; Topic 6 |

## Effect on verdicts

No verdict changed.
