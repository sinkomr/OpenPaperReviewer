# Phase 5: Methods deep-dive

## Topic 1: Film composition and phase identification
**What the paper does.** RHEED, one XRD window (36-45 deg), phi scans, XPS peak energies (pp. 2-3). Growth flux "Co:Sn ... 1:1.3".
**What standard practice requires.** Quantitative composition and diffraction that excludes competing phases; CoSn has c = 4.260 A [C-001] and its films give (0002) at 42.57 deg [C-002]; kagome M3Sn layers are grown at 3:1 [C-003].
**Assessment.** Gap, and the most serious one. **Claims affected.** A-01, A-02, A-03, A-05, E-01, D-05.
**What would close it.** RBS or calibrated EDS; full-range theta-2theta with the (0001) region near 20.8 deg; several off-specular reflections; STEM-EDS.

## Topic 2: Conduction through the Pt buffer
**What the paper does.** Grows 5 nm Pt under the film and reports rho_xx, n, RRR for the device with no mention of current sharing.
**What standard practice requires.** A bare-buffer control or parallel-conduction model; the same group corrects Fe3Sn transverse data for it (factor up to 1.19) [C-007]; Pt films near 5 nm are about 25 uOhm cm (annealed, on TiN) [C-004].
**Assessment.** Gap for rho_xx, sigma_xx, n, rho_AHE, RRR. Sigma_AHE is largely protected (see C-09): sheet Hall conductances add. **Claims affected.** C-01, C-07, C-08, C-09, D-06, D-07.
**Estimate (reviewer's calculation).** Stack R_s = 150e-6 Ohm cm / 50e-7 cm = 30 Ohm/sq (if t = 50 nm). Pt: R_s = rho_Pt/5e-7 cm. rho_Pt = 25, 50, 100 uOhm cm gives 50, 100, 200 Ohm/sq, so Pt carries 60%, 30%, 15%. Film rho = 150/(1-f): about 375, 214, 176 uOhm cm. The range is wide because the Pt resistivity on sapphire is not measured here.
**What would close it.** rho(T) and Hall of Pt(5 nm)/Al2O3, then a two-layer correction.

## Topic 3: Magnetometry
**What the paper does.** Normalized M(H) at 300 K to 2 kOe.
**What standard practice requires.** Absolute moment, substrate subtraction, saturation (unverified judgement).
**Assessment.** Gap. Loops unsaturated; no moment per Co to compare with DFT or with a 3:1 composition; M(T) not shown though the range was available. **Claims affected.** B-03, B-04, B-05, B-06.
**What would close it.** Absolute M(H) to 2 T or more and M(T).

## Topic 4: AHE extraction and scaling
**What the paper does.** Antisymmetrizes, subtracts R0 B above 1 T, computes sigma = rho_AHE/rho_xx^2.
**What standard practice requires.** Scaling over a useful range of rho_xx against known regimes [C-005].
**Assessment.** Extraction sound (C-06). The mechanism analysis is not: rho_xx changes 6%, and the trend (rho_AHE -2%) is not rho_xx^2 (+13%). **Claims affected.** C-09, D-05, D-06, D-07.
**What would close it.** Thickness or disorder series, M(T) normalization, buffer correction.

## Topic 5: Angle-dependent symmetric signal
**What the paper does.** Reads the field-independent offset as AMR.
**Assessment.** Gap: the offset persists with the out-of-plane field far above saturation (field direction inferred; the Fig. 3(a) caption's "fixed along Mx" is not demonstrated). **Claims affected.** C-05, B-03.
**What would close it.** In-plane field rotation; non-magnetic control device.

## Topic 6: DFT
**What the paper does.** PBE, Wannier interpolation, dense AHC mesh.
**Assessment.** The dense 201x201x151 mesh and Wannier approach are appropriate. Structure, moments, M direction and E_F sensitivity are not stated. **Claims affected.** D-01, D-03, D-04.
**What would close it.** State inputs; plot sigma_xy(E_F).

## Topic 7: Replication, uncertainty and data
**What the paper does.** Mentions a second device (supplement); no uncertainties; placeholder data link.
**Assessment.** Gap. **Claims affected.** C-10, E-05, C-09.
**What would close it.** Number of growths and devices, uncertainties, a working data record.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | E-05 |
| P-2 | Uncertainties and calibrations | departs | C-07, C-09; Topic 7 |
| P-3 | Controls and nulls | departs | C-05, B-03; Topics 2, 5 |
| P-4 | Processing steps described | departs | B-05; Topics 3, 4 |
| P-5 | Evidence proportionate | departs | A-01, E-01 |
| P-6 | Internal consistency | departs | A-07, A-08, B-02, C-03 |
| P-7 | Sample numbers and replication | not enough detail to tell | C-10 |
| P-8 | Composition measured | departs | A-01; Topic 1 |
| P-9 | Competing phases excluded | departs | A-03; Topic 1 |
| P-10 | Buffer conduction quantified | departs | C-01; Topic 2 |
| P-11 | AHE scaling and regimes | departs | D-06, D-07 |
| P-12 | DFT inputs stated | departs | D-03 |

## Effect on verdicts

No verdict changed.
