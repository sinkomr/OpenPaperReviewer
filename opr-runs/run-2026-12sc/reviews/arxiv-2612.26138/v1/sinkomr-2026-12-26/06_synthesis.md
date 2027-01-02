# Review of "Layer-Selective Dispersion Kinks and Constraints on Interband Scattering in Five-Layer Bi2245"

| | |
|---|---|
| Paper | arXiv:2612.26138v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-25 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports laser ARPES on an intergrowth region assigned to five-layer Bi2245: kinks near 70 meV on the outer-plane sheet and near 100 meV on the innermost-plane sheet, a gap on the innermost pocket at about 5% hole doping, and, with a two-band electron–phonon calculation, a constraint on scattering between those two planes. The measurements of the kinks and the gap hold. The interband constraint holds only in a much narrower form: no limit on any coupling is derived, three of the four model channels produce structure where intraband scattering already does, and the model without interband scattering itself predicts an outer-plane feature that the data do not clearly resolve (I-1). The reported bare-band robustness test cannot fail (B-06).

**In plain language.** The researchers measured how electrons move in one patch of a layered superconductor and found two clear bends in their energy–momentum curves, at different energies for two different layers. That observation is solid. The further conclusion, that electrons rarely scatter between those layers, is only weakly supported, because the expected tell-tale signs would mostly be hidden underneath other signals.

## 2. What the paper establishes

- Two distinct kink energies, about 70 and 100 meV, visible in the raw dispersions and ReΣ and stable over the angles measured (B-01, B-02). Extracting the plotted points and varying the fit windows keeps them near these values.
- A clear momentum-dependent gap on the innermost resolved pocket (A-03).
- No secondary anomaly stands clear of the noise (B-03).
- The energies are numerically compatible with a mode plus final-state gap, which the paper presents as non-unique (C-01).
- The model is specified well enough to reproduce: an independent re-implementation gives the structures of Fig. 4a (D-01, D-02, D-03).
- The paper separates extrapolated from measured gap values and states that its model omits IP1 and pairing self-consistency.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The interband-scattering constraint is much narrower than stated (D-04)

No model curve is compared with a measured one, and no detection limit or coupling bound is given. With the Table I values, OP←IP0 structures (near 99 and 69 meV) and the 70-meV IP0←OP structure (near 96 meV) fall within a few meV of intraband peaks. Only the 40-meV IP0←OP channel adds a new energy; its departure from a straight line (up to 7 meV at λ = 0.25) exceeds the near-nodal IP0 scatter (about 2 meV rms), so that channel at about that strength is disfavoured. The intraband-only calculation already has a separate OP structure near 100 meV (Fig. 4a, "SC") that the data do not clearly resolve (only a short plateau, comparable to the scatter), so failing to resolve OP structure there says nothing about interband coupling. The paper states that its constraint is qualitative, depends on the assumed parameters, concerns distinguishable channels and can be affected by overlap (Sec. IV), and that IP1 is omitted (App. A). It does not, however, say that only one channel is distinct: it names an OP feature near 105 meV as a signature (Sec. IV), and the Abstract and Conclusion state the constraint for the channels in general. A closely related study [C-003] did report a 70-meV inner-plane shoulder in Bi2223, leaving its origin open between two mechanisms. What would resolve it: joint fits of both measured ReΣ with free interband couplings and the measured noise, giving upper limits per channel, with IP1 included.

## 4. Minor and cosmetic points

- B-06: for a linear bare band, changing its slope leaves the piecewise-linear intersection exactly unchanged (ReΣ′ = rReΣ + (1−r)ω), so the robustness statement tests nothing; vary windows and curvature instead.
- A-01: five rather than six layers rests on a comparison given without numbers; no spatial map.
- A-02: no formula or uncertainty for p (the IP0 value does reproduce from Table II).
- A-04, A-06: IP0 and IP1 gaps curve above the linear fits; extrapolated amplitudes carry no uncertainty.
- A-07: equal gaps of the two OP branches are stated with no data.
- B-05: IP0 peaks are narrower at intermediate energies, not at E_F.
- C-02: the reasons for disfavouring a 100-meV phonon are not quantified and apply also to the preferred picture.
- C-03: the summary of ref. [21] omits the secondary inner-plane feature it reported.
- Kink-energy error bars (Fig. 3d) are undefined; OP ReΣ scatter exceeds the MDC-fit bars; no IP1 kink analysis is reported.

## 6. References

Refs. [28], [29], [36], [15] and [19] support the statements checked ([19] read mainly at abstract level; [28], [29] as preprints). Ref. [21] supports the comparison in part. Ref. [32] (an iron-based superconductor study) states a laser spot of about 35 µm but does not discuss intergrowths. Other references were checked for their records only, if at all.

## 7. Methods

Laser ARPES below 4 K with a referenced Fermi level and fitted EDCs is adequate for the gap and kink observations. Gaps: no spatial characterisation of the region; bare-band test uninformative; errors of unstated or incomplete origin; no detection limit; no quantitative model–data comparison; one region, data on request, no code.

## 8. What would settle the open questions

1. Fit the model to the measured ReΣ of both bands with free interband couplings and report upper limits (smallest set for I-1, together with 2).
2. State the noise level and the smallest secondary feature detectable, by injection tests or repeated cuts.
3. Include IP1 in the analysis and model; report its kink.
4. Spatial map and pocket-area comparison for the layer assignment.
5. Doping or temperature dependence of kink energies against gaps.
6. Gaps of the two OP branches; uncertainties on p and Δ0.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: finite off-nodal IP0 gap at p ≃ 0.048 | established |
| B-01: kinks near 70 (OP) and 100 meV (IP0) | established |
| B-02: energies nearly constant in momentum | established |
| B-03: no secondary anomaly resolved | established |
| C-01: consistent with oxygen modes plus gaps | established |
| D-01: model interband scattering adds features | established |
| D-04: absence constrains OP–IP0 channels | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Layer assignment | 2 | Partially Supported | Minor | Medium |
| A-02 | Hole concentrations | 1 | Partially Supported | Minor | Medium |
| A-03 | Finite off-nodal IP0 gap | 2 | Supported |  | High |
| A-04 | Extrapolated gap amplitudes | 1 | Partially Supported | Minor | Medium |
| A-05 | Priority statement | 2 | Supported |  | Medium |
| A-06 | Comparable gap scales near 5% doping | 2 | Partially Supported | Minor | Medium |
| A-07 | Two OP branches with equal gaps | 1 | Unsupported | Minor | High |
| A-08 | Spot size and reference [32] | 1 | Supported |  | Medium |
| B-01 | Kinks near 70 and 100 meV | 2 | Supported |  | High |
| B-02 | Weak momentum dependence | 2 | Supported |  | Medium |
| B-03 | No secondary anomaly resolved | 2 | Supported |  | Medium |
| B-04 | Linewidth change | 1 | Supported |  | Medium |
| B-05 | IP0 peaks narrower | 1 | Partially Supported | Minor | High |
| B-06 | Bare-band robustness test | 1 | Partially Supported | Minor | High |
| B-07 | Band overlap | 1 | Supported |  | High |
| C-01 | Consistency with mode plus gap | 2 | Supported |  | Medium |
| C-02 | High-energy phonon less likely | 2 | Partially Supported | Minor | Medium |
| C-03 | Summary of the Bi2223 study | 1 | Partially Supported | Minor | High |
| D-01 | Model produces extra features | 1 | Supported |  | High |
| D-02 | Calculated anomalies | 1 | Supported |  | High |
| D-03 | Nodal and off-nodal model kinks | 1 | Supported |  | High |
| D-04 | Constraint on interband channels | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chen et al., Nat. Commun. 17, 6195 (2026), doi:10.1038/s41467-026-73765-y; read as https://arxiv.org/pdf/2604.23162 | full_text | confirmed |
| C-002 | Luo et al., Nat. Commun. 17, 8841 (2026), doi:10.1038/s41467-026-75301-4; read as https://arxiv.org/pdf/2606.08643 | full_text | confirmed |
| C-003 | Ideta et al., J. Phys.: Conf. Ser. 428, 012039 (2013), doi:10.1088/1742-6596/428/1/012039; https://arxiv.org/pdf/1208.6442 | full_text | confirmed |
| C-004 | Hepting et al., Phys. Rev. Lett. 129, 047001 (2022), doi:10.1103/physrevlett.129.047001; https://arxiv.org/pdf/2206.14083 | full_text | confirmed |
| C-005 | Sandvik et al., Phys. Rev. B 69, 094523 (2004), doi:10.1103/physrevb.69.094523; https://arxiv.org/pdf/cond-mat/0309171 | abstract | confirmed |
| C-006 | Wang et al., Phys. Rev. B 113, L020502 (2026), doi:10.1103/vy32-xtt9; https://arxiv.org/pdf/2601.07380 | full_text | confirmed |
| C-007 | Lee et al., Phys. Rev. B 77, 140504(R) (2008), doi:10.1103/physrevb.77.140504; https://arxiv.org/pdf/0804.0888 | full_text | confirmed |
| C-010 | Johnston et al., Phys. Rev. B 82, 064513 (2010), doi:10.1103/physrevb.82.064513; https://arxiv.org/abs/1007.3451 | abstract | confirmed |
| C-011 | Publisher Correction to Anzai et al., Sci. Rep. (2020), doi:10.1038/s41598-020-69656-x | full_text | confirmed |
| C-012 | Wilkinson et al., Sci. Data 3, 160018 (2016), doi:10.1038/sdata.2016.18 | abstract | confirmed |
| C-013 | JCGM 100:2008, doi:10.59161/JCGM100-2008E | metadata | removed |

Supporting quotations for C-001 to C-007 are in the files in 04_references/. C-010, abstract: "we formulate a systematic examination of the variations in electron-phonon coupling to oxygen phonons in the cuprates". C-006, main text: "The laser spot size on the sample is approximately 35 µm." C-011 records the correction notice on ref. [16]; C-012 the FAIR principles named in 05_methods.md. C-013 (JCGM 100:2008) could not be reached and its mention was removed. The sources listed on the core checklist cards are the method's provenance and were not used as evidence here.

## Appendix C: Limits of this review

- Journal versions of refs. [28], [29] and [32] were not reached; preprints were read. The supplement of [32] was not read.
- Only the references above were opened; others had record checks or none.
- Point values from Fig. 2b,c were extracted from the PDF's vector graphics with an approximate axis calibration (a few meV in ReΣ offset does not affect the results used); Fig. 3 and Fig. 1 values were read from the images.
- The model re-implementation used a binned gap distribution and may differ from the authors' code by a few meV in peak position; spectral functions (Fig. 4c,d) were not recomputed.
- The statement about the inner-plane local environment in C-02 is field knowledge, not checked against a source.
- Phase 7 re-read ReΣ points for IP0 and re-implemented the IP0 self-energy terms independently; publisher versions of preprint-read sources were not compared.
- Raw data and code were not available. No supplementary material exists or was supplied.
