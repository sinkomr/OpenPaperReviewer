# Review of "Evidence for an Intrinsic Full Superconducting Gap with Finite In-Gap Spectral Weight in Kagome CsV3Sb5"

| | |
|---|---|
| Paper | arXiv:2612.16812v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports STM spectra of CsV3Sb5: a flat-bottomed gap in high-RRR crystals with a residual conductance of 4.5%, a gap that stays open at Sb vacancies, a more sloped spectrum with a 17% floor in a lower-RRR batch, and no detected 4×4 charge order. The measurements as plotted hold up: the quoted spectral numbers were reproduced from the curves in the PDF. The interpretation goes further than the data in one main respect. A finite floor of unexplained origin remains, so a fully open and intrinsic gap is not demonstrated. Earlier STM work on the same compound saw U-shaped spectra with a flat floor and read them as gapless states; the paper cites the two most direct reports only for other points.

**In plain language.** The authors looked at how easily electrons can tunnel into this superconductor at very low temperature. There is a deep dip where a superconductor should block tunnelling, but it does not reach zero. The shape argues against one kind of "hole" in the superconducting gap, yet something still conducts, and the paper cannot say what. A separate search for a patterned version of superconductivity found nothing above its stated noise limit.

## 2. What the paper establishes

- A representative high-RRR spectrum is flat-bottomed with a floor of about 4–6% (B-01), with a 0.29 mV peak and a 0.47 mV shoulder (B-05).
- At the one vacancy pair shown, the gap stays open, no new in-gap state appears, and the shoulder is suppressed within about a nanometre (C-01, C-02, C-03, C-06). Re-running the stated shoulder procedure on the plotted curves reproduces the numbers, given a smoothing window of 30–40 µeV (the width is not stated).
- The lower-RRR spectrum has a 17% floor and the same peak energy (D-01, D-02), and that batch has about ten times more vacancies (A-01, A-04).
- No amplitude at the tested 4×4 wave vectors exceeds the stated noise criterion (E-02), with thresholds that apply to coherent order (E-03), and limits of the null are stated (E-05).
- The literature statements checked match their sources (E-01, E-07, F-01 to F-04).

The injection test and explicit noise level are a sound way to report a null.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: A floor of unknown origin does not allow "fully open", "nodeless" or "intrinsic full gap" (B-02, B-03, B-04)

The spectrum of Fig. 2(d) keeps about 4.6% of its normal-state conductance at zero bias, flat to ±0.05 mV. Thermal smearing cannot produce this, the instrumental broadening is not measured (A-02), and the paper states that the spectra cannot determine its origin (p. 5). A flat floor is compatible with a full gap plus an added channel, and also with gapless states. Deng et al. (Nature 632, 775) observed a U-shaped gap with flat residual states in CsV3Sb5 and KV3Sb5 and read them as Bogoliubov Fermi arcs [C-002]; Song et al. report the same shape at RRR 290 [C-004]; Xu et al. inferred nodes from their residual conductance [C-001]. ARPES reports a gap of about 0.1 meV, a possible node, on one vanadium sheet [C-010], which the Sb-surface junction may weight weakly (speculation; no matrix-element estimate exists in the paper).

What holds: there is no V-shaped, node-like rise in the signal that dominates tunnelling, consistent with bulk probes that find a nodeless gap [C-007, C-008]. To resolve: zero-energy maps and quasiparticle interference on the high-RRR surface, or a calibrated broadening fit that accounts for the whole floor.

#### I-2: The sample comparison rests on unshown replication and confounded batches (A-03, D-03)

Five samples and several regions are mentioned, but one representative spectrum per batch is shown, without counts of spectra or regions or any spread. The V shape is reported for one lower-RRR sample (p. 5). The batches differ in growth recipe as well as disorder. Xu et al. saw both line shapes on one surface [C-001]. The caution that a sloped spectrum need not mean intrinsic nodes is reasonable; the comparison does not show what causes it, or explain other groups' crystals. To resolve: floor and line shape for every sample and region, plotted against local vacancy density.

## 4. Minor and cosmetic points

- Energy resolution of 20 µeV is stated without a reference spectrum (A-02).
- The Cs-adatom comparison is described but not shown (C-07).
- The orbital-weight explanations for the vacancy contrast and shoulder suppression are untested (C-04, C-05).
- The detection thresholds come from coherent sinusoids at exact wave vectors; short-range or domain order was not injected, no drift correction is described and the nine thresholds are not listed (E-03).
- The PDW signatures reported earlier are modulations of the gap and coherence peaks, which were not mapped (E-04).
- Fig. 4(c) has a narrow maximum at 3/4 QBragg in the topograph (about four times the neighbouring median) that the text does not discuss. It appears along only one of the two tested directions in the Fourier panel, so it is not bidirectional order; a sentence on it would help (E-02).
- The "±0.15 mV" maps use Vrms = 100 µV, a ±141 µV excursion, so they average most of the gap (E-02).
- No +0.15 mV map or transform is shown.
- "4.5%" is near the low end of the plotted high-RRR values; the line cut gives 4.8–6.3% between vacancies and 4.2% on them (B-01).
- The lower-RRR bottom is rounded, not linear (D-01); this favours the paper's reading and is worth saying.
- No data or code statement.

## 6. References

[30], [31], [38], [40], [41], [29], [33], [35] support the statements they are cited for. [32] is cited only as a line-shape report though its reading of a U-shaped floor bears directly on the main claim. [27] quotes ξab = 20.3 nm from other data and does not measure it. Identifiers for all 46 references were looked up (one, [2], confirmed through OpenAlex); no notices were reported. References not listed in Appendix B were not opened beyond their records.

## 7. Methods

Small lock-in modulation and dense spectra resolve the gap bottom; the shoulder procedure is reproducible; the null search states a noise criterion and tests it by injection. The shoulder result depends somewhat on the unstated smoothing. Gaps: no resolution calibration, one representative spectrum per batch, batch confounding, coherent-only injection, large modulation on maps, no drift correction described, no data statement.

## 8. What would settle the open questions

Smallest set for the Major findings (there are no Critical ones): items 1–3.

1. Zero-energy conductance maps and quasiparticle interference on a high-RRR surface.
2. A reference-superconductor spectrum fixing electron temperature and broadening.
3. Spectra from all five samples against local vacancy density.
4. Injection tests with finite correlation length after drift correction.
5. A superconducting-gap map over the Fig. 3 field.
6. The Cs-rich and Cs-free spectra.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: flat U-shaped spectrum, 4.5% floor | established |
| B-02: fully open gap demonstrated | established in part |
| B-03: nodeless gap in clean CsV3Sb5 | established in part |
| B-04: intrinsic full gap with finite in-gap weight | established in part |
| C-01: gap open, shoulder suppressed at vacancies | established |
| D-01: lower-RRR line shape, 17%, same peak | established |
| E-02: no 4×4 signature detected | established |
| E-03: thresholds 0.3–0.6 × 2×2 CDW | established (for coherent order) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | RRR of the two growth batches | 1 | Supported | none | High |
| A-02 | Energy resolution | 2 | Unsupported | Minor | High |
| A-03 | Reproducibility across samples | 2 | Unsupported | Major | High |
| A-04 | Vacancy densities | 1 | Supported | none | Medium |
| B-01 | U-shaped spectrum with 4.5% floor | 2 | Supported | none | High |
| B-02 | Fully open gap demonstrated | 2 | Partially Supported | Major | Medium |
| B-03 | Nodeless gap in clean CsV3Sb5 | 2 | Partially Supported | Major | Medium |
| B-04 | Title: intrinsic full gap with finite in-gap weight | 2 | Partially Supported | Major | Medium |
| B-05 | Coherence peak and shoulder | 1 | Supported | none | High |
| B-06 | Origin of the floor not determined | 1 | Supported | none | High |
| C-01 | Gap stays open at Sb vacancies; shoulder suppressed | 2 | Supported | none | Medium |
| C-02 | Size and range of the shoulder suppression | 2 | Supported | none | Medium |
| C-03 | Coherence peaks at vacancies | 1 | Supported | none | High |
| C-04 | Pz tunnelling explanation | 2 | Partially Supported | Minor | Medium |
| C-05 | Cause of the vacancy contrast | 1 | Unsupported | Minor | Medium |
| C-06 | No in-gap states at isolated vacancies | 2 | Supported | none | Medium |
| C-07 | Cs adatoms do not alter the gap | 1 | Unsupported | Minor | High |
| D-01 | Lower-RRR spectrum | 2 | Supported | none | Medium |
| D-02 | Coherence-peak separation | 1 | Supported | none | High |
| D-03 | Sample dependence removes the case for nodes | 2 | Partially Supported | Major | Medium |
| E-01 | PDW can induce 4x4 charge order | 1 | Supported | none | Medium |
| E-02 | No bidirectional 4x4 signature detected | 2 | Supported | none | Medium |
| E-03 | Detection thresholds | 2 | Supported | none | Medium |
| E-04 | What counts as a PDW signature | 2 | Partially Supported | Minor | Medium |
| E-05 | Stated limits of the null | 1 | Supported | none | High |
| E-06 | Unidirectional 4a0 modulation | 1 | Supported | none | High |
| E-07 | Greenberg comparison | 1 | Supported | none | High |
| F-01 | Bulk probes support nodeless gap | 1 | Supported | none | Medium |
| F-02 | Electron irradiation | 1 | Supported | none | High |
| F-03 | Xu et al. line shapes and vacancy | 1 | Supported | none | High |
| F-04 | Low-energy quasiparticles and anisotropy | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | H.-S. Xu et al., Multiband superconductivity with sign-preserving order parameter in kagome superconductor CsV3Sb5, Phys. Rev. Lett. 127, 187004 (2021) | full_text | confirmed |
| C-002 | H. Deng et al., Chiral kagome superconductivity modulations with residual Fermi arcs, Nature 632, 775 (2024) | full_text | confirmed |
| C-003 | H. Chen et al., Roton pair density wave in a strong-coupling kagome superconductor, Nature 599, 222 (2021) | full_text | confirmed |
| C-004 | W. Song et al., Switchable chiral pair density wave in pure CsV3Sb5, Phys. Rev. B 113, 125127 (2026) | full_text | confirmed |
| C-005 | J.-T. Jin et al., Interplay between pair density wave and a nested Fermi surface, Phys. Rev. Lett. 129, 167001 (2022) | full_text | confirmed |
| C-006 | A. G. Greenberg et al., Momentum structure of superconductivity and sublattice effects from quasiparticle interference in CsV3Sb5 (2026) | full_text | confirmed |
| C-007 | M. J. Grant et al., Superconducting energy gap structure of CsV3Sb5 from magnetic penetration depth measurements, J. Phys.: Condens. Matter 37, 065601 (2025) | full_text | confirmed |
| C-008 | M. Roppongi et al., Bulk evidence of anisotropic s-wave pairing with no sign change in the kagome superconductor CsV3Sb5, Nat. Commun. 14, 667 (2023) | full_text | confirmed |
| C-009 | C. C. Zhao et al., Ultralow-temperature heat transport evidence for residual density of states in the superconducting state of CsV3Sb5, Chin. Phys. Lett. 41, 127303 (2024) | full_text | confirmed |
| C-010 | A. Mine et al., Observation of Fermi-surface-dependent anisotropic Cooper pairing in kagome superconductor CsV3Sb5, Commun. Mater. 6, 276 (2025) | full_text | confirmed |
| C-012 | C. Mu et al., s-wave superconductivity in kagome metal CsV3Sb5 revealed by 121/123Sb NQR and 51V NMR measurements, Chin. Phys. Lett. 38, 077402 (2021) | abstract | confirmed |
| C-013 | W. Duan et al., Nodeless superconductivity in the kagome metal CsV3Sb5, Sci. China Phys. Mech. Astron. 64, 107462 (2021) | abstract | confirmed |
| C-014 | R. Gupta et al., Microscopic evidence for anisotropic multigap superconductivity in the CsV3Sb5 kagome superconductor, npj Quantum Mater. 7, 49 (2022) | abstract | confirmed |
| C-015 | Z. Shan et al., Muon spin relaxation study of the layered kagome superconductor CsV3Sb5, Phys. Rev. Research 4, 033145 (2022) | abstract | confirmed |
| C-016 | W. Zhang et al., Nodeless superconductivity in kagome metal CsV3Sb5 with and without time reversal symmetry breaking, Nano Lett. 23, 872 (2023) | abstract | confirmed |
| C-017 | A. R. Kaczmarek et al., Direct comparison of magnetic penetration depth in kagome superconductors AV3Sb5 (A=Cs, K, Rb), Phys. Rev. Materials 9, 074802 (2025) | abstract | confirmed |
| C-018 | M. S. Hossain et al., Unconventional gapping behaviour in a kagome superconductor, Nat. Phys. 21, 556 (2025) | full_text | confirmed |
| C-019 | Y.-Q. Zhao et al., Evidence of a strongly anisotropic superconducting gap in kagome superconductor CsV3Sb5: A study of directional point-contact Andreev reflection spectroscopy, Chin. Phys. B 35, 057405 (2026) | abstract | confirmed |
| C-020 | X. Han et al., Nat. Nanotechnol. 20, 1017 (2025) | full_text | confirmed |

## Appendix C: Limits of this review

- No raw data; only the spectra and linecuts could be checked, from the PDF's vector paths, and one Fourier panel from the embedded raster.
- Outside sources were read by targeted search, several as arXiv versions, not the journal versions; C-012 to C-017 and C-019 at abstract level (abstracts from OpenAlex or Crossref).
- References [42]–[44], [28] and the background references were not relied on for any verdict and are not verified beyond records.
- Phases 0 to 6 ran in one context.
