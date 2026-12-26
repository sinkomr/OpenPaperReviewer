# Methods deep-dive

## Topic 1: Variable-load compression measurement

**What the paper does.** A rotating wire grid mixes hot and cold loads to give 91.1–283.3 K; a 298 K point is added with a load directly before the horn (Sec. 3, Fig. 8).

**What standard practice requires.** One optical path for the points being compared, or a null measurement showing that changing the path adds no offset (judgement; no benchmark source was opened).

**Assessment.** Gap. The grid sweep is well made: Fig. 8 is straight to within about 0.5 % over 91–283 K (rms 0.006 µW). The compression is in the one point from the other configuration (2.0 % below the grid-only line). No smooth law fitting the grid points produces that step; a temperature-scale offset of about 8 K between the two paths would. A fixed offset alone would not explain the variation between Fig. 9 points, so the split between artefact and compression is open.

![Residuals of the Fig. 8 points from a line through the wire-grid points](figures/fig8_residuals.png)

*Redrawn from the marker positions of Fig. 8 of Nakajima et al., arXiv:2612.13197v1 (PCTJ example), taken from the marker coordinates in the PDF and plotted as residuals from a line fitted to the wire-grid points.*

**Claims affected.** C-01, C-04, D-01.

**What would close it.** A null measurement, or a 298 K point reached through the grid path.

## Topic 2: Definition of compression and the fit window

**What the paper does.** Fits the lower-temperature data ("e.g., < 150 K") and takes the deviation at 298 K (Sec. 4.2).

**What standard practice requires.** The reference gain stated and taken where compression is negligible, with the same definition in the calculation (judgement).

**Assessment.** Gap. On the Fig. 8 marker coordinates the result is 0.5 % (<150 K), 1.2 % (<170 K), 1.4 % (<200 K) and 2.0 % (all grid points). If compression is c·x, with x the total input power (load plus about 96 K, the fit's zero-power intercept), a line fitted to loaded data has already absorbed part of it, so the deviation from that line is smaller than the compression relative to small-signal gain. Calculation: for a line through the points at x1 and x2, deviation at x3 ≈ c(x3−x1)(x3−x2)/x3; with loads of 91, 150 and 298 K (x1 = 187, x2 = 246, x3 = 394 K) this is c × 78 K, against c × 394 K, one fifth. Whether the calculated curves use the same definition is not stated, and the free gain shift would absorb a constant factor.

**Claims affected.** C-04, D-01, D-02.

**What would close it.** State both definitions and compute the curves with the measurement's fit window.

## Topic 3: Conversion gain and comparison with theory

**What the paper does.** Gain from Y-factor system gain minus shot-noise IF gain, then shifted along the axis to fit the curves (Sec. 4.2).

**What standard practice requires.** A comparison whose free parameters are stated and independent of the quantity tested (judgement).

**Assessment.** Gap. The shift largely sets the level of agreement; its size and whether it is common are not given. The calculation is not written out, and the bandwidth percentages do not match the curve spacing.

**Claims affected.** D-02, D-03, D-04, D-06, D-07.

**What would close it.** Measured input losses, the shifts, and the equation.

## Topic 4: Receiver noise temperature

**What the paper does.** Y-factor with a power meter, 4–12 GHz IF, five four-junction and seven PCTJ mixers (Fig. 7).

**What standard practice requires.** Load radiation temperatures and uncertainty, as in the authors' 2007 work [C-002].

**Assessment.** Sound in showing device-by-device data, which is why the spread can be seen. Gaps: no load temperatures, correction convention or uncertainty; summary bounds that describe the better devices; one device missing from the count.

**Claims affected.** B-01, B-03 to B-06, B-11.

**What would close it.** A table of Trx per device with loads, uncertainty and selection rule.

## Topic 5: Circuit design and simulation

**What the paper does.** HFSS, Genesys and SISMA, with corrections for boundary extensions and interconnecting lines (Sec. 2).

**What standard practice requires.** Stated corrections that reproduce the tabulated dimensions.

**Assessment.** Largely sound: a clear design path, with simulation and measurement overlaid. Gaps: TR3 correction differs from the text; the interconnect correction is not shown; measured junction parameters are not reported.

**Claims affected.** A-05, A-06, B-10.

**What would close it.** Measured Rn and size per device, and the distributed-array simulation.

## Topic 6: Data availability and selection

**What the paper does.** No availability statement; Fig. 8 shows one PCTJ example; no raw data for the four-junction compression.

**What standard practice requires.** The data behind headline values shown or available.

**Assessment.** Gap.

**Claims affected.** D-01, D-03.

**What would close it.** The power-temperature data for every point of Fig. 9.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis availability | departs | Topic 6 |
| P-2 | Consistency of samples and values | departs | A-05, B-11 |
| P-3 | Numbers recomputable | departs | A-05, C-04, D-03 |
| P-4 | Control or null, alternatives | departs | C-01, B-10 |
| P-5 | Conclusions matched to results | departs | B-04, B-05, D-02 |
| P-6 | Processing described and robust | departs | C-04, D-02 |
| P-7 | Sample numbers and selection | not enough detail to tell | B-01, Topic 6 |
| P-8 | Uncertainties with systematics | departs | D-01, B-03 |
| P-9 | Calibrations described | not enough detail to tell | C-02, D-04 |
| P-10 | Load radiation temperatures stated | departs | Topic 4 |
| P-11 | Compression reference and definition | not enough detail to tell | Topic 2 |
| P-12 | Single optical path | departs | Topic 1 |

## Effect on verdicts

The methods analysis changed no verdict when written. Phase 7 later re-rated D-02 and D-04 (see the verification log).
