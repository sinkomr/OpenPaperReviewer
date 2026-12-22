# Phase 5: Methods deep-dive

## Topic 1: NV imaging and field geometry

**What the paper does.** (100) NV probe, field along the NV axis, ODMR contrast maps at 200 and 50 nm lift (pp. 1–2).

**What standard practice requires.** Give the field angle and include it in the dispersion; give NV depth [C-001].

**Assessment.** Gap. The geometry statement omits the out-of-plane field component; NV depth, tip amplitude, microwave power and pixel size are not stated. Sound: coherent-reference imaging and lift-height filtering are established [C-002], [C-001].

**Claims affected.** A-02, B-02, B-09.

**What would close it.** A settings table and measured field angle.

## Topic 2: FFT and isofrequency comparison

**What the paper does.** 2D FFTs (Fig. 2a, b) with a theoretical and a shifted curve.

**What standard practice requires.** Stated window and background removal; fitted offsets quoted with uncertainty and compared with an independent kexc (checklist P-17, judgement).

**Assessment.** Gap. No processing steps, offset value or uncertainty. Read from the figure: offset 2.7 ± 0.2, against 3.3 (solid curve) and 3.76 ± 0.1 rad/µm (Fig. 2a). Real-space stripe spacing in Fig. 1b gives 3.5 ± 0.1. The k-axes of Fig. 2 are rotated 90° relative to Fig. 1 without saying so: Fig. 1b propagates horizontally, Fig. 2a peaks lie on the vertical axis.

**Claims affected.** B-05, C-04, C-05.

**What would close it.** FFT line cuts, stated processing, and the offset at several fields.

## Topic 3: Near-field diffraction simulation

**What the paper does.** Susceptibility-based model (supplement), simulated maps and decompositions (Figs. 1, 2, 4).

**What standard practice requires.** Stated parameters, matched conditions, correct equations [C-001].

**Assessment.** Gap. Eq. S8 swaps P and 1−P away from φ = 90° (the plotted curves suggest the code does not); Ms, γ, A, field angle and scatterer representation are absent; Fig. 1c is at 300 nm against data at 200 nm; the dominance simulations referred to are missing. Fig. 2c's caption says "full signal including the antenna and all spin-wave contributions" while the panel is labelled antenna + main wave and shows only that.

**Claims affected.** A-05, C-01, C-07.

**What would close it.** Code, parameter table and the missing runs.

## Topic 4: Controls

**What the paper does.** Asserts a backward-volume null; uses a below-DE-band map (Fig. 3b) to isolate antenna scattering.

**What standard practice requires.** Show the null; vary one ingredient at a time (C-CONTROLS).

**Assessment.** Gap. No backward-volume data, power series, or antenna-edge comparison. Sound: two lift heights and a below-DE-band drive are informative tests.

**Claims affected.** B-11, C-05, C-08.

**What would close it.** Those three measurements.

## Topic 5: Corrugation study

**What the paper does.** Three simulated widths, one shown arrangement each (Fig. 4).

**What standard practice requires.** Measured roughness, several arrangements, a detectability threshold (judgement).

**Assessment.** Gap. Simulation only.

**Claims affected.** D-03, D-04.

**What would close it.** SEM of the device antenna and a noise-referenced prediction.

## Topic 6: Availability

**What the paper does.** No data or code statement; reference [28] is "[URL r]", though the supplement is bundled in the PDF.

**What standard practice requires.** Data and code with identifiers or a stated reason.

**Assessment.** Gap.

**Claims affected.** none directly.

**What would close it.** Deposit raw maps and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Model reproducible | departs | Topic 3 |
| P-3 | Uncertainties on values | departs | Topic 2 |
| P-4 | Model inputs propagated | departs | A-02; Topic 3 |
| P-5 | Calibration of axes and field | not enough detail to tell | Topics 1, 2 |
| P-6 | Null for cross term | departs | C-08 |
| P-7 | Alternatives tested by measurement | departs | B-11, C-05 |
| P-8 | Processing steps stated | departs | Topic 2 |
| P-9 | Raw data and robustness | not enough detail to tell | Topic 2 |
| P-10 | Evidence proportionate | departs | D-04, E-02, E-03 |
| P-11 | Independent second evidence | departs | C-05 |
| P-12 | Consistency of values and labels | departs | B-04, D-03; Topic 3 |
| P-13 | Numbers recompute | departs | C-04 |
| P-14 | Number of maps and devices | departs | E-02, B-01 |
| P-15 | Signal model matches NV physics | departs | C-02 |
| P-16 | Field angle included | not enough detail to tell | A-02 |
| P-17 | Offset equals kexc | departs | C-04 |
| P-18 | Susceptibility limit | departs | A-05 |
| P-19 | Simulation matches conditions | departs | C-01 |

## Effect on verdicts

No verdict changed.
