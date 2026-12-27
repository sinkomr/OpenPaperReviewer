# Review of "Fully Gapped Superconductivity in the Nonsymmorphic Centrosymmetric Superconductor In2Bi"

| | |
|---|---|
| Paper | arXiv:2610.22917, v1 (16 Oct 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures a melt-grown, polycrystalline In2Bi sample by resistivity, magnetization, tunnel-diode-oscillator (TDO) penetration depth and heat capacity, and concludes that In2Bi is a type-II, orbital-limited, strongly coupled, fully gapped single-gap s-wave superconductor in the dirty limit, "rather than" the multiband superconductor proposed earlier. The basic characterization holds: a sharp bulk transition near 5.7-5.9 K seen by all probes, type-II behaviour, Hc2(0) ≈ 2-2.6 kOe far below the Pauli limit, ξGL ≈ 35 nm, and a penetration depth whose strong curvature above 0.27 Tc rules out line nodes. The gap-structure conclusions go further than the data. The lowest temperature reached (≈ 0.28-0.33 Tc) is too high to show a full gap directly, no free-exponent power law or two-gap model is compared, and the gap values depend on numbers that do not follow from the paper's own inputs: the penetration depth λGL(0) = 101.9 nm used to scale the superfluid density should be ≈ 71-81 nm from the stated Hc1 and ξ, which moves the TDO gap ratio from 4.02 to ≈ 3.5-3.65. One headline number, λGL(0), is contradicted by the paper's own inputs. The single most important reason the gap headline is only partly established is that every gap analysis stops at ≈ 0.3 Tc, where single-gap, two-gap and steep power-law descriptions cannot be told apart.

**In plain language.** The authors made samples of a metal alloy of indium and bismuth that becomes a superconductor below about 6 kelvin, and measured it several ways. Their basic measurements are sound and show an ordinary, well-formed superconductor. They go on to claim that the "energy gap" that protects the superconducting state is open everywhere and of a single size, but their measurements do not go cold enough to show that, and one number they rely on is computed inconsistently. The data fit their picture, but also fit the more complex picture proposed by an earlier study.

## 2. What the paper establishes

- **Bulk superconductivity at Tc ≈ 5.7-5.9 K** in a homogeneous sample, seen as zero resistance, near-full diamagnetic shielding, a TDO transition and a sharp heat-capacity jump (B-01, A-04, A-05, D-09). The sample has RRR ≈ 57 and a 0.1 K resistive width.
- **Type-II superconductivity with orbital-limited Hc2** (B-10, B-05, B-06): resistive and magnetic onset Hc2(0) agree within 7% (2.45 and 2.62 kOe), about 40 times below the Pauli limit; ξGL(0) ≈ 35-37 nm is correctly computed (B-07). Measuring Hc2 with two probes and stating the criteria is good practice; so is giving the sample dimensions and demagnetization factor for the Hc1 analysis.
- **No line nodes.** Δλ(T) over 0.27-0.54 Tc is strongly curved and fits markedly worse to T² than to an activated form (C-03, strongest reading). This is the strongest gap-structure result in the paper.
- **Moderate-to-strong electron-phonon coupling**: λe-ph ≈ 1-1.25 by McMillan, ΔC/γnTc ≈ 1.6 (D-06, D-09, E-02 strongest reading).
- **Consistency with conventional, BCS-type, phonon-mediated superconductivity** (E-04): nothing in the data conflicts with it.
- Correct context: In2Bi is centrosymmetric and nonsymmorphic (P63/mmc) and [24] reported surface states and multiband behaviour (F-02, F-03). Normal-state transport (A-06) and the Dulong-Petit and Debye analyses (D-07, D-08) are in order, and the measurement of Cn in a field above Hc2 is sound.

## 3. Main problems

### 3.1 Critical

**(a) The penetration depth λGL(0) = 101.9 nm given in the abstract does not follow from the paper's own inputs, and it scales the superfluid density (B-09; consequences in C-05, C-06, C-02, E-01).** Eq. 7 with the stated Hc1(0) = 391.83 Oe and ξ = 35.43 nm gives λ ≈ 71 nm self-consistently (κ ≈ 2.0), or ≈ 81 nm if κ is held at 2.88; the stated 101.9 nm would need Hc1 ≈ 247 Oe (p. 5). The paper says λ(0) for the TDO analysis came "from the upper critical field analysis" (p. 7), which cannot give λ. Reanalysing a synthetic ρs(T) that matches the paper's 4.02 fit with λ(0) = 71-81 nm gives 2Δ0/kBTc ≈ 3.5-3.65; Eq. 10 likewise drops from 3.82 to ≈ 3.3-3.5. The TDO calibration G ("2.27 /Hz") is undocumented (C-07). *Resolve:* state λ(0) and its source, recompute λ from Eq. 7, propagate its uncertainty, or measure λ(0) independently.

### 3.2 Major

**(b) The data do not reach low enough temperature to establish a full gap, and the competing models are not fitted (C-03, C-04, C-05, D-10, E-03).** Δλ starts at 0.28 Tc and Cp at 0.33 Tc; only 0.28-0.33 Tc lies in the usual low-temperature fitting range (≲ Tc/3 [C-003]). Only T² is compared with the exponential; a free power law with n ≈ 3 fits the Fig. 5(a) window as well as the exponential (synthetic test, group C). No anisotropic or two-gap model is fitted to ρs or Cel. "Does not have any power law dependency" (abstract) and "strong evidence ... conventional s-wave pairing symmetry" (p. 7) therefore overstate what is shown. *Resolve:* Δλ and Cp to ≈ 0.1 Tc, with free-n power-law and two-gap fits reported alongside single-gap fits.

**(c) The specific-heat gap analysis is internally inconsistent (D-10, D-01).** The α-model curve in Fig. 7 levels off at ≈ −7.2 mJ mol⁻¹ K⁻² as T → 0, not at −γn ≈ −10.6, implying an unreported effective γ or a residual ungapped term of ≈ 30% of γn, which bears directly on "fully gapped". Within the α-model the jump scales as 1.426(α/1.764)² [C-005]: α = 2.025 predicts ΔC/γnTc ≈ 1.88, but 1.61 is measured (corresponding to 2Δ0/kBTc ≈ 3.75). The lattice term is ≈ 95% of Cp at Tc and the stated polynomial (δ > 0) does not reproduce the plotted curve. *Resolve:* report all fit parameters (including any γres), an entropy balance with the stated γn, and data to ≈ 0.4 K.

**(d) "Strongly coupled" and Table I "consistently" support strong coupling (E-01, E-02, D-06).** The four gap ratios span 3.47-4.05 (one below BCS) with no uncertainties; two depend on the questionable λ(0); the Cel value conflicts with its own jump; λe-ph = 1.05 is called "at the boundary" in the text, and uses θD computed with 6 instead of 3 atoms per formula unit (D-02; θD ≈ 84 K, λe-ph ≈ 1.23 with N = 3). What is established is moderate-to-strong coupling.

**(e) "Rather than multiband" and "arguing against ... multiband superconductivity as described by W.Kuang" (F-04).** Fully gapped and multiband are not alternatives. Single-gap fits above ≈ 0.3 Tc cannot exclude two similar gaps, the paper fits no two-gap model, and it does not engage the evidence [24] actually used (temperature dependence of κ2/κ and of Hc2) [C-001]. Its own mention of an Hc2 "upward curvature" (B-03) is what [24] treats as a multiband signature. *Resolve:* two-gap fits compared with single-gap fits, and κ2(T)/κ from the M(H) data already in Fig. 4(a).

**(f) "Dirty limit" is asserted without a mean free path or BCS coherence length (E-05).** Estimates from the paper's own numbers swing from clean to dirty depending on an unmeasured carrier density; [24] found single crystals to behave as clean superconductors [C-001]. *Resolve:* ℓ and ξ0 from ρ0, γn and Hall data or band-structure Fermi velocities.

## 4. Minor and cosmetic points

- Sample described as "single crystal" in Sec. II and polycrystalline elsewhere (A-01).
- XRD: no reference pattern, refinement or detection limit (A-02); supplementary Fig. 2 (air exposure) not supplied (A-03).
- Grain-boundary claim cites no single-crystal values (A-07).
- BG fit ρ0 = 2.211 μΩ cm exceeds the measured resistivity just above Tc; R given in μΩ cm K⁻² (A-08).
- WHH comparison and "upward curvature" asserted, not shown (B-03); the GL fit of Hc2(T) is taken as evidence of conventional pairing, which it is not (B-04); Hc2 extrapolations carry no uncertainty (B-02).
- Demagnetization correction printed as 1/(1 + NL) instead of 1/(1 − NL) (B-08).
- "Consistent with the previous report(s)" for Hc2, ξ, λ, κ, though [24] reports Hc2(2 K) ≈ 950 Oe, ξ ≈ 60 nm, λ ≈ 65 nm, κ ≈ 1 (B-11).
- Hc1-derived ρs gives 3.467 with data only above 0.3 Tc (C-01).
- λe-ph = 0.67 attributed to the McMillan formula that gives 1.05 (D-05); free-electron Ef = 0.33 eV is not meaningful for In2Bi (D-04).
- Comparison of 4.05 with other families lists no values; [34], [35] are not "Pd/Pb-Bi alloys" (F-05).
- "Debate" framed as conventional vs unconventional; the cited works differ on multiband and surface states (F-01).
- Labels: the exponential fit is cited as Fig. 5(b) (it is 5(a)); total Cp cited as Fig. 5(b) (it is 6(b)); Fig. 7 caption calls ΔC/T the "normal state specific heat".
- Reference list: [32] is in J. Low Temp. Phys. 12, not Z. Phys.; [25] and [26] have wrong titles (record: "…topological semimetal β-PdBi2" and "Multiphase superconductivity in PdBi2", article 291); [13] (Carbotte) and [12] (PdTe) cited for statements they are unlikely to address (records only).
- No uncertainties on most fitted quantities; many values quoted to 4-6 significant figures.

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

- [24] Kuang et al. (full text, arXiv preprint) [C-001]: supports the paper's use for the crystal structure and the reported surface states and multiband behaviour (F-02, F-03). It does not support "consistent with the previous report" for the critical parameters (B-11), and its multiband evidence is not addressed by the paper's counter-argument (F-04). Verdict: Supports in part.
- [29] Lei et al. [C-002]: metadata only; the full text could not be reached. The values attributed to it (θD, λe-ph = 0.67) could not be checked; no verdict rests on it.
- Benchmarks opened for the checklist: Prozorov and Kogan [C-003] and Prozorov and Giannetta [C-004] (TDO practice: Tc/3 range, free-n fits, difficulty of λ(0)); Johnston [C-005] (α-model jump relation). All full text.
- Records only: [12], [13], [25], [26], [27], [32], [34], [35], [37] [C-006 to C-014]; record mismatches noted in Section 4. [25] carries an author correction on its record.

## 7. Methods

- Sample preparation (Topic 1): growth route and air-sensitive storage reported well; specimen form contradictory, no composition or impurity limits, one preparation.
- Derived parameters (Topic 2): ξ, Pauli limit, N(EF), λe-ph arithmetic reproduce; λGL(0), θD (N = 6), λe-ph = 0.67, demag sign and BG ρ0 do not.
- TDO (Topic 3): good-quality data, but lowest T 0.28 Tc, only T² compared, λ(0) unsupported, G undocumented.
- Specific heat (Topic 4): field-suppressed normal state is sound; lattice ≈ 95% of signal, α-model curve inconsistent with γn and with the jump, data stop at 0.33 Tc.
- Critical fields (Topic 5): mostly sound; WHH not shown; no uncertainties.
- Fitting practice (Topic 6): no residuals, ranges or model-comparison criteria anywhere, though the headline is a model-comparison claim.
- Availability (Topic 7): no data statement; one supplementary figure missing.

## 8. What would settle the open questions

1. **Δλ(T) and Cp(T) to ≈ 0.1 Tc (≈ 0.5 K)**, with single-gap, two-gap, anisotropic and free-exponent power-law fits compared by a stated criterion. This alone would decide the full-gap and single- vs multi-gap questions (C-03, C-04, C-05, D-10, E-03, F-04).
2. **λ(0) recomputed from Eq. 7 with stated inputs, or measured independently, with uncertainty propagated into ρs** (B-09, C-02, C-05, E-01).
3. **α-model fit parameters including any residual γ, and an entropy balance with the stated γn** (D-10).
4. θD with N = 3 and λe-ph recomputed (D-02, D-06).
5. κ2(T)/κ from the existing M(H) curves, to engage [24]'s multiband evidence (F-04).
6. ℓ and ξ0 from Hall data or band velocities (E-05).
7. Specimen identity, composition, XRD refinement, TDO calibration and the supplementary figure (A-01 to A-03, C-07).

Item 2 is the smallest step that would resolve the Critical finding (B-09); items 1-3 together would resolve the Major findings on the gap.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: Tc 5.86 K, ΔT = 0.1 K, RRR = 57.32 | established |
| A-05: high sample quality | established |
| B-01: Tc ≈ 6 K consistent across four probes | established |
| B-05: Hc2(0) from magnetization agrees with resistivity | established |
| B-06: Hc2 ≪ Pauli limit, orbital-limited | established |
| B-07: ξGL(0) = 35.43 nm | established |
| B-09: λGL(0) = 101.9 nm, κ = 2.88 | contradicted (≈ 71-81 nm, κ ≈ 2.0-2.3 from the paper's own inputs) |
| B-10: type-II superconductivity | established |
| C-03: Δλ best described by s-wave BCS, no power law | established in part (line nodes and T² excluded above 0.27 Tc; steeper power law not excluded) |
| C-05: ρs reveals full gap, 2Δ0/kBTc = 4.02 | established in part (consistent with a nodeless gap above 0.26 Tc; value depends on λ(0), ≈ 3.5-4.0) |
| D-06: λe-ph = 1.05 | established in part (≈ 1.0-1.25 depending on θD) |
| D-10: Cel best described by s-wave, 2Δ0/kBTc = 4.05 | established in part (single gap consistent above 0.33 Tc; fit inconsistent with γn and jump) |
| E-02: strongly coupled | established in part (moderate-to-strong coupling) |
| E-03: fully gapped, predominantly isotropic s-wave (title) | established in part (no line nodes; full and isotropic gap not shown) |
| E-04: type-II, BCS-like, conventional phonon-mediated | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | "single crystal" sample | 1 | Contradicted | Minor | High |
| A-02 | XRD: no impurity peaks | 1 | Partially Supported | Minor | Medium |
| A-03 | In5Bi3 after air exposure (supplementary) | 1 | Cannot Evaluate | Minor | High |
| A-04 | Tc 5.86 K, ΔT 0.1 K, RRR 57.32 | 1 | Supported | none | High |
| A-05 | high sample quality | 1 | Supported | none | Medium |
| A-06 | Fermi-liquid ρ0, A | 1 | Supported | none | High |
| A-07 | grain-boundary scattering negligible | 1 | Unsupported | Minor | Medium |
| A-08 | BG fit values (ρ0 = 2.211) | 1 | Contradicted | Minor | High |
| A-09 | BG ΘD consistent with Cp | 1 | Supported | none | Medium |
| B-01 | Tc ≈ 6 K across probes | 1 | Supported | none | High |
| B-02 | Hc2(0) 2448 / 1961 Oe | 1 | Partially Supported | Minor | Medium |
| B-03 | WHH underestimates; upward curvature | 1 | Unsupported | Minor | High |
| B-04 | GL fit implies conventional pairing | 2 | Unsupported | Minor | High |
| B-05 | magnetization Hc2(0) agrees | 1 | Supported | none | High |
| B-06 | orbital-limited Hc2 | 1 | Supported | none | High |
| B-07 | ξGL(0) = 35.43 nm | 1 | Supported | none | High |
| B-08 | Hc1(0) = 391.83 Oe, demag correction | 1 | Partially Supported | Minor | Medium |
| B-09 | λGL(0) = 101.9 nm, κ = 2.88 | 1 | Contradicted | Critical | High |
| B-10 | type-II | 1 | Supported | none | High |
| B-11 | consistent with previous reports | 1 | Contradicted | Minor | Medium |
| C-01 | ρs from Hc1, 3.467 | 2 | Partially Supported | Minor | Medium |
| C-02 | exponential Δλ fit, 3.82 | 2 | Partially Supported | Major | Medium |
| C-03 | Δλ exponential, no power law | 2 | Partially Supported | Major | Medium |
| C-04 | strong evidence of conventional s-wave | 2 | Unsupported | Major | Medium |
| C-05 | ρs full gap, 4.02 | 2 | Partially Supported | Major | Medium |
| C-06 | λ(0) from Hc2 analysis | 1 | Contradicted | Minor | High |
| C-07 | TDO calibration G | 1 | Unsupported | Minor | Medium |
| D-01 | γn, β, δ | 1 | Partially Supported | Minor | Medium |
| D-02 | θD = 106.11 K with N = 6 | 1 | Contradicted | Minor | High |
| D-03 | N(EF) = 4.51 | 1 | Supported | none | High |
| D-04 | Ef = 0.33 eV | 1 | Unsupported | Cosmetic | High |
| D-05 | λe-ph = 0.67 from McMillan | 1 | Contradicted | Minor | High |
| D-06 | λe-ph = 1.05 | 2 | Partially Supported | Major | High |
| D-07 | Dulong-Petit | 1 | Supported | none | High |
| D-08 | Debye fit γ, θD | 1 | Supported | none | Medium |
| D-09 | ΔC/γnTc = 1.61 | 1 | Supported | none | Medium |
| D-10 | Cel s-wave, 4.05 | 2 | Partially Supported | Major | Medium |
| E-01 | Table I consistent, strong coupling | 2 | Partially Supported | Major | Medium |
| E-02 | strongly coupled | 2 | Partially Supported | Major | Medium |
| E-03 | fully gapped isotropic s-wave (title) | 2 | Partially Supported | Major | Medium |
| E-04 | type-II, BCS-like, phonon-mediated | 2 | Supported | none | Medium |
| E-05 | dirty limit | 2 | Unsupported | Major | High |
| F-01 | "ongoing debate" | 1 | Partially Supported | Minor | Medium |
| F-02 | P63/mmc centrosymmetric nonsymmorphic | 1 | Supported | none | High |
| F-03 | what [24] showed | 1 | Supported | none | High |
| F-04 | single gap rather than multiband | 2 | Unsupported | Major | Medium |
| F-05 | 4.05 agrees with other families | 1 | Unsupported | Cosmetic | Low |
| F-06 | significance, scope | 1 | Supported | none | Medium |

Counts: 17 Supported, 14 Partially Supported, 9 Unsupported, 7 Contradicted, 1 Cannot Evaluate (48 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kuang et al., Adv. Mater. 33, 2103257 (2021) [paper's ref 24] | full_text | confirmed |
| C-002 | Lei et al., Mater. Today Phys. 46, 101505 (2024) [ref 29] | metadata | unverified |
| C-003 | Prozorov and Kogan, Rep. Prog. Phys. 74, 124505 (2011) | full_text | confirmed |
| C-004 | Prozorov and Giannetta, Supercond. Sci. Technol. 19, R41 (2006) | full_text | confirmed |
| C-005 | Johnston, Supercond. Sci. Technol. 26, 115011 (2013) | full_text | confirmed |
| C-006 | Padamsee et al., J. Low Temp. Phys. 12 (1973) [ref 32] | metadata | unverified |
| C-007 | Iwaya et al., Nat. Commun. 8 (2017) [ref 25] | metadata | unverified |
| C-008 | Powell et al., Nat. Commun. 16, 291 (2025) [ref 26] | metadata | unverified |
| C-009 | Aharoni, J. Appl. Phys. 83, 3432 (1998) [ref 27] | metadata | unverified |
| C-010 | Chen et al., Phys. Rev. B 101, 054514 (2020) [ref 34] | metadata | unverified |
| C-011 | Yang et al., Phys. Rev. B 106, 224501 (2022) [ref 35] | metadata | unverified |
| C-012 | Hiroi et al., Phys. Rev. B 76, 014523 (2007) [ref 37] | metadata | unverified |
| C-013 | Yadav et al., Phys. Rev. B 110, 054515 (2024) [ref 12] | metadata | unverified |
| C-014 | Carbotte, Rev. Mod. Phys. 62, 1027 (1990) [ref 13] | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Fig. 2 (air-exposure magnetization) was not supplied and is not on arXiv; A-03 is Cannot Evaluate.
- [29] Lei et al. could not be read (publisher page returned no text; the open-access preprint host is not reachable from this session). Values attributed to it were not checked.
- References [12], [13], [25]-[27], [32], [34], [35], [37] were checked as records only; statements about what they contain rest on their titles and are flagged as such.
- [24] was read as the arXiv preprint, not the published version.
- No raw data were available; values were read from figures at 100-250 dpi. The λ(0)-sensitivity and power-law tests used synthetic data generated from the paper's own fitted curves, not the measured points; they show what the analysis can and cannot distinguish, not what the true values are.
- The whole review was run by one model in one agent, without sub-agents and without a human check.
