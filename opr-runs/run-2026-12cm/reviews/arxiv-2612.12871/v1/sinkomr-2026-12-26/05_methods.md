# Phase 5: Methods

## Topic 1: Film preparation and the SS reference

**What the paper does.** One PE-ALD recipe per configuration (Table 1), one common stack and anneal (p.3). Thickness is nominal (≈10 nm).

**What standard practice requires.** Measured thickness and composition of each film when films are compared, since laminate properties depend on start layer and layer thickness [C-006].

**Assessment.** Gap. By Table 1's sublayer values the SS recipe (55 Hf + 110 Zr cycles) comes to about 11 nm against 10.0 and 10.2 nm; SS starts with HfO2 and the laminates with ZrO2. Neither thickness nor composition is reported as measured; the Fig. 3e images (about 11–12 nm for all three, ±1 nm) cannot resolve the difference. Shared process flow otherwise is a sound design.

**Claims affected.** A-01, F-01.

**What would close it.** XRR or STEM thickness, and an SS film matched in cycle count.

## Topic 2: Polarization measurement (DHM and PUND)

**What the paper does.** DHM loops through wake-up (Fig. 2); PUND at ±4.5 V, 1 kHz for quantitative 2Pr and Ec on five capacitors (Fig. 3).

**What standard practice requires.** Leakage and capacitive charge separated before quoting 2Pr, because lossy loops can imitate ferroelectric ones [C-017].

**Assessment.** Sound for the headline numbers: PUND is used, loops are shown with ±1 SD, and distributions are plotted. Gaps: wake-up is read at a changing amplitude, and two descriptive sentences disagree with Fig. 2.

**Claims affected.** B-01, B-02, B-04, C-01, C-02.

**What would close it.** Fixed-amplitude reads during wake-up; corrected text.

## Topic 3: Endurance protocol

**What the paper does.** ±3.0 V, 100 kHz stress; DHM read at ±3.5 V, 1 kHz; normalized mean with min–max band (Fig. 4).

**What standard practice requires.** Stated device number, and a stress amplitude whose switched fraction is known (unverified judgement, P-24).

**Assessment.** Gap. Fig. 3a indicates that +3 V reaches only about 60–75% of positive-going switching at 1 kHz. The number of devices is not stated; NL1 and NL2 means sit at the middle of the min–max bands, as two devices would give. Showing the bands is good practice and lets a reader see the NL1 spread.

**Claims affected.** D-01, D-02, D-03, F-02.

**What would close it.** n per configuration, individual traces, and a second run at a saturating voltage.

## Topic 4: Small-signal capacitance

**What the paper does.** 1 kHz double sweep, ±3 V, one 40 µm capacitor each of SS and NL1; εr on a full-stack basis (Fig. 5).

**What standard practice requires.** A read bias shown not to disturb the state [C-009]; spread over devices.

**Assessment.** Gap: no spread, no disturb or retention data, AC amplitude, sweep rate and wake-up state unstated. The full-stack definition of εr is stated clearly and does not affect the NL1/SS window ratio.

**Claims affected.** D-05, F-04.

**What would close it.** Several devices, repeated reads at the chosen bias, stated measurement settings.

## Topic 5: GIXRD and fitting

**What the paper does.** SS and NL1 only; background subtraction; two pseudo-Voigt components, m(−111) and o/t (Fig. 6).

**What standard practice requires.** All lines expected for a fitted phase, a described background, and fit uncertainties (unverified judgement, P-26).

**Assessment.** Partly sound: raw points, fits and overlay are shown, and the o/t overlap and model dependence are stated. Gaps: m(111) near 31.7° is marked in Fig. 6a but not fitted; the background method is not described; the 27.5–29.5° average includes main-peak tail; the two plotted o and t reference positions (≈29.9°, 30.3°) both lie below the measured maximum (≈30.65°) and their source is not given.

**Claims affected.** E-01, E-02, E-04, E-05.

**What would close it.** Three-component fit, stated background, residuals.

## Topic 6: STEM and EDS

**What the paper does.** Multiple FIB lamellae, two process stages, HAADF and EDS (p.4, p.10).

**What standard practice requires.** Data shown for compositional statements.

**Assessment.** Gap: EDS and grain-size data are not in the main text. The null result for NL1 and the stage-dependent grain size are reported plainly.

**Claims affected.** E-06 to E-09.

**What would close it.** The SI, with EDS line profiles and grain counts.

## Topic 7: Statistics, replication and availability

**What the paper does.** Four (Fig. 2) or five (Fig. 3) capacitors; one for C–V; unstated for endurance; one film per recipe. SI on request.

**What standard practice requires.** Device and deposition replication stated; data available.

**Assessment.** Gap: no run-to-run replication; no data statement.

**Claims affected.** D-02, D-05, F-01.

**What would close it.** Repeat depositions; deposit of loop, C–V and XRD data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | departs | Topic 7; B-03, C-04 |
| P-2 | analysis reproducible | not enough detail to tell | Topics 4, 5 |
| P-3 | uncertainties quoted | departs | C-01, E-01 |
| P-4 | uncertainty of ratios | departs | D-05 |
| P-5 | calibration, geometry, thickness | departs | A-01 |
| P-6 | control and selection | not enough detail to tell | Topic 1 (SS reference used; device choice unstated) |
| P-7 | alternatives tested | departs | A-01, E-05 |
| P-8 | processing described | departs | Topic 5 (background) |
| P-9 | unprocessed data | departs | E-07; Fig. 6 shows points |
| P-10 | processing robustness | departs | E-04 |
| P-11 | evidence proportionate | complies | polarization; departs for E-05 |
| P-12 | second line of evidence | complies | Fig. 2 DHM and Fig. 3 PUND both put NL1 high |
| P-13 | conclusions match results | departs | F-02, E-05 |
| P-14 | values beyond limits | complies | 2Pr 36 µC/cm2 is within reported HZO range |
| P-15 | same samples and values | complies | 00_extraction section 4 |
| P-16 | numbers recompute | complies | C-01, C-02, C-03, D-05 |
| P-17 | figures match text | departs | B-01, B-04 |
| P-18 | separate data distinct | complies | no repeated traces or images seen |
| P-19 | sample size stated | departs | D-02; stated for Fig. 2, 3, 5 |
| P-20 | effect sizes with spread | complies | Fig. 3c; departs for Fig. 5 |
| P-21 | selection rules | departs | E-06 |
| P-22 | scatter plausible | not enough detail to tell | D-02 |
| P-23 | leakage separated | complies | Topic 2 (PUND); DHM only in Fig. 2 and 4 |
| P-24 | stress switches fully | departs | D-01, Topic 3 |
| P-25 | read non-disturbing, several devices | departs | D-05 |
| P-26 | all monoclinic lines fitted | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
