# Verification log

Done in a fresh context: no (single agent: no sub-agent tool was available, so the same agent that wrote Phases 0 to 6 ran this phase; the checks below were done by scripts and by re-reading the source texts, which reduces but does not remove the risk of seeing what I expect)
Web access: yes

Interruption: the run was interrupted by a usage limit while the review was being finished (after the Phase 6 draft and during Phase 7). On the coordinator's message that the limit had reset, I resumed in the same sandbox: I re-read the existing output and work folders to see what was done, kept the same brief and isolation rules, and continued from there. The interruption did not change any verdict; the files `06_synthesis.md`, `07_verification.md`, `claims.json` and `citations.json` were regenerated or re-checked after the resumption (the consistency check in section 4 and the validator were run after it).

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-025 | [45] Popovic, Kliche, Liu, Aliev, Vibrational properties of MeNiSn (Me = Ti, Zr, Hf), Solid State Commun. 74, 829 (1990) | metadata | could not open (record confirmed through Crossref, no abstract and no full text) | none | status unverified; the paper cites it with [46] and [47] for the infrared-active phonon statement (D-03), whose verdict rests on [46] (C-001), [47] (C-012) and Fig. 4(b), not on [45]; no verdict, severity or basis uses C-025 |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014, C-015, C-016, C-017, C-018, C-019, C-020, C-021, C-022, C-023, C-024, C-026, C-027, C-028, C-029 (28 sources).

Notes on the 28 valid sources. Nineteen were read in full text (C-001 to C-014, C-020 to C-024). Nine were read at abstract level only and say so in `citations.json` and in their deep-dive files: C-015 ([16]), C-016 ([53]), C-017 ([54]), C-018 ([21]), C-019 ([33]) and the four benchmark records C-026 to C-029. For those nine the review attaches only what the abstract says; where the paper's use of the source could not be judged from the abstract the deep-dive gives the verdict "could not access" ([16], [53], [54]) and the claims that depend on them carry Low or Medium confidence (E-02, E-10, D-12). `verify_citations.py` was run on `citations.json` and reports "29 matches". Four identifiers (C-002, C-020, C-023, C-026) were first given as arXiv ids and flagged for a year mismatch (preprint year against journal year); they were changed to the journal DOIs and now match. The published title of [52] differs from the arXiv preprint that was read; the statements used were found in the preprint text and this is noted in the deep-dive. Every supporting quotation in `citations.json` (28 quotations, at most 40 words each) was found in the saved abstract record or PDF text of its source after whitespace and hyphenation normalisation.

## 2. Numbers

Calculations are listed under the table and are numbered; scripts are in the work folder (`numbers.py`, `threeband.py`, `twoband_mr.py`). Figure values (resistivity, MR percentages, conductivity points, Hall-fit values at 4 and 8 K) were read from plots and are approximate. Constants: e = 1.602176634e-19 C, epsilon_0 = 8.8541878128e-12 F/m, 1 meV = 8.0655 cm^-1.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-11; synthesis 3.2 | zero-field conductivity of the printed three-band set 1.54e3 S/cm (0.65 mOhm cm) | 1536.0 S/cm (143.9 + 719.8 + 672.3); 0.651 mOhm cm | 1 | yes |
| B-11; synthesis 3.2 | measured sigma(2 K) about 2.3e2 S/cm; ratio about 6.6 | 232.6 S/cm; ratio 6.60 | 1, 13 | yes |
| B-11; B-06; synthesis 3.2 | three-band MR(9 T) about +520%, rho_xy(9 T) 2.1 mOhm cm | +519.1% (+199.1% at 4 T); 2.08 mOhm cm; measured rho_xy about 4.2 (factor 2.0) | 2 | yes |
| B-11; B-12 | two-band 4 K and 8 K: sigma(0) about 295 and 376 S/cm; MR(9 T) +44% and +88% | 295 and 376 S/cm; +44% and +88%; rho_xy(9 T) 4.58 and 3.87 mOhm cm | 2 | yes |
| synthesis 3.2 | 4 K and 8 K model conductivity "about 2 to 3 times" the measured | 295/150 = 1.97; 376/130 = 2.89 | 2, 13 | yes |
| B-06; B-11 | mu*B up to about 4 at 9 T (0.6 to 4) | 0.62, 3.49, 4.11 (0.28, 1.55, 1.83 at 4 T) | 3 | yes |
| A-04 | 10 mu_B saturation moment of Dy3+; 6 mu_B at 7 T is 6 of 10 | g*J = 4/3 x 15/2 = 10; 6/10 = 60%; g*sqrt(J(J+1)) = 10.646 mu_B against the paper's 10.48 (1.6% lower) | 4 | yes (the 10.48 label as "free-ion" is the point of the finding) |
| D-04; synthesis 2 | Eq. (3) gives 135 against 133 S/cm at 5 K and 159 against 162 S/cm at 295 K | 135.2 and 158.5 S/cm (+1.7% and -2.2%) | 5 | yes |
| B-11; synthesis 3.2 | Eq. (3) at 5 K (133 S/cm) is close to the transport value of about 150 S/cm | 133/150 = 0.89 (11% lower) | 5, 13 | yes |
| D-01; synthesis 2 | screened plasma frequency 233 to 278 cm^-1 from 28.9 to 34.5 meV | 233.1 and 278.3 cm^-1 | 6 | yes |
| D-06 | implied epsilon_infinity about 27 | (180/34.5)^2 = 27.2 (5 K); (150.5/28.9)^2 = 27.1 (295 K) | 6 | yes |
| D-06 | unscreened omega_p "1210 to 1450 cm^-1" | 1213.9 and 1451.8 cm^-1 | 6 | yes |
| D-08; synthesis 3.2 | 2E_F about 350 cm^-1 (v = 1e5 m/s) and 3500 cm^-1 (v = 1e6 m/s) for n = 1.2e18 cm^-3 | 349 and 3491 cm^-1 (E_F 21.6 and 216.4 meV) | 7 | yes |
| D-04; methods Topic 7 | m* about 0.1 m_e for the Hall density of 2.5e18 cm^-3; n/m* about 2.3e19 cm^-3 per m_e | 2.35e19 cm^-3 per m_e; m* = 0.105 m_e for 2.46e18 cm^-3 | 8 | yes |
| D-06; synthesis 3.2, 6 | DyPtSb unscreened plasma frequency 4 to 5 times that of GdPtBi (about 300 cm^-1 [C-001]); screened about 6.5 to 9 times | 4.84 (5 K) and 4.05 (295 K); screened 233 to 278 cm^-1 against 30.0 to 35.9 cm^-1 gives 6.5 to 9.3 | 9 | yes |
| D-04; synthesis 3.2 | optical and transport sigma_dc differ by about 8 to 28%; variation 1.27 (optical) against 1.85 (transport) between 35 and 295 K | 7.6% (35 K), 26.4% (300 K), 27.8% (250 K); 0.162/0.128 = 1.27; 0.22/0.119 = 1.85 | 10 | yes |
| D-04 | optical mobility about 340 cm^2/Vs against about 590 cm^2/Vs from the measured conductivity and Hall density | 342 cm^2/Vs (m* = 0.105 m_e, gamma = 260 cm^-1); 590 cm^2/Vs (232.6 S/cm, 2.46e18 cm^-3) | 11 | yes |
| A-01 | EDS composition within about 2 at.% of 1:1:1 | Dy 31.3 (-2.03), Pt 35.0 (+1.67), Sb 33.7 (+0.37) at.% from 33.33 | 12 | yes |
| synthesis header and 1 | 59 claims: 21 Supported, 24 Partially Supported, 12 Unsupported, 2 Contradicted, 0 Cannot Evaluate; 11 headline | 21 + 24 + 12 + 2 + 0 = 59; headline count 11 in `claims.json` | 14 | yes |
| synthesis 6 | 25 references: 19 full text, 5 abstract, 1 record; 29 sources: 28 confirmed, 1 unverified | 19 + 5 + 1 = 25; 25 + 4 benchmarks = 29; 28 + 1 = 29 | 14 | yes |
| synthesis 7 | 45 checklist items: 38 depart, 4 not enough detail, 2 comply, 1 not applicable | 38 + 4 + 2 + 1 = 45 (counted from the close-out table in `05_methods.md`) | 14 | yes |

Calculations.

1. Zero-field conductivity from the printed 2 K three-band set (SM p. 4): sigma(0) = e x sum(n_i mu_i), with n_h1 = 1.3e24 m^-3, n_h2 = 1.16e24 m^-3, n_e = 9.18e23 m^-3 and mu = 0.0691, 0.3873, 0.4571 m^2/Vs: 1.3e24 x 0.0691 x e = 14.39 kS/m = 143.9 S/cm; 1.16e24 x 0.3873 x e = 719.8 S/cm; 9.18e23 x 0.4571 x e = 672.3 S/cm; sum 1536.0 S/cm, so rho = 0.651 mOhm cm.
2. Semiclassical multiband conductivity tensor, sigma_xx = e sum n_i mu_i / (1 + (mu_i B)^2) and sigma_xy = e sum +/-n_i mu_i^2 B / (1 + (mu_i B)^2), inverted to rho_xx and rho_xy. Three-band set at 2 K: rho_xx(9 T) = 4.03 mOhm cm against 0.651 at zero field, MR = +519.1%; MR(4 T) = +199.1%; rho_xy(9 T) = 2.08 mOhm cm; sigma_xy(9 T) = 101.0 S/cm (this matches Fig. S3(a), which is why only sigma_xy looks right). Two-band 4 K (n_h = 1.2e18, n_e = 7.3e16 cm^-3, mu_h = 1200, mu_e = 5500 cm^2/Vs, read from Fig. S3(f)): sigma(0) = 295 S/cm, MR(9 T) = +44%, rho_xy(9 T) = 4.58. At 8 K: 376 S/cm, +88%, 3.87. Measured: TMR(2 K) about -3% at 9 T (about -10% near 4 to 5 T), plateau about -28% at 4 K; so the sign of the predicted MR is wrong at every temperature compared.
3. mu_B = mu x B with mu in m^2/Vs: 0.0691 x 9 = 0.62; 0.3873 x 9 = 3.49; 0.4571 x 9 = 4.11; at 4 T 0.28, 1.55, 1.83.
4. mu_eff = g_J sqrt(J(J+1)) with g_J = 4/3 and J = 15/2: 4/3 x sqrt(7.5 x 8.5) = 10.646 mu_B; saturation moment g_J J = 10 mu_B.
5. sigma_dc = epsilon_0 omega_p^2 / gamma. At 5 K omega_p = 180 meV = 2.735e14 rad/s, gamma = 260 cm^-1 = 4.897e13 rad/s: 135.2 S/cm. At 295 K omega_p = 150.5 meV, gamma = 155 cm^-1: 158.5 S/cm. The gamma values were read from the plotted scattering rate and are approximate; the agreement with the plotted points (133 and 162 S/cm) is within 2%.
6. 1 meV = 8.0655 cm^-1: 34.5 meV = 278.26 cm^-1; 28.9 meV = 233.09 cm^-1; 180 meV = 1451.8 cm^-1; 150.5 meV = 1213.9 cm^-1. epsilon_infinity = (omega_p / omega_p,screened)^2.
7. E_F = hbar v (3 pi^2 n)^(1/3) for n = 1.2e24 m^-3, k_F = 3.29e8 m^-1: v = 1e5 m/s gives E_F = 21.6 meV = 175 cm^-1, 2E_F = 349 cm^-1; v = 1e6 m/s gives E_F = 216.4 meV = 1745 cm^-1, 2E_F = 3491 cm^-1.
8. n/m* = epsilon_0 omega_p^2 / e^2 for omega_p = 180 meV: 2.35e19 cm^-3 per m_e; for n = n_h1 + n_h2 = 2.46e18 cm^-3, m* = 0.105 m_e.
9. GdPtBi [46]: unscreened about 300 cm^-1 at 10 K and epsilon_infinity 70 to 100, so screened 300/sqrt(70) = 35.9 and 300/sqrt(100) = 30.0 cm^-1. DyPtSb: 1451.8/300 = 4.84 and 1213.9/300 = 4.05 (unscreened); 233.1/35.9 = 6.5 to 278.3/30.0 = 9.3 (screened).
10. Optical and transport sigma_dc from Fig. 5(a), in units of 1e3 S/cm: 35 K: optical 0.128, transport 0.119, difference 7.6% of transport; 250 K: 0.156 and 0.216, difference 27.8%; 300 K: 0.162 and 0.22, difference 26.4%. Variation from 35 K to 295 K: transport 0.22/0.119 = 1.85, optical 0.162/0.128 = 1.27.
11. Optical mobility mu = e / (m* gamma) with m* = 0.105 m_e and gamma = 260 cm^-1 = 4.897e13 rad/s: 342 cm^2/Vs. From the measured conductivity: mu = sigma / (n e) = 232.6 S/cm / (2.46e18 cm^-3 x e) = 590 cm^2/Vs.
12. Atomic percent deviations from 100/3 = 33.33: 31.3 - 33.33 = -2.03; 35.0 - 33.33 = +1.67; 33.7 - 33.33 = +0.37.
13. rho to sigma: 1/4.3 mOhm cm = 232.6 S/cm; 1/6.7 mOhm cm = 149.3 S/cm; 1536/232.6 = 6.60.
14. Counts: verdict totals from `claims.json`; reference access levels from `04_references/` (19 full text, 5 abstract, 1 record); checklist outcomes from the close-out table in `05_methods.md` (38 depart, 4 not enough detail, 2 comply, 1 not applicable).

## 3. Quotations

All 59 claim texts were compared with the paper's text layer by script (`check_quotes.py`) after normalising ligatures, whitespace and minus signs: 59 of 59 are verbatim, none is longer than 60 words, and quotes that run across a page break or a figure caption carry "…" at the break (B-01, D-12). The page and section given for each claim were then compared with the PDF page on which its text sits. Eight claims were mislocated by one page and were corrected (A-02 and A-03 are on p. 2, A-07 on p. 3, C-06, C-07 and C-08 on p. 5, D-08 on p. 6, D-12 on pp. 6 to 7); the abstract-based claims (B-02, B-09, C-04, D-04, D-07, E-01, E-05, F-01, G-02) were confirmed against the abstract text. Page tags for the references in `01_checklist_and_references.md` and the registry coverage table were corrected in the same pass. The 28 supporting quotations in `citations.json` were found in the saved source texts (see section 1). The one paraphrase of a source that is not a quotation, the T^2 statement for [52], was re-read in the preprint text: the T^2 law is for the scattering rate (Drude width) and the plasma frequency "decreases slowly".

## 4. Consistency

A script compared, for each of the 59 claims, the verdict, severity, confidence and tier in the scrutiny block, in Appendix A of `06_synthesis.md` and in `claims.json`, and the headline assessments in section 9 of the synthesis against the verdicts. No claim differed. The verdict counts in the synthesis summary (21, 24, 12, 2, 0) equal the counts in `claims.json`. The citation-verification line agrees across `run.json`, the synthesis header, the synthesis line "Citation verification: partial" and the computed value (28 confirmed, 1 unverified). The calculation numbers cited in the scrutiny blocks ("07_verification, calculation 1, 2, 5, 7") match the numbering above.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| G-01 (Critical) | Sec. V is a summary of six techniques; the individual steps are hedged with "suggest", so "governed by" is not a claim that each mechanism was quantified. | yes: the verdict is on the sentence as written ("these observations show"), and rests on the failed model check (B-11) and the missing Fermi-surface probe (F-01); the observations themselves are accepted (A-02, B-08, C-05, D-07) | none; kept Unsupported, Critical |
| B-09 | A sign change of the Hall resistivity at a low density is the standard signature of electron and hole pockets, and the claim is only that the data are consistent with multiband transport. | yes: Partially Supported grants exactly that, and states that an anomalous Hall term is not excluded (P-24) and that the printed parameters fail (B-11) | none |
| B-11 | The parameters are effective values from a fit to sigma_xy alone; zero-field sigma_xx can differ with sample or contact geometry, and field-dependent scattering would spoil a constant-parameter MR. | partly before this pass; now yes: the block states that Eq. (3) fixes the absolute resistivity scale (133 S/cm at 5 K against about 150 S/cm from transport), so a geometry error of 6.6 is not plausible, and the MR sign fails regardless of scale (+519% against -3%); constant parameters are the paper's own model (P-25) | answered with evidence (sentence added to the B-11 block); kept Contradicted, Major, Medium (Medium because the rho(2 K) reading is from a plot) |
| C-01 | Fig. 3 (one plane) and Figs. S4 and S5 (other planes) are different datasets by design, and the SM shows both geometries. | yes: the main text and the Fig. 3 caption already disagree with each other (010 plane against 001 plane), and the paper itself cites Fig. S4(c) as the evidence for the sign-change discussion, so the geometry behind that analysis cannot be tied to Fig. 3 | none |
| C-04 | "Change sign" refers to the phase of the pattern, the four-fold amplitude does change sign, and the abstract is loosely worded. | yes: C-05 is Supported, C-06 is Contradicted on the amplitude reading, C-04 is Partially Supported as a result | none |
| C-06 | The sign change may be a phase change of pi in the two-fold term, which an amplitude plot with a fixed-sign convention would hide ("a change in the phase" is the paper's own wording). | yes: the block's Alternatives section covers it; phi_2 is not reported, so the phase reading cannot be checked, while the amplitude reading, which is what the cited panel Fig. S4(c) plots, never changes sign | none; kept Contradicted, Major, High on the amplitude reading |
| C-08 | Both scales are measured at 2 K and coincide; the 4 K angular crossover occurs above T_N because the field polarises the paramagnet, whereas the MR upturn is a 2 K effect. | yes: the review records the 4 K crossover without an MR upturn and does not say the two are unconnected, only that the connection is not shown | wording corrected ("one measurement" became "slices of the same rho_xx(B, theta)"); verdict kept |
| D-04 | Agreement within 8 to 28% is typical for optical against transport dc conductivity, and one Drude term is standard at this resolution. | yes: Partially Supported accepts the order-of-magnitude agreement and states the gap (temperature dependence 1.27 against 1.85, no parameter table, no criterion for "consistent") | none |
| D-08 | The wording is "suggests"; in GdPtBi at a comparable density the linear regime starts near 300 cm^-1, so its absence from 350 to 2000 cm^-1 is informative. | partly before this pass; now yes: the block states that with the GdPtBi velocity the onset (about 350 cm^-1) lies inside the window and the null would be informative, but the DyPtSb velocity is not given, the Drude tail is not subtracted and the paper does not use its own calculations to estimate it | answered with evidence (text added to the D-08 block and the synthesis); kept Unsupported (the evidence offered does not establish the claim; it may still be true) |
| E-01 | The paper reports the sensitivity openly and uses MBJGGA, the functional recommended in [62]; "narrow-gap" is hedged by the stated sensitivity. | yes: Partially Supported accepts 27 meV for that functional and phase; the lattice parameter, an AFM calculation and a measured gap are missing | none |
| E-06 | Fig. 7 shows the anisotropy directly, and "can account for" is qualitative. | yes: E-05 is Supported; E-06 states that no transport or Fermi-surface calculation is compared with the measured angular MR | none |
| E-09 | The statement is hedged ("suggest") and rests on GGA, MBJGGA and FM results. | yes: Partially Supported accepts the calculated proximity to the boundary and states what experiment does not decide | none |
| F-01 | "Suggesting" marks an interpretation, and Fermi-surface reconstruction is listed as one possibility. | yes: Partially Supported grants the transport change near 4 T and states that nothing probes the Fermi surface | none |
| F-02 | "Spin-polarized regime" means the field-driven state above the AFM boundary near 3 T, so 4 T lies in it; "in the AFM state" refers to the temperature range below T_N. | yes: the block quotes both placements and notes that no saturated or polarised state is defined or measured (M about 6 mu_B at 7 T) | none |
| F-03 | Field sweeps and angle sweeps are separate runs with different observables, so a common field scale is a meaningful coincidence. | yes: the block states that both are slices of rho_xx(B, theta) on one sample, that the coincidence is within about 1 T on a six-field grid, and that the 4 K crossover occurs without the MR upturn | wording corrected in C-08 and F-03; verdict kept |
| F-05 | The temperature evolution of the Hall conductivity (three bands at 2 K, two at 4 K) is what the paper calls consistent with a reconstruction. | yes: B-10 and B-11 show that the band number is a choice of model and that the printed parameters fail the zero-field check; the claim says "corroborates", which is not hedged | none |
| F-06 | Sec. V discusses each contribution and the combined results "allow us to assess" them qualitatively. | yes: no fit or calculation compares the contributions, which is what "assess the relative importance" needs | none |
| G-02 | The characterisation follows from the nonlinear Hall effect and the Hall density, and "closely tied" is qualitative. | yes: Partially Supported grants the low-carrier antiferromagnet with nonlinear Hall effect and states that the pocket assignment and the tie to the electronic structure are not shown | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-11 first attributed a 2 K conductivity of 2.3e2 S/cm to Fig. 5(a); the lowest transport point in Fig. 5(a) (about 0.149e3 S/cm) belongs to about 4 to 5 K | rho(2 K) of about 4.3 mOhm cm is read from Fig. 2(a); Fig. 5(a) is used only for the 4 to 5 K comparison | `03_scrutiny/group_B.md`, `claims.json` | B-11 | no |
| 2 | D-04 gave the optical-transport difference as 8 to 26% | recomputed 7.6% to 27.8%; stated as about 8 to 28% (calculation 10) | `03_scrutiny/group_D.md`, `05_methods.md`, `06_synthesis.md`, `claims.json` | D-04 | no |
| 3 | D-04 said the optical value did not reproduce the 35 K minimum | the optical value has a shallow minimum; the variation factors (1.27 against 1.85) are stated instead | `03_scrutiny/group_D.md` | D-04 | no |
| 4 | D-06 screened ratio against GdPtBi was stated too large, then as 8 to 9 | recomputed as 6.5 to 9.3 across 5 to 295 K (calculation 9); unscreened 4 to 5 | `03_scrutiny/group_D.md`, `04_references/ref_46.md`, `06_synthesis.md`, `claims.json` | D-06 | no |
| 5 | D-05 described the HoPdBi [6] resistivity as having a maximum or minimum | corrected to a maximum near 40 K | `03_scrutiny/group_D.md`, `04_references/ref_6.md` | D-05 | no |
| 6 | B-07 gave the temperature range of the low-field cusp too widely | "persists up to about 30 K" | `03_scrutiny/group_B.md` | B-07 | no |
| 7 | Author lists for [16] and [49] included names recalled from memory | reduced to the first author and "et al." as on the record | `04_references/ref_16.md`, `04_references/ref_49.md`, `citations.json` | none | no |
| 8 | Hall-fit values at 30 and 50 K read from Fig. S3(f) implied a density (about 8e18 cm^-3) five times the one implied by the Hall resistivity (about 1.5e18) | those values are not used; the comparison rests on the printed 2 K values and the approximate 4 and 8 K values | `03_scrutiny/group_B.md`, `05_methods.md` | B-11, B-12 | no |
| 9 | Page and section locations of eight claims were one page off; reference page tags in Phase 1 were off for [6], [48] to [54] | corrected after matching each claim text with the PDF page (section 3) | `02_claims_registry.md`, `03_scrutiny/`, `04_references/`, `01_checklist_and_references.md`, `00_extraction.md`, `claims.json` | A-02, A-03, A-07, C-06, C-07, C-08, D-08, D-12 | no |
| 10 | First draft of `06_synthesis.md` stated reference access counts (16 full text, 9 abstract) and checklist outcomes (36 depart, 2 comply) that did not match the phase files | recounted from `04_references/` (19, 5, 1) and from the close-out table (38, 4, 2, 1); section 6 rewritten to follow the deep-dive verdicts; the A-04 bullet aligned with its scrutiny block | `06_synthesis.md` | none | no |
| 11 | D-04 gave optical and Hall mobilities as about 300 and 600 cm^2/Vs | recomputed 342 and 590 (calculation 11) | `03_scrutiny/group_D.md` | D-04 | no |
| 12 | Identifiers C-002, C-020, C-023 and C-026 were arXiv ids and flagged for a year mismatch | changed to the journal DOIs; `verify_citations.py` reports 29 matches | `citations.json` | none | no |
| 13 | Defence pass: B-11 did not rule out a geometry error; D-08 did not say the null is informative for a small velocity; C-08 and F-03 called MR and AMR "one measurement" | sentences added or reworded (see section 5); no verdict, severity or confidence changed | `03_scrutiny/group_B.md`, `group_C.md`, `group_D.md`, `group_F.md`, `claims.json`, `06_synthesis.md` | B-11, D-08, C-08, F-03 | no |
| 14 | Length limits exceeded in claim blocks (C-01, C-08, B-11) and summaries (F-02, C-08) | trimmed to at most 350 words per block and 40 words per summary | `03_scrutiny/`, `claims.json` | C-01, C-08, B-11, F-02 | no |

No verdict, severity or confidence was changed to satisfy the validator; none was changed in this phase.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. The only source not confirmed (C-025, [45]) appears in no basis list, in no verdict argument and in no severity decision; it is named only where the paper's own citation of it is described.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-025, [45] Popovic et al., Solid State Commun. 74, 829 (1990) (bibliographic record only). The only statement involving it is the paper's own citation of [45] to [47] for the infrared-active phonon modes (D-03); the review's verdict on D-03 (Supported, Medium) rests on [46], [47] and Fig. 4(b). No Contradicted verdict and no Critical severity rests on an unverified source. Nine further sources were read at abstract level only (C-015 to C-019, C-026 to C-029); the verdicts that lean on them are marked Low or Medium confidence (E-02, E-10, D-12, B-07, G-03) and the synthesis says so in Appendix C.
