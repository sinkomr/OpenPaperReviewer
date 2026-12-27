# Review of "Polymer Dynamics in Low-cis Polybutadiene Probed by Diamagnetic Muon Spin Relaxation: Molecular Weight Dependence"

| | |
|---|---|
| Paper | arXiv:2612.16162, v1 (10 Dec 2026) |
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

The paper measures diamagnetic-muon spin relaxation in four amorphous polybutadiene samples (Mn = 0.45k–3.3M Da) and reports three headline results: the low-temperature nuclear dipolar linewidth Λ is larger in shorter chains, read as denser local packing; the motional-narrowing onset T* rises from about 100 K to 150 K as Mn falls, opposite to Tg; and an empirical multi-mode analysis of the fluctuation rate separates a broad elemental (E) mode present at all Mn from Johari-Goldstein (JG) modes that dominate short chains. The T* result and its contrast with Tg are well supported by the raw data (D-01, D-02). The linewidth trend holds only in a narrower form: one sample (3.3M, from a different supplier) is lower, and the three shorter samples do not differ significantly (C-01). The packing interpretation (C-03) and the energy-barrier mechanism (D-05) are not established: the implied ≈1.8-fold local proton density is not reconciled with the paper's own density and free-volume reasoning, ordinary alternatives are untested, and the paper's own fitted barriers do not rise with decreasing Mn. The mode analysis rests on an empirical mapping not validated for this case, and the paper's Table III contradicts two statements made from it (B-06, E-05).

**In plain language.** The authors use implanted muons as tiny magnetic probes inside rubber-like polybutadiene of different chain lengths. They find clearly that the temperature at which molecular motion becomes visible to the muons rises for shorter chains, although the usual glass-transition temperature falls. Their claim that short chains pack much more tightly rests mainly on one long-chain sample looking different from the others and would require a density change far larger than seems plausible; it has not been checked by any direct density or structure measurement. Their separation of the motions into two named types depends on a fitting model whose results are not fully self-consistent.

## 2. What the paper establishes

- **T* rises as Mn falls (D-01), opposite to Tg for Mn ≤ 33k (D-02).** T* ≈ 100, 110, 120 and 150 K for 3.3M, 32.5k, 1.9k and 0.45k; the ordering is visible in the raw Λeff(T) points of Fig. 3(b), not only in the fitted curves, while DSC Tg rises from 165 to 180 K over the same range. Both empirical fits, Eq. (15) for Tg and Eq. (17) for T*, recompute to within a few kelvin (D-03, D-04).
- **Basic μSR bookkeeping is sound.** The diamagnetic yield of 34 % recomputes from the stated asymmetries (A-04); the background asymmetry is quoted; the TF cross-check of the diamagnetic fraction is shown (A-11); LF series at each temperature constrain the fluctuation rate (Topic 1).
- **The fitted end-point linewidths** (0.45 MHz for 3.3M, 0.80 MHz for 0.45k) match the figures (C-02), and the stated fixed prefactor is close to the E-process value of the authors' earlier work (B-04, [C-001]).
- **The free-volume arithmetic** (θ ≈ 3.7 Å³ from K, ρ and the Simha-Boyer rule) is correct (D-06, [C-006]).
- **Sample description** is adequate as a list (A-01–A-03), and the paper states its fixed parameters and assumptions openly (B-04, B-05), which makes the gaps identifiable.
- The paper also establishes, in narrower form: a smaller Λ in the 3.3M sample than in the three shorter-chain samples (C-01); a broad low-temperature νeff component in all samples (E-01); a νeff peak near 175–200 K in the two shortest-chain samples, absent in 33k (E-04, E-08); and that the μSR onset temperature does not follow Tg (F-04).

## 3. Main problems

### 3.1 Critical

**Local packing is not shown (C-03; also C-01, C-04, C-05, A-09, A-10).** The abstract's "direct microscopic evidence" of enhanced packing rests on Λ at low temperature. (i) Fig. 4(a) is non-monotonic: Λ ≈ 0.80, 0.60, 0.76, 0.47 MHz for 0.45k, 1.9k, 32.5k, 3.3M; only the 3.3M sample is distinct, and it differs in supplier and dispersity (Table I), and its lowest point (90 K) is just below its T* (100 K). (ii) The paper's own 0.83 distance factor implies a ≈1.8-fold local proton density in the 0.45k liquid; since the muon can sit on any monomer, this is a bulk change, yet Sec. V uses ρ ≈ 0.95 g/cm³ for all samples and the Fox-Flory picture predicts more free volume for short chains. (iii) The intra-chain reference Λintra ≈ 0.196 MHz is not derived, and the model switches between an r^-6 second moment (Eq. 14) and r^-3 scaling (C-04); an order-of-magnitude estimate (A-10) suggests inter-chain protons at ≥ 0.3 nm cannot give 4–16 times the intra-chain second moment at ordinary proton density. (iv) Alternatives are untested: sample source and additives, microstructure (vinyl 8–15 %), end groups, Mu+ site distribution, dissolved O2 in the liquid samples. Would resolve: density or X-ray/neutron S(Q) measurements on the same samples plus a computed Λ for realistic structures; a matched sample series below 70 K.

**The barrier mechanism for T* is not supported by the paper's own fits (D-05).** Table III gives E_E = 0.125–0.117 eV and E_JG = 0.172–0.173 eV for 3.3M, 33k and 2k (0.196 eV for 0.5k only); from νeff, E0 = 0.051–0.076 eV and E1 = 0.217–0.262 eV with no trend toward short chains. What changes with Mn is the mode weight Φ, as the paper itself notes for Fig. 4(d). The packing cause depends on C-03. Would resolve: barriers with uncertainties for each sample showing a systematic rise as Mn falls, plus the packing measurement above.

### 3.2 Major

- **The analysis framework is extrapolated beyond its validation (B-02, B-03).** [C-002] validates the effective-parameter mapping for a Gaussian KT function with one fluctuating mode; this paper applies it to the Lorentzian KT with up to three modes and a distribution of barriers, with no simulation benchmark. Good LKT fits (Fig. 2, one sample at 160 K) do not show that LKT approximates G^EA (B-01).
- **The two analyses of the same data disagree (B-06, B-07).** E_JG from Λeff (0.17–0.20 eV) is lower than Em from νeff (0.22–0.32 eV) in every sample, and the implied JG rates at 200 K differ by two to six orders of magnitude, contrary to the stated equivalence. Eq. (10) as printed gives an apparent energy below E0 (negative for 0.5k below 131 K), so the stated correspondence of E0 ≈ 0.05–0.08 eV with E_E ≈ 0.12 eV, and the m = 0 contribution to νeff at 100–150 K, cannot be reproduced (E-01).
- **Statements contradicted by Table III (E-05).** "E process fluctuations dominate" in 3.3M is cited to ΦE ≈ 0.42; Table III and Fig. 4(d) give ΦJG = 0.576. The JG weight is non-monotonic in Mn (0.58, 0.08, 0.96, 1.00), which weakens "JG emerges predominantly in the shorter-chain regime" (E-04).
- **Mode assignment and energies are assumptions (B-05, E-04, E-09).** Every mode above 0.118 eV is "presumed" JG; α relaxation (the short-chain peaks lie near Tg), vinyl side-group and chain-end motions are not considered. With ν0 fixed at 10^12 s^-1, Em restates the peak temperature; no sensitivity test. "Highly cooperative" is not measured; "multiple" applies to 0.5k only, where the JG Λp uncertainties exceed the values.
- **Significance (F-01).** "Unique capability ... to unravel spatial and temporal correlation" is established only in the narrower sense that diamagnetic μSR detects Mn-dependent changes in linewidth and onset temperature.

## 4. Minor and cosmetic points

- A-08: DFT predicts a 13 % cis/trans difference in the Mu-radical hyperfine constant that the measurements do not show; the extension to Mu+ is an analogy.
- A-05, A-06, A-07: the PBH-P yield and the Mu+ DFT result are not in the main text of [6]; the PBL-3.3M HTF data are "not shown".
- B-01: no comparison of Lorentzian and Gaussian KT; one raw-spectrum set only.
- B-08: the Ad dip near T* (up to half the signal) is explained but not tested.
- C-07: the Eq. (18) fit to four scattered points; the text's "cage size inversely proportional to Mn^β" disagrees with Eq. (18).
- D-06: the polystyrene θ ≃ 45 Å³ has no citation; θ uncertainty not propagated.
- D-07, D-08, E-03, E-07, F-02: interpretive statements argued, not tested.
- E-02, E-06: no uncertainties for E0, Ed, Φα; "sharp peaks" are defined by one to three points.
- E-08: the 3.3M high-temperature feature rests on large error bars.
- E-10: [6] did not test a distribution of barriers in high-cis PB.
- Cosmetic: PM3 and PM7 both named for the same geometry step; TF field given as ≈20, 20–30 and 30 Oe; Fig. 3 caption cites Eqs. (5)–(6) while the text uses Eq. (8); Eq. (14) omits the physical prefactors; "MHz" used for relaxation rates; reference [9] has no year; data said to span 50–320 K but plotted from about 90 K.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- [6] Takeshita et al. 2025 [C-001], full text of the arXiv version: supports in part. It gives the E-process energy (mean 0.117 eV) and prefactor (about 3 × 10^12 s^-1) used here; the 35/65 % yields and the Mu+ DFT result were not found in its main text (its SM was not read), and it did not test a distribution of barriers.
- [9] Kadono, arXiv:2610.16006 [C-002], full text: supports in part. It validates the empirical mapping for a Gaussian single-mode case only.
- [25] Fetters et al. 1994 [C-003]: could not access (metadata only); the Me ≈ 2k Da value is unverified. [26] not reached.
- [3] Kanaya et al. 2014 [C-004], abstract: reports a JG process in PB; whether it gives an E-process energy could not be checked.
- [27] Fox and Flory 1950 [C-005] and [29] Simha and Boyer 1962 [C-006], abstracts: support their uses (1/Mn form; K1 = 0.113).
- Not read: [8], [24] (method bases for G^EA and Λ ≡ Δ), [10]–[16] (prior polymer μSR, F-03).
- Record notices: [14] has a corrigendum (which is the paper's own [15]); [21] has an erratum (J. Appl. Phys. 137, 049901 (2025)); neither affects the claims.

## 7. Methods

- Topic 1, μSR measurement: sound basics (LF series, background, TF check); low-temperature data missing and facility per data set not stated.
- Topic 2, samples: one sample per Mn from three suppliers, differing in dispersity, microstructure and probably end groups; the main confound for C-01 and C-03.
- Topic 3, EA mapping: not validated for the case used; internal inconsistencies between Λeff and νeff analyses; many free parameters, several without uncertainties.
- Topic 4, linewidth as structural probe: Λintra not derived; inconsistent r^-6/r^-3 scaling; implied density change not checked.
- Topic 5, T*: sound; ordering visible in raw data.
- Topic 6, calorimetry: fits recompute; DSC procedure not given.
- Topic 7, DFT: adequate for radical hyperfine parameters; nothing computed for Mu+ dipolar fields.
- Topic 8, statistics and availability: incomplete uncertainties, no residuals, no data or code statement.

## 8. What would settle the open questions

1. **(Critical, smallest set)** Bulk density or X-ray/neutron S(Q) inter-chain peak on the same four samples, plus a computed Λ (intra and inter, on the fitted normalization) for realistic amorphous PB structures with Mu+ bonded — settles C-03, A-09, A-10, C-04.
2. **(Critical, smallest set)** A matched sample series (one synthesis route, same end groups and microstructure, two samples per Mn) measured below 70 K — settles whether the Λ trend (C-01) is a chain-length effect; with item 1 it also tests D-05.
3. **(Critical, smallest set)** Fitted barriers with uncertainties per sample, showing whether any rises as Mn falls — settles D-05.
4. A simulation benchmark of Eqs. (5)–(11) for the Lorentzian multi-mode case, and a joint fit of Λeff and νeff with shared parameters — settles B-02, B-03, B-06, B-07, E-01.
5. Em as a function of the fixed prefactor, and a model-comparison test of the number of modes — settles E-04, E-06, E-09.
6. An independent relaxation map (dielectric or neutron) of the same samples — identifies the 175–200 K process (B-05, E-04).
7. Correction of the ΦE statement for 3.3M (E-05) and of the minor inconsistencies listed in Section 4.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: LKT with the empirical EA mapping approximates G^EA | established in part |
| C-01: Λ at low T increases with decreasing Mn | established in part |
| C-03: direct evidence of enhanced local packing in short chains | not established |
| D-01: T* rises from ≈100 K to 150 K as Mn decreases | established |
| D-02: T* trend opposite to Tg for Mn ≤ 33k | established |
| D-05: higher energy barrier from denser packing explains T* | not established |
| E-01: broad E-process mode persists at all Mn | established in part |
| E-04: cooperative multiple JG modes emerge mainly in short chains | established in part |
| F-01: unique capability of μSR for spatial and temporal correlation | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Four samples, Mn 0.45k-3.3M Da | 1 | Supported | none | High |
| A-02 | Low-cis PB fully amorphous | 1 | Supported | none | Medium |
| A-03 | Tg by DSC (Table I) | 1 | Supported | none | Medium |
| A-04 | Diamagnetic yield 34 % | 1 | Supported | none | High |
| A-05 | Same yield as high-cis PB | 1 | Cannot Evaluate | Minor | Medium |
| A-06 | Mu+ forms covalent C-Mu bond [6] | 1 | Cannot Evaluate | Minor | Low |
| A-07 | Same hyperfine A in PBH-P and PBL-3.3M | 1 | Cannot Evaluate | Minor | Medium |
| A-08 | Cis/trans radicals alike, so Mu+ alike | 2 | Partially Supported | Minor | Medium |
| A-09 | Lambda_intra = 0.196 MHz | 2 | Unsupported | Major | Medium |
| A-10 | Lambda >= 0.45 MHz shows inter-chain protons sensed | 2 | Unsupported | Major | Medium |
| A-11 | TF cross-check of Mu+ asymmetry | 1 | Supported | none | Medium |
| B-01 | LKT fits imply Lorentzian n(H) | 2 | Partially Supported | Minor | Medium |
| B-02 | LKT approximates G^EA | 2 | Partially Supported | Major | Medium |
| B-03 | Multi-mode generalization Eqs. (4)-(7) | 2 | Unsupported | Major | Medium |
| B-04 | nu0 fixed at 10^12 s^-1 | 1 | Supported | none | Medium |
| B-05 | 0.118 eV mode is E; higher modes JG | 2 | Partially Supported | Major | Medium |
| B-06 | E_JG(Lambda_eff) = mean Em(nu_eff) | 2 | Contradicted | Major | High |
| B-07 | E0 with Ed corresponds to E_E 0.12 eV | 2 | Unsupported | Major | Medium |
| B-08 | Ad dip from signal counted in Af | 1 | Partially Supported | Minor | Medium |
| C-01 | Lambda rises with decreasing Mn | 2 | Partially Supported | Major | Medium |
| C-02 | Lambda 0.45 to 0.80 MHz | 2 | Supported | none | Medium |
| C-03 | Direct evidence of denser local packing | 3 | Unsupported | Critical | Medium |
| C-04 | Inter-chain distance reduced by 0.83 | 2 | Unsupported | Major | Medium |
| C-05 | Entanglement voids; short chains pack tightly | 2 | Unsupported | Major | Medium |
| C-06 | Me about 2k Da [25, 26] | 1 | Cannot Evaluate | Minor | Low |
| C-07 | Eq. (18) fit, beta = 0.07(1) | 1 | Partially Supported | Minor | Medium |
| D-01 | T* 100 to 150 K as Mn decreases | 2 | Supported | none | Medium |
| D-02 | T* trend opposite to Tg | 2 | Supported | none | Medium |
| D-03 | Fox-Flory fit of Tg | 1 | Supported | none | Medium |
| D-04 | Eq. (17) fit of T* | 1 | Supported | none | Medium |
| D-05 | Higher barrier from packing explains T* | 2 | Unsupported | Critical | Medium |
| D-06 | theta about 4 A^3 vs 45 A^3 for PS | 1 | Partially Supported | Minor | Medium |
| D-07 | T* is onset of local motion in muSR window | 2 | Partially Supported | Minor | Medium |
| D-08 | T-infinity* is where E process predominates | 2 | Unsupported | Minor | Medium |
| E-01 | Broad E mode persists at all Mn | 2 | Partially Supported | Major | Medium |
| E-02 | E0, Ed nearly invariant | 2 | Partially Supported | Minor | Medium |
| E-03 | E process is intra-chain C-C motion | 2 | Unsupported | Minor | Medium |
| E-04 | Cooperative multiple JG modes in short chains | 2 | Partially Supported | Major | Medium |
| E-05 | E dominates in 3.3M (Phi_E 0.42) | 2 | Contradicted | Major | High |
| E-06 | JG modes dominate 2k, 0.5k | 2 | Partially Supported | Minor | Medium |
| E-07 | JG cooperative without entanglement pinning | 2 | Unsupported | Minor | Medium |
| E-08 | Peak diminishes in 33k, moves up in 3.3M | 1 | Partially Supported | Minor | Medium |
| E-09 | JG energies 0.22-0.32 eV | 2 | Partially Supported | Major | Medium |
| E-10 | E_E distribution from amorphous low-cis PB | 2 | Partially Supported | Minor | Medium |
| F-01 | Unique capability of muSR | 2 | Partially Supported | Major | Medium |
| F-02 | EA autocorrelation essential | 2 | Unsupported | Minor | Medium |
| F-03 | EA not used in earlier polymer muSR | 1 | Cannot Evaluate | Minor | Low |
| F-04 | Local dynamics may differ from Tg expectations | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Takeshita et al., Phys. Rev. B 111, 214208 (2025), doi:10.1103/lzc5-7n6x (read as arXiv:2506.05665v2) | full text | confirmed |
| C-002 | Kadono, arXiv:2610.16006 (v3, 2026) | full text | confirmed |
| C-003 | Fetters et al., Macromolecules 27, 4639 (1994), doi:10.1021/ma00095a001 | metadata | unverified |
| C-004 | Kanaya et al., J. Chem. Phys. 140, 144906 (2014), doi:10.1063/1.4869541 | abstract | confirmed |
| C-005 | Fox and Flory, J. Appl. Phys. 21, 581 (1950), doi:10.1063/1.1699711 | abstract | confirmed |
| C-006 | Simha and Boyer, J. Chem. Phys. 37, 1003 (1962), doi:10.1063/1.1733201 | abstract | confirmed |

## Appendix C: Limits of this review

- No supplementary material exists; the HTF-μSR data on PBL-3.3M are described as not shown (A-07).
- No raw time spectra beyond Fig. 2 and no fitted-parameter files were available; values were read from figures at 100–220 dpi.
- [25] (Me) was reached only as metadata and [26] not at all, so C-06 is Cannot Evaluate. [3], [27], [29] were read as abstracts only. The supplementary material of [6] was not read, so the yield and Mu+ DFT statements attributed to it (A-05, A-06) could not be checked. [8], [24] and [10]–[16] were not opened.
- No outside source on the density of PB as a function of Mn, or on JG relaxation rates of PB, was opened; the review's density and dipolar-sum arguments (A-10, C-03) use the paper's own numbers and the reviewer's order-of-magnitude estimate, shown in 07_verification.md.
- The run was automated; no person checked the review, and no sub-agents were available, so Phase 7 was done in the same context that wrote the review.
