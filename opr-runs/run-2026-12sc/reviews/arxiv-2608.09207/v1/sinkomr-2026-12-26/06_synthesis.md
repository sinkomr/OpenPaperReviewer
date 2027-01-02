# Review of "Exchange-induced suppression of superconductivity in a nano-skyrmion lattice - superconductor hybrid"

| | |
|---|---|
| Paper | arXiv:2608.09207v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6; effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows Fe islands with a nanometre-period magnetic texture on a thin Ir film made superconducting by Nb(110), and finds by tunnelling spectroscopy that the gap seen on Ir largely disappears on the islands. That observation holds on the island shown: coherence peaks all but vanish and the zero-bias conductance is close to that near the peak energies. "Completely quenched" goes somewhat further than the plotted spectra can show: they establish a surface gap filled to about 90 % or more, with no normal-state spectrum to judge the weak remaining structure. The attribution to exchange rests mainly on a tight-binding model whose plotted results agree with experiment less closely than the text states: at J about 2t a deep zero-energy minimum remains, and several chemical-potential curves do not approach the quoted limit. The single most important gap is that nothing measured separates exchange from other ways of filling the gap seen at an Fe surface.

**In plain language.** The authors put a very thin, finely patterned magnet on a superconductor and saw that the usual sign of superconductivity nearly disappears on top of the magnet. That part is convincing for the spot they show. Why it disappears is less certain: magnetism is a sensible suspect, but it has not been singled out by a test.

## 2. What the paper establishes

- A flat, gapped Ir film on Nb(110) with an induced gap near 1.16 meV, 76 % of the Nb value, uniform along a line (A-02, A-05, A-06, A-07). The clean-film spectra are clear.
- Fe islands with a nearly square pattern of about 0.8-0.9 nm period, matching the known Fe/Ir nanoskyrmion lattice; magnetic origin is inferred from that match (B-01 to B-05, E-01).
- A partly filled gap on Ir near the islands (ratio about 0.6) and a sharp change at the island edge to a ratio near 0.95, uniform over the island (C-01, C-03, C-08, C-09, C-10).
- A higher total zero-bias conductance at the edge (C-05), and, in a fixed-pairing model, progressive filling of the gap with growing exchange (D-02).
- Stray fields are an unlikely cause, as argued (B-04, D-08).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: "Complete" quenching goes beyond what the spectra can show (C-02)

On Fe the coherence peaks are essentially gone and the ratio in Fig. 3d stays at 0.92-0.98, so near-complete filling is established. The traces are not perfectly flat: in digitised Fig. 3c the mean of +V and -V at spot D is about 9 % lower at zero bias than at 2.5-4 mV, but nearly all of this comes from a rise on the positive side, so it reads more like background than a gap; spot C has a more even dip of about 6 %. No spectrum above Tc or in a field decides, the temperature is not stated, and a tunnelling spectrum of the Fe surface does not measure pairing in the film beneath. The established statement is a surface gap about 90 % or more filled.

![Fig. 3c: spectra A-D and the clean Ir reference](figures/fig3c.png)

*Look at the green (D) and blue (C) traces between -4 and +4 mV, and compare the two bias signs. From Fig. 3c of Wang et al., arXiv:2608.09207v1; cropped.*

#### I-2: The model matches experiment less closely than stated (D-05, D-06; see also D-03)

At J = 1.94t the plotted DOS has DOS(0)/DOS(+-0.02t) of about 0.29 against 0.92-0.98 measured, although the coherence peaks are gone. Fig. 4e gives 0.57 at the same parameters; the definitions in text (averaged windows) and caption (single energies) differ, and the value depends strongly on the window. In Fig. 4f only mu = -1t rises almost steadily to 1; other curves swing between about 0.1 and 1.1 at J of 2-4t (the plotted range), and mu = -5t never exceeds about 0.74, so the figure does not show a parameter-independent limit. The pairing term is fixed at 0.02t, so the model shows changes of the spectrum and cannot show that superconductivity itself is destroyed. Converged, documented and self-consistent calculations would settle this.

![Fig. 4d and 4f](figures/fig4d_4f.png)

*Left: the deep minimum at E = 0 at J = 1.94t. Right: the mu curves at large J. From Fig. 4 of Wang et al., arXiv:2608.09207v1; two panels cropped and placed side by side.*

#### I-3: Exchange is not isolated as the cause (D-07, E-04)

Exchange is plausible: an Fe monolayer directly on Nb(110) also shows spectral weight throughout the gap and suppressed coherence peaks [C-006]. A non-magnetic single layer would normally be expected to keep a proximity gap (a general argument, not checked against a source), which favours magnetism. But the tip may mainly sample weakly paired Fe-derived states, disorder may contribute, and no non-magnetic control, coupling variation or temperature series is shown to fix the exchange strength. The design constraint for skyrmion hybrids therefore stands for this interface as an observation, not as a measured limit on exchange strength. A non-magnetic monolayer on the same film is the most direct test.

#### I-4: Supporting data not supplied (C-04, C-11)

Figs. S1 and S3, for "numerous" other islands and for gap recovery about 10 nm from an island, are not in the arXiv posting. Both verdicts are Cannot Evaluate. S3 is the control that ties the Ir suppression to the islands.

## 4. Minor and cosmetic points

- A-03: film thickness "about 5 nm" / "3-5 nm" with no measurement described.
- A-04: Ref. [44] reports a 227 pm lattice for Ir on Nb(110) (preprint version), not 0.27 nm.
- C-06: edge "in-gap states" are not demonstrated. Zero-bias and coherence-energy conductance rise together at the edge, the edge traces are noisy and spectrum C has a shallow minimum at zero; the paper itself leaves the origin open (p. 6).
- D-03: the only strong-coupling spectrum shown (J = 1.94t) keeps a deep zero-energy minimum; the plotted ratio approaches experiment only near J = 3t. State one ratio definition and show that spectrum.
- A-08: "atomic layer deposition" for what is e-beam deposition.
- C-07: a ratio of 1 is only a proxy for a closed gap when the background is not flat.
- D-01: text says mu = 0, Fig. 4 caption says -1t.
- D-04: robustness holds for alpha, not evenly for mu.
- D-09: strong gap filling by a metallic Fe layer is precedented [C-006].
- E-02: Ref. [36] is theory, cited as an experiment.
- E-03: Ref. [17] works at exchange comparable to pairing; the contrast is between regimes.
- A sentence on p. 6 about reported boundary signals has no reference.

## 6. References

Ref. [38] supports its use [C-004]; [45] and [17] support theirs in part [C-006, C-001]; [44] does not support the lattice-constant agreement in the version read [C-003]; [36] does not support an experimental claim [C-010]. Ref. [37] was not opened [C-005]. Refs. [11], [13], [47] were consulted for D-09 [C-008, C-009, C-007], [41] for the Nb gap [C-002], and [46] by abstract [C-011]. All were read as preprints or abstracts, not as published versions.

## 7. Methods

Sound: in-vacuum growth on a cleaned substrate with a clear hard gap before Fe; spatially resolved spectra across a boundary with a consistent two-dimensional map; spin-polarized imaging with a period matching the known phase. Gaps: no temperature, tip or thickness calibration stated; no normal-state reference; one island shown; ratio definitions differ; the model lacks size, broadening, convergence and self-consistency details; no data or code statement.

## 8. What would settle the open questions

1. Spectra on the island above Tc or above the critical field (I-1).
2. A non-magnetic monolayer on the same Ir/Nb film (I-3).
3. Figs. S1-S4, with numbers of islands, samples and tips (I-4).
4. Converged, self-consistent model with one ratio definition and several mu (I-2).
5. Normalised low-noise edge spectra on several islands (C-06).
6. State temperature, tip and thickness calibration.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: atomic-scale skyrmion lattice formed on the Fe patches | established |
| E-01: hybrid of nano-skyrmion lattice and proximitized superconductor | established |
| C-02: superconductivity completely quenched on Fe | established in part |
| D-06: model shows gap filling and quenching with J | established in part |
| D-07: exchange coupling is the main cause | established in part |
| E-04: constraint for topological designs | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Nb surface | 1 | Supported | none | High |
| A-02 | Ir film is closed and flat | 1 | Supported | none | Medium |
| A-03 | Film thickness | 1 | Unsupported | Minor | High |
| A-04 | Ir lattice constant | 1 | Partially Supported | Minor | Medium |
| A-05 | Induced gap | 1 | Supported | none | Medium |
| A-06 | Gap relative to Nb | 1 | Supported | none | High |
| A-07 | Uniformity of the Ir gap | 1 | Supported | none | High |
| A-08 | Deposition technique | 1 | Contradicted | Cosmetic | High |
| B-01 | Fe islands identified | 1 | Supported | none | High |
| B-02 | Square 1 nm pattern | 1 | Supported | none | Medium |
| B-03 | Skyrmion lattice identified | 2 | Supported | none | Medium |
| B-04 | Why this texture | 1 | Supported | none | High |
| B-05 | Established system | 1 | Supported | none | Medium |
| C-01 | Ir gap partly filled after Fe | 2 | Supported | none | High |
| C-02 | Complete quenching on Fe | 2 | Partially Supported | Major | Medium |
| C-03 | Uniform on the island | 1 | Supported | none | High |
| C-04 | Other islands | 2 | Cannot Evaluate | Major | High |
| C-05 | Raised zero-bias signal at the edge | 1 | Supported | none | Medium |
| C-06 | Edge in-gap states | 2 | Unsupported | Minor | High |
| C-07 | Ratio as a measure | 1 | Partially Supported | Minor | High |
| C-08 | Ratio profile | 2 | Supported | none | High |
| C-09 | Ratio map on the island | 2 | Supported | none | Medium |
| C-10 | Suppression on nearby Ir | 2 | Supported | none | High |
| C-11 | Recovery with distance | 2 | Cannot Evaluate | Major | High |
| D-01 | Representative parameters | 1 | Contradicted | Minor | High |
| D-02 | Gap fills as J grows | 2 | Supported | none | Medium |
| D-03 | Reproduces experiment at 2-3 t | 2 | Partially Supported | Minor | Medium |
| D-04 | Robustness to alpha | 2 | Partially Supported | Minor | High |
| D-05 | Approach to 1 for all mu | 2 | Contradicted | Major | High |
| D-06 | Superconductivity quenched in the model | 2 | Partially Supported | Major | Medium |
| D-07 | Exchange is the cause | 2 | Partially Supported | Major | Medium |
| D-08 | Not a stray-field effect | 1 | Supported | none | High |
| D-09 | Quenching unexpected | 1 | Partially Supported | Minor | Medium |
| E-01 | Hybrid realised | 2 | Supported | none | Medium |
| E-02 | Theory heterostructure citation | 1 | Contradicted | Minor | High |
| E-03 | Contrast with skyrmion-lattice theory | 2 | Partially Supported | Minor | Medium |
| E-04 | Constraint for design | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Mascot et al. 2021 [17], arXiv:2005.00027 | full_text | confirmed |
| C-002 | Odobesko et al. 2019 [41], arXiv:1906.07796 | full_text | confirmed |
| C-003 | Beck et al. 2022 [44], arXiv:2112.11804 | full_text | confirmed |
| C-004 | Kubetzka et al. 2020 [38], arXiv:2006.12035 | full_text | confirmed |
| C-005 | Heinze et al. 2011 [37] | metadata | unverified |
| C-006 | Goedecke et al. 2022 [45], arXiv:2204.12391 | full_text | confirmed |
| C-007 | Li et al. 2026 [47], arXiv:2603.27214 | full_text | confirmed |
| C-008 | Palacio-Morales et al. 2019 [11], arXiv:1809.04503 | full_text | confirmed |
| C-009 | Bazarnik et al. 2023 [13], arXiv:2208.12018 | full_text | confirmed |
| C-010 | Dahir et al. 2019 [36], arXiv:1810.09908 | full_text | confirmed |
| C-011 | Li et al. 2024 [46] | abstract | confirmed |

## Appendix C: Limits of this review

- Figs. S1-S4 were not available.
- No raw data; numbers from Figs. 3c, 4 were digitised by this review from the PDF (raster for Fig. 3c, vector for Fig. 4). The model was not recomputed.
- Sources were read as arXiv preprints, or an abstract for [46]; published versions were not opened. Ref. [37] was not opened.
- Refs. [34], [35] and most background references were checked by record only or not opened.
