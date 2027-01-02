# Review of "Low loss superconducting resonators enabled by aluminum microstructural engineering and dielectric trimming"

| | |
|---|---|
| Paper | arXiv:2607.22265, v2 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper heats the substrate during aluminium deposition (RT to 300 °C) and trims the silicon around coplanar-waveguide resonators with three etches, then reports single-photon internal quality factors Qi. The data show coarser, rougher films with heating, a tenfold rise of Qi with temperature on unetched chips, and a further rise of about 2.5 times in median Qi with the best etch. They do not show the headline separation of the two effects: in Fig. 9(c), as the bars read consistently with Fig. 8, trimming the room-temperature film removes almost all of the non-TLS loss that heating is credited with removing. The TLS values in the inset exceed the total measured loss. The quoted 6e4 and 2.3e6 are single best resonators; medians give about 26 times, not two orders of magnitude.

**In plain language.** The authors made better superconducting circuits by growing the metal hot and by etching away some silicon. Both seem to help. The paper's explanation that each fixes a different kind of loss does not follow from its own plots. The headline numbers come from the best individual devices.

## 2. What the paper establishes

- Heating during deposition coarsens and roughens the aluminium films (A-01, A-06).
- On unetched chips, Qi rises from about 4e4 to 4e5 between room temperature and 300 °C (C-01), in the single-photon range on the stated attenuation budget (C-10).
- At 300 °C, median Qi rises through the three etches to about 1e6 for the smooth Tropic chip, which also has the lowest TLS loss of the four (D-03). Etch depth raises the frequency (B-06).
- Eight resonators per chip with box plots, a power sweep to about 1e6 photons and a stated attenuation chain are useful practice.
- Several routine statements and citations stand (A-05, B-01, B-02, D-05, E-01, E-03, E-04).

## 3. Main problems

### 3.1 Critical

None. Every headline claim survives in some narrower form.

### 3.2 Major

#### I-1: The two levers are not shown to act on separate channels (D-06)

The conclusion says the levers are independent: heating reduces non-TLS loss and trimming reduces TLS loss. Fig. 9(c) draws the four etches as stacked segments. Read as segments, they reproduce the Fig. 8 totals. The room-temperature film then has non-TLS loss of about 26e-6 unetched and about 1e-6 trimmed, as low as trimmed 300 °C films, and heating gives no consistent gain once a chip is trimmed. Trimming therefore acts strongly on non-TLS loss. Read as cumulative heights, the bars would contradict Fig. 8. The caption does not say which is meant, so the finding rests on the reading that agrees with Fig. 8. What stands is narrower: heating lowers non-TLS loss on unetched chips, and trimming lowers TLS loss on the 300 °C film. A table of Qlp and Qhp for all sixteen chips would settle it.

#### I-2: Grain size as the cause of lower non-TLS loss (D-01, D-07, D-08, D-09, A-04)

The trend holds for one unetched chip per temperature, with roughness changing too and no Tc or resistivity data. The oxide-free argument rests on a 20 nm EDS map, which cannot exclude a nanometre oxide, and absence of oxide would not by itself show that boundaries dissipate. Ref. [41] attributes the benefit of fewer boundaries to lower TLS loss near the substrate (read as preprint [C-001]).

#### I-3: TLS loss values and their attribution (D-02, D-04, D-10)

Eq. 2 requires TLS loss to be no larger than 1/Qlp. The Fig. 9(c) inset means (4.1 and 1.8e-6 for unetched and Stropic) exceed the median total loss of Fig. 8 (2.5 and 1.0e-6) and are about 4–6 times the bar segments. The ordering survives, the sizes do not. No participation analysis assigns the loss to the substrate–air interface.

#### I-4: Headline numbers are single best resonators (C-02, C-03, C-06)

2.3e6 is one outlier; its chip's median is about 1.0e6. 6e4 is the best room-temperature resonator (median 3.8e4). "Stropic roughly doubles Rtropic" is 1.47 times in medians with overlapping ranges. The fit inset's −2.8 dB depth does not match a Qi of order 1e6 with the stated Qc.

#### I-5: Sidewall smoothness and etch depth are not isolated (B-05, C-07, C-09, C-08)

Depth differs between all four etches and rises in the same order as Qi. Chamber pressure changes more than roughness, no roughness value is reported in the main text, and the 3 µm control sits in a supplement that is not available (C-08, Cannot Evaluate).

#### I-6: Surface quality of the Tropic etch (B-04)

SEM shows a smoother floor. No roughness, defect or chemical measurement supports "minimal defects and redeposition".

## 4. Minor and cosmetic points

- The introduction gives 1.2 µm average grain size; Fig. 3 and §2.1 give 570 nm (A-03).
- "Two orders of magnitude" is 38 times at most (C-04); "40 times over the unetched baseline" in §2.3 does not match the baseline just named (C-05).
- AFM sizes are not verified as grains (A-02); Fig. 6 lacks scale bars (B-03); local trimming is not demonstrated (B-07).
- The redeposition citation is not borne out by [21]; [48] was not read (B-08).
- Eq. 3 prints ħf for hf and gives no frequency dependence at 10 mK (D-12). Eq. 2 decomposition is shown for one resonator (D-11).
- [41]'s rising high-frequency loss is non-TLS (E-06); its result is not limited to one frequency (E-02); [43] concerns niobium (E-05). Novelty (E-07) was not checked; the device forecast (E-08) is untested.
- Ref. [42] lists the first author as Aguilar-Sanchez; the record gives Yánez-Parreño.
- Fig. 1 caption keeps "[using buffered oxide etch (BOE 7:1) / in dilute HF]"; the Fig. 10 caption calls a bar chart of four films the topography of a 300 °C film; Fig. 7's caption says boxes span the range and whiskers extend to the full range; §4 describes a reflection setup for an S21 feedline measurement.
- Sonication was used on unetched and anisotropic chips but not on Tropic chips.

## 6. References

[31], [42], [44] and [47] support their use; [41] and [43] support it in part; [21] does not support the SF6 redeposition statement; [48] and [49] could not be read.

## 7. Methods

Film trends are clearly displayed. The weak points are the unstated fit model and overcoupled resonators, an unexplained and internally inconsistent decomposition figure, one chip per condition with coupled variables, coarse chemical mapping, and a missing supplement.

## 8. What would settle the open questions

1. A table of frequency, Qc, Qlp and Qhp for every resonator on all sixteen chips, with the fit model and the definition of Fig. 9(c). This, with item 2, would resolve the most serious finding (I-1).
2. Replicate chips for the room-temperature unetched and trimmed conditions, with the same cleaning.
3. Matched-depth Rtropic and Stropic etches with measured sidewall roughness and participation simulations.
4. STEM-EELS or ToF-SIMS of interfaces and boundaries; Tc and resistivity of the films.
5. The supplementary notes.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: heating enlarges grains | established |
| B-04: ultra-smooth, low-defect surface | established in part |
| C-02: single-photon Qi of 2.3e6 | established in part |
| C-03: improvement from 6e4 to 2.3e6 | established in part |
| D-01: temperature lowers non-TLS loss | established in part |
| D-02: trimming lowers TLS loss | established in part |
| D-06: two independent levers on two channels | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Heating enlarges grains | 1 | Supported | none | High |
| A-02 | Average grain sizes | 1 | Partially Supported | Minor | Medium |
| A-03 | Grain size of 1.2 µm | 1 | Contradicted | Minor | High |
| A-04 | Oxide-free substrate–metal interface | 2 | Unsupported | Major | High |
| A-05 | No detectable oxide at one boundary | 1 | Supported | none | Medium |
| A-06 | Heating roughens the films | 1 | Supported | none | High |
| B-01 | Aluminium etch removes some silicon | 1 | Supported | none | High |
| B-02 | Anisotropic etch is smooth and vertical | 1 | Supported | none | Medium |
| B-03 | CHF3 step smooths the trench floor | 2 | Partially Supported | Minor | Medium |
| B-04 | Ultra-smooth, low-defect surface | 2 | Partially Supported | Major | Medium |
| B-05 | Rtropic and Stropic differ only in sidewall roughness | 2 | Unsupported | Major | Medium |
| B-06 | Frequency rises with etch depth | 1 | Supported | none | High |
| B-07 | Post-fabrication trimming | 2 | Partially Supported | Minor | High |
| B-08 | SF6 roughness from redeposition | 1 | Cannot Evaluate | Minor | Low |
| C-01 | Mean Qi rises with deposition temperature | 2 | Supported | none | Medium |
| C-02 | Single-photon Qi of 2.3e6 | 2 | Partially Supported | Major | High |
| C-03 | Improvement from 6e4 to 2.3e6 | 2 | Partially Supported | Major | High |
| C-04 | Two orders of magnitude | 1 | Contradicted | Minor | High |
| C-05 | Forty times over the unetched baseline | 1 | Contradicted | Minor | High |
| C-06 | Stropic doubles Rtropic | 2 | Contradicted | Major | High |
| C-07 | Gain from smoothing alone | 2 | Unsupported | Major | High |
| C-08 | Etch-depth control | 2 | Cannot Evaluate | Minor | High |
| C-09 | Improvement not from etch depth | 2 | Unsupported | Major | Medium |
| C-10 | Single-photon regime | 1 | Supported | none | Medium |
| D-01 | Temperature lowers non-TLS loss, TLS constant | 2 | Partially Supported | Major | Medium |
| D-02 | Trimming lowers TLS loss | 2 | Partially Supported | Major | Medium |
| D-03 | Stropic has the lowest TLS loss | 2 | Supported | none | Medium |
| D-04 | Inset TLS loss values | 2 | Contradicted | Major | High |
| D-05 | Levers used separately or combined | 1 | Supported | none | High |
| D-06 | Two independent levers on two channels | 2 | Partially Supported | Major | Medium |
| D-07 | Grain-boundary loss is non-TLS because boundaries are oxide-free | 2 | Unsupported | Major | High |
| D-08 | Fewer boundaries lower non-TLS loss | 2 | Unsupported | Major | Medium |
| D-09 | Boundary density, not roughness, dominates | 2 | Unsupported | Major | High |
| D-10 | TLS loss set at substrate–air interface | 2 | Partially Supported | Major | Medium |
| D-11 | Power-dependent decomposition | 1 | Partially Supported | Minor | Medium |
| D-12 | Effective where TLS loss is most pronounced | 2 | Unsupported | Minor | High |
| E-01 | Thicker films gave higher Qi before | 1 | Supported | none | Medium |
| E-02 | No clear correlation known | 1 | Partially Supported | Minor | Medium |
| E-03 | Cryogenic growth gave no improvement | 1 | Supported | none | High |
| E-04 | Boundary oxides are a known loss source | 1 | Supported | none | High |
| E-05 | TLS and non-TLS origins from literature | 1 | Partially Supported | Minor | High |
| E-06 | Prior work at higher frequency | 1 | Partially Supported | Minor | Medium |
| E-07 | Tropic etch introduced here | 2 | Cannot Evaluate | Minor | Low |
| E-08 | Gains will carry to quantum devices | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. Biznárová et al., doi:10.1038/s41534-024-00868-z | full_text | confirmed |
| C-002 | W. J. Yánez-Parreño et al., doi:10.1103/7kzr-571v | full_text | confirmed |
| C-003 | M. V. Altoé et al., doi:10.1103/PRXQuantum.3.020312 | full_text | confirmed |
| C-004 | C. R. H. McRae et al., doi:10.1063/5.0017378 | full_text | confirmed |
| C-005 | C. Müller et al., doi:10.1088/1361-6633/ab3a7e | full_text | confirmed |
| C-006 | K. P. Larsen et al., doi:10.1149/1.2357723 | metadata | unverified |
| C-007 | E. V. Zikiy et al., doi:10.1038/s41598-023-42332-6 | full_text | confirmed |
| C-008 | J. Wenner et al., doi:10.1063/1.3637047 | full_text | confirmed |
| C-009 | S. K. Karuppannan et al., doi:10.1002/admi.202500020 | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Notes S1–S5 and the raw data were not available.
- [48] and [49] were not read; no statement against the paper rests on them. All other sources were read as preprints, not published versions.
- Values from figures were read by eye from 300–600 dpi renders (bars ±0.2e-6, Qi ±5%).
- Background references without identifiers were not record-checked. No prior-art search was made.
- Ad hoc item P-17 rests on unverified judgement, as does the remark in B-04 about fluorocarbon films.
