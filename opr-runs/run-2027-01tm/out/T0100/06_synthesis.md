# Review of "Electrostatic Control Enables Robust Helical Edge Channel Transport in III-V Quantum Spin Hall Insulators"

| | |
|---|---|
| Paper | arXiv:2607.19051v2 (published as Phys. Rev. B 114, 305302, 2026; only its Crossref record was read) |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper studies dual-gated InAs/GaInSb/InAs trilayer Hall bars. Two results hold: the large bars have a resistive bulk and an edge resistivity of about 9 kΩ/µm that is flat for back-gate voltages up to about +2 V (C-02, C-03), and a small bar stays within about 5 % of the quantized local and nonlocal values from -10 to +7 V (D-01). The interpretation goes further than the data. No improvement by gating over zero back-gate voltage is shown for the edges (F-01). One device geometry, with segments of 3-3.5 µm against the paper's own backscattering length of about 3 µm, does not by itself establish ballistic helical transport or its resilience to fields (D-02, D-03, D-04). The single most important reason is the missing length series on these devices.

**In plain language.** The authors change voltages above and below a thin layered semiconductor and measure how current flows along its edges. Over a wide voltage range the resistance hardly changes, and in a very small device it is close to the value expected for an ideal "topological" edge. That is a solid measurement. It does not yet show that the voltages remove unwanted conduction, or that the small-device value could not arise from an ordinary resistive edge of the right length.

## 2. What the paper establishes

- Structure: a trilayer with layer thicknesses matching design (A-01), and a calculated inverted gap of 27 meV (A-02).
- Gate response: the back gate moves the resistance ridge over 20 V and changes the band features (B-04); an activation gap near 28.5 meV at negative voltage (B-01).
- Large bars: MΩ-scale bulk (C-02) and a flat edge resistivity (C-03), which agrees with a hand estimate from the raw local resistance except near +1 to +2 V, where it relies on the bulk fit. The second bar was fitted with 45 geometries.
- The value is compatible with a backscattering length near 3 µm (C-04), and the positive-voltage decrease is compatible with n-type trivial edges (C-07).
- Small bar: near-quantized local and nonlocal resistance, flat over 17.5 V (D-01). Above +7.5 V the extra conduction is not from the bulk (D-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: One length does not establish ballistic helical transport (D-02, D-03)

Fig. 4 has segments of 3 and 3.5 µm. Bar 1 gives ρedge ≈ 9 kΩ/µm, that is λ = h/(e²ρ) ≈ 2.9 µm, not longer than the segments, although the abstract says the edges are shorter than the coherence length. λ is not measured on the small devices. (The text on p. 10 says 'below or close to'; that caveat alone is rated minor, D-04.) (Calculation) A purely resistive edge of 7-9 kΩ/µm gives local values of 0.81-1.05 h/2e² for these lengths, so the local plateau alone is not diagnostic. The nonlocal value disfavours a uniform resistive edge by about 20 %, but that depends on whether the end segments are 3.5 or 3.0 µm. Trivial InAs/GaSb edges with resistance proportional to length have given values near the helical predictions in micrometre devices [C-004]. In favour of the paper's reading, earlier work on the same nominal structure reports length-independent quantization for 1-3 µm and λ ≈ 4.7 µm [C-001]; it has overlapping authors and is not a measurement on these devices. "Intrinsic resilience" also needs λ to be insensitive to gate fields, which a plateau in a short segment cannot show, and back-gate tuning of λ has been reported in a related system [C-005]. A length series on the same chip at several VBG would settle it.

#### I-2: Mitigation by gating is not demonstrated (F-01, F-02)

At VBG = 0 V the edge resistivity of bar 1 already equals its value at -10 V (Fig. 3b) and the small bar is already near-quantized (Fig. 4). The authors can reply that parasitic conduction present at high positive voltage is removed by lowering it; that state is itself set by the back gate. Negative voltage raises ρbulk but leaves the edge unchanged; positive voltage adds conduction. What is shown is a window, including zero, where the edge is unaffected, and a degradation outside it. The reproducibility statement rests on four devices with onsets from about +2 to +8 V or higher. A device with parasitic conduction at zero back-gate voltage that gating removes would settle it.

## 4. Minor and cosmetic points

- A-03: no back-gate leakage data for "without leakage".
- A-04: slopes in Fig. 2a give about 11, 4, 20 nF/cm², not 15, 6, 22; the SM distances do not match ε = 10.9; Eq. S1 has an undefined C2.
- A-05: AFM cannot rule out electrical disorder.
- B-02: top and back fields are not equal at -10 V by the paper's own numbers.
- B-03: the gap maximum at +6 V is about 2σ above the 0 V value.
- B-05 (cosmetic): "lower quantum scattering times" should be the reverse, per [56].
- C-01: coincidence of local and nonlocal maxima is visible only for the second bar at 12 V (Fig. S5), not for bar 1.
- C-05: refs. [9] and [37] do not report λ ≈ 3 µm; the numbering is probably wrong (the published reference list has the same entries).
- C-06: a finite activation gap does not by itself show the phase stays topological.
- C-08: a change of slope followed by a gradual fall does not argue against a gate-dependent coherence length.
- C-09: added conduction is shown at high voltage in the small bars; that it is the primary cause of the large bar's fall from +2 V is not. A fall in ρedge of a 70 µm bar can also be a longer λ, which has been gate-tuned from about 6 to 11 µm in InAs/GaInSb bilayers [C-005]. A length series would separate the two.
- C-10: the second large bar has four voltages and inconsistent quoted numbers (Ge 200 against 122-139 µS·µm).
- D-04: the small-bar lengths are 'below or close to' λ, as p. 10 says; the abstract's 'below' is not measured.
- D-06: "general feature" is a conjecture.
- D-07 (cosmetic): a step from 0.96 to 0.87 near +7.6 V is described as gradual.
- E-01: the second small bar ranges from 0.94 to 1.12 before falling.
- E-02: onset shifts are attributed to capacitances that were not measured for three devices.
- F-03: 25-33 meV is not an enhancement over the ~30 meV quoted for strained bilayers.
- F-04: no data on scalability.
- Also: the small-bar local value sits about 4 % below h/2e², which the SM's own argument (p. 24) would read as added conduction; an uncertainty budget is needed to say.

## 5. Concerns raised at intake

Standard review; no concerns.

## 6. References

[59] and [31] support their use. [21] supports the material-level statements but not λ for these devices. [32] supports its use, and its warning about near-quantized values is not discussed. [46] supports its use and also shows gate-tunable λ. [9] and [37] do not support "previously observed". [56] states the opposite direction for the scattering time. [60] could not be judged from its abstract. Background references were checked for records only; [7] and [36] carry corrections that affect no claim.

## 7. Methods

Sound: structural characterization; the edge resistivity extraction, confirmed by hand; local plus nonlocal measurement; four devices. Gaps: no length series on these devices; no uncertainties on ρ; gap fit window unstated; no sweep history or leakage data; VBG not converted to field; no data statement.

## 8. What would settle the open questions

No Critical finding; the first two items address the Major ones.

1. Resistance versus edge length (about 1-20 µm), same chip and cool-down, at several VBG.
2. A device or regime with parasitic conduction at VBG = 0 that gating removes.
3. λ(VBG) with the computed field at each point; in-plane-field dependence.
4. Both sweep directions, back-gate leakage, uncertainties, and reconciled capacitances and bar-2 numbers.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-02: insulating bulk | established |
| C-03: constant edge resistivity | established |
| D-01: near-quantized plateau in the small bar | established |
| D-02: helical edges, no parasitics | established in part |
| D-03: intrinsic resilience to fields | established in part |
| F-01: limitations mitigated by gating | established in part |
| F-02: reliable, reproducible platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Structure matches design | 1 | Supported | none | High |
| A-02 | Calculated inverted gap | 1 | Supported | none | Medium |
| A-03 | Back gate without leakage | 1 | Partially Supported | Minor | High |
| A-04 | Back-gate capacitances | 1 | Contradicted | Minor | Medium |
| A-05 | Disorder ruled out by AFM | 2 | Unsupported | Minor | High |
| B-01 | Gap versus back-gate voltage | 1 | Supported | none | Medium |
| B-02 | Fields cancel at negative back gate | 2 | Contradicted | Minor | Medium |
| B-03 | Gap optimized by dual gating | 2 | Partially Supported | Minor | Medium |
| B-04 | Van Hove features follow the gates | 2 | Supported | none | Medium |
| B-05 | Up-sweep and scattering time | 1 | Contradicted | Cosmetic | High |
| C-01 | Coincident local and nonlocal maxima | 1 | Partially Supported | Minor | Medium |
| C-02 | Insulating bulk | 2 | Supported | none | High |
| C-03 | Constant edge resistivity | 2 | Supported | none | High |
| C-04 | Compatible with helical edges, λ ≈ 3 µm | 2 | Supported | none | High |
| C-05 | λ previously observed | 1 | Unsupported | Minor | Medium |
| C-06 | Decrease is not bulk or loss of phase | 2 | Partially Supported | Minor | Medium |
| C-07 | Consistent with trivial n-type edges | 2 | Supported | none | High |
| C-08 | Abrupt onset argues against λ change | 2 | Unsupported | Minor | Medium |
| C-09 | Macroscopic decrease is from parasitic channels | 2 | Partially Supported | Minor | Medium |
| C-10 | Second macroscopic bar reproduces | 1 | Partially Supported | Minor | High |
| D-01 | Near-quantized resistance from -10 to +7 V | 2 | Supported | none | High |
| D-02 | Transport by helical edges, no parasitics | 2 | Partially Supported | Major | Medium |
| D-03 | Intrinsic resilience to electric fields | 3 | Partially Supported | Major | Medium |
| D-04 | Edges shorter than coherence length | 2 | Partially Supported | Minor | Medium |
| D-05 | Added conduction is at the edge | 2 | Supported | none | Medium |
| D-06 | General feature of QSH systems | 3 | Unsupported | Minor | High |
| D-07 | Gradual onset above +7 V | 1 | Partially Supported | Cosmetic | High |
| E-01 | Second microscopic bar agrees | 1 | Partially Supported | Minor | High |
| E-02 | Onset shifts from capacitances | 2 | Unsupported | Minor | High |
| F-01 | Limitations mitigated by gating | 2 | Partially Supported | Major | High |
| F-02 | Reliable, reproducible platform | 2 | Partially Supported | Major | Medium |
| F-03 | Enhanced gaps | 2 | Partially Supported | Minor | Medium |
| F-04 | Scalable platform | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Meyer et al., Quantum spin Hall effect in III-V semiconductors at elevated te… | full_text | confirmed |
| C-002 | L. Riney et al., Interface Dependent Coexistence of Two-Dimensional Electron and… | abstract | confirmed |
| C-003 | J. Buckeridge, T. D. Veal, C. R. A. Catlow, and D. O. Scanlon, Intrinsic point d… | full_text | confirmed |
| C-004 | F. Nichele et al., Edge transport in the trivial phase of InAs/GaSb, New J. Phys… | full_text | confirmed |
| C-005 | L. Du et al., Tuning Edge States in Strained-Layer InAs/GaInSb Quantum Spin Hall… | full_text | confirmed |
| C-006 | S. Benlenqwanssa et al., Multi-probe analysis to separate edge currents from bul… | full_text | confirmed |
| C-007 | M. Meyer, S. Schmid, F. Jabeen, G. Bastard, F. Hartmann, and S. Höfling, Voltage… | full_text | confirmed |
| C-008 | L. Lunczer, P. Leubner, M. Endres, V. L. Müller, C. Brüne, H. Buhmann, and L. W.… | abstract | unverified |
| C-009 | B. M. Nguyen et al., Decoupling Edge Versus Bulk Conductance in the Trivial Regi… | full_text | confirmed |
| C-010 | M. G. Vergniory et al., Author Correction, Nature 582, E13 (2020) | metadata | unverified |
| C-011 | N. Segercrantz et al., Publisher's Note, Appl. Phys. Lett. 105, 169901 (2014) | metadata | unverified |

## Appendix C: Limits of this review

- The text of the published Phys. Rev. B version was not read. Its Crossref reference list has the same works at [9] and [37] as the preprint.
- The correction notices on refs. [7] and [36] were checked as records only; no finding rests on them.
- Sources [21], [31], [32], [37], [46], [56], [59] were read as arXiv preprints (relevant passages located by search); [9] and [60] as abstracts only.
- No raw data are available. Plot readings carry the stated reading uncertainties.
- The resistive-edge calculation is a one-dimensional estimate that ignores contact size and bulk shunting.
- The band-structure calculation was not repeated.
