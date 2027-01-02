# Review of "20 Second Parity Lifetime in an InAs–Pb Tetron Device"

| | |
|---|---|
| Paper | arXiv:2606.03884v2 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a Pb-based InAs tetron in which parity switches on a scale of tens of seconds, against milliseconds in earlier Al-based devices, with an rf method for measuring the wire-end energy splitting and transport data showing a larger topological gap on a test wire. The long switching time and the h/2e-periodic, injection-driven signal are well supported. The causal and interpretive statements go further than the data: one wire, compared with earlier devices that differ in several ways, cannot isolate the gap or the superconductor as cause, and the measured state is not shown to be Majorana. Two statements disagree with the paper's own figures: the dwell histogram does not follow a single exponential, and the displayed conductance cut shows a clear zero-bias peak at only one end of the test wire.

**In plain language.** The team built a new version of a device meant to hold a fragile quantum property, and that property now flips about once every half minute instead of every few thousandths of a second. That measurement looks solid. The explanation for why, and the claim that the device hosts the special particles it is designed for, are not yet proven.

## 2. What the paper establishes

- A two-level signal at a parity-sensitive point that switches on a scale of tens of seconds, with intervals up to about 145 s (D-02), more than three orders of magnitude longer than the cited Al values (E-06) and about seven orders longer than 1 µs (E-07).
- Driven parity switching gives a flux-periodic two-level response with a period matching h/2e, which vanishes between flux maxima (D-01, D-06). This is a well-built check against direct pick-up.
- An rf method that reads parity-dependent resonance shifts at the level of a few µeV, with low-energy signal seen from both ends and E_M of order 1 µeV in a region of gate and field (C-01, C-03, C-06).
- A test wire with a TGP-passing region, extracted gaps of tens of µeV and a region larger than the cited Al devices (B-02, B-05); a planar induced gap near 400 µeV, high mobility and an abrupt interface (A-01, A-04, A-05).
- Localization lengths above 1 µm over most of the lowest subband (A-06).
- The cited Al baselines and Pb-island precedent are reported faithfully (E-03, E-04, E-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The gap and the superconductor are not isolated as the cause (E-01, E-02, E-08)

The comparison is between one new device and earlier Al devices. Superconductor, substrate, quantum well and layout changed together, and the field, temperature and shielding of the new lifetime run are not stated. Quasiparticle poisoning depends strongly on environment: stray infrared alone changes quasiparticle density in Al circuits by large factors [C-007]. No quasiparticle density or temperature dependence is measured. What stands is that the new platform shows a larger gap on a test wire and a far longer lifetime on a tetron, consistent with the principle. A same-layout Al/Pb comparison in one setup would resolve it.

#### I-2: The long lifetime is not shown to be a Majorana parity lifetime (D-05)

The measured wire was tuned by rf spectroscopy, which the paper says applies to trivial or topological states. The cited interferometry work states that this measurement does not by itself distinguish Majorana modes from fine-tuned trivial states [C-003]. The TGP data come from a different wire. Established: a long Z-parity lifetime of a low-energy state.

#### I-3: Right-end zero-bias peak not visible in the displayed cut (B-03, B-04)

![Fig. 3(d) local conductance, left and right junctions](figures/fig3d_local_conductance.png)

*Compare zero bias between G_LL (left) and G_RR (right). From Fig. 3(d) of Microsoft Quantum, arXiv:2606.03884v2; cropped to the two local-conductance panels from the embedded image and resized. The field axis, about 3.6 to 5.1 T from left to right, is labelled under the omitted lower panels.*

G_RR is 0.01–0.11 e²/h at zero bias from 3.75 to 4.45 T, against 0.4–0.7 e²/h for G_LL (colour-bar reading, about ±0.03). The text and caption say peaks persist at opposite ends. The protocol's region in Fig. 3(c) is not disputed here; it may rest on other cutter settings or a sensitive peak detector, which should be shown.

#### I-4: "No longer limited by quasiparticles" exceeds what was tested (E-11)

Only Z parity of one wire, read continuously at one operating point, was followed. No X or two-qubit measurement, error rate or second wire is reported, while the sentence speaks of qubit operations in general.

## 4. Minor and cosmetic points

- A-02: the 570 µeV nanowire gap has no data.
- A-03: α of 12–16 meV nm "in Pb-proximitized NWs" is an estimate; the opened preprint of [78] shows the Sb enhancement under Al.
- A-07: robustness does not follow from the ratio of localization to clean coherence length alone (ℓ is about 0.45 µm at the bottom of the lowest subband).
- D-03: the plotted dwell times do not follow one exponential (details below). The tens-of-seconds scale is unaffected.
- E-12: "smaller than typical values in earlier Al-based devices" is not shown: the cited Al tetron paper estimates E_M ∼ 0.1–0.3 µeV from a model [C-001], below the roughly 1 µeV floor here.
- B-01: lever arm and g factor of the test wire are missing.
- C-02, C-04: the 1 µeV resolution is expected, not measured; data bound E_M at about 2–3 µeV rather than below 1 µeV.
- C-05, C-07, C-08: Majorana oscillations, threshold robustness and parallel tuning are not shown.
- D-04: ±1 s is only a fit error.
- E-09, E-10: the substrate effect and suppressed generation are argued, not measured.
- E-13: τ_X should scale as E_M^-2, not E_M^2.
- E-14, E-15: forecasts for τ_X and tiling are untested.
- The Fig. 4 caption says panels (c,e) are measured on QD1 (QD2); the text and axes say (c) is read on QD2.
- No data or code availability statement.

**Dwell histogram (D-03).**

![Fig. 6(e) dwell-time histogram](figures/fig6e_dwell_histogram.png)

*Compare the bars above about 70 s with the black fit line. From Fig. 6(e) of Microsoft Quantum, arXiv:2606.03884v2; cropped from the embedded image and resized.*

Read from the bars (323 of 324 counts): 36 intervals above 68 s where τ = 22 s predicts about 14, and 17 above 98 s where it predicts 4. χ² is 68 for 13 degrees of freedom at τ = 22 s, and 44 for 16 at the best single τ of 27 s. Without the first bin a single τ ≈ 30 s is marginally compatible (p ≈ 0.07). The quoted 22 ± 1 s should be revisited (D-04).

## 6. References

[59], [60], [61] and [53] support their baseline uses, with two exceptions for [59]: the τ_X exponent, which it contradicts, and the E_M comparison, which it does not establish. [78] supports the Sb enhancement under Al only. [62] and [89] support the quasiparticle argument in part; [68] concerns stray light and not the effect of a higher gap. Each was read as a preprint. Crossref lists a publisher correction (2024-03-29) to [60], not opened.

## 7. Methods

Sound: reversed-role rf spectroscopy, the driven flux null, hysteresis thresholding. Gaps: TGP disclosure for the test wire, measured E_M noise floor and lever arm, dwell statistics with censoring and run conditions, a one-factor comparison with Al, and data availability.

## 8. What would settle the open questions

1. Same-layout Al and Pb devices in one cryostat, with lifetime against temperature (I-1).
2. A discriminating topological test on the measured tetron wire, or X-loop lifetimes against E_M (I-2).
3. G_RR cuts per cutter setting with the TGP decision (I-3).
4. X-loop and two-qubit measurements and error rates on several wires (I-4).
5. Unbinned, per-trace dwell analysis and long traces off the flux maximum (D-03).

There is no Critical finding. Items 1 to 4 address the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: gap improves performance, validated | established in part |
| E-02: Pb improves topological robustness | established in part |
| C-01: rf method with µeV precision | established |
| B-02: top-quintile gap ≈ 70 µeV | established |
| B-05: improvement over Al platform | established |
| D-01: h/2e bimodality on parity switching | established |
| D-02: ∼20 s switching time | established |
| D-05: Majorana parity lifetime > 20 s | established in part |
| E-06: over three orders longer than Al | established |
| E-07: orders longer than µs operations | established |
| E-11: no longer quasiparticle limited | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Induced gap, planar | 1 | Supported | none | High |
| A-02 | Induced gap, nanowire | 1 | Unsupported | Minor | High |
| A-03 | Spin-orbit coupling | 2 | Partially Supported | Minor | Medium |
| A-04 | Mobility | 1 | Supported | none | High |
| A-05 | Interfaces | 1 | Supported | none | Medium |
| A-06 | Localization length | 2 | Supported | none | High |
| A-07 | Disorder robustness | 2 | Partially Supported | Minor | Medium |
| B-01 | TGP region size | 2 | Partially Supported | Minor | Medium |
| B-02 | Topological gap | 2 | Supported | none | Medium |
| B-03 | Zero-bias peaks at both ends | 2 | Contradicted | Major | Medium |
| B-04 | Hallmark signatures | 3 | Partially Supported | Major | Medium |
| B-05 | Improvement over Al | 2 | Supported | none | Medium |
| C-01 | rf technique | 2 | Supported | none | Medium |
| C-02 | Resolution | 2 | Partially Supported | Minor | Medium |
| C-03 | E_M in region of interest | 2 | Supported | none | High |
| C-04 | E_M below 1 µeV | 2 | Partially Supported | Minor | Medium |
| C-05 | Majorana oscillations | 2 | Unsupported | Minor | Medium |
| C-06 | Correlated regions | 2 | Supported | none | Medium |
| C-07 | Threshold robustness | 1 | Unsupported | Minor | High |
| C-08 | Scalable tuning | 2 | Partially Supported | Minor | High |
| D-01 | h/2e bimodality | 2 | Supported | none | High |
| D-02 | ~20 s switching time | 3 | Supported | none | Medium |
| D-03 | Single exponential | 2 | Contradicted | Minor | Medium |
| D-04 | τ_Z = 22 ± 1 s | 2 | Partially Supported | Minor | High |
| D-05 | Majorana parity lifetime | 3 | Partially Supported | Major | Medium |
| D-06 | Driven switching | 1 | Supported | none | High |
| E-01 | Gap principle validated | 3 | Partially Supported | Major | Medium |
| E-02 | Robustness from Pb | 3 | Partially Supported | Major | Medium |
| E-03 | Pb islands 2e | 1 | Supported | none | Medium |
| E-04 | Al gap baseline | 2 | Supported | none | Medium |
| E-05 | Al lifetime baseline | 2 | Supported | none | High |
| E-06 | Three orders of magnitude | 3 | Supported | none | Medium |
| E-07 | Against operation time | 1 | Supported | none | High |
| E-08 | Attribution to Pb | 3 | Unsupported | Major | Medium |
| E-09 | Substrate effect | 2 | Unsupported | Minor | High |
| E-10 | Gap suppresses generation | 2 | Partially Supported | Minor | Medium |
| E-11 | No longer QP limited | 3 | Partially Supported | Major | Medium |
| E-12 | Smaller E_M than Al | 2 | Unsupported | Minor | Medium |
| E-13 | τ_X scaling | 2 | Contradicted | Minor | High |
| E-14 | τ_X forecast | 3 | Unsupported | Minor | Medium |
| E-15 | Tileable array | 3 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Aghaee et al., arXiv:2507.08795v2 | full_text | confirmed |
| C-002 | Aghaee et al., arXiv:2207.02472v4 | full_text | confirmed |
| C-003 | Aghaee et al., arXiv:2401.09549v4 | full_text | confirmed |
| C-004 | Zimmerman et al., arXiv:2605.13722v1 | full_text | confirmed |
| C-005 | Kanne et al., arXiv:2002.11641v1 | full_text | confirmed |
| C-006 | Aumentado et al., arXiv:cond-mat/0308253v1 | full_text | confirmed |
| C-007 | Barends et al., arXiv:1105.4642v1 | full_text | confirmed |
| C-008 | Wilson and Prober, arXiv:cond-mat/0310525v1 | full_text | confirmed |

## Appendix C: Limits of this review

- No raw data: values for Figs. 3, 5 and 6 were read from raster images, with colour-bar inversion for Figs. 3(d) and 5(d).
- The χ² analysis uses binned counts recovered from bar heights (one count of 324 not recovered), takes the bin width from the axis ticks and ignores censoring.
- The published correction to [60] was not opened.
- Preprint versions of [53], [60], [61], [62], [68], [89] were read, only in the sections relevant here; published versions were not opened.
- Background references were record-checked where an identifier exists and not read; [54]–[56] (novelty over earlier large-gap work) and [86], [87] were not opened.
- No supplementary material is referred to.
- The sources of the core checklist cards are method background and were not re-verified for this paper.
