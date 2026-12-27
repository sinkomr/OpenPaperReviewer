# Phase 5: Methods deep-dive

## Topic 1: μSR measurement and asymmetry bookkeeping

**What the paper does.** ZF, LF (0–20 Oe) and weak-TF μSR at J-PARC S1 and TRIUMF M20 on 1.5–2.0 mm slabs, 50–320 K (Sec. II); background Ab = 0.013(2) and total asymmetry 0.24 (Sec. V, p. 4); TF cross-check of the diamagnetic fraction (Eq. 13, Fig. 2); global fits of multiple LF spectra per temperature (Sec. V).

**What standard practice requires.** Background from muons stopping outside the sample measured and subtracted (P-25); LF dependence used to separate static from dynamic fields (P-24); calibration of total asymmetry (P-23). [C-001] describes the same group's procedure for the background and the calibration of instrumental asymmetry with a blank silver holder.

**Assessment.** Sound in its basics: LF series at each temperature constrain νeff, the TF cross-check is shown, Ab is quoted, and the 34 % diamagnetic yield recomputes (A-04). Gaps: which data came from which facility is not stated; only one raw spectrum set (PBL-P, 160 K) is shown; the plastic cells for liquid samples add a stopping material whose contribution is not discussed; the stated 50–320 K range is not matched by Fig. 3, which starts at about 90–100 K (Q-1).

**Claims affected.** A-04, A-11, C-01, D-01.

**What would close it.** Low-temperature (≤ 70 K) ZF/LF spectra for every sample; a statement of facility per data set; the cell contribution.

## Topic 2: Samples and their characterization

**What the paper does.** Four PBL samples from three suppliers (Sec. II, Table I), with Mn, Mw, microstructure and DSC Tg; one high-cis reference from [6].

**What standard practice requires.** Method for Mn and dispersity (P-31); preparation, purification, end groups, additives and storage (P-43, P-44); spread related to sample properties (P-42); more than one sample per condition (P-41).

**Assessment.** Gap. The comparison is between four single samples that differ not only in Mn but in supplier, dispersity (1.03–1.39), microstructure (vinyl 8–15 %, cis 34–49 %) and probably end groups. The Mn trend in Λ is carried by the single commercial 3.3M sample (C-01). Neither end groups nor additives nor degassing of the liquid oligomers is stated. The beam-time proposals (2014MS03, M1504) suggest the data are about a decade old; storage between characterization and measurement is not described. DSC criteria and traces are missing (P-27).

**Claims affected.** A-01, A-03, C-01, C-03, D-01, D-02.

**What would close it.** A matched series from one synthesis route (same initiator, end groups and microstructure), two samples per Mn, with SEC and NMR microstructure measured on the samples as measured.

## Topic 3: The empirical EA mapping (Eqs. 4–11)

**What the paper does.** Fits Λeff(T) and νeff(T) with multi-mode sums of the single-mode formulae of [9] (Eqs. 5–8), Arrhenius rates (Eqs. 7, 9), a Gaussian distribution of the E-process energy (Eqs. 10–11), ν0 fixed at 10^12 s^-1, and a presumed E/JG split at 0.118 eV.

**What standard practice requires.** A model whose form is justified and whose free parameters the data can resolve (P-34); validation on simulated data of the same kind [C-002 does this for its own case]; reported correlations (P-35); stated fixed parameters with sensitivity tests (P-39); model comparison for the number of modes (P-38).

**Assessment.** Gap, and the one that matters most for groups B and E. (i) [9] validated the mapping for a Gaussian KT with one mode; the paper's Lorentzian, multi-mode, distributed-barrier case is not validated (B-02, B-03). (ii) The two analyses of the same data disagree: E_JG from Λeff (0.17–0.20 eV) differs from Em from νeff (0.22–0.32 eV), and the implied rates at 200 K differ by two to six orders of magnitude (B-06). (iii) Eq. (10) as printed gives an apparent energy below E0 and, for 0.5k, a negative one below 131 K, so the stated correspondence with E_E ≈ 0.12 eV and the m = 0 contribution to νeff at 100–150 K cannot be reproduced (B-07, E-01). (iv) Up to about 10 free parameters per sample against 7–10 temperature points in νeff, with no uncertainties for several (Table III), and Λp uncertainties larger than the values for 0.5k (E-06). (v) Fixing ν0 makes Em a restatement of peak temperature (E-09).

**Claims affected.** B-02, B-03, B-06, B-07, E-01, E-02, E-04, E-06, E-09.

**What would close it.** A simulation benchmark for the case used; a joint fit of Λeff and νeff with shared parameters; the explicit νeff function including the distribution; uncertainties and correlations; Em vs fixed ν0.

## Topic 4: Static linewidth as a structural probe

**What the paper does.** Takes Λ = Λeff(T → 0) as a nuclear dipolar width (Eq. 14), separates intra- and inter-chain parts with a computed Λintra ≈ 0.196 MHz (Sec. III), and converts the change in Λ into an inter-chain distance change (Sec. V, p. 6).

**What standard practice requires.** Muon site and dipolar sum stated and computed (P-26, P-46); an independent structural measurement (P-11); a check of implied values against established limits (P-13).

**Assessment.** Gap. The calculation of Λintra is not described (A-09); Eq. (14) is a second-moment r^-6 sum while the text and the 0.83 factor use r^-3 scaling and total Λ (C-04); and the implied ≈1.8-fold local proton density change is not compared with bulk density, while the paper's own free-volume discussion predicts the opposite sign (C-03). A reviewer's order-of-magnitude estimate (A-10) suggests inter-chain protons at ≥ 0.3 nm cannot supply 4–16 times the intra-chain second moment at ordinary proton density. Electronic contributions (dissolved O2, residual paramagnetic species) are not excluded (P-24).

**Claims affected.** A-09, A-10, C-03, C-04, C-05.

**What would close it.** A computed Λ for a realistic amorphous PB configuration with Mu+ bonded, and a density or S(Q) measurement on the same samples.

## Topic 5: Definition of T* and its robustness

**What the paper does.** T* is where the Eq. (8) fit falls 10 % below the plateau, with an error from the temperature range of that change (Sec. V, p. 5).

**What standard practice requires.** A definition whose result survives processing choices (P-16), with propagated uncertainty (P-22).

**Assessment.** Sound for the main conclusion. The ordering of T* is visible in the raw Λeff points of Fig. 3(b), independent of the fit, and the 50 K shift between 3.3M and 0.45k exceeds any plausible fitting effect. The Ad dip coincides with the T* region (B-08), so precise values could shift by a few kelvin; that does not change D-01 or D-02.

**Claims affected.** D-01, D-02, D-04.

**What would close it.** A model-free T* (half-plateau crossing) as a check, and fits with Ad fixed.

## Topic 6: Calorimetry and the Tg comparison

**What the paper does.** DSC Tg values (Table I), fitted with Fox-Flory (Eq. 15) and used with Simha-Boyer (Eq. 16) to estimate θ.

**What standard practice requires.** Tg criterion, rate, thermal history (P-27); uncertainties propagated into K and θ (P-22).

**Assessment.** Partly sound. The Fox-Flory fit recomputes (D-03) and the θ arithmetic is correct (D-06). Missing: the DSC procedure and Tg uncertainties, and a source for the polystyrene θ comparison. Microstructure differences between samples would shift Tg, but in a direction that strengthens rather than weakens the Mn trend (D-02).

**Claims affected.** A-03, D-02, D-03, D-06.

**What would close it.** DSC traces with criterion and rate; a cited polystyrene value.

## Topic 7: DFT support

**What the paper does.** PM3 (also called PM7 [23] in the next paragraph) geometries and B3LYP/cc-pVDZ hyperfine tensors for Mu radicals on three-unit cis and trans oligomers (Table II, Fig. 1).

**What standard practice requires.** Functional and basis justified (P-45); structural model matching the sample (P-46); a prediction that could disagree (P-47).

**Assessment.** Sound for its limited role (radical hyperfine parameters, benchmarked against Mu in benzene). But the DFT predicts a 13 % cis/trans difference in A that the measured values do not show (A-08), and no DFT result is given for the Mu+ geometry or dipolar fields, which is what the headline linewidth argument needs. The PM3/PM7 naming is inconsistent.

**Claims affected.** A-06, A-08, A-09.

**What would close it.** Mu+ geometries per isomer and the resulting dipolar widths.

## Topic 8: Statistics, uncertainties and availability

**What the paper does.** One sample per Mn; error bars in Figs. 3–4; uncertainties for some Table III entries; no data or code statement.

**What standard practice requires.** Stated sample numbers (P-17); effects judged against uncertainties (P-18); uncertainties for all reported quantities and their origin (P-21, P-40); data and code (P-1, P-2).

**Assessment.** Gap. Φα, Eα (Λeff), E0, Ed and Λp0 have no uncertainties; the origin of the given ones is not stated; β = 0.07(1) from four scattered points looks narrow (C-07). No residuals or χ² are shown (P-37). No data or code availability statement.

**Claims affected.** C-01, C-07, E-02, E-04, E-06.

**What would close it.** Full uncertainty tables, residual plots, and the time spectra and fitting scripts in a repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Code or reimplementable analysis | departs | Topics 3, 8; B-07 |
| P-3 | Same value everywhere | departs | E-05; A-11; Topic 7; C-07 |
| P-4 | Derived numbers recompute | complies | A-04, C-04, D-03, D-04, D-06 (arithmetic reproduces; model issues separate) |
| P-5 | Figures show what text says | departs | C-01 (Fig. 4a non-monotonic); Fig. 3 caption cites Eqs. (5)–(6), text uses Eq. (8) |
| P-6 | Distinct data in separate panels | complies | Figs. 3, 5 show different samples with different data |
| P-7 | Comparison where effect absent | departs | C-01, C-03 (no matched-microstructure control) |
| P-8 | Bias safeguards | not enough detail to tell | Topic 3 (assignments "presumed") |
| P-9 | Alternatives tested | departs | C-03, D-05, B-05 |
| P-10 | Tier-3 evidence strength | departs | C-03 |
| P-11 | Independent measurement | departs | C-03; Topic 4 |
| P-12 | Abstract matches body | departs | E-04, F-01 |
| P-13 | Values beyond limits | departs | C-03 (≈1.8-fold local density not addressed) |
| P-14 | Processing described | departs | B-07, B-08; Topic 3 |
| P-15 | Unprocessed data shown | departs | B-01 (one spectrum set) |
| P-16 | Robust to processing | not enough detail to tell | Topic 5; E-09 |
| P-17 | Number of samples | complies | one sample per Mn, stated by Table I; Topic 2 |
| P-18 | Effects with uncertainties | departs | C-01, E-04 |
| P-19 | Choices disclosed | complies | fixed ν0 and E/JG presumption stated (B-04, B-05) |
| P-20 | Scatter vs errors | departs | C-01, C-07 |
| P-21 | Uncertainties reported | departs | Topic 8; E-02 |
| P-22 | Uncertainty propagated | departs | C-04, D-06 |
| P-23 | Calibration described | not enough detail to tell | Topic 1 |
| P-24 | Nuclear vs electronic separation | not enough detail to tell | A-10; Topic 4 |
| P-25 | Background subtraction | complies | Ab = 0.013(2); Topic 1 |
| P-26 | Muon site | departs | A-09, A-10 |
| P-27 | Tg criterion and rate | departs | A-03; Topic 6 |
| P-28 | Equilibrated state | not enough detail to tell | Topic 1 (cooling protocol not stated) |
| P-29 | Amorphous throughout | not enough detail to tell | A-02 |
| P-30 | Relaxation time definition and range | departs | E-01, E-04; Topic 3 |
| P-31 | Mn method | departs | A-01; Topic 2 |
| P-32 | Polymer measured = characterised | not enough detail to tell | Topic 2 |
| P-33 | Exponent fitting range | departs | C-07 |
| P-34 | Model form and parameter count | departs | B-02, B-03; Topic 3 |
| P-35 | Parameter correlations | departs | B-06, E-02 |
| P-36 | Objective function matches noise | not enough detail to tell | Topic 3 (χ² stated, weights not) |
| P-37 | Residuals shown | departs | B-01; Topic 8 |
| P-38 | Model comparison criterion | departs | B-01, E-04 |
| P-39 | Fixed parameters and sensitivity | departs | B-04, E-09 |
| P-40 | Fit uncertainty method | departs | C-07; Topic 8 |
| P-41 | Samples made and measured | complies | one per Mn, all shown |
| P-42 | Spread related to sample properties | departs | C-01; Topic 2 |
| P-43 | Preparation details | departs | Topic 2 |
| P-44 | Storage and timing | departs | Topic 2 |
| P-45 | Functional justified | complies | Topic 7 (benchmarked against Mu in benzene) |
| P-46 | Structural model matches sample | departs | A-09; Topic 7 |
| P-47 | Calculation could disagree | departs | A-08 (disagreement not discussed) |

## Effect on verdicts

No verdict changed.
