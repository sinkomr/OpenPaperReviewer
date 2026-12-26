# Phase 5: Methods deep-dive

## Topic 1: Threshold-voltage measurement and energy scales

**What the paper does.** 20 mK IVCs; VC where current exceeds the noise floor by three orders of magnitude; EJ from RJ with Δ = 210 µeV; ECP = 4eVoff/N (Sec. 2).

**What standard practice requires.** The same recipe as Ref. [15], which also gives a noise level and a switching-distribution rule for hysteretic devices [C-001].

**Assessment.** Sound in outline. Gap: no noise level, no rule for hysteretic devices, no VC, EJ, ECP or uncertainty per device.

**Claims affected.** A-03, C-01, C-05.

**What would close it.** A device table as in Ref. [15], with uncertainties.

## Topic 2: Scaling variables, Bloch bandwidth and screening length

**What the paper does.** Plots υ against w; prints the large-g formula for W (Eq. 2); takes Λ = 5.5 (p. 10).

**What standard practice requires.** Numerical W at moderate g, and Λ with its source [C-001].

**Assessment.** The computation appears right, the description is not. Check: invert Eq. 1 for g with Λ = 5.5, diagonalise H = ECP (n+q)² with nearest-neighbour coupling -EJ/2 in the charge basis, take W = E0(q=1/2) - E0(q=0), and form ln(W/sqrt(2 EJ ECP)). This returns the tabulated ln w with implied Λ = 5.50 for all rows of Tables 1 and 3 except two (BII, ln w = -4.22 and -4.01, which need 6.13 and 6.16), and for one of the six post-oxidised Table 2 rows; the other five need 5.19 to 5.42. Eq. 2 as printed instead needs Λ = 4.84 to 4.98 on the rows that agree; its 4π should be π (Ref. [15]; confirmed by diagonalisation at large g), and the π form needs 5.7 to 6.7. Λ = 5.5 itself has no data behind it in the paper, and Ref. [15] reports 7.7 and 3.2 from gate periodicity.

**Claims affected.** A-04, A-05, C-07, D-08, E-12.

**What would close it.** State how W and ωp are defined, publish per-family Λ, and correct the inconsistent rows.

## Topic 3: Fits and local slopes

**What the paper does.** Draws "theory" curves (Figs. 2h, 3c, 5d), fits five-point moving slopes, converts them with Keff = (3 - 4/αeff)/2.

**What standard practice requires.** Fit parameters reported; derived quantities obtained from the model actually fitted [C-001].

**Assessment.** Gap. Points were digitised from the embedded figure images (uncertainty about 0.1 in ln υ). Refit of υ = a w^(4/(3-2K(w))), K = (π/Λ) sqrt(g/2), numerical W:

| Family | best Λ | ln a | rms (ln υ) | rms with Λ = 5.5 |
|---|---|---|---|---|
| Type-AI (15 points) | 4.16 | -1.48 | 0.21 | 0.51 |
| AI post-oxidised (6) | 2.86 | -1.53 | 0.13 | 0.52 |
| BII (5) | 9.42 | -1.92 | 0.09 | 0.35 |
| BI (5) | no minimum (runs to the limit) | - | 0.56 | 0.88 |

With Λ fixed at 4.16 and a free, the post-oxidised residuals are -0.62, -0.26, -0.09, +0.24, +0.13, +0.61: a prefactor change does not describe the difference.

The model's local slope is d ln υ/d ln w = α + ln w dα/d ln w:

| Λ | ln w | K | α | local slope | Keff from Eq. 6 |
|---|---|---|---|---|---|
| 4.16 | -3.00 | 0.44 | 1.89 | 2.50 | 0.70 |
| 4.16 | -2.45 | 0.38 | 1.78 | 2.25 | 0.61 |
| 4.16 | -2.00 | 0.32 | 1.70 | 2.06 | 0.53 |

At Λ = 5.5 the model curve gives 0.47 over -2.82 to -2.09 (K = 0.25 to 0.32; paper 0.57 ± 0.13), so most of the excess of Keff over K0 in that window comes from the inversion itself. The post-oxidised values (0.79 to 0.82) lie well above the Λ = 5.5 model; those data do depart, but a smaller Λ in Eq. 4 also describes them. Eq. 6 applied to the quoted BII slope 1.75 gives 0.36, not the printed 0.33.

Digitised points used (ln w, ln υ). AI: (-4.86,-12.5) (-4.09,-10.25) (-3.85,-9.75) (-3.57,-9.0) (-3.29,-8.05) (-3.22,-7.85) (-2.97,-6.95) (-2.61,-6.35) (-2.48,-6.05) (-2.24,-4.95) (-2.12,-5.2) (-1.63,-4.0) (-1.59,-3.9) (-0.85,-2.7) (-0.57,-2.3). 0.5 Å/s: (-3.0,-7.7) (-2.39,-5.8) (-2.09,-5.0). 4 Å/s: (-2.815,-6.45) (-2.65,-5.95) (-1.76,-4.5). O2: (-3.07,-8.8) (-2.79,-7.75) (-2.48,-6.85) (-2.31,-6.15) (-1.95,-5.5) (-1.74,-4.6). BI: (-3.05,-4.95) (-2.50,-4.6) (-1.87,-4.05) (-1.42,-4.18) (-1.33,-3.95). BII: (-4.22,-8.75) (-4.01,-8.25) (-3.42,-7.25) (-2.41,-5.4) (-2.37,-5.6).

**Claims affected.** C-06, C-08, D-04, D-05, D-06, E-08, E-11, F-02.

**What would close it.** A direct fit with K(w), reporting Λ, a and uncertainties for every family.

## Topic 4: Controls and replication

**What the paper does.** Compares process variants, mostly one deposition run each; Type-A and Type-B from separate runs.

**What standard practice requires.** Variables isolated on co-processed samples, or replicate runs.

**Assessment.** Gap. Post-oxidation is compared at the same rate; run identity and oxidation conditions for the scaled devices are not tabulated. The gap comparison also differs in island length, metal strips, junction area (BI) and run. The 0.3 Å/s arrays are absent from the scaling data.

**Claims affected.** C-02, D-07, E-04, E-07, F-01, F-03.

**What would close it.** Gap and no-gap arrays on one chip; replicate runs; all variants in the scaling plot.

## Topic 5: Fabrication and characterisation

**What the paper does.** SEM, room-temperature resistance against dose, ellipsometry.

**What standard practice requires.** Measured areas, grain sizes and barrier statistics where these are the variables.

**Assessment.** Sound: systematic dose series on many arrays, with smooth Rj(dose) trends for most variants. Gap: no measured areas, grain sizes, gap sizes or ellipsometry data.

**Claims affected.** B-01, B-05, B-08, D-02, E-01.

**What would close it.** Image analysis of SEM, AFM, ellipsometry spectra.

## Topic 6: Internal consistency and availability

**What the paper does.** Text, figures and tables; no data or code statement.

**What standard practice requires.** Numbers matching figures; data accessible.

**Assessment.** Gap: factor-of-two post-oxidation claim against Fig. 3; interchanged intervals on p. 16; panel reference 5(c) for 5(d) on p. 16; 5.5 against the cited source; 4π for π in Eq. 2; Keff = 0.33 printed for a slope that gives 0.36; "conductivities" given in (MΩ)⁻¹, which are conductances; no data availability.

**Claims affected.** D-01, E-08, E-10.

**What would close it.** Corrections and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties stated and propagated | departs | Topic 1; C-01, D-04 |
| P-3 | Calibration and noise floor | not enough detail to tell | Topic 1; A-03 |
| P-4 | Controls isolate variables | departs | Topic 4 |
| P-5 | Alternatives tested by measurement | departs | D-07, E-04, E-07 |
| P-6 | Selection, exclusion, replication | departs | Topic 4; C-02 |
| P-7 | Processing repeatable and robust | departs | Topic 3 |
| P-8 | Conclusions match results | departs | F-01, F-02 |
| P-9 | Consistency of values | departs | Topic 6 |
| P-10 | Bloch bandwidth valid at these g | complies (description wrong) | Topic 2; A-04 |
| P-11 | Fit parameters stated and compared | departs | Topic 3; C-08 |
| P-12 | Hysteretic threshold rule | not enough detail to tell | Topic 1; A-03 |
| P-13 | Grain size measured | departs | Topic 5; B-01 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changes are logged in 07_verification.md.
