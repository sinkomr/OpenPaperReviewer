# Phase 5: Methods deep-dive

## Topic 1: Josephson signal and its normalization

**What the paper does.** Takes I_max or G0 at a constant-current setpoint as the local Josephson response (Eq. 2, Figs. 2–4). No normalization by junction resistance.

**What standard practice requires.** Normalize by R_N, or show the setpoint fixes it [C-004], [C-005].

**Assessment.** Gap for Bi2212 (10 mV setpoint inside a ≈28 mV gap) and, less, for the Li compound (−10 mV near the 9 mV feature); sound for FeSe (8 mV above all gap peaks). Zeros of I_c are unaffected; relative amplitudes and spot shapes can be.

**Claims affected.** A-04, B-04, E-06, D-02.

**What would close it.** R_N(r) maps from a high-bias setpoint in the same field of view.

## Topic 2: Phase-diffusion analysis

**What the paper does.** Fits the IZ form on Pb (Fig. 1d); assumes V_p and Z_env constant.

**What standard practice requires.** Fit on the samples studied; I_max ∝ 1/R_N² scaling [C-010].

**Assessment.** Sound on Pb; not shown on the three compounds.

**Claims affected.** A-04.

**What would close it.** V_p per site and a junction-resistance series.

## Topic 3: Controls, replication and uncertainty

**What the paper does.** Pb(111) null (Fig. 1f); two or three kinds of presentation per material; further regions and barriers in SM.

**What standard practice requires.** Stated numbers of tips, crystals and fields of view; uncertainties.

**Assessment.** The agreement of maps, point spectra and line cuts is a strength. Counts, noise floor and uncertainties are not given; Figs. S2, S3 were not available.

**Claims affected.** B-03, B-04, C-04, F-03.

**What would close it.** Those counts, and the supplementary figures.

## Topic 4: Symmetry analysis

**What the paper does.** Applies D4h characters to I_c(r) (Sec. IV).

**What standard practice requires.** The point group of the surface and structure actually measured [C-002], [C-003].

**Assessment.** The criterion is correct. Gaps: rotations and S4 listed as protecting lines; two mirrors claimed at Fe–Fe midpoints; no treatment of FeSe orthorhombicity, although the site dependence in Fig. 4 disfavours a d-dominated response.

**Claims affected.** E-02, E-07, F-05.

**What would close it.** C4v surface analysis for the tetragonal cases and C2v (D2h) for FeSe.

## Topic 5: Model calculation against data

**What the paper does.** Maps |I_c| at z/a = 4.0 (Fig. 5).

**What standard practice requires.** Matched height, quantity and contrast; parameters stated [C-001].

**Assessment.** Nodal geometry is reproduced; the FeSe contrast is not (2 % against a factor of about 1.9 in |I_c|). Parameters are in the unsupplied SM.

**Claims affected.** E-04, E-05, E-06, F-05.

**What would close it.** Height dependence, I_c² plots, parameters.

## Topic 6: Data consistency and availability

**What the paper does.** "Raw data available upon request"; no code statement.

**Assessment.** Gap: the Fig. 2(b) scale (206 fA) does not match Fig. 2(d) (up to 740 fA) under the same stated conditions; no deposit; processing of maps (smoothing, symmetrization, extremum finding) not described.

**Claims affected.** B-01 (presentation).

**What would close it.** Deposited grid spectra and analysis code; corrected scale.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | claim B-04; Topic 3 |
| P-3 | Null control | complies | claim A-05 |
| P-4 | Alternatives tested by measurement | not enough detail to tell | claims B-03, C-04 |
| P-5 | Processing described | departs | Topic 6 |
| P-6 | Conclusions match results | departs | claims E-06, F-05 |
| P-7 | Figure and text consistency | departs | claim B-01; Topic 6 |
| P-8 | Numbers of samples and sites | departs | Topic 3 |
| P-9 | Junction-resistance normalization | departs | Topic 1 |
| P-10 | Tip height in theory | departs | Topic 5 |
| P-11 | Phase-diffusion relation on samples | departs | Topic 2 |
| P-12 | True point group | departs | Topic 4 |
| P-13 | Theory and data in same quantity | departs | claim E-06 |

## Effect on verdicts

No verdict changed in Phase 5. (Phase 7 later changed F-05 to Supported and lowered the severity of E-06; see 07_verification.md.)
