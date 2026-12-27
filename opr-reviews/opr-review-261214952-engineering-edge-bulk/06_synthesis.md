# Review of "Engineering Edge and Bulk Robustness in Quantum Spin Hall Insulators toward Higher-Temperature Operation"

| | |
|---|---|
| Paper | arXiv:2612.14952, v1 (9 Dec 2026) |
| Notices on the paper | none found (arXiv landing page checked 2026-12-13) |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that in InAs/GaInSb/InAs trilayer quantum-well QSH insulators, gate training lengthens the helical-edge backscattering length λ (to 5.2 µm with a SiO₂/Si₃N₄ gate and 7.8 µm with HfO₂), that an HfO₂ gate gives longer λ than SiO₂/Si₃N₄, and that training also raises the bulk resistivity of a Corbino disk, about fourfold at 4.2 K and by about 60 % at 80 K, at an unchanged ≈38 meV activation gap, with low-temperature variable-range hopping whose parameters change with training. The within-device training effects at 4.2 K, the hopping analysis and the gap extraction stand. The cross-device conclusions are narrower than written: the dielectric comparison and the wafer comparison each rest on one or two devices per condition, in a material where the cited method paper found a five-fold device-to-device spread in λ, and the high-temperature Corbino gains are measured against a down-sweep baseline that mixes sweep-direction hysteresis and earlier training with the training effect. The single most important reason the headline is narrower than stated is n = 1 per dielectric (B-06).

**In plain language.** The authors repeatedly sweep the gate voltage of small topological-insulator devices and find that this makes the conducting edges less "leaky" and the interior more insulating, which matters for running such devices at liquid-nitrogen temperature. These improvements within each device are shown convincingly at 4.2 K. The claim that a different gate insulator (HfO₂) is better rests on one device of each kind, so it may reflect ordinary differences between devices. The improvement in the interior at higher temperatures is real but partly reflects how the reference measurement was taken, and no device is shown working at 77 K.

## 2. What the paper establishes

- **Training raises λ within each device (B-01, B-03).** In both Hall bars the CNP peak shifts and the fitted λ rises with training, from ≈3.0 to 5.2 µm (SiO₂/Si₃N₄) and from ≈4.6–5.0 to 7.8 µm (HfO₂), then falls; values in the text, Fig. 2 and Fig. S1 agree (Topic 7).
- **The multiprobe method is applied as published (A-04).** The relation λ = (h/e²)Ge and the model are those of Ref. [19], which the review read in full [C-001]; Gedges in Fig. S1 converts to the plotted λ.
- **Training raises bulk resistivity in the Corbino disk (D-01, D-03).** At 4.2 K the gain (≈4×) is a training effect: the least-trained up-sweep lies below the down-sweep reference. Trained curves exceed the least-trained up-sweep at 30 and 60 K too.
- **The activation gap is unchanged by training and close to the calculated gap (D-04),** within window-shift error bars; the window (80–110 K) is where Ref. [36] expects the gap to be reflected [C-002].
- **The hopping analysis is consistent and candidly qualified (E-01, E-02, E-04 to E-07).** The Mott fits describe 2–10 K; the paper says ES cannot be excluded; the Mott localization length (≈300–400 nm) recomputes from the stated formulas, which match Ref. [63] [C-003], including a self-consistency check of the screened-Mott regime.
- **Literature citations used for interpretation are accurate (A-02, C-02, C-03, F-07),** and the paper flags the cooldown-dependent shift of the training sequence between Figs. 4 and 5, and that the gap comparison "does not isolate the influence of gap size".

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**3.2.1 Dielectric comparison rests on one device per dielectric (B-06, C-01; F-03).** The HfO₂ Hall bar has λ 1.5–1.7 times that of the SiO₂/Si₃N₄ Hall bar in each of three states, differences of 2–3 times the fit uncertainty (Fig. 2). There is one device per dielectric (S1), the dielectrics also differ in thickness (≈100 vs ≈75 nm) and presumably process (A-01), and the "first training cycle" comparison pairs different training stages. Ref. [19], same method and material family, found λ ≈ 1.3–6.5 µm across six Hall bars from one wafer and that Ge is "very sensitive to the device preparation, and the gate voltage sweeps performed" [C-001]. The abstract's "Replacing SiO₂/Si₃N₄ with HfO₂ … yields longer edge backscattering lengths" therefore holds for this pair of devices, not as a general effect of the dielectric. Resolve: several Hall bars per dielectric from one run, ideally capacitance-matched.

**3.2.2 Training-gain baselines (B-05, D-02; D-05, F-04).** The 100 % and 77 % λ gains are relative to the mean down-sweep; relative to the least-trained up-sweep they are ≈73 % and ≈56–70 %, and the HfO₂ figure carries ±42 % from the stated uncertainties. For the Corbino, at 30 and 60 K the least-trained up-sweep already lies 1.25–1.55× above the down-sweep reference (Fig. 3b, c), and the high-temperature series was not started from a pristine state (S2: gate "returned to 0 V" before each temperature). The 4.2 K fourfold gain stands; the 60–80 K gains are partly sweep-direction hysteresis (training alone ≈1.4× at 60 K), and the training share at 80 K is not shown. Resolve: quote gains relative to the least-trained up-sweep at each temperature; reset by warming before each series.

**3.2.3 Cross-wafer bulk comparison at the detection limit (F-01; F-06).** Table S1's wafer-A values (5.9 and 5.8 MΩ/□) correspond to σb ≈ 0.17 µS, at or below the fit sensitivity of ≈0.2 µS stated in S3 for the same devices; no uncertainties are given, there are two devices per wafer, and the wafers differ in buffer. The direction (larger gap did not give higher bulk resistivity here) holds as a lower-bound argument; the size of the difference, and the S4 conclusion that material quality is "the main limiting factor" near 77 K (F-06, Unsupported), do not follow. Resolve: detection limits and uncertainties in Table S1, more devices, data at 30–80 K.

**3.2.4 Simultaneity and the 77 K outlook (F-03, F-04).** Edge and bulk improvements were measured on different devices and wafers, with different optimal Vg,min; no device shows both, and Table S1 shows no bulk benefit from HfO₂ (5.8 vs 5.9 MΩ/□). All edge data are at 4.2 K. At 80 K the trained ρb,max ≈ 0.02 MΩ/□ (Fig. 4a inset) would make the bulk of a 30 × 20 µm channel (≈30 kΩ) more conductive than its edges (≈75 kΩ at 4.2 K); Ref. [12] notes that quantization needs the bulk resistance to exceed the edge resistance [C-004]. The improvements are in the right direction; "a promising route toward robust operation at 77 K" is an outlook not tested here. Resolve: edge and bulk transport at 60–80 K in one trained, short, HfO₂-gated device.

## 4. Minor and cosmetic points

- A-05: bulk negligibility at the CNP is shown only for Vg,min = −5 V (Fig. S1).
- A-06: "a single Ge reproduces all configurations" and per-segment HfO₂ variation are asserted; no fit-vs-data figure (Unsupported, Minor).
- A-07, Topic 3: Corbino terminal configuration, contact resistance at 80–110 K and gate leakage not reported.
- B-03: the HfO₂ starting value "5.0 ± 0.9 µm" does not correspond to a plotted point (≈4.6 µm at Vg,min = −0.5 V).
- B-04: down-sweep λ values are not shown; only their means.
- B-07, B-08, B-09: the λ–hysteresis correlation is clear for SiO₂/Si₃N₄ but weak for HfO₂ (λ ≈ constant within uncertainty while ΔV grows from ≈0.7 to ≈4.6 V); the "two competing processes" and the vertical-field alternative are untested.
- D-04, Topic 6: the Arrhenius form (exp(E/kBT) vs exp(E/2kBT)) is not stated and the 80–110 K data are not shown.
- E-03: the ES localization-length estimate and TES values, referred to the SI, are not in the SI (Cannot Evaluate).
- E-07: κ ≈ 17.4 as a "capacitance-weighted average" is not derived; no uncertainties on TM, ρ0, ξ.
- F-05: the vertical-field change accompanying the CNP shift is an untested alternative for the edge improvement.
- References: [62] duplicates [25]; [46] lacks volume and page (the record is Phys. Rev. B 114, 305302 (2026)).
- No data or code availability statement; sweep rate not stated.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Four references were read in full. Ref. [19] (multiprobe method) supports its use; it also reports the device-to-device spread used in 3.2.1 [C-001]. Ref. [36] (2D narrow-gap insulators with Coulomb disorder) supports in part: it supports the puddle picture and large inter-puddle localization lengths, but treats ungated systems in which the lowest-temperature law is ES [C-002]. Ref. [63] (gate-screened VRH) supports the TES, g(0) and TM formulas [C-003]. Ref. [12] (QSH to 60 K in this platform) supports the paper's framing and the role of hysteresis [C-004]. Abstracts were read for [9], [21], [43], [44], [54], [55] and SI [7]; all support their use ([43] gives ε ≈ 15 for HfO₂, the low end of the quoted 15–20). Not opened beyond the record: [50] and the book [60]. All 63 main-text references and SI [7] matched their bibliographic records; no notices were found.

## 7. Methods

- Topic 1, multiprobe analysis: sound and as published; fewer configurations than the method paper, no fit-vs-data display, detection limit relevant to Table S1.
- Topic 2, training protocol: sweep rates not stated; high-temperature baseline not reset.
- Topic 3, Corbino: sound at low T (ohmic regime check passes); contact resistance and gate leakage unreported at high T.
- Topic 4, replication: n = 1–2 per condition; within-device comparisons are on firm ground, between-device comparisons are not.
- Topic 5, hopping: candid, with a regime self-consistency check; ES fits missing.
- Topic 6, gap: appropriate window and robustness check; form not stated.
- Topic 7, consistency: quantities agree across text, figures and SI apart from the first-cycle HfO₂ value.
- Topic 8, availability: no data or code statement.

## 8. What would settle the open questions

1. Several Hall bars per dielectric from one fabrication run, capacitance-matched, with the distribution of λ (B-06, C-01, F-03). Together with item 2, this is the smallest set that would resolve the Major findings on the headline.
2. Training gains relative to the least-trained up-sweep at every temperature, and a high-temperature series started from a pristine (warmed) state (B-05, D-02).
3. Edge and bulk transport at 60–80 K in one trained HfO₂-gated QSH device, short enough for the bulk to exceed the edge resistance (F-03, F-04).
4. Table S1 with uncertainties and detection limits, more devices per wafer, and values at 30–80 K (F-01, F-06).
5. Fit-vs-data figures for all multiprobe configurations; σb at the CNP against Vg,min; down-sweep λ values (A-05, A-06, B-04).
6. ES fits and TES; Arrhenius form and plots; Corbino contact resistance and gate leakage at 80–110 K (E-03, D-04, A-07).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: λ rises from 3.0 to 5.2 µm and from 5.0 to 7.8 µm with training | established |
| B-05: training increases λ by ≈100 % and 77 % | established in part |
| B-06: HfO₂ yields longer λ than SiO₂/Si₃N₄ | established in part |
| D-02: fourfold bulk-resistivity gain at 4.2 K, gains persisting to 80 K | established in part |
| D-04: extracted gap unchanged, close to 39 meV | established |
| E-01: low-T data described by 2D Mott VRH, ES not excluded | established |
| E-06: VRH parameters suggest modified disorder-assisted conduction at unchanged gap | established |
| F-01: 30 meV sample has higher bulk resistivity than 39 meV sample | established in part |
| F-03: dielectric engineering and gate training simultaneously strengthen edge and bulk | established in part |
| F-04: a promising route toward robust operation at 77 K and above | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Hall bars differ only in dielectric | 1 | Partially Supported | Minor | High |
| A-02 | Permittivities 5–6 and 15–20 | 1 | Supported | none | Medium |
| A-03 | Calculated gaps 30 and 39 meV | 1 | Supported | none | Medium |
| A-04 | Multiprobe fit, λ = Ge·h/e² | 2 | Supported | none | High |
| A-05 | Bulk negligible at CNP in both devices | 2 | Partially Supported | Minor | Medium |
| A-06 | Homogeneous SiO₂/Si₃N₄ edges; HfO₂ segment variation | 1 | Unsupported | Minor | Medium |
| A-07 | Corbino conversion, negligible contact resistance | 1 | Partially Supported | Minor | Medium |
| B-01 | Peak shift and magnitude with training | 1 | Supported | none | High |
| B-02 | Shift consistent with charge trapping | 1 | Supported | none | High |
| B-03 | λ values over training | 2 | Supported | none | Medium |
| B-04 | Down-sweep λ constant at 2.6 and 4.4 µm | 2 | Partially Supported | Minor | Medium |
| B-05 | Training gains of 100 % and 77 % | 2 | Partially Supported | Major | Medium |
| B-06 | HfO₂ longer λ in all three states | 2 | Partially Supported | Major | High |
| B-07 | λ rises at ΔV ≈ 0, falls with hysteresis | 1 | Partially Supported | Minor | Medium |
| B-08 | Two competing processes | 2 | Partially Supported | Minor | Medium |
| B-09 | Reducing hysteresis may raise λ | 2 | Partially Supported | Minor | Medium |
| C-01 | Dielectric provides additional control | 2 | Partially Supported | Major | Medium |
| C-02 | Higher permittivity suppresses fluctuations | 1 | Supported | none | Medium |
| C-03 | Screening weakens edge interactions (WTe₂) | 1 | Supported | none | Medium |
| D-01 | Training raises ρb,max at all T shown | 2 | Supported | none | High |
| D-02 | Fourfold at 4.2 K, gains to 80 K | 2 | Partially Supported | Major | Medium |
| D-03 | 300 %, 120 %, 60 % at 4.2, 60, 80 K | 2 | Supported | none | High |
| D-04 | Gap unchanged, close to 39 meV | 1 | Supported | none | Medium |
| D-05 | Improved bulk insulation, suppressed disorder conduction | 2 | Partially Supported | Minor | Medium |
| E-01 | Mott VRH describes 2–10 K; ES acceptable | 2 | Supported | none | Medium |
| E-02 | TM and ρ0 values | 2 | Supported | none | Medium |
| E-03 | ES ξ ≈ 250–350 nm | 2 | Cannot Evaluate | Minor | Medium |
| E-04 | Large ξ favours puddle hopping | 2 | Supported | none | Medium |
| E-05 | Higher TM may reflect smaller ξ | 2 | Supported | none | Medium |
| E-06 | VRH parameters suggest modified disorder conduction | 2 | Supported | none | Medium |
| E-07 | Mott ξ ≈ 300–400 nm | 2 | Supported | none | Medium |
| F-01 | 30 meV sample more resistive than 39 meV | 2 | Partially Supported | Major | High |
| F-02 | Multiprobe agrees with Corbino | 1 | Supported | none | Medium |
| F-03 | Complementary, simultaneous routes | 2 | Partially Supported | Major | High |
| F-04 | Promising route to 77 K | 2 | Partially Supported | Major | Medium |
| F-05 | Electrostatic disorder limits both channels | 2 | Partially Supported | Minor | Medium |
| F-06 | Material quality is main limit near 77 K | 2 | Unsupported | Minor | Medium |
| F-07 | QSH near 77 K remains rare | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [19] Benlemqwanssa et al., Phys. Rev. Applied 22, 064059 (2024) | full_text | confirmed |
| C-002 | [36] Huang, He, Skinner, Shklovskii, Phys. Rev. B 105, 054206 (2022) | full_text | confirmed |
| C-003 | [63] Aleiner and Shklovskii, Phys. Rev. B 49, 13721 (1994) | full_text | confirmed |
| C-004 | [12] Meyer et al., Sci. Adv. 11, eadz2408 (2025) | full_text | confirmed |
| C-005 | [43] Shekhar et al., ACS Appl. Mater. Interfaces 14, 33960 (2022) | abstract | confirmed |
| C-006 | [55] Jia et al., Nat. Commun. 13, 6046 (2022) | abstract | confirmed |
| C-007 | [9] Wu et al., Science 359, 76 (2018) | abstract | confirmed |
| C-008 | [21] Lunczer et al., Phys. Rev. Lett. 123, 047701 (2019) | abstract | confirmed |
| C-009 | [44] Meyer et al., New J. Phys. 25, 023035 (2023) | abstract | confirmed |
| C-010 | SI [7] Yakimov et al., Phys. Rev. B 61, 10868 (2000) | abstract | confirmed |
| C-011 | [54] Rösner et al., Phys. Rev. B 92, 085102 (2015) | abstract | confirmed |
| C-012 | [50] Albertin and Pereyra, Microelectron. Eng. 77, 144 (2005) | metadata | unverified |

## Appendix C: Limits of this review

- Not opened beyond the bibliographic record: Ref. [50] (C-012, SiO₂/Si₃N₄ permittivity) and Ref. [60] (Shklovskii and Efros book, source of the 13.8 coefficient; not entered as a source, since Ref. [63] gives the equivalent β ≃ 14). Statements resting on [50] (the 5–6 permittivity, A-02) are unverified; A-02 does not depend on the exact value.
- References [43], [55], [9], [21], [44], [54] and SI [7] were read at abstract level only.
- Supplementary items referred to but absent: ES fits, TES values and the ES localization-length estimate (E-03). No raw data or analysis code are available. No ancillary files on arXiv.
- Figure values were read from rendered pages (250 dpi for Fig. 2, 100 dpi elsewhere); readings carry an uncertainty of a few percent.
- The review was run in a single agent: the tool provided no way to start sub-agents, so Phase 7 was not done in a fresh context.
- No person checked this review.
