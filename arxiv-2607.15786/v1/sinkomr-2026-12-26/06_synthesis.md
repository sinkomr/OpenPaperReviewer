# Review of "Fermion parity of an Andreev molecule probed by nonlocal Josephson effect"

| | |
|---|---|
| Paper | arXiv:2607.15786v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper studies two carbon-nanotube devices in which a flux across one Josephson junction modulates the signal of its neighbour. That nonlocal effect is large and well shown, and in the gate-controlled device its contrast concentrates near the avoided crossings of the two dots. The nonlocal modulation also reverses sign with gate voltage. The further step, that these reversals read out the global fermion parity, is reproduced by the paper's model (checked here independently) but is not established by the measurements: parity is not determined independently, the device-T evidence is a conductance signal in one partly masked window, and for the second device a cited earlier description places it in the weakly interacting regime, unlike the model used. Separately, the plotted traces disagree with the quoted flux period and with the contrast definition.

**In plain language.** Two tiny superconducting junctions on one carbon tube influence each other, and the paper shows this convincingly. It also says the direction of that influence reveals whether the pair holds an even or odd number of electrons. A calculation agrees, but the experiment does not yet check the electron number on its own.

## 2. What the paper establishes

- A double-dot system on one nanotube with two junctions (A-01), ballistic transport in device B (A-02), and a loop inductance small enough for phase biasing (A-04).
- A pronounced, gate-tunable nonlocal Josephson response in two devices and with two detection methods (B-01, B-02, B-04). Eq. (1) applied to the plotted traces spans 0.06 to 0.94.
- Contrast concentrated near avoided crossings and, with the flux dependence, good evidence for coherent coupling and delocalized states (C-01, C-03).
- Antiphase modulation at two operating points (D-01), and phase steps of π along the gate in device B (D-03).
- A minimal model in which the sign of the response tracks ground-state parity (E-01): an independent diagonalization agrees at every sampled point for two parameter sets and at all but 10 of 2019 for the third. The two pairing regimes of Fig. S6 also follow (E-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The parity reading of the π shifts is not established independently in device T (A-07, D-02, D-05, D-06)

The maps of Fig. 4a,c agree with the paper's reading within their window: the normalized signal is above 1 inside the Λ-shaped ridge pair, including the conductance valley between the ridges, below 1 outside it (weakly on one side), and crosses about 1 near the crest. The two exterior configurations, which differ in both dots' parity, share a sign, as total parity predicts. What is missing: the charge states are read from the same conductance map, with no diamonds or spectroscopy; the signal is zero-bias conductance with no fit showing it measures a critical current [C-002]; and about 37% of this single window is grey. A change of ridge separation with flux would give the same pattern, so the map does not by itself identify parity. Theory on a related molecule finds phase shifts of the local current-phase relation without parity change [C-007]; that is a different observable.

What survives: the nonlocal modulation reverses sign across ridge lines, consistent with the model's parity changes. Resolving it: independent charge-state identification, the phase in further windows, and bias traces fitted for Ic.

#### I-2: Device B has no independent parity information, and may not be in the model's regime (D-04)

No charge states, diamonds or spectroscopy are shown for 13.66–13.70 V. Ref. [45] describes a metallic-nanotube "device B", designed for Andreev-molecule experiments, in the Fabry–Pérot regime with U ≪ Γ [C-001, read as arXiv:2405.19192v2]. Fig. S1a reproduces the normal-state data of its Fig. 3c, so it is evidently the same device, which the paper does not say. The model of Fig. 4f uses U = 10 Γ. In a weakly interacting ballistic conductor a doublet ground state is not expected, and interference could change the sign of the coupling as the gate moves [C-006]; this second point is a hypothesis. The preprint also reports fast 17 mV oscillations, which it does not attribute to charging but which might leave room for it. Resolving it: identify the regime and charge states at the gates used.

## 4. Minor and cosmetic points

- A-05: the plotted traces give flux-line periods of about 130 µA (device T: 129.2–130.6) and 160 µA (device B: 160–166), not (150 ± 10) µA for both. (Contradicted.)
- B-03: the Fig. 2c contrasts 0.11, 0.75, 0.97 are (max − min)/max; Eq. (1) gives 0.06, 0.60, 0.94. (Contradicted.)
- A-06: Eq. (3) with the stated 9.5 × 65 µm loop and 2 µm distance gives 3.4 or 1.0 × 10⁻¹⁵ Wb depending on orientation, not 2.0 × 10⁻¹⁵ Wb. The h/2e period itself is physically expected.
- A-08: agreement between pulsed and I–V contrasts is asserted without a side-by-side comparison.
- A-03: the lithographic separation that L ≈ 700 nm is compared with is not given.
- C-02: the scaling of contrast with anticrossing size is shown in one window and not quantified.
- B-04: device T shows the nonlocal modulation, but not with the same flux-line period as device B.
- D-07: conductance and switching reversals come from different devices, so independence of the detection scheme is not tested.
- E-02: the model reproduces alternation, not a mapped sequence.
- E-03 (cosmetic): the Fig. 4f energy axis is offset by U from Eq. (4) and Fig. S6.
- Also: Fig. S3b holds one contrast of 1.16, above its axis; Methods B quotes 10 nA where the preprint of ref. [45] reports up to 8 nA; no data or code statement.

## 6. References

The prior observations of the nonlocal effect [42]–[44] and the theory [39], [41] support their use (preprint versions; [42]–[44] and [41] read at abstract and introduction level). Ref. [20] supports phase-diffusion analysis through full I–V fits, not use of the zero-bias value alone. Ref. [45] supports the platform, but describes its device B as weakly interacting and reports up to 8 nA. Ref. [49] is theory; it supports the stability-diagram picture and cautions that nonlocal phase shifts can occur without parity change. All 57 reference records resolve; ref. [9] carries a published erratum, which affects only background.

## 7. Methods

Sound: phase-biasing inductance estimate; two devices and two detection schemes; traces shown with their scatter; a model offered as qualitative and reproducible from its stated Hamiltonian. Gaps: one flux period quoted for two different ones; no formula for the conductance contrast and a mismatch for the current contrast; no phase-diffusion fit; no independent parity identification; unstated masking; no uncertainties on contrasts and no data or code availability.

## 8. What would settle the open questions

1. Charge-state identification (diamonds or subgap spectroscopy) for both devices at the gates used. **Smallest set for the Major issues, with item 2.**
2. Modulation phase mapped across identified even and odd regions, including (odd, odd), in more than one window of device T.
3. I–V traces against flux at the "+" and "−" points, fitted for Ic and background.
4. A statement of how device B relates to that of ref. [45].
5. Fitted periods, current calibration, flux-line geometry, and contrast code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Andreev molecule of two dot junctions on one nanotube | established |
| B-01: pronounced nonlocal Josephson response | established |
| C-01: contrast maximal at avoided crossings | established |
| C-03: delocalized Andreev molecular states | established |
| D-05: parity changes manifest as π shifts | established in part |
| D-06: global parity detected locally | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Andreev molecule realized | 2 | Supported | — | Medium |
| A-02 | Ballistic transport | 1 | Supported | — | High |
| A-03 | Cavity length matches lithography | 1 | Cannot Evaluate | Minor | High |
| A-04 | Loop inductance negligible | 1 | Supported | — | High |
| A-05 | 150 µA period for both devices | 1 | Contradicted | Minor | High |
| A-06 | Period equals Φ0 | 1 | Partially Supported | Minor | Medium |
| A-07 | Zero-bias conductance as proxy | 2 | Partially Supported | Major | Medium |
| A-08 | Pulsed and I–V contrasts agree | 1 | Unsupported | Minor | High |
| B-01 | Pronounced nonlocal response | 2 | Supported | — | High |
| B-02 | Contrast near zero to near unity | 1 | Supported | — | High |
| B-03 | Fig. 2c contrast values | 1 | Contradicted | Minor | High |
| B-04 | Nonlocal effect in device T | 2 | Partially Supported | Minor | High |
| C-01 | Contrast peaks at anticrossings | 2 | Supported | — | Medium |
| C-02 | Consistent, scales with crossing | 2 | Partially Supported | Minor | Medium |
| C-03 | Delocalized molecular states | 2 | Supported | — | Medium |
| D-01 | Antiphase at two points | 2 | Supported | — | High |
| D-02 | Parity transitions throughout | 2 | Partially Supported | Major | Medium |
| D-03 | Abrupt π shifts in device B | 2 | Supported | — | High |
| D-04 | Device B reversals are parity changes | 2 | Unsupported | Major | Medium |
| D-05 | Parity changes manifest as π shifts | 2 | Partially Supported | Major | Medium |
| D-06 | Global parity detected locally | 2 | Partially Supported | Major | Medium |
| D-07 | Independent of detection scheme | 2 | Partially Supported | Minor | Medium |
| E-01 | Model phase tracks parity | 1 | Supported | — | High |
| E-02 | Model reproduces observed sequence | 2 | Partially Supported | Minor | High |
| E-03 | Fig. 4f parameters and axis | 1 | Partially Supported | Cosmetic | High |
| E-04 | Two pairing regimes | 1 | Supported | — | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Annabi et al. 2024 (ref. 45) | full_text | confirmed |
| C-002 | Jørgensen et al. 2007 (ref. 20) | full_text | confirmed |
| C-003 | Matsuo et al. 2022 (ref. 42) | abstract | confirmed |
| C-004 | Matsuo et al. 2023 (ref. 43) | abstract | confirmed |
| C-005 | Haxell et al. 2023 (ref. 44) | abstract | confirmed |
| C-006 | Pillet et al. 2019 (ref. 39) | full_text | confirmed |
| C-007 | Kocsis et al. 2024 (ref. 49) | full_text | confirmed |
| C-008 | Pillet et al. 2023 (ref. 41) | abstract | confirmed |

## Appendix C: Limits of this review

- All outside sources were read as arXiv preprints, in relevant sections or abstracts; published versions were not opened. The I-2 comparison with ref. [45] rests on its preprint.
- No raw data or code is available. Values were taken from vector coordinates and embedded rasters of the PDF; raster values carry about one colour step and one pixel of uncertainty. The extraction and model scripts are not part of the review folder.
- The other reference records were checked automatically for identity and notices only.
- The model check samples δR at four values and ground-state parity at zero phases.
