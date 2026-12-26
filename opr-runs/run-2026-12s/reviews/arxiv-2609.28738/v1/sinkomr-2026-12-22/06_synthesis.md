# Review of "Imaging an obstructed Wannier orbital"

| | |
|---|---|
| Paper | arXiv:2609.28738, v1 |
| Notices on the paper | none found on the abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper builds acoustic resonator lattices: two SSH chains and an extended kagome lattice designed to have an isolated flat band whose eigenstate is an f-like pattern on a hexagon around an empty site. It maps amplitude and phase with one driven cavity and cuts the lattice to produce boundary states. The design, the SSH contrast, and the alternating-sign pattern on the hexagon are well supported. The experimental image is weaker than described: it shows five of the six lobes (the sixth is the driven cavity) and has sizeable response outside the hexagon where the text says near zero. The corner mode's place inside the gap is not resolved. The "COMSOL" curves over the measured band map are compressed relative to the simulation shown earlier; this does not affect the flat band.

**In plain language.** The authors made a sound-wave model of a crystal and listened at each node. They do see the expected six-petal pattern, with one petal missing because the loudspeaker sits there. There is more sound just outside the pattern than the text says, and one of the "edge of the crystal" tones sits too close to other tones to be sure it is separate.

## 2. What the paper establishes

- The designed lattice has an isolated flat band with a compact hexagon eigenstate (C-02, C-03, C-04, C-05); this review reproduced the tight-binding bands and the gap from the stated parameters.
- The SSH chain cut through the strong bond shows end-weighted response at the simulated in-gap frequency, and the other chain does not (B-02, B-05). The control chain is a good design choice.
- At 5.782 kHz the response is concentrated in the central cell with alternating phase on the measured hexagon sites, unlike the spread response at 3.9 kHz (D-04, D-05, D-06, D-07, D-10).
- Cutting a corner produces a new corner-weighted resonance whose sign pattern agrees with tight binding at most sites (E-03, E-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The image is a damped driven response, not the orbital alone (D-03, D-08)

Fig. 4c plots no value at the driven inner-hexagon cavity. Sites just outside the hexagon next to the source reach about 0.6-0.7 of the inner maximum in marker diameter; the size legend puts them at roughly 0.45-0.65 in |p|, against "near zero" in the text. A point-driven check with the paper's tight-binding model, at a linewidth like that of the flat-band ridge in Fig. 4d, gives less leakage than this, so its cause (damping, direct coupling from the source, or something else) is not identified. The narrower statement that stands: the driven map has the f-like sign pattern on five hexagon sites plus a background. Resolve with the source-cavity datum, measured Q and a driven simulation or multi-source projection.

#### I-2: The corner mode is not shown to lie inside the gap (E-02, E-07)

5.702 kHz is 3 Hz above the lower gap edge implied by the paper's 83 Hz, and below the dispersive band top of the simulation (about 5.71 kHz) and of the measured map (about 5.72 kHz). Resonance widths here (about 60 Hz for the flat-band ridge of Fig. 4d; 0.12 kHz for the possibly blended corner peak) are far larger than these differences. The paper's tight-binding model, solved here, does predict a corner state inside its own gap, so the physics is plausible; the measurement does not resolve it. Resolve with a damped COMSOL simulation of the cut corner, the corner frequency from each model, and a sharper resonance.

## 4. Minor and cosmetic points

- A-02: "only where" severed, and a guaranteed mode, are stronger than a filling-anomaly statement.
- D-02: the white "COMSOL" curves of Fig. 4d match Fig. 3e only after about 6 % compression towards the flat band (lowest bands move by up to 130 Hz, about 3.5 %); no scaling is stated. The flat band and gap agree unscaled. An axis error in one panel would also explain it.
- B-03: only one in-band frequency, with 1.8-2.3 times variation, against "uniformly" in valence or conduction band.
- B-04: the chain interior is about one third of the ends, not silent.
- C-06: cavity dimensions are not given, so "the same pz resonant cavities" cannot be checked.
- D-01: 83 Hz has no stated derivation; the figure suggests roughly 65-85 Hz.
- D-11: an obstructed flat band is shown; an OAI phase at a stated filling is not.
- Cosmetic: the Fig. 5 phase scale reads -π to π, under which the plotted neighbours would be in phase; it presumably should be ±π/2 (E-01 stands).
- E-04: hybridization is asserted as the cause of the corner mode's spread; linewidth excitation is an ordinary alternative.
- E-06: only one non-trivial cut is studied.
- F-02: no quantum-geometric quantity is measured.
- F-03: screening of thousands of materials is not demonstrated.
- The lowest frequency tick of Fig. 4d (labelled 3.9) sits at 3.97 kHz on the scale of the others.

## 6. References

Ref. 24 supports its use (simulated isolated flat band in an extended kagome lattice) and already images plain-kagome compact states by the same method. Ref. 16's related preprint supports the statement. Ref. 15 (preprint, main text) supports both the experimental identification and the paper's description of its method. No reference was found to contradict the paper. Ref. 16's journal text was not opened.

## 7. Methods

Phase-sensitive fixed-source mapping and the control structures are sound. Missing: linewidths, source-cavity data, calibration, repeats, processing details of the band map, data and design files, and the cited supplement. The stated tight-binding model reproduces the bulk bands.

## 8. What would settle the open questions

1. Amplitude and phase at the driven cavity, per-site values and fitted linewidths (with item 2, the smallest set for I-1).
2. Driven, damped COMSOL simulations of the bulk and cut corner compared site by site (I-1, I-2).
3. Numerical simulation eigenfrequencies, measured peak positions and any overlay scaling (D-02).
4. A lower-loss or larger-gap sample to separate the corner mode from the band edge.
5. Data, design files and the supplementary information.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-04: engineered isolated flat band | established |
| D-03: direct image of the orbital centred in a void | established in part |
| D-10: C6 eigenvalue -1 places the centre | established |
| F-01: first phase-resolved image | established |
| B-05: SSH edge state only for the cutting termination | established |
| E-02: new in-gap corner mode | established in part |
| E-07: predicted boundary states observed | established in part |

The F-01 entry is of low confidence: it means a limited search found no earlier example.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | OAI definition | 1 | Supported | none | Medium |
| A-02 | Boundary mode only where an orbital is severed | 1 | Partially Supported | Minor | Medium |
| A-03 | Identification is hard | 1 | Supported | none | Medium |
| A-04 | Thousands predicted, a handful supported | 1 | Supported | none | Medium |
| A-05 | No phase imaging so far | 2 | Supported | none | Low |
| A-06 | How the STM works infer the centre | 1 | Supported | none | Medium |
| A-07 | Flat-band Wannier orbital is an eigenstate | 1 | Supported | none | Medium |
| B-01 | SSH is an obstructed case | 1 | Supported | none | High |
| B-02 | COMSOL SSH spectrum | 1 | Supported | none | High |
| B-03 | Uniform bulk response | 1 | Partially Supported | Minor | High |
| B-04 | Response only at the end sites | 1 | Partially Supported | Minor | High |
| B-05 | Edge state only for the cutting termination | 1 | Supported | none | Medium |
| C-01 | Kagome plaquette states are incomplete | 1 | Supported | none | High |
| C-02 | C6 eigenvalue places the centre at 1a | 1 | Supported | none | High |
| C-03 | On-site potential opens the gap | 1 | Supported | none | High |
| C-04 | Engineered isolated flat band | 2 | Supported | none | High |
| C-05 | Simulated frequency and gap | 1 | Supported | none | High |
| C-06 | Same cavities in both lattices | 1 | Cannot Evaluate | Minor | Medium |
| D-01 | Measured flat band and 83 Hz gap | 2 | Partially Supported | Minor | Medium |
| D-02 | Agreement with finite-element simulation | 2 | Partially Supported | Minor | Medium |
| D-03 | Direct image of the Wannier orbital | 2 | Partially Supported | Major | Medium |
| D-04 | Confined versus spreading | 1 | Supported | none | High |
| D-05 | Maximum is farthest from the source | 1 | Supported | none | Medium |
| D-06 | Localization from interference | 1 | Supported | none | High |
| D-07 | Phase alternation | 2 | Supported | none | Medium |
| D-08 | Amplitude near zero beyond the hexagon | 2 | Contradicted | Major | Medium |
| D-09 | Translations form a complete basis | 2 | Supported | none | Medium |
| D-10 | C6 eigenvalue and centre from the image | 2 | Supported | none | Medium |
| D-11 | Lattice confirmed as an OAI | 2 | Partially Supported | Minor | Medium |
| E-01 | Trivial corner keeps the orbital | 1 | Supported | none | Medium |
| E-02 | New in-gap corner mode | 2 | Partially Supported | Major | Medium |
| E-03 | New peak absent at the trivial corner | 1 | Supported | none | Medium |
| E-04 | Spread attributed to hybridization | 2 | Unsupported | Minor | Low |
| E-05 | Maps agree with tight binding | 1 | Supported | none | Medium |
| E-06 | Each termination has its own signature | 2 | Unsupported | Minor | Medium |
| E-07 | Predicted boundary states observed | 2 | Partially Supported | Major | Medium |
| F-01 | First phase-resolved image | 3 | Supported | none | Low |
| F-02 | Direct probe of quantum geometry | 2 | Unsupported | Minor | High |
| F-03 | Screening thousands of candidates | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Benalcazar, Li, Hughes, arXiv:1809.02142 | abstract | confirmed |
| C-002 | Herzog-Arbeitman et al., arXiv:2110.14663 | abstract | confirmed |
| C-003 | Holbrook et al., arXiv:2412.02813 | full_text | corrected |
| C-004 | Călugăru et al., arXiv:2501.09063 | abstract | confirmed |
| C-005 | Yang et al., arXiv:2609.24721 | full_text | confirmed |
| C-006 | Xu et al., arXiv:2111.02433 | abstract | corrected |
| C-007 | Su, Schrieffer, Heeger (paper's ref. 25) | metadata | unverified |
| C-008 | Author correction to the paper's ref. 2 | metadata | unverified |

## Appendix C: Limits of this review

- No supplementary material, raw data, simulation or design files were available.
- Values from figures were measured from rendered images; how marker size maps to |p| in Figs. 4 and 5 is not fully defined by the legends.
- Linewidths are rough readings from a colour map and an averaged spectrum; the paper gives none.
- The tight-binding checks use a finite geometry chosen by this review and do not model the acoustics.
- The priority search was short. Apart from refs. 10, 15, 16, 24 and the preprints of refs. 3 and 9, the paper's references were checked as records only or not opened. Nothing in this review relies on C-007 or C-008.
