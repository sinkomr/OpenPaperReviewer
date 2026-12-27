# Phase 5: Methods deep-dive

## Topic 1: Electron-beam lithography, PEC and the corner/width image analysis

**What the paper does.** Elionix 125 kV writing with stated current, dose, step and field size; HSQ concentration, thickness and development recipes; three PEC strategies written side by side on one chip as a dose series (Sec. II.A); a described ImageJ pipeline for corner radius and subwire width over ~100 openings per device (Sec. III.A).

**What standard practice requires.** Write and development parameters stated (done, unusually completely); for image-derived dimensions, the pixel calibration, the threshold rule and the spread of values (T-IMAGE-ANALYSIS 3, 6, 7).

**Assessment.** Sound for the process description, which is detailed enough to repeat. Gap in the metrology: no pixel size, threshold algorithm or spread is given, and the metric is described as a mean of four peak curvatures but labelled "minimum corner radius". The ranking of strategies (A-09) therefore cannot be tested for significance. Results of the 50 °C development test are not reported at all (Q-4).

**Claims affected.** A-08, A-09.

**What would close it.** Pixel size, threshold method, and mean ± standard deviation of corner radius and subwire width for each strategy; the 50 °C development result.

## Topic 2: Dimensional metrology across SEM, TEM and AFM

**What the paper does.** SEM with stated voltages and Au coating; one FIB lamella from HSQ6 with an offset-array trick to hit a hole row; AFM tapping mode with a new probe per session; dimensions from ImageJ (Sec. II.B, III.C).

**What standard practice requires.** For dimensions on insulating substrates, charging controlled and stated (T-ELECTRON-MICROSCOPY 6); number of features measured (item 5); AFM tip radius and correction for lateral sizes (T-SCANNING-PROBE 1).

**Assessment.** Sound in design (three techniques, the TEM alignment approach is well thought out, and the paper itself flags AFM lateral convolution). Gap: the techniques were applied to different chips, so no feature is measured twice; the ZEP hole diameter after transfer is measured on an uncoated, charging image (Fig. 3(d)); the AFM-based HSQ thickness ignores the overetch the TEM shows.

**Claims affected.** C-04, C-05, B-04, F-06.

**What would close it.** Measure one structure (or one chip) by SEM, AFM and TEM; measure ZEP6 holes by AFM or coated SEM.

## Topic 3: Films, chip bookkeeping and the Si cap

**What the paper does.** Films from ref. 7 grown at 800 °C; thickness by ellipsometry; 18 HSQ and 6 ZEP chips with roles assigned; Si cap tested on a half-masked chip (Sec. II.A).

**What standard practice requires.** Thickness measured on the films reported (T-THIN-FILM-GROWTH 2), and any cap layer's presence and effect on the measured devices stated (item 7).

**Assessment.** Gap. The "A chips"/"B chips" labels do not match the HSQ/ZEP naming; per-chip thickness is given for HSQ14, ZEP4 and ZEP6 but not for HSQ6, HSQ10 or HSQ11; whether the transport devices carry the Si cap is not stated; and the Si-cap comparison has no reported result. Film TC before patterning is not given for ZEP6, the THz sample.

**Claims affected.** A-04, G-02, C-01 (thickness wording), F-01.

**What would close it.** A table of chips with thickness, Si cap yes/no, and use; the Si-cap comparison images; transport TC of ZEP6.

## Topic 4: Zero-field transport and TC extraction

**What the paper does.** Four-terminal R(T) with a logistic fit and midpoint TC; I-V with separated polarity sweeps (Sec. II.C, III.D).

**What standard practice requires.** Stated TC criterion and fit (T-MODEL-FITTING 1, 4, 7; CL-SUPERCONDUCTIVITY 4); contact configuration (T-TRANSPORT 1); geometry between voltage taps (T-TRANSPORT 2).

**Assessment.** Sound for the claims made: an explicit criterion and fits shown with the data, which allowed the values to be checked off the figure (D-03). Gaps that do not change any verdict: no fit uncertainties, the fits undershoot the data above ~13.5 K, one reference device, and the voltage-tap geometry is not shown, which prevents a quantitative comparison of RN and Isw with the mesh geometry.

**Claims affected.** D-02, D-03, D-04 (no verdict change).

**What would close it.** Fit uncertainties; a device schematic with tap positions; more reference devices.

## Topic 5: Field-dependent transport and its interpretation

**What the paper does.** MPMS perpendicular field, 100 nA at 0.436 Hz for R(H) near TC; Isw sweeps ±60 µA at 4 K, 15 repeats per point; H0 from the design pitch (Sec. II.C, III.D).

**What standard practice requires.** Field calibration and remanent field (T-SAMPLE-ENVIRONMENT 1); sweep directions (item 3); for pinning claims, a measurement that separates enhanced pinning from field-periodic TC (ad hoc P-52; Patel et al. 2007 [C-002]).

**Assessment.** Sound for the observation: minima fall on the computed matching fields with no free parameter, and Isw has repeat statistics. Gap for the interpretation: no TC(H), current-dependence, parallel-field or sweep-direction data, so the wire-network (Little-Parks) alternative, which is natural for 16-22-nm subwires near TC, is not addressed; the claimed Isw periodicity is not resolved.

**Claims affected.** E-04, E-05.

**What would close it.** TC(H) on the same device; R(H) at several bias currents; Isw extrema positions or a Fourier analysis; both sweep directions.

## Topic 6: THz-TDS extraction of superfluid stiffness

**What the paper does.** Transmission of pristine and patterned regions of one 6.5-nm film, normalized to each region's normal-state spectrum; thin-film formula; ρs from ω Im[1/r] averaged over 0.3-0.6 THz (Sec. II.C, III.E).

**What standard practice requires.** Reference, echoes, extraction formula and validity, frequency range with good signal (T-OPTICAL-SPECTROSCOPY 7); the model and band of the stiffness extraction and its sensitivity to the band (item 8).

**Assessment.** Sound in principle: same film, same cryostat run, self-normalization that cancels substrate and system response, and a correct formula. Gaps: no spot size relative to the 2 mm x 2 mm area, no normal-state reference temperature, the frequency flatness of ω Im[1/r] is not shown, no uncertainty on the ratio, and it is unclear whether the 5% prefactor difference was applied to the quoted 62%.

**Claims affected.** F-04, F-05, F-06 (no verdict change).

**What would close it.** Spot size; ωσ2(ω) plotted for both regions; the ratio with an uncertainty and the prefactor treatment stated.

## Topic 7: Replication and sample size

**What the paper does.** 24 chips made; one TEM lamella; one chip with three patterned and one reference device for R(T); one device for field transport; one chip for THz.

**What standard practice requires.** Yield and independence of replicates stated (T-REPRODUCIBILITY 1-3); uncertainties on headline quantities (C-UNCERTAINTY 1).

**Assessment.** Gap. Every functional result beyond zero-field R(T) rests on one device or one chip, and no quantity except Isw(H) carries an uncertainty. This limits the "robust platform" claim (G-01) and the generality of E and F results, not the individual observations.

**Claims affected.** G-01, B-01.

**What would close it.** Device and chip yield; a second field device and a second THz chip.

## Topic 8: Data and code availability

**What the paper does.** "available from the corresponding author upon reasonable request"; no code statement.

**What standard practice requires.** Data for the main results in a repository (C-AVAILABILITY 1-2).

**Assessment.** Gap: no deposited data; the image-analysis parameters are described, but the THz extraction code is not available.

**Claims affected.** none (no verdict depends on it).

**What would close it.** Deposit R(T), R(H), Isw(H), THz spectra and the SEM images used for Fig. 2 metrics.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data deposited | departs | Topic 8 |
| P-2 | Analysis repeatable | not enough detail to tell | Topics 1, 6 |
| P-3 | Same value everywhere | departs | C-01, F-05; Topic 3 |
| P-4 | Derived numbers recompute | complies | E-01, F-02, B-04, C-04 |
| P-5 | Figures show what text says | complies | A-07, E-02; Fig. 2(c) cross-reference error noted |
| P-6 | Separate panels, separate data | complies | Fig. 5(a) curves and Fig. 7(a,b) differ in noise and detail |
| P-7 | Control comparison present | complies | D-01, F-05 (reference strip, pristine region); A-04 control designed but not shown |
| P-8 | Representative selection rule | departs | B-01 |
| P-9 | Alternatives tested | departs | E-05, F-06 |
| P-10 | Evidence proportionate | complies | no tier-3 claims |
| P-11 | Independent lines of evidence | complies | C-01, A-01; C-05 narrower |
| P-12 | Conclusions match results | departs | B-01, G-01, A-04, E-04 |
| P-13 | Values beyond limits | complies | no value beyond established limits found |
| P-14 | Processing steps described | complies | A-08; Topic 1 |
| P-15 | Unprocessed data shown | complies | Fig. 2 raw SEM shown; Fig. 7 spectra shown |
| P-16 | Robust to processing choices | not enough detail to tell | A-09, F-04 |
| P-17 | Independent samples stated | complies | Topic 7 (stated, but small) |
| P-18 | Effect sizes with uncertainties | departs | A-09, D-03, F-05 |
| P-19 | Scatter fits measurement | complies | E-03, E-04 |
| P-20 | Uncertainties stated | departs | Topic 7 |
| P-21 | Uncertainties propagated | departs | F-06 |
| P-22 | Calibration described | not enough detail to tell | Topics 2, 5, 6 |
| P-23 | Zero resistance, four-terminal | complies | D-01 |
| P-24 | TC criterion and agreement | complies | D-03, F-01 (criteria stated; probes on different films) |
| P-25 | Switching-current criterion | complies | D-04, E-03 |
| P-26 | Contacts stated | not enough detail to tell | D-01; Topic 4 |
| P-27 | Geometry to resistance | departs | D-02; Topic 4 |
| P-28 | Uniform current | not enough detail to tell | D-02 |
| P-29 | Excitation stated | complies | Sec. II.C (100 nA); dependence not shown |
| P-30 | TEM preparation | complies | C-03 |
| P-31 | How much was examined | departs | B-01, C-02, C-05 |
| P-32 | SEM charging and coating | departs | B-04 (Fig. 3(d) charging) |
| P-33 | AFM tip correction | departs | C-04 (tip radius not stated; lateral sizes not used) |
| P-34 | AFM heights of thin layers | departs | C-04 |
| P-35 | THz extraction details | departs | F-04, F-05 |
| P-36 | THz stiffness band | not enough detail to tell | F-04 |
| P-37 | Film thickness method | complies | C-01 (ellipsometry; per-chip values partly given) |
| P-38 | Cap or substrate contribution | departs | A-04, G-02; Topic 3 |
| P-39 | Oscillation period vs area | complies | E-02; E-04 departs for Isw |
| P-40 | Pixel calibration | departs | A-08 |
| P-41 | Filtering effects | not enough detail to tell | A-08 |
| P-42 | Thresholding method | departs | A-08 |
| P-43 | Fields of view chosen | not enough detail to tell | A-09 |
| P-44 | Fit model and residuals | complies | D-03 |
| P-45 | Fitted uncertainties | departs | D-03 |
| P-46 | Yield, best vs typical | departs | G-01; Topic 7 |
| P-47 | Independent replicates | departs | D-03 (one chip) |
| P-48 | Variation related to properties | departs | D-05 |
| P-49 | Field calibration | not enough detail to tell | E-02 |
| P-50 | Sweep direction | departs | E-02 |
| P-51 | Thermometry | not enough detail to tell | F-01 |
| P-52 | Pinning vs periodic TC | departs | E-05 |
| P-53 | Matching field vs measured pitch | complies | E-01, E-02 |
| P-54 | Sweep hysteresis | departs | E-02 |

## Effect on verdicts

No verdict changed.
