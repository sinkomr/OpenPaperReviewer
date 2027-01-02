# Review of "Fermiology and the Candidate Chiral Superconductor in Rhombohedral Tetralayer Graphene"

| | |
|---|---|
| Paper | arXiv:2606.05356v1 |
| Notices on the paper | none found on the arXiv page (checked 2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports Shubnikov-de Haas oscillations in one rhombohedral tetralayer graphene device: a single-pocket quarter metal at high density, and at lower density a "multitone" state with two high frequencies, nearly independent of gate density, which a single simply connected pocket cannot produce. That observation is well supported, including its presence across the superconducting densities in the field windows used. Two further steps are only partly established. First, that the multitone state is the superconductor's normal state at zero field: it is seen only with fields extending well above the critical field, the paper's zero-field extrapolation of the quarter-metal boundary reaches only about the upper edge of the dome, and an earlier report's evidence to the contrary is not discussed. Second, that spin- and valley-polarized three-pocket (and related) states are ruled out: the beyond-Onsager check is a density-of-states calculation, which does not show how such effects appear in resistance. The first is the most important reason for caution, because it carries the implications for pairing and topology.

**In plain language.** The paper measures how the electrons move in a graphene material just outside its superconducting state. It finds a more complicated pattern than expected, and that finding holds up. It is less certain that this pattern belongs to the state the superconductivity grows out of when no magnetic field is applied. It is also less certain that the simpler explanations for the pattern have been ruled out.

## 2. What the paper establishes

- Superconductivity in this device with Tc ≈ 175 mK, suppressed by about 0.4 T, with an anomalous Hall response above Tc and a periodic modulation of the critical current (A-01, A-04, A-05).
- A circular quarter metal at high density, with effective mass rising from about 0.39 to 0.7 electron masses on approaching the transition (B-01, B-02).
- A sharp change to a different spectrum at lower density, at or above the superconducting densities, with two high tones that persist to about 670 mK and vary little with density (B-03 to B-07, C-02, C-05).
- In field, that spectrum covers the superconducting densities at each displacement field shown, and at D/ε0 = 1 V/nm it persists well above Tc (C-03).
- That spectrum is not that of a single simply connected pocket (C-01).
- A simple one-band model in the Onsager picture and a non-interacting density-of-states simulation do not reproduce the two tones (D-02, D-03); a localized reservoir or metallic Wigner crystal is offered, as a hypothesis (D-10).

Done well: raw resistance and background-subtracted maps are both shown; the main spectra are repeated across background methods and contact pairs; competing states are stated explicitly, and several limits are stated by the paper itself.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The multitone state is not identified as the zero-field parent state (C-04, E-01, E-03)

The spectra that identify the state need field windows reaching at least 2.5 T, about six times the critical field. For zero field the paper has one estimate, a linear extrapolation of the quarter-metal boundary (Fig. S3). Densities in 10^12 cm^-2, read from the figures (±0.02):

| D/ε0 (V/nm) | 1.04 | 1.02 | 1.00 | 0.98 | 0.95 |
|---|---|---|---|---|---|
| quarter-metal onset extrapolated to B = 0 (Fig. S3) | 0.70 | 0.66 | 0.60 | 0.57 | 0.50 |
| upper edge of zero resistance (Fig. 2a) | 0.69 | 0.66 | 0.62 | 0.59 | not zero |
| upper edge of dome shading (Fig. 4c) | 0.68 | 0.68 | 0.65 | 0.62 | 0.55 |

![Fig. S3c with the dome shading edge overlaid](figures/figS3c_dome_edge.png)

*What to look at: the black line (the paper's quarter-metal boundary) reaches B = 0 at 0.60, to the left of the green line (upper edge of the Fig. 4c shading, 0.65, added by this review; other panels of the paper put the edge at 0.58-0.63). No data exist below 0.6 T in this panel. From Fig. S3c of Kalantre et al., arXiv:2606.05356v1, CC BY 4.0; cropped, green line added.*

The extrapolation does not contradict the claim for most of the dome, but it leaves no margin at the upper edge: against the zero-resistance edge it falls short by about 0.02-0.03 at D = 0.98-1.00, near the reading precision, and against the Fig. 4c shading by up to 0.05. The paper gives that edge at D = 1.00 as 0.58 in the text, about 0.59-0.61 in Figs. 2c and 2d, and 0.65 in the Fig. 2 caption and Fig. 4c. Fig. 4b moves the plotted boundary up by averaging the extrapolation with a finite-field onset (S3). The preprint of [1], on other devices, reported that the quarter-metal boundary moves to lower density on cooling until it encloses SC1 [C-001]; the paper does not discuss this.

The authors' best reply is that Sec. VI calls the identification "likely" and says a field-induced state below 0.5 T cannot be fully excluded. The introduction ("We therefore identify") and the topology argument ("does not emerge from the CQM") drop that caution, so the finding stays Major.

What stands: the multitone state is the leading candidate parent, and is what is found next to superconductivity in field. What would resolve it: one dome-edge definition, the boundary with uncertainties on the zero-field map, and a probe of the boundary that works at zero field (anomalous Hall, resistive feature).

#### I-2: Exclusion of the candidate states does not cover transport-only oscillations (D-04, D-05)

The paper states that breakdown does not alter its exclusion because its Landau-level calculation includes "all breakdown effects". That calculation gives density-of-states frequencies (S15C), while the measurement is Rxx. The paper's reference [24] says quantum-interference oscillations appear in transport and not in thermodynamic properties [C-002]. A later, unreviewed preprint computes the resistivity of the same non-interacting model and reports two nearly flat tones above n from breakdown among three pockets, much weaker in the density of states [C-003]. This review did not reproduce that calculation. The nematic states were compared only by Onsager counting. Resolution: a transport calculation for each candidate, set against the temperature dependence of each tone.

## 4. Minor and cosmetic points

- A-02 (Minor): negative dV/dI and negative four-terminal resistance (S7, S12) are not discussed; the Fig. 2e colour scale shows negative values dark, like zero.
- A-03 (Minor): field training does not separate trapped flux from sweep direction.
- A-06 (Minor): 0.4 T is "comparable" to a report whose preprint gives about 0.6 to 1 T in tetralayer devices.
- A-07 (Minor): the cited orbital-moment work finds the sign of the effect depends on band structure.
- A-08 (Minor): contact dependence is put down to disorder in the text and to competing phases "not" disorder in the S7 caption.
- B-08 (Cosmetic): low tones are weak but not gone at 284 mK.
- C-06 (Minor): the "all displacement fields" pattern is less clean at D = 0.90 and 1.04.
- D-06 (Cosmetic): 1.2 - 0.9 is 0.3, not 0.2.
- D-07 (Minor): the sum-rule search is not shown.
- D-09 (Minor): Table S1 implies about ten times stronger damping in the multitone state, which bears on the disorder argument.
- E-05 (Minor): the earlier identification of the parent state had temperature-dependent evidence behind it, more than a conjecture.

## 6. References

[23], [46] and [47] support the use made of them. [1] and [31] support it in part (C-001, C-004). [24] supports the existence of non-Onsager frequencies and, at the same time, limits what a density-of-states calculation can exclude (C-002). [48] was read as an abstract only [C-009]; most background references were not opened. [49] is cited under the title of an earlier arXiv version (v4); the current version is retitled [C-008].

## 7. Methods

Sound: background subtraction and its robustness, effective-mass fits, disclosure of contact pairs. Gaps: uncertainties on frequencies, Tc, Bc and boundary positions; the zero-field location of the phase boundary relative to the dome; no transport modelling; undiscussed negative resistance; undiscussed damping difference; one device.

## 8. What would settle the open questions

1. Locate the quarter-metal/multitone boundary at zero field across the dome, with one dome-edge criterion (smallest set for I-1, with item 2).
2. Spectra from low-field windows near the upper dome edge, and temperature series at a second displacement field.
3. Transport (Kubo or network) calculations for three-pocket, annular, nematic and intervalley-coherent states (I-2).
4. Peak tables with uncertainties and the Luttinger combinations tested; Dingle analysis per tone against n.
5. Signed dV/dI and reciprocity measurements for all contact pairs; a second device.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: quarter metal at high density | established |
| C-01: spectrum incompatible with a simple quarter metal | established |
| C-02: transition at or above the superconducting onset | established |
| C-03: multitone state throughout the superconducting region at B > Bc | established |
| C-04: multitone state is the parent state | established in part |
| D-05: annular, nematic, three-pocket states excluded | established in part |
| E-01: richer normal state reshapes the pairing search | established in part |
| E-03: topology argument challenged | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | critical temperature | 1 | Supported | — | High |
| A-02 | zero resistance | 2 | Partially Supported | Minor | Medium |
| A-03 | streaks | 2 | Partially Supported | Minor | Medium |
| A-04 | anomalous Hall response | 2 | Supported | — | Medium |
| A-05 | critical-current oscillations | 2 | Supported | — | Medium |
| A-06 | critical field | 2 | Partially Supported | Minor | Medium |
| A-07 | critical field expected for chirality | 2 | Partially Supported | Minor | Medium |
| A-08 | origin of contact dependence | 2 | Partially Supported | Minor | Medium |
| B-01 | circular quarter metal at high density | 2 | Supported | — | High |
| B-02 | effective mass | 2 | Supported | — | Medium |
| B-03 | oscillations below nc and robustness | 1 | Supported | — | High |
| B-04 | two high tones persist above Tc | 2 | Supported | — | High |
| B-05 | tones nearly flat in density | 2 | Supported | — | Medium |
| B-06 | not simple harmonics | 2 | Supported | — | Medium |
| B-07 | low-frequency weight | 2 | Supported | — | Medium |
| B-08 | low tones gone by 280 mK | 1 | Partially Supported | Cosmetic | Medium |
| C-01 | incompatible with a simple quarter metal | 2 | Supported | — | High |
| C-02 | transition at or above the onset of superconductivity | 3 | Supported | — | Medium |
| C-03 | multitone state throughout the superconducting region | 3 | Supported | — | Medium |
| C-04 | multitone state is the parent state | 3 | Partially Supported | Major | Medium |
| C-05 | abrupt change of spectrum | 2 | Supported | — | High |
| C-06 | same pattern at all displacement fields | 2 | Partially Supported | Minor | Medium |
| D-01 | model matches the quarter metal | 2 | Supported | — | Medium |
| D-02 | Landau-level model misses the tones | 2 | Supported | — | Medium |
| D-03 | toy model cannot give two flat tones | 2 | Supported | — | Medium |
| D-04 | breakdown does not change the exclusion | 3 | Unsupported | Major | Medium |
| D-05 | candidate states excluded | 3 | Partially Supported | Major | Medium |
| D-06 | annulus density | 1 | Partially Supported | Cosmetic | High |
| D-07 | no Luttinger-consistent combination | 2 | Unsupported | Minor | Medium |
| D-08 | intervalley coherent states | 2 | Supported | — | Medium |
| D-09 | disorder localization unlikely | 2 | Partially Supported | Minor | Medium |
| D-10 | metallic Wigner crystal as a possibility | 2 | Supported | — | Medium |
| E-01 | richer normal state | 3 | Partially Supported | Major | Medium |
| E-02 | still suggestive of chirality | 3 | Supported | — | Low |
| E-03 | topology challenged | 3 | Partially Supported | Major | Medium |
| E-04 | chiral pairing of a disk is topological | 1 | Supported | — | High |
| E-05 | what was previously conjectured | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [1] Han et al., preprint arXiv:2408.15233v2 | full text | confirmed |
| C-002 | [24] Leeb et al., arXiv:2408.15092v2 | full text | confirmed |
| C-003 | Zhao, Chou, Das Sarma, arXiv:2607.27207v2 | full text | confirmed |
| C-004 | [31] Zhu and Huang, arXiv:2601.12387 | full text | confirmed |
| C-005 | [23] Sato and Ando, arXiv:1608.03395v3 | full text | confirmed |
| C-006 | [46] Han et al., arXiv:2604.00113 | full text | confirmed |
| C-007 | [47] Dong et al., arXiv:2604.00114 | full text | confirmed |
| C-008 | [49] Qin et al., arXiv:2504.05129 (titles of v4 and v5 only) | abstract | corrected |
| C-009 | [48] Feng et al., arXiv:2604.09820 | abstract | confirmed |
| C-010 | [55] data repository, doi:10.25740/pp266vn3552 | none | unverified |

## Appendix C: Limits of this review

- [1] was read as preprint v2; the published version may differ, and A-06, E-05 and part of I-1 use it. An accepted manuscript is listed at the NIMS repository (mdr.nims.go.jp), which this session could not reach. Other references were also read as preprints.
- The data repository (doi:10.25740/pp266vn3552) could not be opened (api.datacite.org and purl.stanford.edu are blocked), so no data were re-analysed; values were read from figures.
- [48] was read as an abstract only, and most of the background references were not opened; their content is unverified.
- The calculation in C-003 was not reproduced.
- Checklist items P-25 to P-29 rest on the reviewer's judgement, without a verified benchmark.
