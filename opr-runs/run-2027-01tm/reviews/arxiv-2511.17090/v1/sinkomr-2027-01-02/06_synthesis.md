# Review of "A topological field-effect memristor"

| | |
|---|---|
| Paper | arXiv:2511.17090v1 |
| Notices on the paper | none found on the arXiv abstract page (https://arxiv.org/abs/2511.17090) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that gate-shorted Hall bars of an InAs/GaInSb/InAs trilayer quantum well, a material previously shown by much of the same collaboration to be a quantum spin Hall insulator, behave as back-gate-tunable memristive devices. The history-dependent pinched loop, its tuning (zero-bias resistance ratio up to about 22), and a bulk-conducting low-resistance state are shown. The stronger statements are shown only in part: that the other state is dissipationless, coherent, quantized helical transport rests on a single differential-resistance peak in one down-sweep of one 3 µm device that reaches h/2e2 near -0.2 µA, and "non-volatile" rests on continuous sweeps with no retention measurement. The most important reason for caution is that neither defining property, quantization nor non-volatility, was tested by the measurement that would decide it. Several figure-text inconsistencies should also be corrected, including a Fig. 4a current scale that disagrees with Fig. 4c by about a factor of ten.

**In plain language.** The authors built a small electronic switch that remembers which way the voltage was last swept. In one of its two settings, the electricity may flow along the edges of the material in a special protected way. The switching is clearly seen; that the edge flow is the protected kind, and that the memory lasts, has not yet been shown.

## 2. What the paper establishes

- A pinched, history-dependent voltage-current loop in the large Hall bar, with negative differential resistance regions (C-01, C-04).
- Dual-gate control: a gap resistance peak in both sweep directions that can be moved to zero gate voltage or zero bias (B-01, B-02, C-10).
- Tunability of the zero-bias resistance ratio with back-gate voltage and amplitude, about 1 to 22.5, consistent between Figs. 4c and 4d (C-11, E-02). The amplitude and back-gate series is a thorough map.
- The large device is not ballistic, as the paper itself says (C-07).
- In the 3 µm device the up-sweep state at zero current is far below h/2e2 and so includes bulk-like conduction (D-04), and the down-sweep state is of the helical-edge size (D-02, D-03, in part).
- A memristive device made in a quantum spin Hall material (E-01), on the strength of the earlier transport study [C-001].

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Quantized coherent edge state rests on one peak (D-02, D-03, D-07, E-03, E-06)

Fig. 5b shows a maximum of about 1.0 h/2e2 at about -0.2 µA in one down-sweep; the value at zero current is about 0.8; the inset shows a broad top, with a shoulder near 0.8 to 0.9, but no plateau at h/2e2. A smoothed derivative of the digitized Fig. 5a trace peaks near 0.85. The same device reaches at least 1.3 on the up-sweep, and large-device peaks range from 34 to 228 kΩ with back-gate voltage, so a peak height near 12.9 kΩ at one setting does not by itself identify quantization. InAs/GaSb devices show gap plateaus both above and below the helical value [C-005]. No nonlocal, length, repeat or temperature test is shown in memristor mode. The earlier study of this material [C-001, read as a preprint] does show length-independent and nonlocal quantization in transistor mode, which is why the high state is judged consistent with edge transport, not unsupported. "Entirely dissipationless" does not apply to the large device, whose high state is up to about 13 h/2e2. Resolution: nonlocal and repeated sweeps on the 3 µm device over a range of back-gate voltages.

#### I-2: Non-volatility, stability and computing function are not measured (C-06, E-05, E-07)

All data are continuous sweeps. No retention time, read after hold, endurance, cycle-to-cycle spread or sweep rate is given. Trap charge that relaxes over minutes or hours would produce the same loops. The claims of a stable, robust state, a non-volatile quantum-coherent memory element, and co-located logic and storage therefore go beyond the data. Resolution: write, hold and read against time, and repeated cycling.

## 4. Minor and cosmetic points

- Fig. 4a: slopes are about ten times the values in Fig. 4c and the Fig. 3a inset (C-08). The current axis or the panels need correcting.
- p. 11: "similar for both sweep directions" at VBG = -2 V; Figs. 4c,d give a ratio of about 6 (C-09). The text also names the trace colours wrongly.
- p. 4: L = 10 µm, but the scale bar of Fig. 1c gives about 75 µm (A-03).
- p. 8: the p- and n-type example for the two sweep directions is reversed relative to Fig. 3a (C-02, Cosmetic).
- p. 4: H1 lies about 25 meV above E2 in Fig. 1a, not 20 (A-02, Cosmetic).
- p. 6: the up-sweep peak resistance falls below VBG = -7 V (B-03); the attribution of the trend to coherence length is untested (B-05); edge-only gap transport is taken from other devices (B-04).
- p. 4: trap location is not tested, and ref. 31 concerns an engineered metal floating gate (A-04).
- Carrier types in Fig. 3a are inferred (C-03); the figure labels "p/gap" where the text says "gap/p".
- A bias-dependent conductance is not yet a stored synaptic weight (C-05).
- The 1.3 h/2e2 maximum touches the axis limit, and its cause is untested (D-05).
- The 60 K result is for transistor-mode 1 and 2 µm devices; the 3 µm device reached 40 K (D-06).
- The novelty wording should say helical edge channels, since chiral edge-state memory devices exist (E-04).
- The closing outlook is too vague to test (E-08).
- The source circuit, series resistance, derivative method, device counts and data availability are not stated.

## 6. References

Records of all 39 references were found. Refs. 34 and 38 support their use; ref. 19 and ref. 20 support theirs and also show that edge-state memory devices existed before. Refs. 30, 32, 33, 39 and 26 support a narrower statement than written or a different regime. Ref. 31 does not support an intrinsic floating gate. Ref. 28 could not be read beyond its abstract. Ref. 36 has a publisher correction that affects nothing here.

## 7. Methods

Dual gating, two device sizes and the amplitude and back-gate mapping are sound and informative. Gaps: edge transport not tested directly in this paper (Topic 1); memory not characterized in time or over cycles (Topic 2); source circuit and derivative not described (Topic 3); figure-text inconsistencies (Topic 4); no device counts, uncertainties or data statement (Topic 5).

## 8. What would settle the open questions

1. On the 3 µm device in memristor wiring: nonlocal h/6e2 and local h/2e2 during the same sweeps, repeated, at several back-gate voltages (I-1).
2. Write-hold-read retention over hours and endurance over many cycles (I-2). Items 1 and 2 are the smallest set that resolves the Major findings; there is no Critical finding.
3. Sweep-rate and temperature series of the loop.
4. A second contact separation to test the coherence-length explanation.
5. Circuit values, derivative method, raw traces, and corrected Fig. 4a and L.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: topological field-effect memristor demonstrated | established |
| E-02: floating-gate reconfiguration with broad tunability | established |
| C-01: pinched hysteresis loop | established |
| E-03: one state entirely dissipationless helical transport | established in part |
| D-02: h/2e2 around zero current | established in part |
| D-03: direct evidence of quantized helical transport | established in part |
| D-04: other state is bulk conduction | established |
| D-07: switching between bulk and coherent edge states | established in part |
| E-05: non-volatile memory functionality | established in part (history dependence only) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 27 meV inverted gap | 1 | Supported |  | Medium |
| A-02 | H1 position | 1 | Partially Supported | Cosmetic | High |
| A-03 | Contact separation of the large device | 1 | Contradicted | Minor | Medium |
| A-04 | Origin of the floating-gate behaviour | 1 | Partially Supported | Minor | Medium |
| B-01 | Resistance peak in the gap | 1 | Supported |  | High |
| B-02 | Gap tunable to zero top-gate voltage | 1 | Supported |  | High |
| B-03 | Peak resistance against back-gate voltage | 1 | Partially Supported | Minor | High |
| B-04 | Edge-only transport in the gap | 2 | Partially Supported | Minor | Medium |
| B-05 | Mechanism of the back-gate trend | 2 | Unsupported | Minor | Medium |
| C-01 | Pinched hysteresis loop | 1 | Supported |  | High |
| C-02 | Carrier types in the p/n region | 1 | Contradicted | Cosmetic | High |
| C-03 | Carrier-type assignment of the regions | 1 | Partially Supported | Minor | Medium |
| C-04 | Negative differential resistance | 1 | Supported |  | High |
| C-05 | Tunable synaptic weight | 2 | Partially Supported | Minor | High |
| C-06 | Stable, robust high-resistance state | 2 | Unsupported | Major | High |
| C-07 | Large device not fully coherent | 1 | Supported |  | High |
| C-08 | Fig. 4a current scale | 1 | Contradicted | Minor | High |
| C-09 | Similar slopes at VBG = -2 V | 1 | Contradicted | Minor | High |
| C-10 | Peak position near zero bias at -8 V | 1 | Supported |  | High |
| C-11 | Maximum ratio 22.5 | 1 | Supported |  | High |
| D-01 | 3 µm shorter than λ | 1 | Supported |  | Medium |
| D-02 | Value h/2e2 at around zero current | 2 | Partially Supported | Major | High |
| D-03 | Direct evidence of helical edge transport | 2 | Partially Supported | Major | High |
| D-04 | Bulk conduction on the up-sweep | 1 | Supported |  | Medium |
| D-05 | 1.3 h/2e2 and its cause | 2 | Partially Supported | Minor | Medium |
| D-06 | Persistence at elevated temperature | 2 | Partially Supported | Minor | High |
| D-07 | Switching between edge and bulk states | 2 | Partially Supported | Major | High |
| E-01 | Topological field-effect memristor demonstrated | 2 | Supported |  | Medium |
| E-02 | Reconfiguration with broad tunability | 1 | Supported |  | High |
| E-03 | High state entirely dissipationless helical transport | 2 | Partially Supported | Major | High |
| E-04 | Unlike other memristors | 2 | Partially Supported | Minor | Medium |
| E-05 | Non-volatile memory functionality | 2 | Partially Supported | Major | High |
| E-06 | Robustness confirmed | 2 | Unsupported | Major | High |
| E-07 | Logic and memory in one coherent medium | 2 | Unsupported | Major | High |
| E-08 | Outlook to hybrid architectures | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Meyer et al., Sci. Adv. 2025 (ref. 30), read as arXiv:2509.22185v1 | full_text | confirmed |
| C-002 | Benlemqwanssa et al., Phys. Rev. Applied 2024 (ref. 29), read as arXiv:2410.21995v1 | abstract | confirmed |
| C-003 | Chen et al., Nat. Nanotechnol. 2024 (ref. 20) | abstract | confirmed |
| C-004 | Liu et al., Nat. Mater. 2025 (ref. 19) | abstract | confirmed |
| C-005 | Mueller et al., Phys. Rev. B 2015 (ref. 32) | abstract | confirmed |
| C-006 | Lunczer et al., Phys. Rev. Lett. 2019 (ref. 33) | abstract | confirmed |
| C-007 | Spanton et al., Phys. Rev. Lett. 2014 (ref. 38) | abstract | confirmed |
| C-008 | Meyer et al., New J. Phys. 2023 (ref. 39) | abstract | confirmed |
| C-009 | Avogadri et al., Phys. Rev. Research 2022 (ref. 26) | abstract | confirmed |
| C-010 | Labes Rodrigues et al., ACS Appl. Electron. Mater. 2025 (ref. 31) | abstract | confirmed |
| C-011 | Ziegler et al., Appl. Phys. Lett. 2012 (ref. 34) | abstract | confirmed |
| C-012 | Chua, Semicond. Sci. Technol. 2014 | abstract | corrected |
| C-013 | Lanza et al., Adv. Electron. Mater. 2019 | abstract | corrected |
| C-014 | Roth et al., Science 2009 (ref. 17) | abstract | confirmed |
| C-015 | König et al., Science 2007 (ref. 14) | abstract | confirmed |
| C-016 | Meyer et al., Phys. Rev. B 2021 (ref. 28) | abstract | confirmed |

## Appendix C: Limits of this review

- Refs. 30, 29, 19, 20, 32, 38, 39, 26, 17 and 14 were read as arXiv versions; published versions were not opened. Except for ref. 30, only the abstract and selected passages were read.
- Refs. 28, 31, 33, 34, Chua and Lanza were read as abstracts only. Open copies of ref. 33 and of Lanza were refused by the session's network settings. The expectation of retention, endurance and sweep-rate tests is the review's own judgement, not taken from an opened source.
- No raw data, supplementary material or data statement exists for the paper; values were read from rasterized figures.
- The search for earlier helical-edge memristors was a single arXiv query and is not exhaustive.
- Statements marked "recollection" in the scrutiny files were not checked against a source.
