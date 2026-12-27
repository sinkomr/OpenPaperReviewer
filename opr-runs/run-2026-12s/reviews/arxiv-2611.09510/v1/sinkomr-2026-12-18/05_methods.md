# Phase 5: Methods deep-dive

## Topic 1: Sample preparation and structural characterisation

**What the paper does.** RF sputtering on (100) SrTiO3 at room temperature, then an oxygen anneal (p. 7). Phase identification by XRD (Fig. 1b) and one TEM image with SAED (Fig. S1b); thickness by AFM (Fig. S1a, B08D only). Four samples are named (B18, B08D, B06C, B59g) with deposition and anneal parameters in Table S2 (p. 18).

**What standard practice requires.** For a comparison between samples, the preparation, thickness and phase purity of each should be stated once, consistently, with an uncertainty on thickness (P-16, P-3). Unverified judgement; no source opened for this topic.

**Assessment.** Sound in part, gap in part. Sound: the XRD peaks (008), (0010), (119), (319) at the angles read (±0.5°) give c ≈ 30.8 Å and the (119) spacing expected for the 2212 cell; the AFM step for B08D (≈ 35 nm) agrees with Table S3. Gap: the Methods paragraph describes one recipe (850 °C, 1 h, 100 W, ≈ 10⁻⁸ mbar) that Table S2 contradicts for three of four samples (A-02); B18's thickness is 35 nm in Fig. 1 and 40 nm in Table S3 (A-03); B59g is 120 nm against a stated 35–100 nm; the XRD sample is not named; no screen for minority phases is shown; the transitions are 35–60 K wide in samples of Tc 66–82 K.

**Claims affected.** A-01, A-02, A-03, A-04; B-03, C-05 (through inhomogeneity).

**What would close it.** A single table of growth parameters, thickness and XRD per sample, with the AFM profile for each, and a measure of transition width and spatial homogeneity.

## Topic 2: Transport set-up, geometry and calibration

**What the paper does.** Four-point Hall bars cut by mechanical scribing; Keithley 6221 and 2182 in delta mode; a cryogen-free system with a superconducting magnet (p. 7). Out-of-plane field up to ±2 T.

**What standard practice requires.** Bar length, width and contact spacing (to convert R to sheet resistance and ΔG to sheet conductance, which the AL, MT and HLN prefactors refer to); the measuring current and a check of linearity; the thermometer, its calibration and thermal anchoring; field calibration. Unverified judgement.

**Assessment.** Gap. None of these is given. The HLN fits reproduce the plotted ΔG with the prefactor e²/πh applied directly to the bar conductance in siemens (I recomputed Eq. 9 for the printed parameters: 6.8, 2.8, 0.86 µS in magnitude at 0.8 T against −6.7, −2.65, −0.78 µS read from Fig. 2e–g), so the analysis implicitly takes bar conductance as sheet conductance and a single conducting sheet for a 35–100 nm film. The R(T) and R(B) data of B06C differ in temperature by about 5 K at 80–85 K (E-05).

**Claims affected.** C-01, C-05, D-01, D-03, D-06, E-05.

**What would close it.** Geometry, current, thermometry and a sheet-conductance conversion.

## Topic 3: R(T) analysis: normal-state background and the SF fit

**What the paper does.** A linear fit above 110 K defines G_normal (Eq. 2, Fig. S3a); the excess over it is fitted by AL, MT and DOS terms (Eqs. 3–6) over 78–88 K (B18) and 72–80 K (B08D), with six free quantities and bounds on τ and τφ (p. 3, Fig. S3b).

**What standard practice requires.** A fluctuation-conductivity analysis needs a narrow, homogeneous transition, a background known independently of the fit, theoretical ε dependences, and parameters that are determined by the data. [C-005] shows a case in which SF and WL weights are fitted with reported coefficients. [C-003] shows that a smeared transition and non-linearity can arise from inhomogeneity with no fluctuation formula.

**Assessment.** Gap. In Eq. 4 τφ and in Eq. 5 τ enter only as constants multiplying free amplitudes, so the fit does not determine them (B-01); the amplitudes are not printed (B-02); the background is a straight-line extrapolation over 110–300 K with a residual R0 of 194 Ω (0.46 of R(300 K) for B08D); and the transition is 35–60 K wide. The fitted τφ (2.06 × 10⁻⁹ s) lies above its own stated bound.

**Claims affected.** B-01, B-02, B-03, C-05.

**What would close it.** An excess-conductance plot against ε on log axes, fit uncertainties and covariances, and a background-sensitivity test.

## Topic 4: BKT analysis (Halperin–Nelson fit, V ∝ I^α)

**What the paper does.** HN fit of R(T) over 68–78 K (B18) and 55–65 K (B08D, B06C: 78–84 K); I–V power-law fits for B18; T_BKT from the α = 3 crossing (pp. 3–4, Fig. 1).

**What standard practice requires.** The exponent taken at low current with heating checked; consistency among independent probes; a check that the Pearl length is of the order of the sample size; and a test of inhomogeneity [C-002, C-003].

**Assessment.** Mixed. Sound: the I–V and R(T) data for B18 give transition temperatures that agree within about 1 K (B-06) and a smooth α(T) through 3. Gaps: the fit lines in Fig. 1e cover the high-current end (V up to 0.1 V); no heating or sweep-rate check; the B18 T_BKT takes the values 66.15, 66.85, 67 K and an arrow at 71.7 K; the B08D window (55–65 K) is far from its T_BKT (39.9 K or 33 K); the Pearl length (a few µm for λ ≈ 0.2–0.3 µm, a recalled value) against a bar of at most 5 mm (substrate size; bar dimensions not given) and the stiffness estimate (G-01) are not discussed.

**Claims affected.** B-04, B-05, B-06, B-08, B-09, G-01, G-02.

**What would close it.** Low-current V(I) with a heating check, a kinetic-inductance or penetration-depth measurement of J_s(T), and the Pearl-length comparison.

## Topic 5: Magnetoconductance fits (SF and HLN)

**What the paper does.** AL+MT magnetoconductance (Eqs. 10–17) fitted at 68–78 K (B08D) and 80–100 K (B18) with Tc, C, τφ, D free, D bounded to 10⁻⁶–10⁻⁴ m²/s; HLN (Eq. 9) fitted over ±0.8 T at 80, 82, 90 K (B08D) and 110 K (B18); a −aB² comparison (pp. 4–6).

**What standard practice requires.** Fit parameters printed with uncertainties; physically behaving parameters (|α| near 1/2 per channel for WAL [C-004], ℓφ falling as T rises); a joint fit when two mechanisms are claimed to coexist; Gaussian formulae used in their regime of validity.

**Assessment.** Gap. Fits are shown for 3 + 3 isotherms; the HLN ℓφ rises with T (21.9 → 34.8 nm over 80–90 K) and α′ varies by a factor of 5.7 in 8 K; the sign of Eq. 9 gives positive MC for positive α′; the D bound is 30 times looser than its stated justification (C-02); the printed ℓφ(68 K) exceeds what the stated bounds allow (C-04); at 68 K G = 5.9 G_N so the correction is not small; no joint SF+WAL fit is shown although Eq. 8 defines one. One B18 panel (Fig. S2f) has ΔG of −48 mS against a sample conductance of about 4.5 mS.

**Claims affected.** C-01–C-06, D-01–D-10, G-03, G-04.

**What would close it.** Parameter tables with uncertainties for every isotherm; a joint fit; in-plane-field and thickness-dependence checks.

## Topic 6: Controls, alternatives and replication

**What the paper does.** One semiconducting control film (B59g) measured at 2 K; three superconducting samples (B18, B08D, B06C); a −aB² comparison.

**What standard practice requires.** A control in which the effect should be absent and the other conditions are matched, in the relevant temperature range; at least one alternative mechanism tested by measurement (P-6, P-8); replication reported with the same quantities for every sample.

**Assessment.** Gap. The control differs in thickness, anneal, resistance (a factor of ~50) and ground state, and is not measured at 80–110 K (E-01, E-03). Replication is qualitative: windows and parameters differ by 10–25 K (E-04), and B06C has no MC analysis. Inhomogeneity, flux flow, heating and pseudogap MR are not tested.

**Claims affected.** E-01–E-05, D-06, G-03, G-04.

**What would close it.** The control and a Tc-suppressed film over 80–110 K; a table of the same quantities for each sample.

## Topic 7: Hall measurements

**What the paper does.** Hall resistance R_xy(B, T) of B08D, anti-symmetrised in field (p. 7, Fig. 3).

**What standard practice requires.** Report the Hall density from the normal state, analyse σ_xy near Tc with fluctuation and vortex-core terms, and compare with the same measurement on a second sample [C-001].

**Assessment.** Sound for the observation, gap for the interpretation. The zero crossing near 77 K is plainly shown and the anti-symmetrisation does what it states (A-06, F-01). The reading as a change of carrier concentration is not supported (F-02); the sign change is 10 K above Tc and does not coincide with the WAL band (F-04). With the Hall voltage of order 0.16 Ω at 1.7 T and R_xx ≈ 250 Ω, a small longitudinal admixture (mis-aligned contacts) is removed by anti-symmetrisation, as stated, but an odd-in-field artefact is not.

**Claims affected.** F-01–F-05.

**What would close it.** σ_xy against T and B with a fluctuation and vortex model, and a second sample.

## Topic 8: Consistency of reported values

**What the paper does.** Values for the same quantity appear in the text, figures, captions and the SI.

**What standard practice requires.** The same value (or an explained range) everywhere (P-16).

**Assessment.** Gap. Examples: B18 T_BKT 66.85 K (p. 4), 66.15 K (p. 12), 67 K (Table S3), arrow at ≈ 71.7 K (Fig. 1d); B08D Tc 66.5 K (text) against 74 K (Table S3), T_BKT 39.9 K against 33 K; B18 Tc 76.19 K against 79 K; thickness 35 against 40 nm; Fig. 1e colour bars (65.0–68.5, 72–79 K) against the caption (65.5–69, 71–80 K); τ, τφ on p. 3 against p. 4 (2.83 × 10⁻¹⁵ s, 2.06 × 10⁻⁹ s against ≈ 1.8 × 10⁻¹⁵ s, ≈ 2.4 × 10⁻¹⁰ s, sample unstated); Table S1 "≈ 30 nm"; "Fig. 2(e)" cited for values in Figs. 2f, g. The temperature labels T/Tc in Fig. 2 imply a Tc of 66.5–66.95 K (not a single value).

**Claims affected.** A-03, B-06, B-08, D-02, E-04.

**What would close it.** One table of per-sample values with their sources.

## Topic 9: Data processing, statistics and availability

**What the paper does.** Fits shown over restricted field windows (±0.8 T); selected isotherms shown; one residual plot; no uncertainties anywhere; no data or code statement (p. 7); the supplementary file named is "SuppMat.docx".

**What standard practice requires.** Uncertainties, all fits or a rule for which are shown, available data and analysis code (P-1, P-2, P-3, P-10, P-21, P-22).

**Assessment.** Gap. No uncertainty is attached to any fitted or derived quantity; the unprocessed MC and I–V data are not available; the fit windows are not tested for sensitivity; the number of independent samples is three superconducting plus one control, and one sample carries each analysis.

**Claims affected.** All fit-based claims.

**What would close it.** A data repository, fit tables with uncertainties and an analysis script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 9 |
| P-2 | Code or enough analysis detail | departs | B-02; Topics 3, 9 |
| P-3 | Uncertainties stated | departs | B-01; C-01; Topic 9 |
| P-4 | Uncertainties carried through | departs | C-04; Topic 5 |
| P-5 | Calibration described | departs | Topic 2 |
| P-6 | Control where effect should be absent | departs | E-01, E-03; Topic 6 |
| P-7 | Protection against expectation | not enough detail to tell | C-01; Topic 9 |
| P-8 | Alternatives tested by measurement | departs | C-05, D-06; Topic 6 |
| P-9 | Processing steps described | departs | A-05; Topic 3 |
| P-10 | Unprocessed data available | departs | Topic 9 |
| P-11 | Robustness to processing choices | departs | B-04, B-08; Topics 3, 4 |
| P-12 | Tier-3 evidence strong enough | departs | C-05, G-03, G-04 |
| P-13 | Independent lines of evidence | complies in part | B-09, G-03 |
| P-14 | Conclusions matched to results | departs | G-03, G-04, F-03 |
| P-15 | Values beyond limits | departs | C-02, C-04, D-03 (Fig. S2f) |
| P-16 | Same samples and values everywhere | departs | A-02, A-03; Topic 8 |
| P-17 | Numbers recomputable | departs | C-02, C-04 |
| P-18 | Figures show what text says | departs | D-02, D-05, F-04, E-06 |
| P-19 | Separate measurements, separate data | complies | Figs. 2b–g and S2 show different data per panel; no duplication found |
| P-20 | Sample size and unit of replication | departs | E-04; Topic 9 |
| P-21 | Effect sizes with uncertainties | departs | D-03; Topic 9 |
| P-22 | Analysis choices disclosed | departs | C-01, B-08 |
| P-23 | Scatter fits the measurement | not enough detail to tell | D-01, E-06 (S2a scatter ±1 µS; S6b residual 2 %) |
| P-24 | HLN prefactor sign and size | departs | D-02, D-03; [C-004] |
| P-25 | ℓφ falls with T; fit range vs B_φ | departs | D-03 |
| P-26 | ℓφ larger than thickness for 2D | departs | D-09, G-01 |
| P-27 | SF fit constrained and in its Gaussian regime | departs | B-03, C-05; [C-005] |
| P-28 | Inhomogeneity tested | departs | B-03, B-05, G-01; [C-003] |
| P-29 | I–V at low current, heating, second method | departs | B-05, B-06; [C-002] |
| P-30 | Hall reversal read as fluctuation or vortex term | departs | F-02; [C-001] |

## Effect on verdicts

No verdict changed.
