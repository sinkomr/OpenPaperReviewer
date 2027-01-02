# Review of "Discovery of Quasi One Dimensional Superconductivity in PtPb3Bi"

| | |
|---|---|
| Paper | arXiv:2604.04653v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports superconductivity near 3 K in polycrystalline PtPb3Bi, with specific heat, magnetometry, transport, µSR and DFT. The superconductivity, its bulk type-II character, a nodeless gap and the absence of a detectable time-reversal-breaking field are supported. The quantitative transverse-field µSR analysis does not reproduce from its stated inputs: the plotted field dependence would need an upper critical field near 0.09 T, against the measured 1.43 T. The charge-density wave rests on a resistivity anomaly alone, and the "quasi-one-dimensional", nesting and topological-candidate statements go further than the calculations and polycrystal data shown.

**In plain language.** The material does superconduct, and the evidence that most of the sample takes part is good. Some of the finer numbers about how it superconducts do not agree with each other. Several of the more exciting descriptions of the material are suggestions that have not yet been tested.

## 2. What the paper establishes

- Superconductivity near 3 K seen by three probes (B-02), bulk by the specific-heat jump (B-03). An independent preprint reports the same on single crystals.
- A gap without nodes: electronic specific heat vanishes at low temperature (part of C-05). Coupling somewhat above weak-coupling BCS (C-02).
- No spontaneous field below Tc within µSR sensitivity (C-06).
- A strongly scattering normal state with low mobility and a mean free path far below the coherence length (D-01), far from the unconventional Uemura band (D-06).
- Bands steeper along kz than in plane in DFT, by a moderate amount (E-01).
- Orbital-limited upper critical field (B-08), higher than that of PtPb4 (B-09), and an A1g state as the natural candidate (F-02).

The dilution-temperature specific heat and the zero-field µSR null test are sound pieces of work.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The transverse-field µSR analysis is not consistent with its inputs (C-03, C-04, C-05)

SM Eq. 11 has σ ∝ (1−h)[1+1.21(1−√h)³]λ⁻² with h = H/HC2(T) [C-002]. With HC2(0) = 1.43 T, HC2(1.2 K) = 1.04 T, so σ should fall by only 10% from 12.5 to 30 mT. The data (Fig. S2a) and the drawn fits (Fig. 4b) fall by about 37%. Fitting Eq. 11 with HC2 free gives about 0.09 T and λ⁻² ≈ 1.13 µm⁻², the value plotted in Fig. 4c; with the measured HC2 the three fields give different λ⁻² (0.45–0.65 µm⁻² at 0.6 K). At 0.6 K the three points are also not fitted well by either curve. The lowest drawn curve (3.0 K) falls and then rises, which Eq. 11 cannot do. Either HC2 was treated as a free parameter and came out far from the measured value, or the drawn curves or data differ from what is described; a second gap or disorder effect could also steepen σ(H). The paper does not say.

The gap from λ⁻²(T), 2.27(4), is less certain than quoted. A refit gives the paper's Δ0 (about 0.58 meV) only with Tc = 2.87 K and an unexplained baseline, as the drawn curve has; with Tc = 3.01 K it gives 0.40–0.48 meV (Δ0/kBTc = 1.5–1.9). The uncertainty is about ±0.04–0.1 meV when scaled to the scatter and up to ±0.23 meV with the plotted error bars, not ±0.01. Separately, the specific-heat fit value 2.03 implies a jump of 1.89, not 1.64 [C-006]. The nodeless gap stands on specific heat; an isotropic single gap is not demonstrated.

![Field dependence of the muon relaxation rate against the vortex-lattice formula](figures/sigma_vs_field.png)

*Points read from Fig. S2(a) of Srivastava et al., arXiv:2604.04653v1 (reading uncertainty about 0.001 µs⁻¹); curves are this review's evaluation of the paper's Eq. 11. Redrawn; not a reproduction of the original figure.*

**Resolution.** State σN, HC2 and λ for each fit, refit with HC2 fixed to the measured value, and propagate errors into Δ0.

#### I-2: The charge-density wave is not identified (D-03)

Fig. 1b shows a hysteretic anomaly: a minimum near 280 K on cooling, a feature at about 330–390 K on warming, and curves still separate at 400 K. No diffraction, thermodynamic or spectroscopic data accompany it. Structural change, secondary phases, microcracking or annealing would also produce it. The anomaly stands; its identification as a CDW does not yet. Variable-temperature diffraction with repeated thermal cycling would decide.

#### I-3: "Quasi-one-dimensional" electronic behaviour is not shown (F-03)

The structure has chain-like units along c, and DFT bands are steeper along kz than in plane. The difference is moderate on reading the plots: slopes near the Fermi level differ by a factor of about 2 (each ±50%), and Fig. 3a has closed and tubular pockets as well as sheets. All measurements are on a polycrystal, so no anisotropy is measured. A DFT conductivity or plasma-frequency anisotropy, then single-crystal data, would settle it.

#### I-4: Nesting is asserted from contour shapes (E-03)

No susceptibility or nesting vector is computed. Flat segments appear on some kz slices only. χ(q) and phonon calculations would test the link to a CDW.

#### I-5: Topology and topological-superconductor candidacy (E-04, F-04)

The calculation shows one branch of Wannier centres crossing a reference line on kz = 0, for a band partition whose gap is shown only along symmetry lines; other planes and parity eigenvalues are not given, and the cell is the undistorted one. The measured bulk state looks conventional, and no surface measurement is reported. A plane-wide gap, parity check and then ARPES or STM would be needed.

## 4. Minor and cosmetic points

- A-01: PtPb3Bi has a 1978 structure report (ref. [46], cited by the paper), so the compound is not new.
- B-01: "observed here for the first time": Lesser et al., arXiv:2510.07373v2, posted 2 April 2026, four days before this v1, already report superconductivity near 3 K in PtPb3Bi [C-001]. Their v1 does not mention it, and the work appears concurrent.
- B-05, B-07: the Meissner line in Fig. 1d gives N ≈ 0.27, not the 0.45 behind HC1 = 2.09 mT, and Fig. 1c and the inset disagree at 1 mT. λ = 534.5 nm conflicts with about 930 nm from µSR.
- B-06: HC2(0) depends on model and data set (0.92–1.43 T); criterion unstated. The other report gives 0.667 T on a single crystal [C-001].
- D-02: le = 0.27 nm and kF le = 2.32 follow from the 0.62 mΩ cm of Fig. 1e; the 0.87 mΩ cm of Fig. 1b, which matches µ, gives 0.20 nm and 1.65.
- D-04, D-05, E-02: disorder-broadened CDW, strong correlations (the cited SrVO3 study [C-004] does not support it) and agreement of mobility with DFT are not established.
- A-02: no Rietveld agreement factors. B-04: a resistive width cannot confirm bulk superconductivity. C-07: Λ differs between 0.1 and 4 K by more than its bars. F-01: the exclusion of other pairing states should state its Fermi-surface assumption.
- C-08 (cosmetic): there is no BCS value of the electron–phonon constant.
- The beamtime DOI [38] names PtPb4; the supplement's reference note reads "[39? –64]".

## 6. References

Brandt (2003) supports the formula used. Xu et al. supports the PtPb4 comparison. Brahlek et al. does not support the correlation inference. Abrikosov (1983) and Matković and Schubert (1978) could not be read.

## 7. Methods

Sound: dilution-temperature specific heat, consistent Tc across probes, zero-field µSR null test, stated DFT settings, openness about the crystal impurity. Gaps: µSR field analysis, demagnetization, two resistivity values, HC2 criterion, CDW identification, scope of topology calculations, no data or code deposit.

## 8. What would settle the open questions

Smallest set for the main findings (there are no Critical ones):

1. Refit the µSR σ(H) with stated parameters and measured HC2 (I-1).
2. Variable-temperature diffraction across the anomaly (I-2).
3. DFT anisotropy, χ(q), and plane-wide gap with parities (I-3 to I-5).

Further: single crystals for anisotropy and HC2; ARPES or STM; sample dimensions for demagnetization; deposited data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: type-II superconductivity below 3.01 K | established |
| B-03: bulk superconductivity | established |
| C-05: fully gapped isotropic s-wave | established in part |
| C-06: time-reversal symmetry preserved | established |
| D-01: low mobility, diffusive transport | established |
| D-03: CDW at 280 K | established in part |
| E-01: strong kz, flatter in-plane dispersion | established |
| E-03: pronounced nesting | established in part |
| E-04: nontrivial band topology | established in part |
| F-03: new quasi-1D superconductor | established in part |
| F-04: topological superconductor candidate | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Compound is new | 1 | Contradicted | Minor | High |
| A-02 | Single phase P42/mnm | 1 | Partially Supported | Minor | Medium |
| A-03 | EDX composition | 1 | Supported | none | Medium |
| B-01 | First observation | 2 | Contradicted | Minor | High |
| B-02 | Type-II below 3.01 K | 2 | Supported | none | High |
| B-03 | Bulk superconductivity | 2 | Supported | none | High |
| B-04 | Resistive width confirms bulk | 1 | Unsupported | Minor | High |
| B-05 | HC1 = 2.09 mT | 2 | Partially Supported | Minor | Medium |
| B-06 | HC2 = 1.43 T | 2 | Partially Supported | Minor | High |
| B-07 | ξ, λ from GL | 2 | Unsupported | Minor | High |
| B-08 | Orbital limiting | 1 | Supported | none | High |
| B-09 | HC2 above PtPb4 | 1 | Supported | none | High |
| C-01 | s-wave Δ/kTc = 2.03 | 2 | Partially Supported | Minor | High |
| C-02 | Jump and λ_ep | 1 | Supported | none | Medium |
| C-03 | Brandt fits of σ(H) | 2 | Contradicted | Major | Medium |
| C-04 | µSR gap 2.27(4) | 2 | Partially Supported | Major | Medium |
| C-05 | Isotropic full gap | 2 | Partially Supported | Major | High |
| C-06 | TRS preserved | 2 | Supported | none | Medium |
| C-07 | ZF parameters unchanged | 1 | Partially Supported | Minor | High |
| C-08 | Gap, λ above BCS | 1 | Partially Supported | Cosmetic | High |
| D-01 | Low mobility, diffusive | 1 | Supported | none | High |
| D-02 | kF le = 2.32 | 1 | Partially Supported | Minor | High |
| D-03 | CDW at 280 K | 2 | Partially Supported | Major | High |
| D-04 | Disorder broadens CDW | 2 | Unsupported | Minor | Medium |
| D-05 | Strong correlations | 2 | Unsupported | Minor | High |
| D-06 | Outside Uemura band | 1 | Supported | none | Medium |
| E-01 | Dispersion anisotropy | 2 | Supported | none | Medium |
| E-02 | Mobility matches DFT | 2 | Unsupported | Minor | High |
| E-03 | Pronounced nesting | 2 | Partially Supported | Major | Medium |
| E-04 | Nontrivial topology | 2 | Partially Supported | Major | Medium |
| F-01 | Only two gapped states | 2 | Partially Supported | Minor | Low |
| F-02 | A1g most probable | 1 | Supported | none | Medium |
| F-03 | Quasi-1D superconductor | 2 | Partially Supported | Major | Medium |
| F-04 | TSC candidate | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lesser et al., arXiv:2510.07373 | full_text | confirmed |
| C-002 | Brandt 2003 | full_text | confirmed |
| C-003 | Xu et al. 2021 (PtPb4) | full_text | confirmed |
| C-004 | Brahlek et al. 2024 | full_text | confirmed |
| C-005 | Matković and Schubert 1978 | metadata | unverified |
| C-006 | Johnston 2013 (α-model) | full_text | confirmed |
| C-007 | Abrikosov 1983 | metadata | unverified |
| C-008 | Karn et al. 2024 (Pb–Bi) | full_text | confirmed |
| C-009 | Prozorov and Kogan 2018 | full_text | confirmed |
| C-010 | Soluyanov and Vanderbilt 2011 | full_text | confirmed |
| C-011 | Carrington and Manzano 2003 | metadata | unverified |
| C-012 | Sigrist and Ueda 1991 | metadata | unverified |
| C-013 | Monceau 2012 | metadata | unverified |

## Appendix C: Limits of this review

- No raw data; plot values were read from rendered figures, and the refits use those readings.
- Matković and Schubert, Abrikosov, Carrington and Manzano, Sigrist and Ueda and several other references were not read.
- Preprint versions were read for C-001 to C-003, C-006, C-008 to C-010; published versions were not opened.
- The DFT was not rerun; the anisotropy estimate comes from plot slopes and is rough.
- Items P-8, P-17 and P-25 could not be decided.
