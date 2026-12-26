# Review of "Superconducting ground state study of Cr-based equiatomic high-entropy alloy through µSR"

| | |
|---|---|
| Paper | arXiv:2608.21273v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a bcc Cr-V-Ti-Nb-Ta alloy that superconducts near 2.2-2.3 K, and uses µSR to argue for a BCS-like nodeless gap and no time-reversal symmetry breaking. The core µSR results hold: bulk type-II superconductivity, no sign of gap nodes, a gap ratio near 1.78, and no detectable spontaneous field. The weaker parts are around that core. The heat capacity shows only the start of an anomaly, not a pronounced jump. The critical-field discussion uses a slope that does not match the plotted data and concludes that Pauli limiting is negligible although the fields are near the Pauli value. The role of Cr magnetism, which frames the paper, is not measured, and the paper's own magnetization loop suggests no sizeable local moment.

**In plain language.** The measurements with muons make a reasonable case that this alloy is an ordinary kind of superconductor. Several numbers worked out from the other measurements do not agree with each other or with the graphs. The paper presents the alloy as a place to study magnetism together with superconductivity, but it does not show that the sample has magnetic moments.

## 2. What the paper establishes

- A bcc phase with near-equiatomic average composition (A-01, A-03).
- Resistive and magnetic transitions, with the resistive one higher and reasonably put down to a minority path (B-01, B-02, B-03); strong flux pinning (B-04, B-08).
- Bulk type-II superconductivity, carried by µSR and magnetization (B-05, C-06).
- A normal-state Debye-Sommerfeld analysis that reproduces on recalculation (D-04, D-05, D-06), with weak electron-phonon coupling (D-07), and a dirty-limit, strongly disordered metal (D-01, F-02).
- A TF-µSR study with raw spectra and field distributions, a clear low-temperature plateau, no sign of nodes (E-01) and Δ(0)/k_BT_c ≈ 1.78 (E-02).
- ZF spectra with no precession and unchanged parameters across T_c, which "suggests" preserved time-reversal symmetry (E-06, E-07, E-08).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Upper critical field and pair-breaking analysis (C-02, C-03, C-09, C-10, C-11)

- **Extrapolation.** The bulk value 3.79(8) T comes from magnetization points at T/T_c ≥ 0.925 and fields ≤ 0.3 T (Fig. 2(d)). The same points with a WHH slope give about 2.7 T.
- **Mixed transitions.** The 5.57 T value follows the resistive transition (about 2.9-3.1 K), which the paper calls possibly filamentary. It is compared with a Pauli field computed from the bulk T_c; with the resistive T_c the limit is 1.86 × 2.94 = 5.47 T.
- **Slope.** The orbital field 2.15 T uses T_c dH_c2/dT = -3.10 T. The points in Fig. 2(d), read from the figure's vector graphics, give about -6.1 T (resistivity) and -3.9 T (magnetization), so 4.2 and 2.7 T (WHH).
- **Conclusion.** "Negligible" Pauli effect is inferred from α_M = 0.70. With the plotted slopes α_M is about 0.9-1.1. The paper's suggestion of spin-orbit scattering from Ta could reduce paramagnetic limiting [C-013], but no rate is fitted.

What stands: a bulk H_c2(0) of roughly 2.7-3.8 T by model extrapolation, still a sizeable fraction of the Pauli value. Resolution: bulk H_c2(T) to low temperature and a WHH fit with α_M and spin-orbit scattering.

#### I-2: The role of Cr magnetism is not shown (G-02, G-04)

- No Cr-free or Cr-varied sample is measured, and the "non-Cr analog" is not named. One of the three works cited for Cr suppression is, by its title, a Cr-free alloy [35].
- The 1.8 K M-H loop has a normal-state slope of about 2.3 × 10⁻⁴ emu/mol, about twice the bare Pauli value from the paper's own density of states. Read from an inset, this is rough, but local moments of order 1 µ_B would give a signal about a hundred times larger. The one possible hint of electronic moments, the ZF rate Λ ≈ 0.107 µs⁻¹, is not assigned to Cr by the paper.
- Outside work does support a Cr effect: the Cr-free TiVNbTa has T_c ≈ 4.65 K [C-001]; Cr substitution suppresses T_c in related alloys [C-002, C-003]. Adding Cr also raises the electron count from 4.75 to 5.0 relative to TiVNbTa.

What stands: a Cr-containing disordered s-wave superconductor with a lower T_c than the Cr-free parent. Whether the cause is magnetic in this sample is open. Resolution: χ(T) with a Curie-Weiss analysis, and a Cr series.

## 4. Minor and cosmetic points

- No substantial specific-heat jump is shown (D-03): Fig. 3 has only the start of an anomaly (C/T about 10.4 mJ mol⁻¹ K⁻² at the lowest point near 1.95 K; a complete BCS transition would give about 18). Bulk superconductivity stands on magnetization and TF-µSR. C(T) to ³He temperatures would settle the size.
- R_H: the Fig. 1(c) inset slope gives about 9.7 × 10⁻¹¹ m³/C (n ≈ 6.4 × 10²⁸ m⁻³), not 1.27 × 10⁻¹⁰ (D-02); m*, v_F, l, ξ0 and T_F shift by up to about 30%, without changing dirty-limit or Uemura conclusions (F-01).
- H_c = 78 mT disagrees with 49.5 mT from γ_n and T_c and 44 mT from the µSR λ (C-07); Gi is then about 1.3 × 10⁻⁶, and its 1% uncertainty is not possible (C-08).
- The λ difference is more likely an H_c1 problem than a µSR one: pinning disorder would lower the apparent µSR λ [C-014], and the paper's transport numbers give about 500 nm (C-01, C-05, E-05).
- J_c = 1.2 × 10⁴ A/cm² is not "close to" 10⁵ (B-06). The comparison with [42] could not be checked (B-07). No H_irr criterion, and J_c does not vanish there (B-09).
- "Isotropic" is not tested by a powder single-gap fit (E-03); "confirming" time-reversal symmetry should be a bound of about 7 µT (E-09).
- The λ(0) uncertainty does not follow from σ_N = 0.27(6) µs⁻¹, probably a misprint (E-04).
- Uemura inequality for conventional superconductors is reversed (F-03).
- Random site occupancy and homogeneity are stated more firmly than the data allow (A-02, A-04).
- Spin-orbit enhancement of H_c2 is untested (C-12). A recent study of the same alloy family is not cited (G-03).
- Cosmetic: "Tc = 2.33(3) T" in Fig. 2(a); Fig. 4(b) inset labelled mT for values in gauss; Fig. 5 caption temperatures differ from text; δ missing in "Λ = 0.0023" sentence; panel references to Fig. 2 are scrambled; "Eq. (10)" for Eq. (11); γ_n 7.51(2) vs (3); λe-ph 0.525 vs 0.520; "32(7) ≫ l".

## 6. References

[40] supports its use. [36] is consistent with the plotted band. [16] supports the 10⁵ A/cm² threshold but not that the measured value is close to it. [34] supports Cr pair breaking in a different alloy family. [28], [35] and [42] could not be read. Sharma et al. (2026) was read as an abstract only.

## 7. Methods

Sound: synthesis with repeated remelting, routine XRD and EDS, the normal-state heat-capacity fit, and above all the TF-µSR measurement (suitable field, raw data shown, clear plateau). Gaps: critical-field criteria and temperature range, the specific-heat range, two-temperature ZF, no cross-check between λ and H_c estimates, and no data statement.

## 8. What would settle the open questions

1. Normal-state χ(T) on this sample, to find out whether Cr carries a moment.
2. C(T) below 1 K with an entropy balance.
3. Bulk H_c2(T) to low temperature, with the slope and criterion shown.
4. The raw Hall fit, and a recomputed Table I.
5. ZF Λ(T) at more temperatures with a stated field bound.
6. A Cr series, or a Cr-free control made the same way.

There are no Critical findings; items 1 and 3 address the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: bcc structure | established |
| B-02: T_c = 2.33(3) K | established |
| B-05: bulk type-II superconductivity | established |
| C-06: type-II | established |
| C-02, C-03, C-11: high H_c2 approaching the Pauli limit | established in part |
| D-07: weak electron-phonon coupling | established |
| E-01, E-02: nodeless gap near the BCS value | established |
| E-07, E-08: ZF suggests preserved time-reversal symmetry | established |
| G-02: lower T_c due to Cr pair breaking | established in part |
| G-04: platform for disorder-magnetism interplay | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | bcc structure | 1 | Supported |  | High |
| A-02 | random site occupancy | 1 | Partially Supported | Minor | High |
| A-03 | EDS composition | 1 | Supported |  | Medium |
| A-04 | homogeneity | 1 | Partially Supported | Minor | Medium |
| B-01 | resistive transition | 1 | Supported |  | High |
| B-02 | magnetic T_c | 1 | Supported |  | High |
| B-03 | filamentary explanation | 1 | Supported |  | High |
| B-04 | flux pinning | 1 | Supported |  | High |
| B-05 | bulk type-II superconductivity | 2 | Supported |  | Medium |
| B-06 | J_c against the technological threshold | 1 | Contradicted | Minor | High |
| B-07 | J_c comparison with another HEA | 1 | Cannot Evaluate | Minor | Low |
| B-08 | maximum pinning force | 1 | Supported |  | High |
| B-09 | irreversibility field | 1 | Partially Supported | Minor | Medium |
| C-01 | H_c1(0) | 1 | Partially Supported | Minor | Medium |
| C-02 | H_c2(0) from magnetization | 2 | Partially Supported | Major | High |
| C-03 | H_c2(0) from resistivity | 2 | Partially Supported | Major | High |
| C-04 | coherence length | 1 | Supported |  | High |
| C-05 | GL penetration depth from H_c1 | 1 | Partially Supported | Minor | Medium |
| C-06 | type-II | 1 | Supported |  | High |
| C-07 | thermodynamic critical field | 1 | Contradicted | Minor | High |
| C-08 | Ginzburg number | 1 | Partially Supported | Minor | High |
| C-09 | WHH orbital field | 2 | Contradicted | Major | High |
| C-10 | orbital pair breaking, Pauli negligible | 2 | Unsupported | Major | Medium |
| C-11 | high H_c2 approaching the Pauli limit | 2 | Partially Supported | Major | Medium |
| C-12 | proposed cause of the enhancement | 2 | Unsupported | Minor | High |
| D-01 | RRR | 1 | Supported |  | High |
| D-02 | Hall coefficient and carrier density | 1 | Contradicted | Minor | High |
| D-03 | specific-heat jump | 2 | Partially Supported | Minor | High |
| D-04 | C(T) fit parameters | 1 | Supported |  | High |
| D-05 | Debye temperature | 1 | Supported |  | High |
| D-06 | density of states | 1 | Supported |  | High |
| D-07 | electron-phonon coupling | 1 | Supported |  | High |
| E-01 | nodeless gap | 2 | Supported |  | Medium |
| E-02 | gap ratio | 2 | Supported |  | Medium |
| E-03 | isotropic s-wave | 2 | Partially Supported | Minor | Medium |
| E-04 | µSR penetration depth | 2 | Partially Supported | Minor | Medium |
| E-05 | why the two λ differ | 2 | Unsupported | Minor | Medium |
| E-06 | no long-range order | 1 | Supported |  | High |
| E-07 | ZF parameters unchanged | 2 | Supported |  | High |
| E-08 | ZF-µSR suggests preserved time-reversal symmetry | 2 | Supported |  | Medium |
| E-09 | "confirming" preserved time-reversal symmetry | 2 | Partially Supported | Minor | Medium |
| F-01 | effective mass | 1 | Partially Supported | Minor | High |
| F-02 | dirty limit | 1 | Supported |  | High |
| F-03 | Uemura classification | 1 | Contradicted | Minor | High |
| F-04 | outside the unconventional band | 1 | Supported |  | High |
| G-01 | magnetic impurities suppress T_c | 1 | Supported |  | High |
| G-02 | Cr lowers T_c by magnetic pair breaking | 2 | Partially Supported | Major | Medium |
| G-03 | unexplored | 2 | Partially Supported | Minor | Medium |
| G-04 | platform for disorder-magnetism interplay | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Li et al. 2023, TiVNbTa (arXiv:2308.15869) | full_text | confirmed |
| C-002 | Sharma et al. 2026 | abstract | confirmed |
| C-003 | Xiao et al. 2023 (arXiv:2302.06036) | full_text | confirmed |
| C-004 | Sarkar et al. 2022 | metadata | unverified |
| C-005 | Liu et al. 2021 | metadata | unverified |
| C-006 | Bianchi et al. 2001 (arXiv:cond-mat/0108081) | full_text | confirmed |
| C-007 | Kim et al. 2020 | metadata | unverified |
| C-008 | Jung et al. 2022 | full_text | confirmed |
| C-009 | Motla et al. 2021 (arXiv:2109.03368) | full_text | confirmed |
| C-010 | Ghosh et al. review (arXiv:2003.04357) | full_text | confirmed |
| C-011 | Klimczuk et al. 2007 (arXiv:0706.2177) | full_text | confirmed |
| C-012 | Rosa et al. 2014 (arXiv:1409.1287) | full_text | confirmed |
| C-013 | Werthamer, Helfand, Hohenberg 1966 | abstract | confirmed |
| C-014 | Brandt 1988 | abstract | confirmed |
| C-015 | Leung et al. 2022 (arXiv:2111.11013) | full_text | confirmed |
| C-016 | Sonier et al. 2000 | abstract | unverified |
| C-017 | Hsieh et al. 2018 | metadata | unverified |
| C-018 | Ding et al. 2022 | abstract | unverified |
| C-019 | Jangid et al. 2025 | abstract | unverified |
| C-020 | Motla et al. 2022 (arXiv:2112.02388) | abstract | unverified |
| C-021 | Fesenko et al. 1991 | metadata | unverified |

## Appendix C: Limits of this review

- Values read from figures (Hall slope, C/T, M-H slope) carry reading uncertainty; the M-H slope from a small inset is the roughest. The Fig. 2(d) points were taken from the vector graphics of the PDF.
- No raw data are available.
- [28], [35], [42] could not be read; Sharma et al. only as an abstract (publisher refused access). Sources on arXiv were read as preprints.
- [24], [25], [33], [38], [56] and [58] were not read (bibliographic record or abstract only); [45] and [57] were read as abstracts.
- A web search during this review listed a journal version of this paper (APS Open Science, DOI 10.1103/ft3z-h51w). It was not opened; the review is of arXiv v1.
- "Read" for long sources means the relevant passages were searched and read, not the whole document.
