# Phase 5: Methods deep-dive

## Topic 1: Directional ZGV measurement and peak extraction

**What the paper does.** Line-source thermoelastic excitation (cylindrical lenses, SLM for the orthogonal lens), interferometric detection at the line centre, specimen rotated 0–358° in 2° steps, 1000 shots per angle, time window "after early transient signal contributions and remaining edge reflections" (Sec. 2.1, p. 4; Fig. 1b). A silicon (100) control checks the line-length requirement (Fig. 4a,b), and the steel is measured with the long line (Sec. 2.3). Repeatability: RX ≈ 0.1 %, FH ≈ 0.3 % (Fig. 5).

**What standard practice requires.** A known-crystal control and a demonstration that the peak position does not depend on the analysis window; Kiefer et al. [C-006] is the cited basis (opened at full text in Phase 7: the escape time of the transverse-group-velocity contributions depends on the line length, which is the mechanism behind Fig. 4a; the steel-specific window independence is not covered by it).

**Assessment.** Sound for the demonstration, with a gap: the control on silicon and the repeatability data are shown, but the window independence for steel is stated, not shown (A-04); the peak-picking procedure and its uncertainty are not described.

**Claims affected.** A-03, A-04, A-05, A-06, F-04.

**What would close it.** An overlay of peak tracks for two time windows and a stated frequency uncertainty from the fit.

## Topic 2: Thickness, density and the f·h scale

**What the paper does.** Thickness from a micrometer screw gauge per specimen ("variations between specimens ... a few micrometers", p. 4), density 7.856 g/cm³ from composition (Table 1, p. 4); all figures plot f·h.

**What standard practice requires.** f_ZGV ∝ 1/h, so a thickness error of δh/h appears one-to-one in f·h; 1 µm in 1 mm is 0.1 %. The paper attributes the sample 2 deviation (0.2–0.3 %, read at native resolution in Phase 7) to thickness errors; that would be 2–3 µm. The micrometer uncertainty and the local thickness at the measurement spot are not given. Density: composition-based, effect on f of order 0.1 % (B-03).

**Assessment.** Gap: the scale of the experiment–model comparison (0.3–0.8 %) is the same as the unstated thickness and density uncertainty.

**Claims affected.** A-06, B-03, C-01, D-01, D-02.

**What would close it.** Thickness uncertainty and mapping across the disc; a measured density; an uncertainty on f·h that includes both.

## Topic 3: Texture characterisation and choice of input

**What the paper does.** EBSD and XRD on "representative specimens retained from the same material batches" (p. 4), not on the measured discs; XRD-based ODFs used because they "yielded better agreement with the experimental results" (p. 5). The texture of the annealed FH discs is not re-measured; "no effect on the crystallographic texture" is taken from [40]–[42].

**What standard practice requires.** The sample used for the texture measurement, the probed depth and ODF reconstruction parameters should be given. An input selected against the measured outcome should be flagged (P-7, P-22).

**Assessment.** Gap: ODF details are absent (instrument, depth, resolution); selection against the outcome weakens the predictive reading of C-01 by an unknown amount (B-02). The RX ODF is strong and clear (Fig. 3).

**Claims affected.** B-01, B-02, C-01, D-01, D-06.

**What would close it.** The EBSD-based prediction beside the XRD-based one, and XRD on an annealed FH disc.

## Topic 4: Homogenization and numerical convergence

**What the paper does.** Voigt, Reuss, Hill (MTEX) and FE KUBC/SUBC on 2000-grain Neper RVEs with FEniCSx, quadratic elements, six load cases per boundary condition (Sec. 3.1, App. A); mesh levels RCL 0.4–1.3, linear extrapolation to RCL = 0; random orientation sets for the spread; a 3×-stretched RVE for FH.

**What standard practice requires.** Observed order of convergence and independence of RVE size; code and solution verification independent of the experiment [C-008, C-009] (unverified judgement).

**Assessment.** Largely sound: the equations, boundary conditions and the direction of the mesh error are appropriate, the extrapolation shifts are small and shown (Fig. 8), and limitations are stated ("do not constitute a rigorous proof of convergence"; "numerical anisotropy", Sec. 4.2). Gaps: validation of the extrapolation by agreement with experiment (B-05); RVE size not varied (B-04); the stretched model's mesh anisotropy.

**Claims affected.** B-04, B-05, B-07, B-08.

**What would close it.** One finer mesh, one larger RVE.

## Topic 5: The comparison test and model-input uncertainty

**What the paper does.** Compares measured f·h(α) with predicted bands at the 0.3–0.5 % level and concludes agreement; single-crystal constants from [13], solutes neglected, no propagated uncertainty (Sec. 4.1).

**What standard practice requires.** A comparison with a stated model uncertainty so that "within the bounds" has a defined power (P-3, P-4, P-26).

**Assessment.** Gap, partly mitigated: the RX result (0.3 % above Hill, inside the FE band) gives an empirical estimate of the combined chain error for one texture, and FH-recovered agrees to ≈ 0.2 %. The Voigt, Hill and FE predictions cannot be discriminated at this level (the paper says as much for Hill).

**Claims affected.** C-01, C-02, D-01.

**What would close it.** Input-uncertainty bands on Figs. 7, 9, 10.

## Topic 6: Recovery annealing experiment and controls

**What the paper does.** FH sample 3 annealed in three cumulative steps (400 °C 10 min; 450 °C 10 min; 500 °C 10 s), sample 4 once (400 °C 10 min); RX sample 3 annealed once (400 °C 10 min). c_L measured before and after (Fig. 11). The shift is +0.7–0.9 % in f·h, ≈ +1 % in c_L; the RX control shows 0.1–0.25 % with the opposite sign.

**What standard practice requires.** An independent measure of the quantity the interpretation names (dislocation density, hardness, residual stress) before and after, a dose series, and replication (P-29, P-8, P-20).

**Assessment.** Sound for the observation (reproducible, with an RX control that excludes generic annealing artefacts); gap for the interpretation: no direct measurement of dislocations, stress or post-anneal texture, n = 2 annealed FH discs and n = 1 RX disc, atmosphere and heating details unstated, saturation after the first 400 °C step not discussed.

**Claims affected.** A-07, A-08, A-09, D-01, D-02.

**What would close it.** Hardness and XRD line profile on the same discs before and after, plus residual-stress measurement.

## Topic 7: The Granato–Lücke estimate

**What the paper does.** Eqs. (2), (3) from [43] with Λ_ar = 3×10¹⁴ m⁻² (30 % of 10¹⁵ m⁻²), Λ_rec = 0 (assumed), Δc_L = 55.6 m/s, Δc_T = 60.6 m/s derived from c_L and mean f_ZGV by an isotropic inversion; L_T = 34.8 nm and L_L = 39.4 nm (Sec. 4.3).

**Review calculation.** Isotropic Rayleigh–Lamb symmetric branch, h = 1, minimum of the second branch (S1 ZGV): for (c_L, c_T) = (6017.9, 3235.0) m/s f·h = 2.80 MHz mm (measured mean ≈ 2.787); sensitivities d ln f/d ln c_L = 0.73, d ln f/d ln c_T = 0.27 (sum 1; Phase 7 recomputation). Predicted Δf/f for the paper's (Δc_L, Δc_T): −1.19 %; for Δc_L alone: −0.68 %. A shift of −0.7 to −0.9 % read from Fig. 5a (mean −0.83 % for sample 4) needs Δc_T ≈ 3–28 m/s (19 m/s at −0.83 %). L_T from Δc_T = 19 m/s: Δc_T/c_T = 0.58 % gives ΛL² = 0.0058/0.0516 = 0.112, L = 19.3 nm. The calculation uses the isotropic-plate approximation the paper itself names; it is mine, not the authors' implementation (approximation: 0.5 % absolute offset of the model from the measured mean).

**What standard practice requires.** Independently obtained Λ and L and a measured test of the predicted shear/longitudinal ratio [C-001] (unverified judgement); uncertainties on every input.

**Assessment.** Gap: L is a free parameter fitted to one shift, Λ_ar and Λ_rec are assumed, the shear leg is a derived quantity, and my check does not reproduce it (D-03, D-04, D-08).

**Claims affected.** D-03, D-04, D-05, D-06, D-07, D-08.

**What would close it.** The inversion step shown with uncertainties; a measured c_T or c_SAW before and after annealing; Λ from a line profile.

## Topic 8: Identifiability analysis

**What the paper does.** Local SVD of the normalised Jacobian at the Hill tensor, thresholds 10⁻⁶ and 2×10⁻², 19 angles, thickness and density treated as known (Sec. 4.4, App. B); ranks in Table 2.

**What standard practice requires.** A threshold related to measurement noise and parameter ranges, and confirmation by inversion [C-012] (unverified judgement).

**Assessment.** Sound as a sensitivity calculation; gap on the meaning of "practical" (E-01). The restriction to the lowest ZGV mode and to the Hill tensor as base point is stated.

**Claims affected.** E-01, E-02, E-03, F-03.

**What would close it.** Inversion of one measured curve with confidence intervals.

## Topic 9: Availability of data and code

**What the paper does.** A Zenodo archive (doi:10.5281/zenodo.22894167) is stated to hold the data needed to reproduce the results and an example FE implementation (pp. 7, 11). It could not be opened in this run, so its content is not assessed.

**Assessment.** Sound in intent; unverified.

**Claims affected.** None directly (all judged from the paper).

**What would close it.** Opening the archive; it may contain the window-independence data (A-04), the c_L data and the Δc_T derivation (D-03).

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | complies (archive stated; not opened) | Topic 9 |
| P-2 | Code and analysis detail | departs (FE example in archive; ZGV extraction and Δc_T inversion undescribed) | Topic 1, 7, 9 |
| P-3 | Uncertainty stated | departs (f, h, c_T, L, Λ lack uncertainties; Fig. 9 error bars given) | Topic 2, 5; A-06, B-03 |
| P-4 | Uncertainty carried through | departs | Topic 5, 7; D-03, D-04 |
| P-5 | Calibration described | departs (micrometer, density, interferometer calibration unstated) | Topic 2 |
| P-6 | Control comparison | complies (Si control; RX anneal control) | A-03, A-09 |
| P-7 | Protection against expectation | departs (ODF chosen by agreement with outcome; time window chosen by the authors) | Topic 3; B-02 |
| P-8 | Alternatives tested by measurement | departs (stress, pinning not tested) | D-02, D-07 |
| P-9 | Processing steps described | departs (peak extraction, ODF reconstruction, isotropic inversion) | Topic 1, 3, 7 |
| P-10 | Unprocessed data available | not enough detail to tell (archive not opened; Fig. 4 shows spectra) | Topic 9 |
| P-11 | Robustness to processing choices | departs (window independence not shown; mesh checked) | A-04, B-05 |
| P-12 | Evidence for tier-3 claims | not applicable (none set); applied to the dislocation claim | D-02 |
| P-13 | Independent lines of evidence | complies in part (f_ZGV and c_L shift together; both rest on the same texture model) | C-05, D-01 |
| P-14 | Conclusions no stronger than results | departs (dislocation conclusion, f/c_L normalisation, "rich information") | D-02, D-08, F-01, F-03 |
| P-15 | Values beyond established limits | complies (c_L 5950–6240 m/s, f·h 2.8 MHz mm, L ≈ 40 nm are plausible) | Topic 7 |
| P-16 | Same samples and values everywhere | departs (as-received against recovered FH not stated in Figs. 7, 11 caption; Δc_L 55.6 against ≈ 64 m/s read from Fig. 11) | C-02, Topic 7 |
| P-17 | Numbers recomputable | complies in part (0.7 %/5 %, 0.3 %, Eq. arithmetic yes; Δc_T no) | B-04, C-03, D-03 |
| P-18 | Figures show what text says | departs in part (Fig. 3 FH fibres; Fig. 7 caption) | B-01, C-02 |
| P-19 | Separate measurements, separate data | complies (curves differ in detail in Figs. 5, 9, 10) | Topic 1 |
| P-20 | Sample numbers and unit of replication | departs (n not stated in text; 4 FH, 3 RX in Fig. 5; 2 FH and 1 RX annealed) | A-07, A-09 |
| P-21 | Effect sizes with uncertainties | departs (0.3 %, 0.8 % offsets given without uncertainty) | C-01, D-01 |
| P-22 | Analysis choices disclosed | departs (ODF choice, thresholds, extrapolation choice partly disclosed) | B-02, E-01 |
| P-23 | Scatter matches noise | not enough detail to tell (no noise estimate) | A-05, A-06 |
| P-24 | Line length and window independence | departs (Si shown, steel stated) | A-03, A-04 |
| P-25 | Local thickness uncertainty small against effects | departs (not stated) | Topic 2; A-06 |
| P-26 | Input uncertainty propagated | departs | B-03, C-01 |
| P-27 | Mesh convergence order | complies in part (six levels, linear; no order test) | B-05 |
| P-28 | RVE size varied | departs (one size, 2000 grains) | B-04 |
| P-29 | Dislocation density measured; alternatives tested | departs | D-02, D-06 |
| P-30 | Λ and L independent; ratio matched | departs | D-03, D-04 |
| P-31 | Threshold tied to precision; inversion shown | departs | E-01 |

## Effect on verdicts

No verdict changed.
