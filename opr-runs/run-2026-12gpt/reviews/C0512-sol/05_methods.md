# Methods across claims

## Topic 1: Cleavage, identity and sampling

**What the paper does.** Methods p2 cites growth and hard x rays. III assigns a valence shoulder to polarity and F2 returns to the same nominal patches at two temperatures.

**What standard practice requires.** A domain label must be distinguishable from the response whose contrast is being estimated. Kato's independent core markers supply one implementation [C-017]. An exclusion from a bulk measurement requires a detectable concentration [C-045].

**Assessment.** gap. Spectra and maps from the same windows cross-check integration. A mask selected for a bright shoulder at 120 K could lose distinction on a noisier repeat by regression toward the mean. Independent n, surface age, boxes used for SD, exclusions and registration error are missing. The nominal endpoints straddle the literature transition. A cleave-specific transition was not determined.

**Claims affected.** A-01, A-02, A-07, C-01, C-03, D-08

**What would close it.** Record core shifts or a co-located independent marker. Lock and erode the domain masks, record fiducials through a cooling and warming cycle, and disclose all crystals, exclusions and replicate fields.

## Topic 2: Resolution and momentum assignment

**What the paper does.** II gives photon energy, objective and nominal angular and energy widths. F6c explicitly acknowledges the energy resolution.

**What standard practice requires.** The beamline report measures a reference edge and distinguishes imaging from angular modes [C-046]. A kz interpretation needs an explicit final-state calibration. Perpendicular momentum scans in [C-018] illustrate how to check periodicity.

**Assessment.** gap. The settings support micrometre-scale contrast. At EF, a free-electron estimate with an illustrative 5 eV work function gives k≈0.512√22=2.40 Å⁻¹. One degree corresponds to about 0.042 Å⁻¹ at normal emission. This conversion concerns angular resolution. It leaves the inner potential undetermined. A single 27 eV scan mixes uncertainty in the sampled plane with the apparent difference between two faces.

**Claims affected.** A-03, A-04, B-02, B-03, B-04, B-05, B-12

**What would close it.** Report reference linewidths, flux, polarization, dwell, angular bins, surface normal, inner potential, work function and spot test. Calibrate kz with an energy series.

## Topic 3: Energy windows, scaling and nulls

**What the paper does.** F2 uses opposite arrows to distinguish two bands. F3–4 compare the same nominal interval at other momenta. F7 moves to EF and F6c compares a transverse cut.

**What standard practice requires.** For a spatial comparison, preserve how the angular and energy selection creates the image [C-046]. Compare a fixed response with the alternative window separately. Orbital selectivity needs geometry [C-019].

**Assessment.** gap. Three momentum views and the deeper window give useful negative comparisons. A shared gain multiplying a spectrum would move its peaks together. Opposite local trends therefore contain information. An angular displacement can select different momenta at the same location and an energy shift can move intensity through a fixed edge. Their effects survive simple division. Integration, background and colour limits interact. The F7 yellow interval spans roughly 0.6±0.1 eV, about 12 resolution widths including unoccupied energy. A narrow gap can have little leverage on this integral.

**Claims affected.** C-03, C-09, C-11, C-14, D-07, E-02

**What would close it.** Give count units, display limits, actual integration bounds, background treatment, detector corrections and fiducial transforms. Show a normalized spectral ratio and translated-window controls alongside the original maps.

## Topic 4: Spatial statistics and replication

**What the paper does.** III p3 prints SD divided by mean on wide scans and a nested fine scan. F7 compares selected bright and dark locations.

**What standard practice requires.** The observed statistic should answer the intended comparison. This follows directly from the definition on p3. Surface regions may differ even at one temperature [C-017]. The independent unit for generalizing across cleaves is a cleave, and paired regions can improve precision within one.

**Assessment.** gap. Define D as (mean A − mean B)/(mean A + mean B). Define W as SD(A)/mean(A). A common positive multiplier leaves D and W unchanged, an additive offset changes both and a mask change alters both distributions. W gives no estimate of D. Under independent Poisson counting with expected intensity λ varying over pixels, total variance equals mean λ plus variance of λ. The corresponding squared CV contains 1/mean λ even at fixed fractional spatial modulation. Exposure normalization, backgrounds, shared denominators and drift modify this expression. The warm-to-cold wide values change W² by 0.000424 in the shallow channel and −0.001169 in the deep channel. At purely illustrative constant W≈0.106 with independent Gaussian cells the relative SE of a single SD is about 1/√(2n). Two independent scans would need order (1.96×0.106/0.002)² ≈ 10,800 effective cells per scan to distinguish the shallow difference at a nominal two-sided 95% threshold in that simple model. Pairing may improve this, spatial correlation may reduce information, and this calculation is no measured significance or prescribed sample size.

**Claims affected.** C-05, C-06, C-07, C-12, D-06, D-07, D-08

**What would close it.** Give raw and corrected means and SD separately. Use repeat differences at the same temperature for noise, paired blocks larger than the measured correlation length for uncertainty within scans, and replicate cleaves for generalization. Keep fields and window bounds fixed. Compare Cs and Sb over equal areas and define the M tolerance in advance.

## Topic 5: DFT and ARPES alignment

**What the paper does.** II specifies codes, cutoffs, pseudopotentials and grid. F1 and F6 overlay two planes from bulk theory. F6 reuses the parent calculation on cooling.

**What standard practice requires.** Report the cell of the source [C-001], reciprocal path, terminations, spin-orbit setting and the projections used to assign sites [C-019]. For a gap compare peak positions or lineshapes after convolution [C-013].

**Assessment.** gap. The implied repeat is 9.28 Å. The claimed cubic cell conflicts with the hexagonal source. The DFT overlay tests coarse dispersion. A comparison across the CDW also needs a distorted input or explicit data tracing replicas. At a schematic resolution of 50 meV, 0.2 eV is separable in principle, yet peak tails, background and normalization still control the difference. A bulk core-energy comparison [C-045] is useful but lacks momentum selectivity.

**Claims affected.** A-06, B-05, B-06, B-11, B-12, C-15, E-01, E-03

**What would close it.** Supply input files and convergence, overlay extracted peaks with uncertainties and compare slab and bulk bands including orbital weights. Give crystallographic directions for each panel and the effective kz acceptance.

## Topic 6: Mechanism and interface transfer

**What the paper does.** F1a shows Sb sites. F7 compares orbital windows at 60 K. III and IV connect this to local disorder, periodic order and superconducting contacts.

**What standard practice requires.** A site-specific mechanism must vary with the putative site perturbation. Termination-resolved diffraction is one structural comparison [C-068]. Polarity affects states in this family [C-069]. An interface inference also requires a boundary condition and a response observable.

**Assessment.** gap. A submicron spot can distinguish the extended patches seen on a 10 µm scale. It averages many unit cells. A random occupancy fluctuation, a periodic displacement and a surface potential correspond to three different observables. The data align only spectral intensities. A real boundary may introduce another potential or relax the cleaved surface.

**Claims affected.** E-05, E-06, E-08, E-09, E-10, E-11, E-12, E-13, E-16

**What would close it.** Register defect maps and structural order with spectra, then test hybridization and transparency for a defined contact. Restrict the present interpretation to hypotheses in the interim.

## Topic 7: Reanalysis and data access

**What the paper does.** II and captions describe settings. III gives selected spectra, two coefficients per warm field and wide and fine cold summaries. End matter on p6 goes from acknowledgements to the bibliography.

**What standard practice requires.** To reproduce the reported ratios a reader needs the actual masked numbers. Their sufficiency follows from SD/mean. The source beamline article distinguishes analyzer settings and spatial imaging [C-046], which need a record for each scan.

**Assessment.** gap. No raw arrays, script, direct data pointer or mask archive appears. Map colours carry ordering within a panel. Quantization and clipping prevent an intensity-CV audit. Recurring edges in wide scans help identify the field. The traces and temperature panels show differences in grain or shape. The same nominal positions across windows and common theory overlays are expected. The images supply no count-level independence audit.

**Claims affected.** C-05, C-06, C-12, D-07

**What would close it.** Deposit count cubes with coordinate axes, scan log, flux and calibration, scripts and DFT input/output. Include a manifest linking every panel to acquisition, box and processing version.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Underlying counts and spectra | departs | Topic 7 |
| P-2 | Executable analysis and input | departs | Topic 7 |
| P-3 | Crossing and contrast uncertainty | departs | Topic 4 |
| P-4 | Propagation of counting errors | departs | Topic 4 |
| P-5 | Instrument calibration and references | not enough detail to tell | Topic 2 |
| P-6 | Deep window and M comparison | complies | Topic 3 |
| P-7 | Box choice and scan sequence | not enough detail to tell | Topic 1 |
| P-8 | Defects versus ordinary alternatives | departs | Topic 6 |
| P-9 | Count to intensity conversion | not enough detail to tell | Topic 3 |
| P-10 | Raw and normalized availability | departs | Topic 7 |
| P-11 | Stability under window changes | not enough detail to tell | Topic 3 |
| P-12 | Exceptional claims requiring exclusions | not applicable | Topic 6 |
| P-13 | Independent evidence by observable | departs | Topic 6 |
| P-14 | Results behind closing inferences | departs | Topic 6 |
| P-15 | Physical and instrumental scales | complies | Topic 2 |
| P-16 | Labels settings units and assignments | departs | Topic 5 |
| P-17 | Derived coefficient arithmetic | complies | Topic 4 |
| P-18 | Scales paths and position labels | departs | Topic 5 |
| P-19 | Panel reuse and independence | not enough detail to tell | Topic 7 |
| P-20 | Independent sample size disclosure | not enough detail to tell | Topic 1 |
| P-21 | Intervals on spatial differences | departs | Topic 4 |
| P-22 | Selection exclusions and stopping | not enough detail to tell | Topic 1 |
| P-23 | Shot noise and spatial scatter | not enough detail to tell | Topic 4 |
| P-24 | Spot and acceptance calibration | not enough detail to tell | Topic 2 |
| P-25 | Independent surface polarity marker | departs | Topic 1 |
| P-26 | Polarization and orbital weights | departs | Topic 5 |
| P-27 | Space group of input | departs | Topic 5 |
| P-28 | Photon energy and folding | departs | Topic 2 |
| P-29 | Local structural order control | departs | Topic 6 |

P-12 has no tier 3 claim. P-17 covers the arithmetic on supplied inputs. Reproduction of the inputs is covered by P-1 and P-2.

## Effect on verdicts

No verdict changed.
