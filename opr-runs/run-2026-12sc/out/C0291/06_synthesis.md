# Review of "Resolving unconventional gap structure in kagome superconductors with hybrid microwave circuits"

| | |
|---|---|
| Paper | arXiv:2609.00964v1 |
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

The paper transfers CsV3Sb5 flakes onto Nb coplanar resonators, coupling them capacitively through a thin silicon cap, and reads the temperature dependence of the resonance. The integration works, and in one device the frequency falls close to linearly from 40 to 300 mK. The data do not resolve the gap structure. The linear result comes from a single flake, the conversion to superfluid density is not calibrated, ordinary extrinsic explanations are not excluded, and the measured slope is more than ten times below what the paper's own nodal formula gives with measured penetration depths. The lower end of the literature range quoted for comparison rests on a calculated penetration depth that its source says disagrees with measurement.

**In plain language.** The authors built a gentle way to test a fragile superconducting flake with a microwave circuit. One flake showed a signal that changes steadily as it warms from very near absolute zero. That could point to a particular kind of superconductivity, but other causes have not been ruled out, and the size of the effect is much smaller than that explanation predicts.

## 2. What the paper establishes

- Flakes can be placed on the resonators by dry transfer with capacitive coupling; STEM of a companion flake shows ordered layers and a sharp interface (A-01, A-04).
- In devices A-C the thermally induced frequency upshift falls as overlap area grows, and the fitted TLS quality factor rises (B-01, B-03).
- Device D's resonance shows a power-dependent shift absent in the on-chip reference (C-02), with Q near 3 × 10³ (C-01).
- Device D's frequency falls close to linearly between 40 and 300 mK and faster above. Digitized from Fig. 4d, a power-law fit gives an exponent of 1.26 (95 % interval 1.02-1.52) (D-01).
- The paper states correctly that this response does not by itself identify the order parameter (E-06), and reports the failed, bubbled device (A-06).

## 3. Main problems

### 3.1 Critical

#### I-1: The gap structure is not resolved (E-02, E-01, E-03, D-07)

The title says the structure is resolved; page 6 says the measurement does not uniquely determine the order parameter. A linear superfluid density is compatible with nodes, but also with unexcluded alternatives: a very small gap minimum, low-energy states in a damaged or interfaced surface layer, heating at the unstated drive power, or residual TLS.

The size does not support a nodal reading as argued. Evaluating the paper's Eq. (31) with its vF = 2.6 eV·Å, vΔ = 2.3 meV·Å and n/d = 10⁹ m⁻¹:

| λ0 (nm) | Source of λ0 | Predicted slope (K⁻¹) |
|---|---|---|
| 58 | DFT calculation | 0.067 |
| 195 | measured, lower end | 0.76 |
| 387 | measured | 3.0 |
| 460 | measured | 4.2 |

The plotted data give about 0.07 K⁻¹. Table S2 lists the 58 nm as "calculation", and its source states that the DFT value is about 4 to 8 times smaller than measured λ(0) [C-001]. Without it, the statement that the slope agrees with the literature range does not hold. A node on a band with small superfluid weight could reconcile this, but that is not modelled. Bulk penetration-depth and irradiation work reports full gaps, anisotropic or two-gap [C-003], [C-004], [C-005]; ARPES leaves a possible node on one band [C-002].

**To resolve:** reproduce the exponent in a second calibrated device, vary drive power, and compare the slope with a stated multiband nodal model using measured λ(0).

### 3.2 Major

#### I-2: "Inapplicable to thin flakes" is too broad (F-01)

The abstract says electrodynamic measurements are inapplicable to thin flakes. Resonator measurements of kinetic inductance on thin van der Waals flakes are published [C-007], [C-008], and the paper's introduction says such circuits have been widely developed. The introduction's narrower statement, that conventional bulk probes are restricted, stands (p. 1). It is a framing sentence on which none of the paper's results depends; it is Major only because the rubric rates a narrowed headline sentence so.

**To resolve:** restrict the sentence to conventional bulk probes.

#### I-3: The superfluid density is uncalibrated and from one device (D-04, D-03)

Eq. (30) needs Lk0, Z0 and the line length; none is given. The inset implies a participation of about 1 %. With Z0 = 50 Ω and the reference line length (assumed here), the listed Ce and that Lk0 predict about 5.03 GHz for device D against 5.141 GHz measured. So the normalization cannot be checked, although the near-linear shape, which is proportional to the frequency shift, does not depend on it. Only device D shows the behaviour; A-C show no such term in their fits, which were not tested for one.

**To resolve:** publish the circuit parameters so the frequency is reproduced; measure a second large-overlap device.

#### I-4: Isolation of the intrinsic response is not shown (B-06)

The TLS-type upshift shrinks with area in A-C. Internal Q does not improve: 12510, 21507, 10680 and 2803 for A-D (Table S1). The headline device is the lossiest, and no power series of its loss or flake-free equivalent geometry shows that what remains is intrinsic.

**To resolve:** power- and temperature-dependent loss for all devices.

#### I-5: The platform is demonstrated as coupling, not yet as a quantitative probe (F-02)

No flake with a known gap validates the capacitive scheme, and the calibration of I-3 is missing.

**To resolve:** a known-gap flake in the same geometry.

## 4. Minor and cosmetic points

- Eq. (33) gives 1 - 0.04 T; the Fig. 4d inset gives 0.069 K⁻¹ (D-06).
- Table S1 frequencies are not reproduced by Eqs. (5)-(7) under Z0 = 50 Ω and equal lengths (-3, -9, -8, -1 % for A-D) (B-05, C-04).
- Ce is not linear in area (B-04).
- The fit of device A misses below 0.5 K; Δ0 values have no units (B-02).
- Flake CDW temperature: 80 K in the text, about 83 K at the marker, "around 90 K" in the caption (A-03).
- Flake Tc of 4.5 K is from a separate flake; the bulk midpoint in Fig. 2b is nearer 3.4 K than 3 K (A-02).
- The aged device's loss is asserted without data (A-05); the bubble attribution is from one device with design changes (A-06).
- The drive power of the temperature sweeps is not given; heating is not separated from kinetic nonlinearity (C-03).
- The second sweep's low-temperature linearity is not visible at the scale of Fig. S7a (D-02).
- No fit is shown for the 0.3 meV scale (D-05) or the multiband reading (E-04).
- Qi is roughly linear only above 0.3 K and does not discriminate gap structures (D-08, D-09).
- Ref. [71] measured a different Nb film (C-05). "High-coherence" is undefined (F-03).
- References 53 and 78 are the same article listed twice. The Fig. S5 caption's line styles do not match its legend.

## 6. References

Opened and consistent with their use: [48], [51], [52], [54], [56], [62]; [16] and [18] as prior method. In part: [43] (oxidized thinner flakes), [50] (symmetry checked, numeric values not), [71] (another film). Not supporting the use made: [78] for a 58 nm "experimental estimate". Refs. [68], [75], [76] and the background references were not opened.

## 7. Methods

Sound: cryogenic dry transfer with companion STEM; an on-chip flake-free reference; a geometry series; data to 40 mK; reporting of failed devices. Gaps: unstated circuit parameters; no fitted exponent or uncertainties; unstated sweep power; no control sharing the flake contact; one device for the headline; no numerical data or code.

## 8. What would settle the open questions

Smallest set for the Critical gap-structure issue, items 1-3:

1. A second large-overlap device with a fitted exponent and uncertainty.
2. The same sweep at two or more drive powers.
3. Computed participation and Lk0 that reproduce the measured frequencies, then a slope comparison using measured λ(0).
4. A known-gap flake in the same geometry.
5. Power-dependent loss for A-D.
6. Deposited frequency sweeps and fit code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: capacitive integration preserves the flake | established |
| B-06: geometry suppresses TLS and isolates the intrinsic response | established in part |
| D-04: superfluid density linear at low temperature | established in part |
| E-01: consistent with a nodal gap | established in part |
| E-02: gap structure resolved (title) | not established |
| F-01: measurements inapplicable to thin flakes | established in part |
| F-02: noninvasive platform for probing flakes | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | capacitive integration | 2 | Supported | none | Medium |
| A-02 | flake Tc 4.5 K | 2 | Partially Supported | Minor | Medium |
| A-03 | CDW at 80 K | 1 | Partially Supported | Minor | Medium |
| A-04 | ordered layers in STEM | 1 | Supported | none | High |
| A-05 | ageing degrades interface | 1 | Partially Supported | Minor | High |
| A-06 | bubble causes irreproducibility | 2 | Partially Supported | Minor | Medium |
| B-01 | upshift falls with area | 2 | Partially Supported | Minor | Medium |
| B-02 | model fits well | 2 | Partially Supported | Minor | High |
| B-03 | QTLS rises with area | 2 | Supported | none | Medium |
| B-04 | Ce linear in size | 1 | Partially Supported | Minor | High |
| B-05 | frequency from loading | 2 | Partially Supported | Minor | Medium |
| B-06 | intrinsic response isolated | 2 | Partially Supported | Major | High |
| C-01 | Q of device D | 1 | Supported | none | Medium |
| C-02 | reference power independent | 1 | Supported | none | High |
| C-03 | inductive participation | 2 | Partially Supported | Minor | Medium |
| C-04 | capacitive termination | 2 | Partially Supported | Minor | Medium |
| C-05 | Nb gap 1.48 meV | 1 | Partially Supported | Cosmetic | Medium |
| D-01 | near-linear f(T) | 2 | Supported | none | Medium |
| D-02 | repeat sweep linear | 2 | Partially Supported | Minor | High |
| D-03 | superfluid-density extraction | 2 | Unsupported | Major | Medium |
| D-04 | linear superfluid density | 2 | Partially Supported | Major | High |
| D-05 | 0.3 meV scale | 2 | Partially Supported | Minor | Medium |
| D-06 | slope 0.04 per K | 2 | Contradicted | Minor | High |
| D-07 | slope matches literature | 2 | Contradicted | Major | High |
| D-08 | Qi linear | 1 | Partially Supported | Minor | High |
| D-09 | Qi supports nodes | 2 | Unsupported | Minor | Medium |
| E-01 | consistent with nodes | 3 | Partially Supported | Major | Medium |
| E-02 | gap structure resolved | 3 | Unsupported | Critical | High |
| E-03 | not an isotropic gap | 2 | Partially Supported | Major | Medium |
| E-04 | smallest gap dominates | 2 | Unsupported | Minor | Medium |
| E-05 | ARPES citation | 1 | Supported | none | High |
| E-06 | does not determine order parameter | 1 | Supported | none | High |
| E-07 | survey of gap reports | 1 | Supported | none | Medium |
| F-01 | inapplicable to thin flakes | 2 | Partially Supported | Major | Medium |
| F-02 | platform established | 2 | Partially Supported | Major | Medium |
| F-03 | high-coherence devices | 2 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Grant et al. (arXiv:2411.05611) | full_text | confirmed |
| C-002 | Mine et al. (arXiv:2404.18472) | full_text | confirmed |
| C-003 | Roppongi et al. (arXiv:2206.02580) | full_text | confirmed |
| C-004 | Duan et al. (arXiv:2103.11796) | full_text | confirmed |
| C-005 | Kaczmarek et al. (arXiv:2412.19919) | full_text | confirmed |
| C-006 | Gupta et al. (arXiv:2108.01574) | full_text | confirmed |
| C-007 | Kreidel et al. (arXiv:2407.09916) | full_text | confirmed |
| C-008 | Zaman et al. (arXiv:2511.08466) | full_text | confirmed |
| C-009 | Pronin et al. (1998) | abstract | confirmed |
| C-010 | Sun et al. (arXiv:2408.08117) | full_text | confirmed |
| C-011 | Qian et al. (arXiv:2107.04545) | full_text | confirmed |
| C-012 | Song et al. (arXiv:2105.09898) | full_text | confirmed |
| C-013 | Gao et al. (arXiv:0802.4457) | full_text | confirmed |

## Appendix C: Limits of this review

- Sources were read as arXiv versions (Pronin: abstract only), and searched for the passages bearing on the paper's use rather than read line by line. "full_text" means the full copy was retrieved and searched.
- Refs. [68], [75], [76] and most background references were not opened, so the formula of Eq. (31) was taken as printed.
- The slope, exponent and several values were digitized from figures; no numerical data are available.
- The frequency check assumes Z0 = 50 Ω and a hybrid line as long as the reference; neither is stated in the paper.
- The thermometry, chip and raw spectra could not be inspected.
