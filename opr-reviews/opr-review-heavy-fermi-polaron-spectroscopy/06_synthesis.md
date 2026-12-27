# Review of "The heavy Fermi polaron II: injection and ejection spectroscopy"

| | |
|---|---|
| Paper | arXiv:2612.11477, v1 (7 December 2026) |
| Notices on the paper | none found (arXiv landing page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports injection and ejection Raman spectra of ¹³³Cs impurities in a degenerate ⁶Li Fermi gas (mass ratio ≈ 22) across interaction strengths at T/T_F = 0.19, and ejection spectra at unitarity up to T/T_F ≈ 2.2. Its central comparison holds: parameter-free finite-temperature FDA and Chevy-ansatz predictions are nearly identical at this temperature and reproduce the measured line shapes well, in injection and ejection (C-02, C-03, C-04). Three things are weaker than written. The fitted ejection peak positions deviate from the FDA in a systematic, sign-changing pattern that no common Fermi-energy error can produce. That makes the deviation real but contradicts the conclusion that both models reproduce the data "within experimental uncertainties" (C-07). The attribution of the deviation to the polaron–molaron crossover rests on a zero-temperature calculation, while the paper's own estimate says both states are thermally populated at all interactions (D-02, D-03, D-06, D-07). The higher-temperature shift lacks the calibration and equilibration checks needed to exclude ordinary explanations (E-05). The single most important reason: the molaron interpretation and the high-T discrepancy are compared against theories or references that are not at the experimental conditions, and the fitted peak positions carry no uncertainties.

**In plain language.** The authors put a few heavy caesium atoms into a cloud of very cold lithium atoms and measured, with laser pulses, how much energy the caesium atoms gain or lose from their interaction with the lithium. Two leading theories predict these measurements almost identically at the temperature reached, and both match the data well. Small, consistent offsets in one kind of measurement may hint that the caesium atom sometimes binds a lithium atom into a molecule-like state, but that reading is not yet pinned down. At higher temperatures the measurements disagree with theory, and the cause is still open.

## 2. What the paper establishes

- **The system and its parameters** (A-01 to A-07). ⁶Li–¹³³Cs gives the largest impurity-to-bath mass ratio among stable alkali mixtures (22.1). E_F, τ_F, densities and T/T_F recompute correctly and match the apparatus paper [40] (C-006). Finite-range effects are negligible (k_F R* ≈ 0.02), and finite cloud size and impurity momentum are shown within the models not to matter.
- **Spectral features** (C-01). Injection shows attractive and repulsive polaron branches; ejection shows a single attractive branch with a long high-frequency tail.
- **Theory agrees with data at T/T_F = 0.19** (C-02, C-03, C-08). Without parameters fitted to the spectra (B-09), FDA and Chevy predictions follow the peak positions, widths, inter-branch structure and ejection tails across 14 injection and 13 ejection interaction strengths. All single-shot data are shown (Fig. 7), so a reader can judge the agreement.
- **FDA and Chevy are nearly indistinguishable at this temperature** (C-04, C-05, C-06, E-08), and T=0 calculations show that the differences reappear at lower temperature (F-04).
- **Drive-strength characterisation** (B-03): quadratic response at low drive and saturation near α ≈ 0.6, consistent with the linear-response framework of Ref. [8] (C-007). Pulse resolution and the Blackman factor ξ recompute exactly (B-06, B-07).
- **A systematic ejection peak deviation exists** (D-01). Ejection peaks lie slightly above the FDA for attractive and below it for repulsive interactions. Because a Fermi-energy error moves the theory the same way at all interactions, this sign-changing pattern is not an E_F artefact. The finite-T Chevy ansatz already moves toward the data on the repulsive side (D-05).
- **Temperature dependence** (E-01, E-03, E-04, E-07): T/T_F is raised mainly by lowering T_F (density reduced tenfold, recomputed); injection loses its structure and becomes a broad unshifted peak, as predicted; ejection line shapes roughly follow theory while peak positions do not.
- **Imported theory and citations** used for the mass gap (F-05, C-004), the dressed dimer (F-06, C-003) and detailed balance (C-09, C-008, C-009) say what the paper cites them for.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**(a) Ejection peaks are not "within experimental uncertainties" as a dataset (C-07).** Fig. 5 places the measured ejection peaks at the upper edge of the E_F band on the attractive side and near the lower edge on the repulsive side. The band is a pure rescaling by E_F (half-widths ≈0.02, 0.07 and 0.23 E_F at 1/(k_F a) = −1, 0, +1, matching 12.5% of E_FDA). E_F is stated to be a common scale factor, so one value must serve all spectra; since E_FDA is negative everywhere, any E_F change moves the theory in the same direction at all interactions. Removing the offset at −1 needs E_F changed by −17%, at +1 by +8%. The paper's two statements, that deviations are systematic (Sec. IV) and that both models agree within experimental uncertainties (Sec. VI), cannot both hold. The first is the one the data support (D-01). Resolve by giving a full uncertainty budget with a common E_F and peak-fit uncertainties.

**(b) The molaron interpretation is compared with a theory at the wrong temperature (D-02, D-03, D-06, D-07, D-09).** The "sharp change" sits between 1/(k_F a) = +0.20 and +0.32, about 0.05–0.17 beyond the T=0 mass-gap crossing (≈+0.15); it rests on adjacent points without error bars. App. D itself states that the polaron–dressed-dimer splitting stays below 0.05 E_F, below k_B T ≈ 0.19 E_F, so both states are populated at all interactions (D-08). Under those conditions a ground-state crossing should be smoothed, as Ness et al. [6] found for an equal-mass gas at T ≈ 0.2 T_F (C-003). The finite-T Chevy ansatz, with finite mass but no dressed dimer, already accounts for much of the repulsive-side deviation (Fig. 10a). The T=0 mass-gap curve matches the data's shape but differs by 0.03–0.07 E_F in places, comparable to the signal. The claim that a dressed-dimer description is "essential … at finite temperature" (D-07) has no finite-temperature calculation behind it. What the data do support is that the deviations from the static FDA point to finite-impurity-mass physics. Resolve with a mass-gap (or other dimer-inclusive) calculation at T = 0.19 T_F (Ref. [34] provides one), peak positions with uncertainties, and a denser scan around 1/(k_F a) ≈ 0–0.4.

**(c) Equilibrium of the ejection state is assumed beyond one test (B-02).** Fig. 2 shows the spectrum becoming stationary at one interaction (1/(k_F a) = 0.48) and T/T_F = 0.19. The waiting time used is not stated, no series is shown at other interactions or at the ten-times-lower densities of Sec. V, and losses during waits comparable to the repulsive-polaron lifetime are not quantified. Stationarity is necessary, not sufficient. The direct test, detailed balance between the measured injection and ejection spectra (C-009), is deferred to an unpublished Letter (F-03). Resolve by showing that test on the Fig. 7 data.

**(d) The spectral-function extraction is narrower than "demonstrated" (B-05, with B-04 and B-08).** The heuristic desaturation is calibrated only at the peak, against FDA-normalised drive, and assumed to depend on α alone. Fig. 8 shows the ejection response at 1/(k_F a) = +0.96 (and +0.54) well below the common curve, and −1.02/−0.71 above it (B-04). The statement that near resonance α < 0.3, so corrections are negligible, is contradicted by Fig. 4, where ejection peaks reach α ≈ 0.35–0.55 and the correction is 28–83% (B-08). The paper acknowledges that the scheme fails at higher T (E-11). Because the theory passes through the same transform, the α-space comparisons in Sec. IV are robust to this; the extracted I(ħω) axis and amplitudes are not.

**(e) The high-temperature ejection shift lacks calibration and equilibration checks (E-05).** At T/T_F ≳ 1 the measured maxima sit ≈8–10 kHz from the bare transition while the FDA predicts ≈1–2 kHz (≈1.0–1.1 E_F vs 0.15–0.23 E_F). The paper does not say how the frequency zero was referenced for these runs. At 0.24 kHz/mG for the Cs transition (C-006), a 20–30 mG field difference would produce 0.7–1 E_F at the lowest density. Equilibration at low density and the drive treatment (E-11) are also untested. The authors present the result as "only partially understood". The observation may well be physical, and equal-mass gases also show discrepancies [5], [47] (C-001, C-002), but the ordinary explanations are not yet excluded.

## 4. Minor and cosmetic points

- D-04: robustness of peak positions to the extraction method is asserted, not shown.
- B-09: "no free parameters" — true for fits to spectra, but two calibration constants per protocol and an ejection background offset (size not given) enter the curves.
- E-02: n_Cs/n_Li varies between ≈0.04 and ≈0.17, not "approximately constant".
- E-06: App. E says the ejection peak position "remains constant" with T; Fig. 12b shows it roughly doubling (0.48 → 0.9–1.0 E_F) before levelling off above T/T_F ≈ 0.6.
- E-09: "not captured by any existing theoretical model [25, 47]" overstates [47], which reproduces the equal-mass shift up to T/T_F ≈ 0.75 and predicts a sharp transition near unitarity qualitatively (C-002).
- E-10: the equal-mass molaron-population statement is an inference not found in [6].
- T/T_F quoted as 0.19(3) here and 0.20(3) in [40] for nominally the same conditions; theory curves at T = 0.2 T_F only, without a T band.
- F-03: the Tasaki–Crooks analysis is in an unpublished Letter and could not be evaluated.
- No data availability statement for a paper offered as a benchmark (F-01).

## 6. References

Seven references were read in full (via arXiv): [5] Yan et al. supports the observed equal-mass jump near T/T_F ≈ 0.75 (C-001); [47] Tajima & Uchino supports the paper's use in part, since it reproduces the shift up to 0.75 and qualitatively predicts a sharp transition (C-002); [6] Ness et al. supports the observation of a dressed molecule and a smooth polaron–molecule transition in an equal-mass gas, and bears against a sharp crossing at T ≈ 0.2 T_F (C-003); [32] Chen et al. supports the mass-gap formula Δ = k_F²/M (C-004); [33] Rodríguez et al. supplies the mass-gap FDA method, but the crossing value used in Fig. 5 is the paper's own calculation (C-005, supports in part); [40] Rautenberg et al. supports every number the paper takes from it (C-006); [8] Chen et al. supports the FGR convolution form and the breakdown of linear response at strong drive (C-007). [38], [39] and [25] were read at abstract level and support the detailed-balance relation and the finite-T T-matrix approach (C-008 to C-010). All 47 references with an identifier have matching records and no notices; [35] is unpublished.

## 7. Methods

Sound: characterisation of the Fermi sea via the apparatus paper, with recomputable numbers (Topic 1); parameter-free comparison with two independent theories at the measured temperature, with an E_F band and identical processing of theory and data (Topic 6); all single-shot data shown in appendices (Topic 7). Gaps: frequency reference and field stability for the Sec. V runs not described (Topic 2); desaturation calibrated only at the peak and interaction-dependent (Topic 3); equilibration shown at one condition (Topic 4); no uncertainties on fitted peak positions and robustness asserted (Topic 5); mass-gap comparison at T=0 only (Topic 6); no data deposition (Topic 8).

## 8. What would settle the open questions

No Critical findings; the first three would most directly resolve the Major ones.

1. Peak-position uncertainties (bootstrap or covariance) for every ejection spectrum, and a combined uncertainty budget with a single E_F (C-07, D-01, D-02).
2. A mass-gap or other dimer-inclusive calculation at T = 0.19 T_F, compared with those peak positions (D-03, D-06, D-07, D-09).
3. The detailed-balance test Iej(−ω) = Iinj(ω)exp[β(ΔF−ω)] on the Fig. 7 injection and ejection spectra, plus waiting-time series at representative interactions and at the lowest density (B-02, E-05).
4. For Sec. V, an interleaved bare-transition reference and field-stability record for each dataset (E-05, E-06).
5. Drive scans off the peak and per interaction strength, or reduced-drive spectra near resonance, to validate the α-only desaturation (B-04, B-05, B-08).
6. The Fig. 5 inset for all three extraction methods (D-04).
7. Deposited α(ω) data with calibration constants (F-01).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: heaviest mass ratio among stable alkali mixtures (≈22) | established |
| B-02: ejection spectra describe thermal equilibrium | established in part |
| B-05: spectral function extracted slightly beyond linear response | established in part |
| C-02: injection in excellent agreement with theory | established |
| C-03: ejection well captured by both models, including tails | established |
| C-04: FDA and Chevy nearly indistinguishable under experimental conditions | established |
| C-07: both models reproduce the measurements within experimental uncertainties | established in part |
| D-01: small systematic deviations of ejection peaks from theory | established |
| D-03: deviations may signal the polaron–molaron crossover | established in part |
| D-09: deviations might indicate the crossover, a sign of remaining mobility | established in part |
| E-05: sizable measured shift at T/T_F ≳ 1 where FDA predicts almost none | established in part |
| F-01: the measurements provide a benchmark for Fermi polaron theories | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Heaviest mass ratio, M/m ≈ 22 | 1 | Supported | none | High |
| A-02 | E_F = h×32(4) kHz | 1 | Supported | none | High |
| A-03 | n_Li/n_Cs ≈ 8, impurity picture | 1 | Supported | none | Medium |
| A-04 | T/T_F = 0.19(3) | 1 | Supported | none | Medium |
| A-05 | Finite cloud size negligible | 1 | Supported | none | Medium |
| A-06 | Finite range negligible | 1 | Supported | none | High |
| A-07 | Impurity momentum negligible | 1 | Supported | none | Medium |
| B-01 | Waiting time optimized to stationarity | 1 | Supported | none | Medium |
| B-02 | Ejection spectra are thermal equilibrium | 2 | Partially Supported | Major | Medium |
| B-03 | Quadratic then saturating response | 2 | Supported | none | High |
| B-04 | Same response for all interactions and methods | 2 | Partially Supported | Minor | Medium |
| B-05 | I extracted slightly beyond linear response | 2 | Partially Supported | Major | Medium |
| B-06 | ξ ≈ 0.3 | 1 | Supported | none | High |
| B-07 | Resolution 0.14/0.22 E_F | 1 | Supported | none | High |
| B-08 | α < 0.3 near resonance, correction negligible | 1 | Contradicted | Minor | Medium |
| B-09 | No free parameters | 2 | Partially Supported | Minor | Medium |
| C-01 | Two branches in injection, one in ejection | 1 | Supported | none | High |
| C-02 | Injection excellent agreement | 2 | Supported | none | Medium |
| C-03 | Ejection well captured incl. tail | 2 | Supported | none | Medium |
| C-04 | FDA and Chevy nearly indistinguishable | 2 | Supported | none | Medium |
| C-05 | FDA–Chevy residuals below E_F uncertainty | 1 | Supported | none | Medium |
| C-06 | Thermal effects mask model differences | 2 | Supported | none | Medium |
| C-07 | Both models within experimental uncertainties | 2 | Partially Supported | Major | Medium |
| C-08 | Remarkable FDA agreement for all interactions | 2 | Supported | none | Medium |
| C-09 | Injection–ejection detailed-balance relation | 1 | Supported | none | Medium |
| D-01 | Sign-changing ejection peak deviation | 2 | Supported | none | Medium |
| D-02 | Sharp change near predicted crossing | 2 | Partially Supported | Major | Medium |
| D-03 | Deviation may signal polaron–molaron crossover | 2 | Partially Supported | Major | Medium |
| D-04 | Extraction method does not matter | 1 | Unsupported | Minor | Medium |
| D-05 | Chevy slightly better, no sharp change | 2 | Supported | none | Medium |
| D-06 | Mass-gap (T=0) good agreement incl. sharp change | 2 | Partially Supported | Major | Medium |
| D-07 | Dimer description essential at finite T | 2 | Unsupported | Major | Medium |
| D-08 | Polaron–dimer splitting < 0.05 E_F | 1 | Supported | none | Medium |
| D-09 | Conclusion: crossover, sign of mobility | 2 | Partially Supported | Major | Medium |
| E-01 | Li density reduced tenfold | 1 | Supported | none | High |
| E-02 | Li/Cs ratio approximately constant | 1 | Partially Supported | Minor | High |
| E-03 | Shape captured, peak positions differ | 2 | Supported | none | Medium |
| E-04 | Peaks approach ω=0 with T | 1 | Supported | none | Medium |
| E-05 | Sizable shift where FDA predicts none | 2 | Partially Supported | Major | Medium |
| E-06 | Peak position remains constant with T | 1 | Partially Supported | Minor | Medium |
| E-07 | Injection broad unshifted peak at high T | 1 | Supported | none | Medium |
| E-08 | FDA and Chevy identical for T/T_F ≳ 0.2 | 1 | Supported | none | Medium |
| E-09 | Equal-mass jump not captured by any model | 1 | Partially Supported | Minor | High |
| E-10 | Molaron populated here; equal mass only near jump | 2 | Partially Supported | Minor | Medium |
| E-11 | Amplitude mismatch shows treatment limits | 1 | Supported | none | Medium |
| F-01 | Benchmark for polaron theories | 1 | Supported | none | Medium |
| F-02 | Comprehensive injection/ejection comparison | 1 | Supported | none | High |
| F-03 | Letter demonstrates Tasaki–Crooks theorem | 2 | Cannot Evaluate | Minor | Medium |
| F-04 | Lower T/T_F needed to differentiate | 1 | Supported | none | Medium |
| F-05 | Mass gap Δ_M/E_F = 2m/M | 1 | Supported | none | High |
| F-06 | Dressed dimer observed in [6] | 1 | Supported | none | High |

Verdict counts: 33 Supported, 14 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate (51 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yan et al., PRL 122, 093401 (2019) [ref. 5] | full_text | confirmed |
| C-002 | Tajima & Uchino, PRA 99, 063606 (2019) [ref. 47] | full_text | confirmed |
| C-003 | Ness et al., PRX 10, 041019 (2020) [ref. 6] | full_text | confirmed |
| C-004 | Chen et al., PRL 135, 193401 (2025) [ref. 32] | full_text | confirmed |
| C-005 | Rodríguez et al., arXiv:2608.30539 (2026) [ref. 33] | full_text | confirmed |
| C-006 | Rautenberg et al., arXiv:2608.27322 (2026) [ref. 40] | full_text | confirmed |
| C-007 | Chen et al., Nat. Phys. 22, 1453 (2026) [ref. 8] | full_text | confirmed |
| C-008 | Liu et al., PRL 125, 065301 (2020) [ref. 38] | abstract | confirmed |
| C-009 | Liu et al., PRA 102, 023304 (2020) [ref. 39] | abstract | confirmed |
| C-010 | Hu & Liu, PRA 105, 043303 (2022) [ref. 25] | abstract | confirmed |
| C-011 | Karpov et al., arXiv:2607.15616 (2026) [ref. 48] | metadata | unverified |

## Appendix C: Limits of this review

- No sub-agent tool was available; all phases, including Phase 7 verification, were run by one agent, so the verification was not done in a fresh context.
- No supplementary material exists. The accompanying Letter [35] is unpublished, so F-03 is Cannot Evaluate and the detailed-balance test it describes could not be checked.
- Values from figures (peak deviations, α at peaks, n_Cs/n_Li, −E0/E_F) were read from rendered pages at 100–250 dpi; they carry reading errors of a few per cent of full scale.
- No raw data or code were available; no reanalysis was possible.
- References [38], [39], [25] were read at abstract level only; [48] only as a record (C-011, unverified); background references were checked as records only.
- Ref. [8] was read in its April 2025 arXiv version, not the published version.
- Citation verification is partial: one source (C-011) remains unverified; no verdict rests on it.
