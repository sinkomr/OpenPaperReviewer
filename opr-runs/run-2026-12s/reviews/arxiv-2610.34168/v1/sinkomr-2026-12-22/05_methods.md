# Methods deep-dive

## Topic 1: samples and remounting

**What the paper does.** Four FeTe-capped films (sample 1 3 UC, samples 2-4 1 UC; Fig. S2) and a Corbino film; remounts of sample 3 (Fig. 2d,e) and sample 4 (Fig. S4c).

**What standard practice requires.** A statement that the film is unchanged between mountings.

**Assessment.** Sound for sample 3 (Fig. S3). Gap for sample 4, whose resistance after remounting is far higher (Fig. S4b,c). The inset of Fig. 1(b) labels a 1 UC film for sample 1, given as 3 UC in Fig. S2.

**Claims affected.** A-05, D-06, A-01.

**What would close it.** Zero-field R(T) of every mounting; a corrected inset or label.

## Topic 2: angle-dependent magnetoresistance

**What the paper does.** Single-axis rotation at 14 T. phi is defined from the a or b axis (p. 5), but in Fig. 2(e), with the chip rotated by 33 deg, the drawn angle is referred to the rotator.

**What standard practice requires.** Alignment quantified or nulled (two-axis mapping [C-008]); current direction varied to isolate vortex-motion anisotropy [C-009].

**Assessment.** Sound: a remount control with in-plane rotation, several films, and a Corbino device. Gap: no current-direction test, no stated temperature stability, excitation current or repeat sweeps.

**Claims affected.** C-03, D-05.

**What would close it.** Those disclosures and a current-switched measurement.

## Topic 3: the fit and its inputs

**What the paper does.** R(phi) = twofold term (Eq. 2) + R(theta(phi)) with theta from Eq. (1); R(theta) from Fig. S4(a) (p. 9).

**What standard practice requires.** A parameter table with uncertainties, the input curves actually used, and both inputs from one mounting and cooldown.

**Assessment.** Gap. Digitized from Fig. S4(a) at 600 dpi (reading uncertainty about 0.05 ohm at 10 K, 0.5-1 ohm at 15-20 K, 0.02 ohm at 25 K), with R(theta) at +0.83 and -0.83 deg averaged:

| T (K) | R(0) | R(0.83 deg) | dR | R(phi) span in S4(b) | swing |
|---|---|---|---|---|---|
| 10 | 0.11 | 0.69 | 0.59 | 0.00-0.24 | 0.24 |
| 15 | 6.9 | 17.8 | 10.9 | 1.6-9.0 | 7.4 |
| 17 | 27.2 | 42.8 | 15.6 | 10-23 | 13 |
| 19 | 71 | 83 | 12 | 35-50 | 15 |
| 20 | 98 | 106 | 8 | 56-70 | 14 |
| 25 | 183.27 | 183.37 | 0.11 | 161.33-161.81 | 0.48 |

No single angle scale and no single offset reconciles the columns (largest angle needed: 0.43, 0.69, 1.06, 1.54, about 1.5 deg at 10, 17, 19, 20, 25 K). Fig. 4(a) plots the 25 K sweep about 0.05 ohm higher (161.38-161.86) than Fig. S4(b). Eq. (1) itself is correct.

**Claims affected.** D-06, D-07, D-08, E-01, E-03.

**What would close it.** Release of the arrays and script; a forward calculation from the plotted R(theta).

## Topic 4: data and code availability

**What the paper does.** Data on request only; no code (p. 11).

**What standard practice requires.** Deposited data for the main results.

**Assessment.** Gap: the check of Topic 3 had to be done by digitizing figures.

**Claims affected.** none.

**What would close it.** A repository with R(phi), R(theta) and the fit script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 4 |
| P-2 | Fit repeatable | departs | D-07; Topic 3 |
| P-3 | Uncertainties on fit values | departs | D-08, D-09 |
| P-4 | Calibration described | not enough detail to tell | Topic 2 |
| P-5 | Remount control | complies | C-01; A-05 |
| P-6 | Alternatives measured | departs | C-03, D-05 |
| P-7 | Processing described | not enough detail to tell | Topic 3 |
| P-8 | Robust to fit choices | not enough detail to tell | D-07 |
| P-9 | Conclusions matched to results | departs | E-01, E-02, E-03 |
| P-10 | Independent lines of evidence | complies | C-01, C-05 |
| P-11 | Consistent samples and values | departs | Topic 1 |
| P-12 | Numbers recomputable | departs | D-06 |
| P-13 | Figures match text | complies | B-01 to B-05; exception D-06 |
| P-14 | Separate data differ | complies | Fig. S4(b) repeats the sample 4 data of Fig. 4(a), as expected (25 K offset by about 0.05 ohm; D-07) |
| P-15 | Sample numbers stated | complies | B-03, E-01 |
| P-16 | Scatter consistent | not enough detail to tell | B-04 |
| P-17 | Current direction varied | departs | D-05 |
| P-18 | Independent alignment | departs | D-08 |
| P-19 | Rotated remount | complies | B-03, C-01 |
| P-20 | Temperature drift | not enough detail to tell | D-04 |
| P-21 | R(theta), R(phi) same state | not enough detail to tell | D-06 |

## Effect on verdicts

No verdict changed.
