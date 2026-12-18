# Phase 5: Methods deep-dive

## Topic 1: Sample set, thickness and replication

**What the paper does.** One film is prepared for each of three annealing temperatures (100, 150 and 200 °C) after room-temperature deposition of a nominal 50 nm film on a 10 nm Bi2Te3 buffer on c-plane sapphire (Sec. II, p. 3). All 3D quantities (ρ, n3D) use the nominal thickness. Film loss on annealing is reported at 250 °C (A-03).

**What standard practice requires.** Thickness measured after the last thermal step, and more than one sample per condition when a trend across conditions is claimed (P-20, P-30; no outside source needed: this is a matter of definition and of replication).

**Assessment.** Gap. Thickness enters ρ and n3D directly. By the paper's own EDS ratio (A-09) the 100 → 200 °C step removes excess Te amounting to about 35 % of the film volume (A-10). With one film per condition, differences of under 10 % in Lφ and about 25 % in 2α cannot be separated from sample-to-sample variation.

**Claims affected.** A-10, B-03, G-01, G-02, C-03, C-04.

**What would close it.** Thickness by X-ray reflectivity for each film, sheet densities, and at least two samples per condition.

## Topic 2: Structural and chemical characterisation

**What the paper does.** ω–2θ XRD, room-temperature Raman, XPS and SEM-EDS (Sec. II and III, pp. 3–5).

**What standard practice requires.** Peak table with all reflections indexed and a log-scale plot; in-plane (φ) scans for epitaxy; widths for crystalline quality; Raman reference spectra for the alternative phases; compositions by a method suited to a 50 nm film (P-28, P-29; C-005 for the Te Raman modes).

**Assessment.** Gap. The XRD scans are plotted in arbitrary units with offsets; the 100 °C pattern has unassigned and non-(00l) peaks (A-04); no peak widths or in-plane scans (A-06); the three Raman peaks coincide with the first-order modes of trigonal Te (A-07; C-005); EDS at 15 kV for a 50 nm film on a Te-containing buffer is not quantitative, and the XPS and EDS data are in the supplement, which was not supplied (A-08, A-09). On the sound side: the (222), (220) and (200) peak positions are consistent with a = 0.631 nm, and the 200 °C scan is clean in the plotted range.

**Claims affected.** A-04 to A-10, E-06.

**What would close it.** A log-scale XRD with every peak indexed, rocking-curve and φ-scan widths, Raman references for Te and the buffer with a laser-power series, and composition by RBS or WDS.

## Topic 3: Hall and resistivity analysis

**What the paper does.** Single-carrier Hall analysis (n = 1/e|R_H|, μ = |R_H|/ρ) on linear ρxy up to 9 T; ρxx(T) from 2.5 to 300 K (Fig. 2).

**What standard practice requires.** A single-carrier analysis is acceptable when ρxy is linear, but a two-band fit is expected where bulk and surface carriers coexist (C-001 fitted two hole types with different density and mobility; C-003 used the single-carrier limit when (μB)² ≪ 1).

**Assessment.** Sound for the quantities that matter: the Hall slope, ρ and μ are mutually consistent (B-04 recomputed μ = 31.2 against 31.5 cm² V⁻¹ s⁻¹ read from the figure; the RRRs follow from Fig. 2a), and μ does not depend on the thickness. Gap: n3D and ρ carry the thickness uncertainty (Topic 1), and Fig. 2c is inconsistent with Fig. 2a and 2b by 16 % in ρ (F-01).

**Claims affected.** B-01 to B-05, A-10, F-01.

**What would close it.** Thickness, sheet quantities, and an explanation of the Fig. 2c scale.

## Topic 4: HLN analysis of the magnetoconductance

**What the paper does.** ΔG(B) = 1/R_s(B) − 1/R_s(0) from the longitudinal resistance only, fitted to Eq. (1) with α, Bφ and β free; β_q from Eq. (2); L_e from n and μ (Sec. III, pp. 8–10, Figs. 3–4).

**What standard practice requires.** The HLN form, α = −1/2 per channel, a validity condition B ≪ B_tr, stated parameter uncertainties and field range (P-9, P-24; C-001, C-002, C-003).

**Assessment.** Mixed. Sound: the cusp and its temperature dependence; Lφ is reproduced by an independent refit of the digitised traces within 9 % (C-03); ΔG is computed correctly given the small Hall angle (ρxy/ρxx ≤ 1.5 % at 9 T, 0.3 % at 2 T). Gap: (i) the reported 2α (2.7–3.5) is about twice what Eq. (1) as printed gives for the plotted curves (1.4–1.7; C-04), the discrepancy being consistent with a missing factor 2 in the prefactor used for fitting; (ii) β_c = μ²B² is dimensionless in an expression for a conductance and is numerically negligible (under 10⁻³ e²/h), so β_q ≈ β; (iii) L_e of 8–9 nm for all three films cannot be reproduced, and B_tr/B_max is about 2 (C-02); (iv) at 2 T the plotted 2.5 K curve of the 200 °C film is nearly flat: it falls by about 0.06 e²/h between 1 and 2 T, whereas a pure HLN logarithm with the reported α as printed would fall by 0.29 e²/h; the high-field part is therefore carried by the free β term, with α and β correlated; (v) no parameter uncertainties.

**Claims affected.** C-01 to C-04, C-06, C-07, D-01.

**What would close it.** The fit code or a table of fitted α, Lφ and β with covariance, the formula for L_e, and a refit of the data with a stated field window.

## Topic 5: Origin of the WAL: surface, bulk and buffer layer

**What the paper does.** Reads Lφ and 2α from the WAL of 50 nm films with n3D of 3–5.5 × 10²⁰ cm⁻³ and interprets the channels as Dirac valleys (Sec. III; Fig. 4a caption).

**What standard practice requires.** A test of 2D character (tilted field or thickness series) and a control separating surface, bulk and buffer; reduced bulk density where surface transport is to be isolated (P-6, P-8, P-25, P-26; C-001, C-006, C-007).

**Assessment.** Gap. None of the tests is made. The sheet conductance (99–359 e²/h, nominal thickness) is carried mainly by the bulk; a 10 nm Bi2Te3 layer lies in parallel and was not measured on its own, and Bi2Te3 films can give WAL (C-006: a 2D component with α = −0.39, Lφ = 331 nm in a 50 nm MBE film), so the buffer is a possible contributor of unknown size; a 2D-coherent bulk of four L valleys can give 2α up to 4. The paper does acknowledge that bulk WAL has been reported in SnTe films (p. 8) and words the analysis neutrally; the abstract and Fig. 4 caption do not.

**Claims affected.** C-06, C-07, G-03.

**What would close it.** Tilted-field magnetoconductance, WAL for a thickness series and the Bi2Te3 buffer alone after the same anneal.

## Topic 6: Dephasing and spin-orbit analysis

**What the paper does.** Fits Lφ(T) ∝ T^−p over 2.5–10 K (p = 0.7) and extracts a single L_so for one film (Sec. III, p. 10).

**What standard practice requires.** An exponent over a wide range, a check of the crossover between dimensions when Lφ approaches the thickness, and an uncertainty on L_so (P-3, P-27; C-010 not opened).

**Assessment.** Gap, small. The exponent is stated with its fit uncertainty and is a fair summary of Fig. 3d. Lφ at 10 K (about 43–48 nm) is close to the thickness (50 nm), so the film is not strictly 2D at the top of the fit window; p = 0.75 (3D e–e) is within 2σ of each fit (D-04). L_so (16.54 nm) disagrees with Fig. 4b (11–14.5 nm) and is given without uncertainty (D-01).

**Claims affected.** D-01 to D-04.

**What would close it.** Lφ(T) over a wider range; L_so with uncertainty for each film and temperature.

## Topic 7: Kohler and extended-Kohler scaling

**What the paper does.** Plots MR against H/ρ0, with n_Hall and with an empirical n_T chosen to collapse each curve onto the 250 K curve (Sec. III, pp. 11–14, Fig. 5, Table I).

**What standard practice requires.** The usage of C-004: n_T as a shift of the field axis, ideally compared with an independent measure of carrier density; a stated noise floor; MR over a wide dynamic range.

**Assessment.** Sound as a description, limited as a test. The plots show the violation of Kohler scaling and the collapse after the shift (E-01 to E-03). One free shift per curve makes the collapse of near-power-law curves weak evidence, n_T has no uncertainty and is not monotonic in T, and the comparison with n_Hall is the only independent check, which fails because n_Hall changes by at most 11 %. The noise floor of the MR (about 10⁻³ %) cuts the low-field data. The paper states that n_T is empirical and shows the unsuccessful earlier attempt.

**Claims affected.** E-01 to E-06.

**What would close it.** Uncertainties on n_T, the supplementary comparison with n_Hall, and, ideally, an independent determination of n_T.

## Topic 8: Statistics, uncertainty and processing

**What the paper does.** Reports a fit uncertainty on p only (Fig. 3d); no uncertainties on Lφ, 2α, L_so, n, μ, n_T; no sample count; processing steps stated in text (conversion of R_s to ΔG; collapse in 0–9 T).

**What standard practice requires.** Uncertainties on each headline quantity and their propagation (P-3, P-4; JCGM 100:2008, C-013, as in the checklist cards, not opened), the raw and processed data, and disclosure of analysis choices (P-9 to P-11, P-22).

**Assessment.** Gap. The scatter of 2α(T) (±0.1 for the 100 °C film) and the point-to-point scatter of Lφ show that the fit uncertainty is of a size that matters for 25 % and 9 % differences between films. Raw ΔG(B) data are shown with the fits (Fig. 3), which is good practice.

**Claims affected.** C-03, C-04, G-01, G-02, E-03.

**What would close it.** Fit uncertainties and replicate samples.

## Topic 9: Availability of data, code and supplementary material

**What the paper does.** No data or code statement. The supplement ([42]) carries the XPS, EDS, Hall data of two films, the fits of the resistivity minimum and part of the scaling analysis; the URL is a placeholder.

**What standard practice requires.** Data for the main results available or a stated reason (P-1, P-2; Wilkinson et al., C-014, and Munafò et al., C-015, are the benchmark sources in the checklist cards, not opened).

**Assessment.** Gap. The supplement was not available for this review; three claims are Cannot Evaluate for that reason (A-08, A-09; E-06 in part) and several rest partly on it.

**Claims affected.** A-08, A-09, A-10, E-06, F-02, F-03.

**What would close it.** The supplement and the numerical data behind Figs. 2, 3 and 5.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9 |
| P-2 | Analysis repeatable | departs | C-02, C-04; Topic 4 |
| P-3 | Uncertainties stated | departs | C-03, D-01; Topic 8 |
| P-4 | Uncertainties propagated | departs | B-03, C-02; Topics 1, 8 |
| P-5 | Calibration described | not enough detail to tell | A-09; Topic 2 |
| P-6 | Control where effect absent | departs | C-07, G-03; Topic 5 |
| P-7 | Randomisation / fixed protocol | not applicable | Topic 8 |
| P-8 | Alternatives tested | departs | A-04, A-07, C-06, C-07, F-03; Topics 2, 5 |
| P-9 | Processing steps described | complies in part | C-01, F-02; Topic 4 |
| P-10 | Unprocessed data shown | complies | C-01 (raw points in Fig. 3) |
| P-11 | Robustness to fit choices | departs | E-03, F-02; Topics 4, 7 |
| P-12 | Evidence in proportion to claim | departs | G-01 |
| P-13 | Independent lines of evidence | departs | A-08, A-09, A-10, G-03 |
| P-14 | Conclusions matched to results | departs | A-06, G-01, G-02 |
| P-15 | Values beyond limits | departs | A-09, A-10 (Te:Sn 2:1 against hole density) |
| P-16 | Same values everywhere | departs | B-01, C-03, D-01, F-01 |
| P-17 | Numbers recomputable | departs | C-02, C-04; Topic 4 |
| P-18 | Figures show what text says | departs | A-05, B-01, F-01 |
| P-19 | Separate measurements, separate data | complies | Fig. 3a–c, Fig. 5 rows differ; F-01 (Fig. 2c) |
| P-20 | Sample size | departs | G-01, G-02; Topic 1 |
| P-21 | Effect sizes with uncertainties | departs | A-05, G-02 |
| P-22 | Analysis choices disclosed | departs | E-03; Topic 7 |
| P-23 | Scatter fits measurement | complies in part | E-01 (noise floor); C-04 (2α scatter) |
| P-24 | HLN reproducibility, field range, uncertainties | departs | C-01, C-02, C-04 |
| P-25 | 2D and surface origin shown | departs | C-07, G-03 |
| P-26 | Buffer and parallel conduction excluded | departs | C-07, G-03 |
| P-27 | Exponent range and dimensionality | departs | D-03, D-04 |
| P-28 | XRD and Raman assignments unambiguous | departs | A-04, A-07 |
| P-29 | EDS quantitative and consistent with Hall | departs | A-09, A-10 |
| P-30 | Thickness measured | departs | A-10, B-03; Topic 1 |
| P-31 | Extended Kohler used as in source | complies | E-02, E-03 |

## Effect on verdicts

No verdict changed in Phases 3–6. Phase 7 changed severities and confidences (see `07_verification.md`).
