# Phase 5: methods deep-dive

## Topic 1: samples and controls
**What the paper does.** One 14 nm MBE wafer masked into bare, C60/MnPc and MnPc/C60 films, molecules grown in vacuum (p. 10-11). **Standard practice.** Replicates and single-layer controls. **Assessment.** Sound: same-wafer comparison and in-situ deposition. Gap: one piece per condition; no C60-only or MnPc-only data in the supplied material; the bare piece is presumably air-exposed (history not stated), and organic capping alone can change Bi2Se3 transport [C-007]. **Claims affected.** B-01 to B-04, C-04. **What would close it.** Replicates, single-layer and inert-cap controls.

## Topic 2: Hall and resistivity
**What the paper does.** Van der Pauw Hall and sheet resistance, 2-160 K. **Assessment.** Sound for the sign and size of the changes: rho = 1/(n e mu) agrees within 4 %. Single-carrier analysis; linearity of Hall resistance is not shown, and Bi2Se3 films can hold several channels. **Claims affected.** B-01, B-02. **What would close it.** Show R_xy(B).

## Topic 3: weak antilocalisation analysis
**What the paper does.** Digamma (HLN) form with tau_0 fixed from resistivity, D from an uncited formula, B_s = 0, one channel; data to ±1 T. **Standard practice.** Fits within B well below B_tr [C-001]; channel prefactor tested [C-002]. **Assessment.** Gap. B_tr = ħ/(2el^2) = 0.31, 0.10, 0.12 T. The magnetoresistance fixes characteristic fields; lifetimes then follow from D. B_so = ħ/(4eD tau_so) = 0.162, 0.150, 0.173 T (bare, n-p, p-n). A forward calculation by this review with Table 1 parameters (formula with its logarithmic terms) gives 0.95, 0.77, 0.51 % at 1 T, against red curves near 1.05, 0.89, 0.55 % (±0.03); the 7-15 % difference may come from the reconstruction and is not used as a finding. **Claims affected.** D-02 to D-07, D-10, D-12, E-05. **What would close it.** Fit ranges, covariances, free prefactor, D from a cited formula, B_so or l_so reported.

## Topic 4: uncertainties
**Assessment.** Gap: Table 1 errors are far smaller than their inputs allow (D-13); no systematic error from model or fit range. **Claims affected.** D-05, D-06, D-13.

## Topic 5: XAS and XMCD
**Assessment.** XMCD null is sound within noise for Se. Gap: normalisation, detection mode, repeat scans and the p-n difference spectrum are not given. **Claims affected.** C-01, C-02, C-04.

## Topic 6: Raman
**Assessment.** Averaging over many points is good practice. Gap: laser power, heating check, calibration per laser line and peak-fit model are not given; shifts are 0.2-0.6 cm^-1. Point number is 32 in the text and 24 in the Fig. 4 caption. Circular selection-rule labels are reversed in the text [C-003]. **Claims affected.** F-02 to F-09.

## Topic 7: DFT
**Assessment.** Setup is described (code, functional, SOC, vdW, dipole treatment). Gap: no orbital projection, no zero-bias band panel, no quantified spin splitting, no computed Berry curvature or sheet-charge transfer; no structure files. **Claims affected.** B-11, E-02 to E-05.

## Topic 8: availability
**Assessment.** Gap: no data or code statement; supplementary figure and table not supplied. **Claims affected.** B-14.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 8 |
| P-2 | analysis reproducible | departs | D-02; Topic 3 |
| P-3 | uncertainties meaningful | departs | D-13 |
| P-4 | propagation and calibration | departs | D-13; Topic 6 |
| P-5 | controls | departs | Topic 1 |
| P-6 | alternatives tested | departs | B-03, F-04 |
| P-7 | fit and processing detail | departs | D-03, C-01 |
| P-8 | tier-3 evidence | departs | E-05, F-06 |
| P-9 | independent lines | departs | D-08, G-05 |
| P-10 | same values throughout | departs | D-05, D-06, D-09 |
| P-11 | recomputable numbers | departs | B-06, B-07, D-10 |
| P-12 | independent samples | departs | Topic 1 |
| P-13 | fit below transport field | departs | D-03 |
| P-14 | channel number tested | departs | D-03 |
| P-15 | robustness to D | not enough detail to tell | D-02, D-07 |
| P-16 | Raman selection rules | departs | F-08 |
| P-17 | laser heating | not enough detail to tell | F-02, F-04 |

## Effect on verdicts

No verdict changed.
