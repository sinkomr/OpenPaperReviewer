# Phase 5: Methods deep-dive

## Topic 1: Transport measurement

**What the paper does.** DC, 50 nA, two current directions averaged, two 8.5-digit meters, T about 2 K, Vg = -0.7 V (Sec. II). Both field sweeps shown (Fig. 2).

**What standard practice requires.** A linearity check at the operating current and tabulated values with scatter (unverified judgement).

**Assessment.** Sound: current reversal, direct current measurement, both sweeps, configurations that probe Hall, longitudinal and nonlocal response. Gap: no I-V linearity check although linear response is assumed in every identity and model; no table of the fitted values; how the saturated value was taken is not stated.

**Claims affected.** B-01, B-08.

**What would close it.** V-I at two or three currents and a data table.

## Topic 2: Linear dependence and internal consistency of the data

**What the paper does.** Uses symmetry and reciprocity to count 17 independent measurements and treats 15 values as independent (Secs. III.A, IV).

**What standard practice requires.** Current conservation and zero-potential sum rules [C-001] apply to the conductance matrix.

**Assessment.** Gap. The symmetry-allowed resistance space has dimension 16, not 17, and the 15 values span 8 dimensions. The reviewer computed this with random 8x8 matrices with zero row and column sums, symmetrised as G = (G + C2 G C2^T + Mx G^T Mx^T + My G^T My^T)/4, and took the rank of the 18 measurement functionals (8). Independent relations include (values from Fig. 2, in RK):

- R(15;28)+ + R(15;28)- = 0: measured -0.0025 +- 0.0038.
- R(15;24)+ - R(15;24)- = 0: measured -0.0014 +- 0.0015.
- R(81;54)+ - R(81;54)- = 0: measured 0.0002 +- 0.0001.
- R(45;85)+ - R(81;21)+ - R(81;42)+ = 0: measured -0.0003 +- 0.0006.
- R(81;54)+ + R(81;42)+ - R(85;12)+ = 0: measured 0.0020 +- 0.0003.
- R(81;42)+ + R(85;24)+ - R(15;24)+ = 0: measured -0.0029 +- 0.0014.

Here (ij;kl) is the configuration and +/- the magnetisation; uncertainties combine dR in quadrature. Projecting the data onto the constraints with weights 1/dR^2 needs a weighted-RMS correction of about 7 ohm (chi-square about 60 for 10 relations). That is the best any linear, symmetric, reciprocal model could do on these data.

Data used (saturated values read from the vector coordinates of Fig. 2, in RK):

| Configuration | +M | -M |
|---|---|---|
| (4,5;2,1) | 0.00309 | 0.00545 |
| (4,5;8,5) | 0.12892 | 1.01433 |
| (8,1;2,1) | 0.07611 | 0.92861 |
| (8,1;5,4) | 0.00412 | 0.00392 |
| (8,1;4,2) | 0.05307 | 0.08206 |
| (8,5;2,4) | 0.26927 | 0.24036 |
| (8,5;1,2) | 0.05520 | 0.08646 |
| (1,5;2,8) | 0.87876 | -0.88124 |
| (1,5;2,4) | 0.32526 | 0.32663 |

**Claims affected.** C-04, C-05, B-08, E-11.

**What would close it.** Report the rank and identity residuals, and add configurations that span the missing dimensions.

## Topic 3: Models, fitting and statistics

**What the paper does.** Weighted RMS (Eq. 12) with dR = 0.003R + 1.7 ohm, parameter covariance, F test (Eq. 13).

**What standard practice requires.** Residuals compared with uncertainties; covariance consistent with the weights; degrees of freedom matched to the fit (unverified judgement; checked by direct calculation).

**Assessment.** Sound: three physically distinct models, a nested test in place of a bare comparison of errors, and stated weights. Gaps: reduced chi-square is about 280 (Table I error 64.8 ohm against a weighted-RMS dR of 4.2 ohm); the covariance formula omits the weights; geometry uncertainty is mentioned but not propagated (the text says dR is used as total uncertainty); the F threshold uses the wrong degrees of freedom.

Reviewer reproduction: bilinear finite elements on a graded 240 x 100 grid, rectangle of aspect ratio 0.41 with probe positions 0.303, 0.499, 0.696 of the length and widths 0.050, 0.033, 0.050, estimated from Fig. 4; contacts as equipotentials.

| Variation | sigma_xx | sigma_xy | error (ohm) | fitted k | F |
|---|---|---|---|---|---|
| nominal | 0.322 | 0.955 | 56 | -0.0035 | 0.25 |
| 160 x 70 grid | 0.323 | 0.956 | 62 | -0.0022 | 0.08 |
| 360 x 150 grid | 0.318 | 0.953 | 56 | -0.0035 | 0.25 |
| contacts 30% wider | 0.309 | 0.948 | 72 | -0.0032 | 0.12 |
| contacts 30% narrower | 0.330 | 0.960 | 39 | -0.0039 | 0.66 |
| aspect 0.39 | 0.314 | 0.969 | 65 | +0.010 | 1.8 |
| aspect 0.43 | 0.329 | 0.944 | 75 | -0.017 | 4.1 |

![Residuals of the two-parameter model](figures/ohm_residuals.png)

*Reviewer's redrawing from the data of Fig. 2 of Ortiz Jimenez et al., arXiv:2511.15930v1, with the reviewer's own finite-element model; geometry estimated from Fig. 4.*

**Claims affected.** E-01, E-02, E-04, E-06, E-11, E-12, E-13, F-02.

**What would close it.** Data and code, the lithographic geometry, and residuals on a linear scale.

## Topic 4: Analytic Landauer-Buttiker results

**What the paper does.** Eqs. 6-9, Fig. 3, and the (1,8;1,2) formulas.

**What standard practice requires.** Closed forms checked against a numerical solution of the stated T matrix.

**Assessment.** Gap. Direct solution shows: Eq. 6/7 sign; Eq. 8 exponent; Eq. 9 omits the source current (correction of order r^(N/2)); Fig. 3 matches the two-terminal deviation; R(-M) = RK/(1+k)^2. The numerical fits solve the linear system directly and are not affected. The qualitative point that non-chiral states spoil quantization stands.

**Claims affected.** D-01 to D-04, E-08.

**What would close it.** Correct the expressions and replot Fig. 3.

## Topic 5: Sample, controls and availability

**What the paper does.** One 6 QL device, one gate voltage, one temperature; data on request; no code.

**What standard practice requires.** A positive control or a stated sensitivity for a null result; data and code deposit (unverified judgement).

**Assessment.** Gap for a null claim: no device or regime where the analysis does find a non-chiral channel. Sensitivity in k is given only as a fit uncertainty.

**Claims affected.** F-01, E-13.

**What would close it.** A thicker device or temperature series analysed the same way, or an injected-signal test.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 5 |
| P-2 | uncertainties include model assumptions | departs | Topic 3; E-02, E-04 |
| P-3 | positive or negative control | departs | Topic 5; F-01 |
| P-4 | sweep-to-value processing described | departs | Topic 1 |
| P-5 | wording proportionate to evidence | departs | F-01 |
| P-6 | text, figures, equations consistent | departs | C-03, D-04, E-09 |
| P-7 | independent data counted | departs | Topic 2; C-05 |
| P-8 | residuals against uncertainty | departs | Topic 3; E-01 |
| P-9 | nested test degrees of freedom | departs | E-11 |
| P-10 | linear identities tested | departs | Topic 2 |
| P-11 | analytic results match direct solution | departs | Topic 4 |
| P-12 | linearity at measurement current | not enough detail to tell | Topic 1 |

## Effect on verdicts

No verdict changed.
