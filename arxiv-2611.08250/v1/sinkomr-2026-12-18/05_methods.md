# Phase 5: Methods deep-dive

## Topic 1: Crystal growth in the sapphire tube

**What the paper does.** A 7 mm sapphire tube holds a 10 mm oriented seed and a feed rod cast at 6 mm; Ar at 2.4 bar after pumping to < 10⁻⁵ mbar; ≈ 3 h melt-in to ≈ 10 mm, then 5 mm/h translation without rotation over the full length (Sec. 2.2, p. 2). The result is a 66 mm rod (Fig. 2a).

**What standard practice requires.** A growth method paper normally gives the number of runs, the run log (power, zone height, interruptions) and a comparison with the baseline process; benchmark: judgement (P-19, P-6), no outside source opened.

**Assessment.** Gap for the reproducibility claim; sound for an existence demonstration. The set-up is described enough to repeat in outline. The feed (6 mm) and tube (7 mm) differ by 14 % in diameter (26 % in volume), which is not "slightly" and affects the zone and the modelling (C-08).

**Claims affected.** A-01, A-03, A-07, A-10, C-08.

**What would close it.** Run logs of at least two growths with the same settings and a feed-rod composition scan.

## Topic 2: XRF composition profiles

**What the paper does.** A line scan on a polished, etched surface of the crystal with a 50 µm capillary under vacuum (Sec. 2.3), points about 0.5 mm apart (Fig. 2b), with data to z ≈ 62 mm.

**What standard practice requires.** Quantitative XRF for alloy composition uses standards of similar composition, a stated matrix correction, counting times and an estimate of reproducibility; an independent check (EDS, EPMA or ICP) on some points is usual (P-5, P-32, P-33). Benchmark: Beckhoff et al. (2006), record only, unverified judgement.

**Assessment.** Gap. The Mn range (≈ 11 at.%) is large against the point scatter (≈ 0.3 to 0.5 at.%), so the profile's shape is not in doubt; but the K* values rest on ratios of two plateaus (a 3.5 at.% step in Mn) whose absolute accuracy is not stated, and the scan position (centre or surface) is not stated although the model implies a convex front and hence radial variation.

**Claims affected.** B-01, C-02, C-04.

**What would close it.** Standards, counting statistics, an EPMA or ICP check of three to five points, and a radial scan at one position.

## Topic 3: The thermal model

**What the paper does.** COMSOL, axisymmetric, rod only, Gaussian boundary heat flux (FWHM 18.8 mm, power 65 W), apparent heat capacity with ΔT_m = 20 K, ε = 0.2, h = 20 W m⁻² K⁻¹, mesh 0.1 mm (0.5 mm for the fits) (Sec. 3.2; App. A; Tables 1, 2). Verified here: the Gaussian integrates to 64.8 W, the FWHM is 18.8 mm.

**What standard practice requires.** Verification (mesh and time-step convergence, the resolution of what is read out), calibration kept apart from validation, a sensitivity analysis on the unmeasured inputs (P-27, P-28, P-29). Benchmark: Oberkampf and Trucano (2002) and Voller and Prakash (1987), records checked only; unverified judgement.

**Assessment.** Gap. The model is simple and transparent (the formulas are given), which is a strength: a reader can see what it contains. But: no convergence study is given for the 0.2 mm sag; no sensitivity to P, ε or h; the sapphire tube and the feed-to-tube gap are not in it; Eq. (5) as printed is discontinuous at 1028 K (a factor 2.9); absorbed power (65 W) is fitted, against lamps nominally at 42 % of four 1000 W lamps.

**Claims affected.** C-08, C-09, D-03, D-06, E-01.

**What would close it.** A mesh and time-step study of the interface position and sag, a sensitivity table (P ±20 %, ε 0.1 to 0.4, with and without the tube), and a statement on Eq. (5).

## Topic 4: Mass-balance model and the parameter fit

**What the paper does.** A volume-based mass balance in a homogeneous melt, with K* applied to freezing material and Ni as the balance (App. A.3 to A.6). The model is adjusted by hand to five features of the profile by changing P, l_bar, z_init, z_seedTopEnd, and the master Mn and Ga composition; K* are read from the tail; the seed profile is a linear fit to the same scan (App. A.7).

**What standard practice requires.** The number of fitted parameters against the data constraints, the fit residual and parameter uncertainty, and an out-of-sample test (P-3, P-21, P-28).

**Assessment.** Gap, and a point in the paper's favour: the appendix states plainly that the identification is manual and "case-specific", and it admits the unexplained mismatch near position 3. The match to ≈ 0.5 at.% is therefore a calibration. The calibration is not unique: this review's rough fit of a simple mass balance (Phase 3, E-01, E-02) reached the same quality with a constant zone height. No loss term for Mn, no mixing model.

**Claims affected.** C-02, C-03, C-04, E-01, E-02, F-01.

**What would close it.** The parameter set with uncertainty (profile likelihood or a bootstrap on the XRF points), the constant-zone control, and the same model run on a second growth.

## Topic 5: EBSD of the quenched interface

**What the paper does.** A growth interrupted by switching off the lamps, a section ground, polished and etched, EBSD at 20 kV with a heating stage for the austenite map (Sec. 2.3, 3.4). The interface radius is obtained by a circular arc fit.

**What standard practice requires.** Identification of the front by contrast between crystal and quenched melt, a stated quench rate and its effect on interface shape, a scale on the maps, the step size and an uncertainty on the arc fit (P-30, P-31). Benchmark: Humphreys (2001) for what EBSD resolves (record only); the quench practice is judgement.

**Assessment.** Gap in reporting, sound in its principle. The two EBSD maps (martensite and austenite) are a good way to confirm orientation and the twin structure. The interface identification is inconsistent in the text (D-01); maps lack a scale; the position along the rod and the time of the interrupt are not given.

**Claims affected.** A-08, A-09, D-01, D-02, D-03, D-05, D-06.

**What would close it.** A scaled map of the whole quenched zone with EDS contrast across the boundary, the lamp-off cooling rate, the arc-fit residual.

## Topic 6: Consistency of numbers across the paper

**What the paper does.** Many values appear more than once (feed composition, seed length, K, power, bar length, tube diameter).

**Assessment.** Several do not agree or are not reconciled: feed Mn is 28.5 (nominal), 28 (Fig. 2c) and 29.0 at.% (Table 2, Fig. 9); seed length 10 mm (Sec. 2.2), 10.5 mm (Table 2), and the melt-back at 7.4 mm; the data availability DOI differs from the one in [47]; Fig. 2 caption labels "e." for the third panel; the text cites "BS study [39]" for a floating-zone paper; the abstract's "visual monitoring" conflicts with Sec. 3.1. Recomputed and agreeing: R and h of Sec. 3.4, the K arrows (0.895 and 1.068 against 0.900 and 1.065), the 65 W integral, the FWHM, t_growth (32.7 ks against 32.6 ks in Fig. 3), and the Pfann equation branches at f = 1 − l.

**Claims affected.** B-03, C-03, A-07, A-02, C-06.

**What would close it.** One list of values in Table 2 with the measured or fitted status of each.

## Topic 7: Data and code availability

**What the paper does.** Data and the COMSOL model "will be made publicly available on Zenodo on the date of publication" (p. 10); two different DOIs and a "v2" appear (p. 10, ref. [47]). None could be opened here.

**Assessment.** Gap, as stated by the authors themselves: nothing is available now. The model is described in full in App. A, which would let a COMSOL user rebuild it, but the raw XRF and EBSD data are not provided.

**Claims affected.** F-03 (adaptability), P-1, P-2.

**What would close it.** A deposit that resolves, with the XRF scan, the EBSD raw data and the model file.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | departs (announced for publication, not available) | Topic 7 |
| P-2 | code or detail to rebuild | complies in part (App. A is detailed; the file is not available) | Topic 3, 7 |
| P-3 | uncertainty on headline numbers | departs | C-04, D-03, Topic 2 |
| P-4 | uncertainty carried through | departs | C-04, E-01 |
| P-5 | XRF and EBSD calibration | departs | Topic 2, 5 |
| P-6 | comparison with the effect absent | departs (no constant-zone control, no baseline growth) | E-02, A-03 |
| P-7 | alternatives tested | departs | E-02 |
| P-8 | processing steps described | complies in part (App. A.7 describes the manual fit; the arc fit of Fig. 5 is not described) | C-02, D-03 |
| P-9 | unprocessed data | departs (no raw data) | A-07, Topic 7 |
| P-10 | robustness to processing choices | departs (no sensitivity) | Topic 3, 4 |
| P-11 | evidence in proportion to claims | departs for F-01, E-02 | F-01 |
| P-12 | independent lines of evidence | departs (the single independent check is one curvature) | D-05, C-07 |
| P-13 | conclusions matched to results | departs (abstract states "show", "improved", "practical means") | A-03, E-02, F-01 |
| P-14 | values beyond limits | complies (K* are 1 % from the cited Bridgman values; Cp, k plausible) | C-05, C-09 |
| P-15 | same values everywhere | departs (feed Mn, seed length, three DOIs, labels) | Topic 6 |
| P-16 | quoted numbers recompute | complies (R, h, 1.3 %, K, 65 W, FWHM) | D-03, C-04 |
| P-17 | figures show what the text says | departs in part (Fig. 5 has no scale on the maps; Fig. 2 panel label) | D-01, A-08 |
| P-18 | separate measurements are separate data | complies (Figs. 4, 9, 10 repeat the same XRF points on purpose; the points are identical) | Topic 6 |
| P-19 | number of samples | departs (number of growths not stated) | A-03 |
| P-20 | effect sizes with uncertainties | departs | C-02, D-03 |
| P-21 | analysis choices disclosed | complies in part (App. A.7 discloses the manual fit; the selection of the ingot for Fig. 5 is not stated) | C-02, D-04 |
| P-22 | scatter fits the measurement | complies (the XRF scatter looks like measurement noise, model curves are labelled) | Fig. 4 |
| P-23 | Scheil–Pfann with the real initial conditions | departs | B-03, E-02 |
| P-24 | boundary-layer treatment of K* | departs (K* described as phenomenological, no boundary-layer estimate) | C-06 |
| P-25 | solute budget closed | departs (no Mn loss term, no mass check) | E-02 |
| P-26 | counterfactual with constant zone | departs | E-02 |
| P-27 | numerical verification | departs | D-03, Topic 3 |
| P-28 | calibration and validation separate | departs | D-05, D-06, C-02 |
| P-29 | boundary conditions justified or tested | departs in part (ε is argued; no sensitivity; no tube) | C-08, E-01 |
| P-30 | identity of the EBSD boundary | departs | D-01 |
| P-31 | discriminating agreement | departs | D-02, D-05 |
| P-32 | XRF standards and statistics | not enough detail to tell | Topic 2 |
| P-33 | independent composition check | departs | Topic 2 |

## Effect on verdicts

No verdict changed in this phase; the methods topics gave the basis of verdicts already given in Phase 3.
