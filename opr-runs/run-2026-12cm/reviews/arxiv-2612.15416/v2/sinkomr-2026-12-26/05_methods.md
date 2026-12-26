# Phase 5: Methods deep-dive

## Topic 1: Thermal-wave slope analysis (membranes)

**What the paper does.** Fits ln A and φ against offset at each frequency; 1D lines or K0; product of D_A and D_φ (Secs. 2, 3.3).
**What standard practice requires.** Report amplitude and phase separately and examine losses [C-006].
**Assessment.** Sound. Both are shown, the Si point/line comparison is a real internal check, and the product is exact for linear loss on a long line. Gap: fit ranges and exclusion thresholds are deferred to the unsupplied SI.
**Claims affected.** A-04, B-01, B-02.
**What would close it.** State fit windows per frequency and show the result against window.

## Topic 2: Origin of the low-frequency artefacts

**What the paper does.** Attributes both membranes' D_A/D_φ split to finite l_pu (Sec. 4.3), supported by a calculation for glass parameters at 63 Hz and by comparing thresholds with onsets.
**What standard practice requires.** Compare the model with the data, and test the competing cause, heat loss, which Sec. 2.1 itself describes [C-006].
**Assessment.** Gap. Reviewer calculation (line of finite length, T(x) = ∫ K0(q·sqrt(x²+y²)) dy over -l/2..l/2, l = 400 µm, linear fits over 15-100 µm):

| sample, f | l/μ | model D_A/D, D_φ/D (length only) | read from figure |
|---|---|---|---|
| Si, 63 Hz (D = 76) | 0.64 | 0.22, 1.16 | 0.18, 0.87 |
| SiNx, 63 Hz (D = 0.71) | 6.6 | 1.03, 1.05 | 0.80, 1.21 |
| SiNx, 112 Hz | 8.8 | 1.02, 1.01 | 0.90, 1.13 |

The stated length does not give the measured size. Root-mean-square differences from the figure readings (mm²/s):

| model | Si, 12 points 63 Hz-9 kHz, D = 76 | SiNx, 63-341 Hz, D fitted |
|---|---|---|
| 400 µm line, no loss | 10.6 | 0.079 |
| shorter line, no loss | 4.6 (260 µm) | 0.013 (200 µm) |
| long line, Γ = 78 s⁻¹ | loss negligible on Si | 0.005 |

So two explanations remain for SiNx: an effective line well below 400 µm, which would also reduce the Si residual, or heat loss. For a long line with loss rate Γ, g = Γ/ω = r/sqrt(1-r²) with r = (D_φ-D_A)/(D_φ+D_A). From the Fig. 3c readings Γ = 82, 81, 73, 78 s⁻¹ at 63, 112, 174, 251 Hz (mean 78 s⁻¹); above 340 Hz a constant split of about 3-5 % remains that this does not explain. Γ·C·d with C·d ≈ 0.12 J m⁻² K⁻¹ is h ≈ 9 W m⁻² K⁻¹ (both faces together), high for a 50 nm film under vacuum unless its emissivity is large. No loss or line-profile measurement is available. See figures/sinx_loss_vs_length.png. For Si, C·d ≈ 3.3 J m⁻² K⁻¹ makes the same h negligible.
**Claims affected.** C-02, C-03, B-04.
**What would close it.** A measured line profile, two line lengths on SiNx, or a pressure series.

## Topic 3: Two-layer fit and its uncertainty

**What the paper does.** Global fit of k_Au and k_glass with fixed heat capacities and thickness; fit errors 1 % (Sec. 4.4).
**What standard practice requires.** Propagate fixed-parameter and calibration uncertainties.
**Assessment.** The separation of the two conductivities is sound given the fixed values (reviewer: r = -0.08). Gap: the error budget. Log-derivatives of the fitted values, from the reviewer's model on the Fig. 6 grid:

| fixed input (+1 %) | Δk_Au (%) | Δk_glass (%) |
|---|---|---|
| C_glass | +0.99 | +1.01 |
| thickness d | -0.99 | -0.01 |
| C_Au | +0.01 | -0.01 |
| offset scale | +3.0 | +2.0 |
| l_pu | 0.00 | 0.00 |
| w_pu | 0.00 | +0.01 |

Signs follow the convention that the fit compensates the changed input. The heat capacity and offset rows dominate.
**Claims affected.** E-01, E-03, E-07, E-08.
**What would close it.** A budget with C_glass, offset calibration and thickness uncertainties.

## Topic 4: Nanoparticle transducer and SiNx preparation

**What the paper does.** 5 nm nominal Au by evaporation; SEM; resistivity (SI).
**What standard practice requires.** Energy balance of the added layer.
**Assessment.** Gap: storage adds about 10 % to C·d (D-02); no control of thickness or bare membrane; no SiNx density or heat capacity stated.
**Claims affected.** D-01 to D-04.
**What would close it.** A nominal-thickness series.

## Topic 5: Calibration, replication and availability

**What the paper does.** Offset calibrated with a camera; one data set per configuration; data on request; no code.
**What standard practice requires.** Stated calibration uncertainty and repeatability.
**Assessment.** Gap: no offset uncertainty, no repeat spots; the ± on mean diffusivities is a spread across frequencies or a fit error, not stated which.
**Claims affected.** B-03, E-03.
**What would close it.** Calibration uncertainty, repeats, data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 5 |
| P-2 | Complete uncertainties | departs | E-03, Topic 3 |
| P-3 | Offset calibration uncertainty | departs | Topic 3, 5 |
| P-4 | Effect-absent controls | not enough detail to tell | D-02, Topic 4 |
| P-5 | Alternatives measured | departs | C-02, Topic 2 |
| P-6 | Exclusion ranges disclosed | not enough detail to tell | E-06, Topic 1 |
| P-7 | Robustness to fit choices | not enough detail to tell | Topic 1 |
| P-8 | Consistency of numbers | departs | C-09, E-05, B-05 |
| P-9 | Repeats reported | departs | Topic 5 |
| P-10 | Evidence matches claims | departs | C-01, C-02 |
| P-11 | Heat losses at low frequency | departs | C-02, Topic 2 |
| P-12 | Transducer heat capacity | departs | D-02, Topic 4 |
| P-13 | Correlation with fixed capacities | departs | E-07, Topic 3 |
| P-14 | Reference-material checks | complies | B-03, E-04 (isotropic only) |
| P-15 | SiNx against measured data | departs | D-04 |

## Effect on verdicts

No verdict changed.
