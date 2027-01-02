# Review of "Proximitized Topological Insulator Charge Island Fabricated via In Situ Multi-Angle Stencil Lithography"

| | |
|---|---|
| Paper | arXiv:2604.18736v2 |
| Notices on the paper | none found (arXiv, Crossref and PubMed Central, 2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code (cloud session) 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports an in situ stencil process giving a (Bi,Sb)2Te3 nanoribbon island under Al with normal-metal leads. The central demonstration holds: Coulomb diamonds are regular over a wide gate range, a low-bias suppression is removed by magnetic field in two orientations, and no even-odd or 2e structure appears. Two points do not hold as written. The two long gate sweeps behind the even-odd histograms (Fig. 4e,f) have a peak period of about 0.17 V, whereas the other island data show 0.27-0.35 V, and the deposit shows they were taken at a finite DC bias; the paper states neither. "Reproducible" barriers are stated without data from a second island. A smaller but easily fixed point: the 95 µeV charging energy is given without a definition and matches diamonds that include the superconducting suppression.

**In plain language.** The authors built a very small superconducting island on a topological insulator and showed that electrons pass through it one at a time. Magnetic-field tests support that superconductivity reaches into the material. One statistical test was made on data that do not look like the rest of the measurements, and the statement that the barriers come out the same from device to device is not backed by data.

## 2. What the paper establishes

- A working proximitized island made by the described process (A-01), with the intended layer stack seen on a similar device (A-07).
- A lithographic, multi-device process without post-growth steps (A-02); yield is not reported.
- Regular Coulomb blockade with a uniform diamond size (B-01, B-02).
- A low-bias suppression that field removes, consistent with proximity-induced superconductivity (C-01, C-02, C-05). The island gap is visible (C-03) but soft, as the paper says on p. 5, and "soft" would be the better word in the conclusion. A gap of about 200 µeV is seen in a separate ribbon from the same chip (C-04).
- No change of period with field, and no even-odd or 2e structure in the maps (D-01, D-04), in line with the subgap-state framework of [C-003] (D-06).
- A process that yields both island and spectroscopy geometries (E-02); no earlier proximitized TI island was found in a limited search (E-01).

The raw data and notebooks are deposited [C-001], which made the checks below possible.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The parity sweeps do not match the island's gate period or bias (D-02)

Fig. 3b has about 32 peaks over 10 V, and Figs. 4a, 4b and 4d show periods of roughly 0.27-0.35 V. Fig. 4e,f has mean spacings near 0.17 V. In the deposit the median spacing is 0.305 V for the Fig. 3 map, 0.34-0.35 V for the normal-state 0.6 T map, and 0.176 and 0.180 V for the two sweeps. A normal-state island cannot have a period below one electron, so the short period is not a parity effect. The sweeps were also not at zero bias: their DC current rises with conductance, pointing to an offset of roughly +20 to +30 µV. Bias can split Coulomb peaks, but finite-bias cuts of the deposited maps broaden the peaks without halving the period, so the cause remains open. The equal even and odd means do reproduce, and a local test on these sweeps also finds no alternation above about 0.02 V. What is not shown is that the sweeps record the island in the state studied by the spectroscopy. The paper's null result (D-04) does not depend on them. A further weakness: a global mean over index-labelled spacings cannot see alternation reliably once peaks are missed or charge jumps occur. To resolve: state device, cooldown and bias of the two sweeps, or repeat them at zero bias with a matching diamond map, and analyse between jumps.

![Three gate traces with different peak periods](figures/gate_period.png)

*Compare the peak spacing in the top trace with the two below, on the same gate axis. Redrawn by this review from the data deposited by Frohn et al. (doi:10.5281/zenodo.23214639), the basis of Figs. 3 and 4e,f of arXiv:2604.18736; windowed to -2 to 2 V. The two lower traces carry a DC bias offset (see above).*

#### I-2: Barrier reproducibility has no supporting data (A-04)

Only one island is shown, and the ribbon of Fig. S4 has a different geometry. No barrier resistances are given, yet the conclusion repeats "reproducible tunnel barriers". To resolve: resistances and diamonds for several co-grown devices.

## 4. Minor and cosmetic points

- B-03: E_C = 95 µeV has no stated definition. The zero-field diamonds reach about ±0.10 mV and the 0.6 T diamonds about ±0.07 mV (Fig. 4a,b); charging energy does not depend on field, while transport in a superconducting island does depend on the gap [C-005]. In the normal state e²/C_Σ is about 45-70 µeV (e²/2C_Σ about 22-35 µeV), threshold-dependent. To resolve: fit normal-state diamond edges and state the convention.
- A-03: "clean" interfaces rest on in situ growth and the sister ribbon's hard gap; the interface was not examined at atomic resolution, and the paper does not exclude effects of the Pt barrier.
- D-03: the sweep used for "B_perp = 0.1 T" is recorded at 0.2 T in the deposited file; the published version also prints 0.1 T [C-002].
- B-04: lever arm given without slopes or uncertainty.
- B-05, B-06: the mask-screening explanation is not modelled; lead-overlap capacitance is an alternative, and E_C then does not fix the island extent.
- D-07: [35] concerns superconducting leads [C-004]; islands with normal leads have shown 2e periodicity [C-005].
- D-05: jumps are visible; their share of the spread and their origin are untested.
- A-05, A-06: barrier thickness and composition are quoted without the measurement.
- Wording: Sec. IV's "clear" gap is the "soft gap" of p. 5.
- Bias-axis shifts of -10 and +20 µV in the notebook are not mentioned in the paper.
- The text gives 108 peaks; the Fig. 4e sweep yields 114 at the notebook's threshold.
- The mean spacings carry no uncertainty (standard errors of the difference computed here: 0.008 and 0.006 V).

## 6. References

[9] supports its use. [35] supports only part of D-07. [25], [26], [28], [34] support their use; [27] in part (SnTe). [31] could not be read (publisher login, repository host blocked) and [32] was read as abstract only, which does not mention the Pt barrier; no verdict rests on either. All 35 reference records were found and match, using the DOI the PDF links for [18]; [19] now carries a different title on arXiv.

## 7. Methods

Field dependence in two orientations and an independent ribbon are sound controls. The data deposit is a strength. Gaps: electrostatic extraction (no definition or uncertainty), parity analysis (device state, DC bias, thresholds, parity labelling), undisclosed bias shifts, and no replication.

## 8. What would settle the open questions

1. Device, cooldown and bias record of VG_001 and VG_003, with a diamond map of the same state (I-1).
2. Data from further co-grown devices (I-2).
3. Smaller items: a normal-state diamond-edge fit with a stated E_C convention, a model fit of the island density of states, interface microscopy, and confirmation of the field value for Fig. 4f.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: technique yields a proximitized TI island | established |
| A-02: allows scalable fabrication | established as a capability; yield not reported |
| B-01: robust Coulomb blockade | established |
| C-01: suppression that vanishes with field | established |
| C-02: consistent with proximity superconductivity | established |
| C-03: clear induced gap | established; the gap is soft |
| D-04: no charge-parity preservation | established |
| E-02: versatile platform | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | technique yields island | 2 | Supported | none | High |
| A-02 | scalable fabrication | 2 | Supported | none | Medium |
| A-03 | clean interfaces | 2 | Partially Supported | Minor | Medium |
| A-04 | reproducible barriers | 2 | Unsupported | Major | High |
| A-05 | barrier about 1 nm | 1 | Unsupported | Minor | Medium |
| A-06 | TI composition | 1 | Unsupported | Minor | Medium |
| A-07 | TEM/EDS stack | 1 | Supported | none | Medium |
| B-01 | robust Coulomb blockade | 1 | Supported | none | High |
| B-02 | constant charging energy | 1 | Supported | none | High |
| B-03 | E_C = 95 µeV | 1 | Partially Supported | Minor | Medium |
| B-04 | lever arm 4e-4 | 1 | Partially Supported | Minor | Medium |
| B-05 | mask screening | 2 | Unsupported | Minor | Medium |
| B-06 | island spans trench | 2 | Unsupported | Minor | Medium |
| C-01 | suppression vanishes with field | 2 | Supported | none | High |
| C-02 | consistent with proximity effect | 2 | Supported | none | High |
| C-03 | clear induced gap | 2 | Supported | none | Medium |
| C-04 | ribbon gap 200 µeV | 1 | Supported | none | High |
| C-05 | B_c,in 0.4 T | 1 | Supported | none | High |
| D-01 | no 1e to 2e transition | 2 | Supported | none | High |
| D-02 | equal even and odd means | 2 | Partially Supported | Major | Medium |
| D-03 | B_perp = 0.1 T | 1 | Contradicted | Minor | Medium |
| D-04 | no parity preservation | 2 | Supported | none | High |
| D-05 | charge-jump broadening | 1 | Partially Supported | Minor | Medium |
| D-06 | soft-gap consistency | 2 | Supported | none | High |
| D-07 | leads as quasiparticle source | 2 | Partially Supported | Minor | High |
| E-01 | first proximitized TI island | 2 | Supported | none | Medium |
| E-02 | versatile platform | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Frohn et al., doi:10.5281/zenodo.23214639 | full_text | confirmed |
| C-002 | Frohn et al., doi:10.1021/acs.nanolett.6c02350 | full_text | confirmed |
| C-003 | Shen et al., doi:10.1038/s41467-018-07279-7 | full_text | confirmed |
| C-004 | Aumentado, doi:10.1103/PhysRevLett.92.066802 | full_text | confirmed |
| C-005 | Eiles, doi:10.1103/PhysRevLett.70.1862 | abstract | corrected |
| C-006 | Hanson, doi:10.1103/RevModPhys.79.1217 | full_text | confirmed |
| C-007 | Atanov et al., arXiv:2603.24220 | full_text | confirmed |
| C-008 | Cho et al., doi:10.1021/nl203851g | full_text | confirmed |
| C-009 | Jing et al., doi:10.1002/adma.201903686 | full_text | confirmed |
| C-010 | Witmans et al., doi:10.1002/aelm.202500027 | abstract | confirmed |
| C-011 | Ngabonziza et al., doi:10.1103/PhysRevB.92.035405 | full_text | confirmed |
| C-012 | Schmitt et al., doi:10.1088/1361-6668/aca4fe | abstract | unverified |
| C-013 | Schüffelgen et al., doi:10.1038/s41565-019-0506-y | metadata | unverified |

## Appendix C: Limits of this review

- [31] and [32] not read in full; Eiles et al. and [27] read as abstracts; most other sources read as preprints.
- The deposit does not identify devices or cooldowns, so the cause of the period mismatch is not known. The bias offset of the two sweeps is estimated from DC current and is approximate.
- Diamond heights extracted here depend on the conductance threshold; they show a field dependence but are not a replacement for an edge fit.
- The COMSOL model is not deposited and was not re-run.
- The novelty search was two web queries.
- The published version was compared only for the passages named in C-002.
