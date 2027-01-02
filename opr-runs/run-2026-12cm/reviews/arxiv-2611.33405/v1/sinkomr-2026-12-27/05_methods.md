# 05 Methods deep-dive

## Topic 1: Electrometry on the SiO2 / In2Se3 stack

**What the paper does.** PUND, I–V, endurance and retention on Au / In2Se3 / SiO2 (29.7 nm) / Ti/Au capacitors (pp.9–15). The SiO2 is e-beam evaporated at room temperature. A reference capacitor without In2Se3 is measured by C–f and C–V within ±2 V only (Supp. Fig. 17).

**What standard practice requires.** Switched charge must be compatible with the series capacitance and dielectric strength; leakage in non-polar dielectrics can mimic ferroelectric responses [C-001]. A bare-oxide control at the operating voltages.

**Assessment.** Gap. Cox = 0.116 µF/cm2, so 1.4 µC/cm2 at 12 V and 2.0 µC/cm2 at 17 V. Reported P − U values are 3–123 µC/cm2, and several µA flow throughout each pulse. The I–V loops suggest up to about 6 pF of capacitance, four times the reference-derived value; the positive-branch charge still exceeds that bound 4–16 times at 13–16 V. The stack conducts, so (i) the PUND charge is not displacement charge, and (ii) the capacitive voltage divider used for Ec does not apply.

**Claims affected.** D-04 to D-10, E-01, E-03, E-04, G-07.

**What would close it.** Capacitors with leakage small compared with the displacement current, a bare-SiO2 control swept identically, pulse-width dependence.

## Topic 2: Quantitative HAADF-STEM

**What the paper does.** One registered four-frame image per state and component, fast scan along the measured component, Wiener filter, Atomap column fits, simulated centrosymmetric reference (pp.22–23).

**What standard practice requires.** For picometre offsets: tilt assessment, repeat images and specimens, a nominally nonpolar control region (unverified judgement).

**Assessment.** Sound: fast-scan geometry, identical filtering for both states, histograms of all four bonds shown with N. Gap: no experimental null, no tilt estimate, no unfiltered analysis, poling conditions absent. Fig. 1e disagrees with Supp. Figs. 7 and 8 in-plane, and its uniformity is not what the per-sequence scatter allows.

**Claims affected.** B-01 to B-05, G-01, G-02, C-05.

**What would close it.** In situ biasing of one region, two zone axes, blind analysis, raw images and vectors deposited.

## Topic 3: Piezoresponse force microscopy

**What the paper does.** Single-frequency (347.28 kHz) off-field loops and written squares (pp.7–8; Supp. Fig. 14).

**What standard practice requires.** Tests against electrostatic and electrochemical origins; loops and poled contrast alone do not discriminate [C-002, C-011].

**Assessment.** Gap. No drive-amplitude, frequency-tracking, on-field or non-ferroelectric control. The 5 nm amplitude loop reaches 1.8 nm and the phase image has no visible domain contrast. The paper soundly declines to take coercive fields from PFM.

**Claims affected.** D-01, D-02, D-03.

**What would close it.** cKPFM or equivalent, AC-amplitude series, control sample, calibrated amplitude.

## Topic 4: First-principles calculations

**What the paper does.** HSE06+D4 relaxation at fixed lattice constants, linear path, Berry phase (pp.6–7, 23–24).

**What standard practice requires.** Comparison with competing phases and phonons before calling a structure the ground state (unverified judgement).

**Assessment.** Sound for what is computed (functional, k-mesh, force criterion, open gap along the path). Gap: no phonons, no β′ or α energies, no deposited coordinates.

**Claims affected.** C-01 to C-04, G-01.

**What would close it.** Deposit structures; phonons; energies of antipolar arrangements.

## Topic 5: Growth and characterization

**What the paper does.** MOCVD recipe given; Raman, AFM, XPS, cross-sectional STEM; AFM thickness.

**Assessment.** Sound for phase family and thickness. Gap: no XRD or electron diffraction, no wafer mapping; XPS accuracy misstated.

**Claims affected.** A-01 to A-05.

**What would close it.** XRD/SAED and a wafer map.

## Topic 6: Replication and statistics

**What the paper does.** 100 capacitors for the switching voltage (Fig. 2h); STEM statistics over ~200 sequences; other results from single devices or images as shown.

**Assessment.** Sound: the 100-device distribution is reported with mean, s.d. and CV. Gap: no replicate count for the thickness series, endurance, retention or FETs; within-image standard error used as total error.

**Claims affected.** B-02, D-07, D-11, E-01, E-04.

**What would close it.** Device and image counts with between-unit scatter.

## Topic 7: Availability

**What the paper does.** Data and code on reasonable request (p.24).

**Assessment.** Gap: nothing is deposited, so the STEM analysis and PUND integration cannot be repeated.

**Claims affected.** B-01, B-03, D-05.

**What would close it.** Deposit raw images, transients and scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code obtainable | departs | Topic 7 |
| P-2 | Uncertainties include model assumptions | departs | D-07, D-09, B-02 |
| P-3 | Controls where switching absent | departs | Topics 1–3 |
| P-4 | Ordinary alternatives measured | departs | D-01, D-04, D-12, F-01 |
| P-5 | Processing described and robust | not enough detail to tell | B-03; Topic 2 |
| P-6 | Independent evidence for tier 3 | departs | G-01 |
| P-7 | Values within physical limits | departs | D-05, D-03 |
| P-8 | Internal agreement, recomputation | departs | B-03, G-05 |
| P-9 | Number of independent units | departs | Topic 6 |
| P-10 | Representative points and scatter | departs | D-07, B-03 |
| P-11 | PUND charge against C·V bounds | departs | D-05 |
| P-12 | PFM artefacts excluded | departs | D-01, D-03 |
| P-13 | STEM tilt, filtering, repeats | departs | B-01 |
| P-14 | DFT competing phases, stability | departs | C-02; Topic 4 |

## Effect on verdicts

No verdict changed.
