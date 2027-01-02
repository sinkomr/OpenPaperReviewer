# Phase 5: Methods deep-dive

## Topic 1: Hall decomposition

**What the paper does.** ρxy antisymmetrized; single-band RH from 7-9 T; ρCA = SH ρxx² M with SH from the highest field; remainder called ρT (Sec. VI, S4, Fig. S3a).

**What standard practice requires.** A stated AHE form and a test of its effect on the result [C-001].

**Assessment.** Sound for the existence of a large residual: ρA is negative where M > 0, and reprocessing [C-010] reproduces Fig. 4c. Gap: the choice of form is not tested although the sample is in the bad-metal regime where ρ² scaling is not expected; ρT = 0 above Hs is imposed; R0 is taken as field independent. Here, ρxx² M, ρxx M and M give dip minima at 2, 6, 15 K of −15.7/−15.1/−14.6, −22.6/−20.7/−19.2 and −19.4/−18.9/−18.4 µΩcm, and fitting RH over 5-9 T changes them by 1 µΩcm or less. The small features near 2 T are far more sensitive: the 2 K hump value is −2.0, +1.7 or +4.7 µΩcm.

**Claims affected.** C-04, C-06, E-07, E-09.

**What would close it.** Quote ρT and the humps with the spread over forms; show the humps in ρA.

## Topic 2: Conductivity conversion and scaling

**What the paper does.** σxx and σT from resistivities; extrema of σT(H) plotted against σxx (Fig. 5).

**What standard practice requires.** Consistent geometry factors, a normal or labelled axis, a fitted exponent with error, and σxx varied over a wide range [C-001].

**Assessment.** Gap. The H ∥ c σxx in Figs. 5a and S4b is higher than 1/ρxx of Figs. S4a and S5a by a factor near 1.4; the σT axes are inverted and the text reads the trends as if they were not; σxx spans 4% (8-15 K) and 15% (2-6 K).

**Claims affected.** D-01, D-02, D-04, D-05, D-06.

**What would close it.** Recompute, replot on ordinary log-log axes, and report exponents; or drop the scaling argument.

## Topic 3: Magnetoresistance and the chiral anomaly

**What the paper does.** Two geometries: H ∥ c ⊥ j ("TMR") and H ∥ j ⊥ c ("LMR").

**What standard practice requires.** Angle dependence and controls for current jetting and spin scattering (unverified judgement, P-10).

**Assessment.** The peak and 8 K values are reproduced from raw data. Gap: the two geometries differ in crystal direction as well as in the angle to the current.

**Claims affected.** B-01 to B-05.

**What would close it.** Angle sweep at fixed angle to c.

## Topic 4: Chirality model and hump analysis

**What the paper does.** Matches features to Hs/√2 taken from Ref. [18].

**What standard practice requires.** The field dependence derived for this spin structure, the texture observed or manipulated, and a size estimate (P-11).

**Assessment.** Gap. The three-spin chirality goes as h(1−h²), h = H/Hs, maximal at 0.577. Observed features sit at 0.66-0.74. The lines in Fig. 6 are placed at 2.16, 2.04, 2.02 T against red lines at 3.13, 3.10, 2.86 T, so the 4 K line is not at 1/√2 of its own Hs. No wall density or size estimate is possible from the paper, because the wall volume fraction and the coupling of the carriers to the wall chirality are both unknown.

**Claims affected.** E-07, E-08, E-09, E-10.

**What would close it.** Domain-state manipulation and a corrected field comparison.

## Topic 5: Samples, uncertainties and data

**What the paper does.** Bars cut from crystals; data deposited on Zenodo.

**What standard practice requires.** Number of samples, which sample gave which curve, uncertainties on derived values.

**Assessment.** Data sharing is sound and allowed independent reprocessing. Gaps: sample count not stated; no uncertainties on ρT, σT, Hs, θP, γ. The files named `EuCd2Sb2_TMR.dat` and `EuCd2Sb2_LMR.dat` hold, respectively, the curves of the paper's LMR and TMR panels. The saturation fields (1.95 T in plane, 3.1 T along c) indicate that the paper's panel labels are right and the file names are swapped, but the files alone do not show the angle between H and j.

**Claims affected.** F-01, B-05, A-03.

**What would close it.** A read-me in the deposit giving geometry, sample dimensions and file-to-figure mapping.

## Topic 6: Thermodynamics and magnetometry

**What the paper does.** Curie-Weiss fit, Debye-Einstein fit, entropy, N(EF).

**What standard practice requires.** Fit windows and uncertainties.

**Assessment.** TN, µeff and the entropy are sound. θP is window dependent; p and θE are poorly determined (A-05); γ is stable within the model; N(EF) has an arithmetic error.

**Claims affected.** A-01 to A-07.

**What would close it.** Report uncertainties and fit windows.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and supplement available | complies | F-01; Topic 5 |
| P-2 | Uncertainties on derived values | departs | A-03, A-05; Topic 5 |
| P-3 | Controls separating mechanisms | departs | E-01, E-09, B-05 |
| P-4 | Processing robust to choices | departs | Topic 1; E-07 |
| P-5 | Evidence proportional to claims | departs | E-01, E-09, E-10 |
| P-6 | Consistency across the paper | departs | A-03, A-06, B-04, D-01, D-06 |
| P-7 | Sample number and fit points | departs | D-04; Topic 5 |
| P-8 | Hall decomposition tested | departs | Topic 1; C-04 |
| P-9 | Scaling regime and exponent | departs | Topic 2; D-02, D-04 |
| P-10 | Negative MR specific to H ∥ j | departs | Topic 3; B-05 |
| P-11 | Chirality derived and texture shown | departs | Topic 4; E-08, E-09 |

## Effect on verdicts

No verdict changed.
