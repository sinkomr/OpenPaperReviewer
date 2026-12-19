# Review of "Metallic quantum anomalous Hall effect in a topological crystalline insulator"

| | |
|---|---|
| Paper | arXiv:2612.13135, v1 (8 Dec 2026); published as Phys. Rev. B (2026), doi:10.1103/gkrr-drnn, not compared |
| Notices on the paper | none found (arXiv abstract page and Crossref record checked) |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper proposes, in Fu's spinless C4-symmetric topological crystalline insulator (TCI) model, that gapping only the top (001) quadratic band touching (QBT) with a time-reversal-breaking orbital mass gives that facet an integer Chern response (Ctop = 1), while the bottom QBT stays gapless and Hall neutral and the side facets stay trivially gapped. A chiral hinge channel follows from the Chern mismatch, and multiterminal transport with Büttiker dephasing probes gives σxy → e²/h with finite σxx. All 14 headline claims are supported for the model studied. The reviewer re-implemented the model independently and reproduced the slab spectra, the side-surface gap and the layer-resolved Chern marker (total 1.0000, bottom layers 0.000; totals 2, 1, 0, −1 for the four mass configurations). The remaining issues are minor: σxx is said to remain finite in robustness tests whose figures show only σxy (D-12); at the lowest energies, the attribution of finite σxx to the metallic carrier density is not separated from probe-induced conduction (D-13); and a SnTe route is suggested without a SnTe calculation (E-06). The most important caveat is methodological rather than a failed claim: the transport quantization is obtained at dephasing strengths larger than the side-facet gap, through a resistivity-to-conductivity conversion whose geometric factor is not varied (05_methods.md, Topic 3).

**In plain language.** In this model, magnetizing only the top surface of a particular kind of topological crystal makes that surface behave like a quantum Hall layer. The bottom surface stays an ordinary, non-magnetic metal, so the whole crystal conducts, yet a single one-way electrical channel runs along the top edges. The calculations, which this review partly repeated independently, show the Hall conductivity of the device settling at the quantized value once electrons lose phase coherence. Whether a real material can be built this way is suggested but not yet calculated.

## 2. What the paper establishes

- **The platform (A-01 to A-10).** The model at the stated parameters is gapped in the bulk and hosts C4- and T-protected winding-two QBTs on both (001) facets at M̄ (energies ±1), while (010) facets are trivially gapped (Δside ≈ 0.2). The surface projection (α0 = 0, β0 = −0.5, γ0 = −1, γ0 = 2β0) gives isotropic double winding, and Qcont = (W/2) sgn(meff) = 1. The algebra and the numbers were checked and the spectra reproduced.
- **Integer top-surface response with a Hall-neutral metallic bottom (B-01 to B-06).** The layer-resolved marker sums to 1, concentrated in the top three layers (0.832, 0.104, 0.037); the bottom contributes zero; the sign follows sgn(m). Reproduced independently and converged in the momentum grid. The full-slab Chern number is correctly treated as undefined.
- **A chiral hinge channel (C-01 to C-09).** The current density circulates around the top facet with opposite-sign peaks at the two hinges; the strip-integrated current plateaus near one unit of e/h; the side-facet current decays exponentially (ξ = 7.3); the bottom current cancels. The Chern-mismatch argument of Eq. (9) is stated with its range of validity (the common top/side gap), and the paper is explicit that it does not extend beyond that gap.
- **Transport (D-01 to D-11).** The four-terminal transmission asymmetry is ΔT = 2, 1, 0, −1 for (+m, +m), (+m, 0), (+m, −m), (−m, 0), giving a null and a sign-reversal control. In the six-terminal Hall bar, σxy approaches e²/h at strong dephasing for six energies while σxx stays finite, and this holds for slab thicknesses Lz = 11–20, three probe densities, bottom-only probes, bottom potential detuning up to ±0.1 and bottom Anderson disorder up to W = 1 (10 realizations with error bars).
- **The overall picture (E-01 to E-03).** Three independent kinds of calculation agree. Within the model, the paper establishes an integer metallic QAH response from facet-selective time-reversal breaking, extending the half-quantized semimagnetic-TI case.

Done well: robustness checks with explicit controls, a model description complete enough to reimplement the static results, and an explicit statement of where the Chern-difference argument stops applying.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

None.

## 4. Minor and cosmetic points

- **D-12 (Unsupported, Minor).** "σxx remains finite" is stated for the probe-density, detuning and disorder tests (App. B, D), but Figs. 5(d) and 7 show σxy only.
- **D-13 (Partially Supported, Minor).** The finite σxx is said to be "set by the metallic carrier density". At E ≥ 0.15 this fits Fig. 4(c). At E = 0.01–0.05, σxx rises with Γφ and saturates near the high-energy values, while Γφ/2 (up to 0.5) exceeds both the side gap and the distance of EF from the bottom QBT. Probe-induced conduction is not excluded there.
- **E-06 (Partially Supported, Minor).** The SnTe route is a suggestion. SnTe (001) has four spinful Dirac cones rather than a spinless QBT, [110] strain removes C4, and the helical hinge modes of strained SnTe [C-007] are left to future work, as the paper says.
- **Transport conversion (Topic 3).** σxy depends on Weff through Eq. (13); with σxx ≈ σxy ≈ 1 e²/h, a 20 % change in Weff changes σxy by about 15 %. Weff counts the side facets even where they are gapped. The convention follows [C-003], but sensitivity is not shown.
- **Quantified precision (P-3).** Ctop, the Iy plateau (≈ 0.97–0.98 by eye), ΔT and σxy at the largest Γφ are given as figures or as "near-unity" or "within numerical precision", with no numbers.
- **Fit of ξ (C-05).** No uncertainty on ξ; the fit window is not stated in the text; no power-law fit is overlaid, though the text contrasts the two forms.
- **Unexplained ΔT plateau in the side-metal window (Topic 4).** ΔT = 1 holds across the whole top gap (|E| ≲ 0.5), beyond the common gap where Eq. (9) applies; the paper does not discuss this.
- **Consistency (A-02, B-01).** In Fig. 1(b) red sits at E = +1, but the caption (for panel (d)) defines red as bottom, and App. A places the top state at +1. The slab thickness used for Fig. 2(a) is not stated; its axis runs to about layer 30, while Fig. 1(b) uses Nz = 21. Cosmetic.
- **Unstated parameters.** The probe spacing L, lead contact extents, ky sampling and the k-grid convergence are not reported.
- **Availability.** No data or code statement.
- **References.** [12] lacks an article number; [5] has a lower-case venue; the standard local Chern marker of Bianco and Resta [C-009] is not cited next to Eq. (7). Cosmetic.
- **Batch description.** The request described the batch as experimental papers; this paper is purely theoretical, and the review treats it as a computational study.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Six references were read in depth (04_references/). Fu [31] (C-001) supports the model, the QBT protection and the T-breaking σy mass. Sun et al. [35] (C-002) supports the 2π Berry flux, σxy = e²/h for the gapped QBCP and nematic splitting. Zhou et al. [24] (C-003) supplies the six-terminal procedure, including the same Weff; it was validated there for gapless side surfaces. Zou et al. [30] (C-004) supports the power-law edge-current comparison. Wan, Liu and Sun [20] (C-005) supplies the metallic-QAH criterion. All of these support their use. Wan et al. [36] (C-006) could be read only as an abstract, which confirms the layer-resolved Chern and ΔT methods, so it supports its use in part. Schindler et al. [56] (C-007) and Fang et al. [55] (C-008) support the SnTe statements. All 61 reference records match their DOIs. Correction notices exist on [13] and [54] (background or material-proposal references; no review conclusion rests on the corrected content).

## 7. Methods

- Topic 1, model and Chern marker: sound, and reproduced independently.
- Topic 2, LDOS, currents and ξ fit: sound qualitatively; the fit is not quantified.
- Topic 3, six-terminal transport: an established protocol. Gaps: no Weff sensitivity test, Γφ larger than the side gap with no control for probe-induced σxx, and σxx not shown for the robustness runs.
- Topic 4, ΔT: sound, with the right null and sign-reversal controls.
- Topic 5, finite size: sound up to Lz ≈ 2.7ξ.
- Topic 6, availability: no data or code statement, partly offset by the reproducible model description.

## 8. What would settle the open questions

No Critical findings, so there is no minimal set. In order of how much they would add:

1. The six-terminal σxx for (+m, +m) under the same probes, to measure probe-induced conduction (D-13; Topic 3).
2. σxy at Γφ = 1 recomputed with an alternative Weff (for example Ly alone at EF = 0.05), and the numerical deviation from 1 (D-04).
3. σxx panels for Figs. 5(d) and 7 (D-12).
4. ξ with an uncertainty and fit window, plus a power-law comparison; numerical values for the Iy plateau and Σl C(l) (C-04, C-05, B-01).
5. A strained-SnTe slab with a magnetized top surface (E-06).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-08: (001) QBT has winding W = 2 | established |
| A-09: QBT protected by C4 and T | established |
| B-01: marker concentrated at top, Σl C(l) = 1 | established |
| B-02: top-only T breaking gives Ctop = 1 | established |
| B-03: bottom facet gapless, T symmetric, Hall neutral | established |
| B-04: full-slab Chern number undefined | established |
| C-07: exponentially localized chiral hinge channel with metallic bottom | established |
| C-08: Chern mismatch fixes NR − NL = 1 | established |
| D-02: ΔT = 1 throughout the gap for (+m, 0) | established |
| D-04: σxy approaches e²/h with dephasing | established |
| D-05: σxx remains finite | established |
| D-07: metallic QAH transport regime | established |
| E-01: markers, currents and transport consistently establish the picture | established |
| E-02: a surface-topological mechanism for quantized Hall transport in a metallic 3D system | established |

All of these are established for the spinless model. D-04 and D-07 are established within the Büttiker-probe dephasing model, with the caveats of Topic 3.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Bulk gapped, ν0 = 1 | 1 | Supported | none | Medium |
| A-02 | Two surface QBTs at M̄ at different energies | 1 | Supported | none | High |
| A-03 | (010) slab trivially gapped | 1 | Supported | none | High |
| A-04 | HM breaks T, preserves C4 | 1 | Supported | none | High |
| A-05 | Scalar potentials shift QBTs without gap | 1 | Supported | none | High |
| A-06 | Quadratic fit confirms QBT | 1 | Supported | none | High |
| A-07 | Projected α, β, γ | 1 | Supported | none | High |
| A-08 | W = 2 QBT | 1 | Supported | none | High |
| A-09 | QBT protected by C4 and T | 1 | Supported | none | High |
| A-10 | Qcont = 1 | 1 | Supported | none | High |
| B-01 | Marker at top, sum = 1 | 2 | Supported | none | High |
| B-02 | Ctop = 1 | 2 | Supported | none | High |
| B-03 | Bottom Hall neutral | 2 | Supported | none | High |
| B-04 | Full-slab Chern number undefined | 1 | Supported | none | High |
| B-05 | Cside = 0, Δside ≈ 0.2 | 1 | Supported | none | High |
| B-06 | Integer versus half-quantized | 1 | Supported | none | High |
| C-01 | LDOS on bottom and top hinges | 1 | Supported | none | Medium |
| C-02 | Counter-propagating hinge currents | 2 | Supported | none | High |
| C-03 | Bottom current cancels | 1 | Supported | none | High |
| C-04 | Iy plateau ≈ 1 | 2 | Supported | none | Medium |
| C-05 | Exponential decay, ξ = 7.3 | 2 | Supported | none | Medium |
| C-06 | Semimagnetic TI power-law current | 1 | Supported | none | High |
| C-07 | Exponentially localized chiral hinge channel | 2 | Supported | none | High |
| C-08 | NR − NL = Ctop − Cside = 1 | 2 | Supported | none | High |
| C-09 | Unit total in side-metal window | 2 | Supported | none | Medium |
| D-01 | ΔT counts net chiral channels | 1 | Supported | none | Medium |
| D-02 | ΔT = 1 throughout gap | 2 | Supported | none | High |
| D-03 | ΔT = 2, 1, 0, −1 | 2 | Supported | none | High |
| D-04 | σxy → e²/h with dephasing | 2 | Supported | none | Medium |
| D-05 | σxx finite | 1 | Supported | none | High |
| D-06 | Dephasing adds no counter-propagating channel | 2 | Supported | none | Medium |
| D-07 | Metallic QAH regime | 2 | Supported | none | Medium |
| D-08 | Thickness robustness | 1 | Supported | none | High |
| D-09 | Probe-density robustness of σxy | 1 | Supported | none | High |
| D-10 | Detuning robustness | 1 | Supported | none | High |
| D-11 | Disorder robustness of σxy | 1 | Supported | none | High |
| D-12 | σxx finite in robustness runs | 1 | Unsupported | Minor | High |
| D-13 | σxx set by carrier density | 2 | Partially Supported | Minor | Medium |
| E-01 | Three lines of evidence consistent | 2 | Supported | none | High |
| E-02 | Surface-topological mechanism established | 2 | Supported | none | Medium |
| E-03 | Facet-separated chiral and metallic sectors | 2 | Supported | none | Medium |
| E-04 | SnTe (001) cones give integer Hall response | 1 | Supported | none | High |
| E-05 | [110] strain gaps (100)/(010) | 1 | Supported | none | Medium |
| E-06 | Route to SnTe heterostructures | 2 | Partially Supported | Minor | Medium |
| E-07 | C2 splitting keeps bottom Hall neutral | 1 | Supported | none | High |

Counts: 42 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Fu, PRL 106, 106802 (2011) [31] | full_text | confirmed |
| C-002 | Sun, Yao, Fradkin, Kivelson, PRL 103, 046811 (2009) [35] | full_text | confirmed |
| C-003 | Zhou et al., PRL 129, 096601 (2022) [24] | full_text | confirmed |
| C-004 | Zou et al., PRB 105, L201106 (2022) [30] | full_text | confirmed |
| C-005 | Wan, Liu, Sun, PRL 135, 186302 (2025) [20] | full_text | confirmed |
| C-006 | Wan, Han, Zhao, Sun, PRB 114, 055412 (2026) [36] | abstract | confirmed |
| C-007 | Schindler et al., Sci. Adv. 4, eaat0346 (2018) [56] | full_text | confirmed |
| C-008 | Fang, Gilbert, Bernevig, PRL 112, 046801 (2014) [55] | full_text | confirmed |
| C-009 | Bianco and Resta, PRB 84, 241106(R) (2011) | full_text | confirmed |
| C-010 | Büttiker, PRB 33, 3020 (1986) [59] | metadata | unverified |
| C-011 | Xing, Sun, Wang, PRB 77, 115346 (2008) [52] | metadata | unverified |
| C-012 | Crossref record of doi:10.1103/gkrr-drnn (the published version of this paper) | metadata | unverified |

## Appendix C: Limits of this review

- The six-terminal and four-terminal transport calculations (Figs. 3–7) were not re-run. Their verdicts rest on reading the figures and on the established protocol [C-003, C-005].
- Reference [36] was reached only as an abstract (the APS page was blocked by a browser challenge, and no arXiv version was found). [59] and [52] were confirmed only as records.
- The published PRB version was not compared with arXiv v1.
- No supplementary material exists; the appendices are in the PDF.
- No systematic novelty search was done beyond the references read; E-02 and E-03 carry Medium confidence for that reason.
- The run was a single agent; no sub-agents were available, so the Phase 7 check was done by the same agent (07_verification.md).
