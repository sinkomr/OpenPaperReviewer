# Phase 5: Methods deep-dive

## Topic 1: Harmonic Hall thermal model

**What the paper does.** Fits the cos φ amplitude as a term in 1/(B_ext + B_sat) plus a constant, up to 1.05 T (Eq. 5, Fig. 2b).

**What standard practice requires.** Separation by field dependence assumes thermal terms independent of field and saturated magnetization [C-003]. The ordinary Nernst effect is linear in B with DL symmetry [C-002] and was found significant in Cr/Co [C-001].

**Assessment.** Gap: no linear-in-B term, wider field range or FM-free control. Sound: multiple devices, automated geometry, Pt reference pair with the expected reversal.

**Claims affected.** D-01, E-01, E-08, E-09, F-01, F-02.

**What would close it.** Cr(10)/TaOx and Cr/Co/Cr controls; fits to several tesla.

## Topic 2: Normalization by R_AHE, Ms and thickness

**What the paper does.** B_DL = raw slope / R_AHE; ξ = (2e/ħ) Ms t B/E.

**What standard practice requires.** Areal moment of the measured samples [C-004].

**Assessment.** Sound choice of areal moment. Gaps: Ms of the Cr/Gd/Co series is not tabulated (its 1 nm value looks inconsistent with Fig. 3a); R_AHE and B_sat shown for one series only. B_DL/E × R_AHE for Co/Gd/Cr is 1.03, 0.97, 0.86, 1.06, 0.81, 0.43 (10^-9 Ω T m/V), so the structure of Fig. 8a,c comes mostly from R_AHE.

**Claims affected.** E-05, E-06, E-09, F-01.

**What would close it.** A per-device table of raw slope, intercept, R_AHE, B_sat, ρ and Ms.

## Topic 3: Magnetometry and magnetic modelling

**What the paper does.** SQUID M(T) and M(B), diamagnetic background from 5-7 T, FMR, AHE, two-macrospin model.

**What standard practice requires.** One parameter set consistent across probes; stated background procedure.

**Assessment.** Sound: two series, compensation behaviour clear, FMR and B_sat agree within about 8 %. Gaps: background fixed where loops still slope (Figs. 4a, 4b at 300 K), and the 5 K loop of Fig. 4b is asymmetric between +7 and −7 T (about 955 against −1045 kA/m); Gd moment is 500/360, 320/160 and 180 kA/m in different places.

**Claims affected.** A-02, B-04, B-05, C-02, C-04.

**What would close it.** Joint fit; substrate-only background; element-specific magnetometry.

## Topic 4: Structure

**What the paper does.** TEM/EDX of one Cr/Gd/Co(5) lamella.

**What standard practice requires.** Comparison of the two orders if their difference is interpreted.

**Assessment.** Sound for showing intermixing; gap for "more intermixed" and for the Co/Gd/Cr series.

**Claims affected.** A-01, A-02, A-04, F-06.

**What would close it.** EDX profiles for both orders.

## Topic 5: Uncertainty, statistics and conditions

**What the paper does.** Weighted mean and standard deviation over 6-8 Hall bars.

**What standard practice requires.** Combined uncertainty including Ms, thickness, R_AHE, B_sat and fit; temperature stated.

**Assessment.** Gap: error bars show device scatter only; all devices of one stack come from one film. Temperature, fit range and whether B and E are both rms or peak are not stated; a mix would scale every B/E and ξ by √2.

**Claims affected.** E-08, E-09.

**What would close it.** An uncertainty budget and a stated amplitude convention.

## Topic 6: Internal consistency and availability

**What the paper does.** No data or code statement.

**Assessment.** Gap. Inconsistencies found: "500 %" (E-02), "factor of five" (E-06), FL self-torque sign (D-04), Fig. 2b legend "Co(2)" for a Co(3) sample, the Cr/Gd/Co(1) Ms value (E-05).

**Claims affected.** D-04, E-02, E-05, E-06.

**What would close it.** Corrections and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainty budget | departs | Topic 5 |
| P-3 | Calibration | complies | Methods: XRR-calibrated rate monitor; instruments commercial |
| P-4 | Null control | not enough detail to tell | D-02, D-03 |
| P-5 | Alternatives tested | departs | F-01, F-02 |
| P-6 | Background and fit robustness | departs | Topic 3 |
| P-7 | Evidence for tier-3 claims | departs | F-02, E-09 |
| P-8 | Conclusions match results | departs | F-06 |
| P-9 | Outlier value accounted | departs | E-09 |
| P-10 | Internal consistency | departs | Topic 6 |
| P-11 | Replication stated | complies | 6-8 devices; one film each (Topic 5) |
| P-12 | Thermal terms separated | departs | Topic 1 |
| P-13 | In-plane saturation | not enough detail to tell | D-01 |
| P-14 | Reversal and no-source control | departs | D-02; no FM-free control |
| P-15 | Areal moment of same samples | not enough detail to tell | E-05 |

## Effect on verdicts

No verdict changed.
