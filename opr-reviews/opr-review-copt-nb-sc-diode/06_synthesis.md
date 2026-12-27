# Review of "Crystal-Symmetry-Dependent Field-Free Superconducting Diode Effect in CoPt/Nb Heterostructures"

| | |
|---|---|
| Paper | arXiv:2611.33717, v1 (25 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a zero-applied-field superconducting diode effect in Nb on epitaxial, perpendicularly magnetized A1-Co30Pt70 on MgO(111). Its sign alternates every 60° of device orientation and it nearly vanishes along mirror directions, following the ΔIc ∝ Mz cos 3θ form allowed by the magnetic point group 3m′. The sign reverses with the CoPt magnetization, and the same threefold pattern appears in field-free spin–orbit-torque switching. The orientation pattern, the magnetization reversal (Fig. 5e, eight write cycles) and the symmetry analysis hold. What is not established in the main text is that the pattern reflects crystal symmetry rather than device-to-device edge asymmetry: each orientation appears to be one device, no ΔIc carries an uncertainty, and the replication and Nb control are in Supporting Information that was not available. The vortex/interfacial-boundary mechanism is a hypothesis: the second-harmonic data were taken in applied field at one orientation only. The single most important reason is the absence of device statistics per orientation and of a CoPt-containing control without threefold symmetry.

**In plain language.** The authors made tiny superconducting strips on top of a magnetic crystal film and found that current flows more easily one way than the other, even with no magnet applied. Which way is "easy" depends on the direction the strip is cut relative to the crystal, repeating every 120°, and flips when the film's magnetization is flipped. This pattern matches what the crystal's symmetry predicts, which makes it a promising design handle. But only about one strip per direction is shown, so ordinary strip-to-strip imperfections have not been ruled out as well as they should be, and the explanation of how it works is not yet tested.

## 2. What the paper establishes

- **A field-free diode of 5–7% efficiency** in CoPt/Nb at 5.4 K (C-01), with the asymmetry in the switching rather than the retrapping current (C-02).
- **An orientation pattern matching cos 3θ in the devices shown**: opposite polarity at 0°/120° vs 60°/180° (C-06), near-zero ΔIc at 30°, 90°, 150° (C-04), and a threefold dependence of ΔIc and η that matches the SOT switching anisotropy (C-07, C-12). The mirror-axis devices act as built-in nulls, a strong design feature (Methods Topic 6).
- **Magnetization control of the polarity**: current-written states of opposite sign give ΔIc of opposite sign in all eight write–read cycles, with warming to 300 K in between (F-02, F-04, F-05); the response is time-reversal-odd (F-03).
- **Correct symmetry analysis**: the magnetic point group 3m′ and the leading form ΔIc ∝ Mz cos 3θ, with zeros on the mirror traces (E-01, E-02; recomputed in group E).
- **Field-free threefold SOT switching** in CoPt films (B-01, B-02), reproducing earlier work on the same system [C-001].
- **Basic characterization**: robust PMA (A-03), Tc = 7.65 K with stated criterion (A-04); second-harmonic γ data with a clearly described extraction (D-01, D-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**(a) Crystal symmetry versus device-to-device edge asymmetry (C-08, C-11, C-03, G-01).** Each orientation appears to be represented by one Hall bar; ΔIc(θ) and η(θ) have no uncertainties; zero-field Ic varies by ≈ 30% between devices (Fig. 2a–g); residuals at 90° (≈ 25% of amplitude) and between 0° and 180° (+1.2 vs −1.5 mA) are unexplained. Edge barriers differ between the two edges of any fabricated strip, and with a time-reversal-breaking field this alone produces a diode [C-003]; here the CoPt stray field supplies that field, as in geometric-asymmetry Co/Nb diodes [C-005]. The Nb/Si control (S12, missing) contains no CoPt and so cannot exclude CoPt/Nb-specific edge effects. The 0°/180° pair is automatically opposite for one axis (Q-2), so the informative contrasts are 0° vs 60° and 0° vs 120°. The pattern fits cos 3θ better than a single-harmonic processing asymmetry, which makes a crystal origin the most plausible reading, but chance agreement with one device per angle is not negligible (1 in 4 to 1 in 8 for the signs alone, depending on Q-2; smaller with the mirror nulls included). Orientation-dependent sidewall morphology in an epitaxial film would also carry C3v symmetry and is not distinguished from the interfacial mechanism. Resolve with several devices per orientation from more than one growth, and a CoPt/Nb control without in-plane threefold symmetry.

**(b) The proposed mechanism is not tested (E-03, D-03, D-04).** The claim that an orientation-dependent GL boundary condition at the CoPt/Nb interface produces inequivalent edge barriers is asserted without calculation or a measurement that isolates the interface, and a uniform bottom interface does not by itself distinguish the two lateral edges. The second-harmonic data, cited in the abstract as consistent with "an orientation-dependent interfacial edge landscape", were measured only at θ = 0° and in ±1.2 T field loops, so they carry no orientation information; their non-monotonic current and temperature dependence is consistent with vortex dynamics but not specific to it, and no check against heating or ferromagnet-related harmonics is shown (Topic 4). Resolve with angle-resolved and zero-field harmonic data and a model calculation or interface-variation experiment.

**(c) Missing Supporting Information (C-09, C-10; also A-01, A-02, F-01).** Reproduction in 8 nm CoPt, the Nb control, the XRD evidence for a single threefold variant, and the field-swept −M data are only in the SI, which was not available. These claims could not be evaluated.

## 4. Minor and cosmetic points

- The printed edge-barrier equations (p. 12) give Δjc = δjc independent of Bz, with +αBz at both edges despite opposite Meissner currents, and contain no magnetization; this is the large-field branch of the cited model [C-003], which gives ΔIc ∝ Bz at small fields and reverses with Bz (E-04).
- ΔIc(H) is antisymmetric about a small offset field, not about H = 0 (C-05).
- The "stray field" channel for time-reversal breaking is plausible but not distinguished from interfacial exchange (A-05).
- SOT writing in CoPt/Nb reverses ≈ 43% of the AHE amplitude (±13 of ±30 mΩ), so the written states are partial; yet ΔIc after writing equals that after field saturation (B-03, F-02, Q-4).
- Fig. 5c gives ΔIc ≈ +1.7 and −0.5 mA for the two written states (read from plot), not equal and opposite (F-02, Q-5).
- The on/off ratio of 10⁶ is set by the voltage floor, the read current sits ≈ 0.1 mA above one switching current, and "distributions" are four points each (F-06).
- Field at the sample: magnet remanence after ±1 T is not addressed (Topic 2, [C-006]); only one sweep direction is shown.
- Ic criterion, sweep rate and repeat count are not stated (Topic 3).
- Methods pulse widths (30 μs vs "also … 2 ms") are inconsistent with the text (B-03).
- XRD (111) peak at 41.1° vs 40.6° reported for the same composition on the same substrate [C-001] (A-01).
- Scalability/CMOS and ultralow-power claims are unsupported; writing costs ≈ 0.2–0.4 mJ per pulse at 300 K (G-02, G-03).
- Fig. 5c labels "Ic,+(−M)" and "Ic,+(+M)" are hard to assign to traces (F-04).

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

All 42 bibliographic records match (Crossref/arXiv); refs 15 and 18 carry corrections (background only). Deep-dives: ref 32 Supports (same CoPt system, threefold field-free switching); ref 31 Supports in part (L11 CuPt/CoPt rather than A1 CoPt; abstract only); ref 29 Supports (edge-barrier + Meissner model; also shows that edges of fabricated strips are never identical and that ΔIc ∝ Bz at small fields); ref 30 Supports in part (M-reversed vortex diode in in-plane EuS/Nb); ref 24 Supports (abstract only: field-free diode from geometric asymmetry plus perpendicular Co stray fields). Medium-priority references 17, 35–42 were not read.

## 7. Methods

Sound: the mirror-axis nulls built into the angle series; the symmetry analysis; clear γ extraction; stated Tc criterion; write–read cycles including thermal cycling. Gaps: device counts and uncertainties (Topic 1), field calibration and sweep directions (Topic 2), Ic criterion and repeats (Topic 3), harmonic artefact checks and angle coverage (Topic 4), growth and interface characterization (Topic 5), the decisive CoPt-containing control (Topic 6), fit details (Topic 7), missing SI and no data statement (Topic 8).

## 8. What would settle the open questions

1. Several devices per orientation (≥ 3, from ≥ 2 growth runs) with ΔIc(0) mean ± spread, and the same for the mirror angles. (Resolves Major (a).)
2. CoPt/Nb devices with no in-plane threefold symmetry (polycrystalline or (001) CoPt) at the same angles. (Resolves Major (a).)
3. Angle-resolved and zero-field second-harmonic data with frequency, amplitude and normal-state baselines. (Major (b).)
4. A model calculation of the edge-barrier difference from a specified interface condition, or devices with an interface spacer. (Major (b).)
5. The Supporting Information (S1, S5, S8–S10, S12, Note 6). (Major (c).)
6. Remanent-field calibration and both sweep directions; Ic criterion and repeat statistics.
7. Switching ratio of SOT writing and read-error statistics over many cycles.

No finding is Critical, so there is no minimal set for Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-03: precise control of the field-free SDE | established in part |
| C-06: polarity reverses under 60° rotation | established |
| C-07: threefold ΔIc and η matching SOT | established |
| C-08: SDE governed by C3v of CoPt, not geometry | established in part |
| C-12: common crystallographic origin with SOT | established |
| B-02: threefold field-free SOT switching | established |
| F-02: polarity reverses with CoPt magnetization | established |
| F-05: readout of electrically written states | established |
| D-04: harmonics consistent with orientation-dependent interfacial edge landscape | established in part |
| G-01: crystal symmetry as a degree of freedom; practical route | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | XRD peak at 41.1°, high quality | 1 | Cannot Evaluate | Minor | High |
| A-02 | Threefold φ scan | 1 | Cannot Evaluate | Minor | High |
| A-03 | Robust PMA | 1 | Supported | none | High |
| A-04 | Tc = 7.65 K | 1 | Supported | none | High |
| A-05 | Stray field breaks TRS | 2 | Partially Supported | Minor | Medium |
| B-01 | SOT switching strong/weak by angle | 1 | Supported | none | High |
| B-02 | Threefold SOT efficiency | 1 | Supported | none | High |
| B-03 | Reliable SOT writing in CoPt/Nb | 1 | Partially Supported | Minor | Medium |
| C-01 | Ic asymmetry at θ = 0° | 2 | Supported | none | Medium |
| C-02 | Retrapping currents equal | 1 | Supported | none | High |
| C-03 | Precise control of field-free SDE | 2 | Partially Supported | Major | Medium |
| C-04 | Branches separated vs coincident | 2 | Supported | none | High |
| C-05 | ΔIc antisymmetric in H | 1 | Partially Supported | Minor | Medium |
| C-06 | Polarity 0°/120° vs 60°/180° | 2 | Supported | none | Medium |
| C-07 | Threefold ΔIc, η match SOT | 2 | Supported | none | Medium |
| C-08 | Governed by C3v, not geometry | 2 | Partially Supported | Major | Medium |
| C-09 | 8 nm sample reproduces | 2 | Cannot Evaluate | Major | High |
| C-10 | Nb/Si control ΔIc ≈ 0 | 1 | Cannot Evaluate | Major | High |
| C-11 | Control excludes fabrication asymmetry | 2 | Partially Supported | Major | Medium |
| C-12 | Common crystallographic origin | 2 | Supported | none | Medium |
| D-01 | γ non-monotonic in current | 1 | Supported | none | High |
| D-02 | γ peaks near 0.9 Tc | 1 | Supported | none | High |
| D-03 | Harmonics support vortex origin | 2 | Partially Supported | Major | Medium |
| D-04 | Orientation-dependent interfacial edge landscape | 2 | Partially Supported | Major | Medium |
| E-01 | Magnetic point group 3m′ | 1 | Supported | none | High |
| E-02 | ΔIc ∝ Mz cos 3θ | 1 | Supported | none | High |
| E-03 | GL boundary condition gives unequal barriers | 2 | Unsupported | Major | Medium |
| E-04 | Edge equations give Δjc = δjc | 1 | Partially Supported | Minor | High |
| F-01 | ΔIc(+H,+M) = −ΔIc(−H,−M) | 2 | Cannot Evaluate | Minor | High |
| F-02 | Sign reverses with M | 2 | Supported | none | High |
| F-03 | Time-reversal-odd response | 1 | Supported | none | High |
| F-04 | Written states opposite nonreciprocity | 2 | Supported | none | Medium |
| F-05 | Polarity controllable after cycling | 2 | Supported | none | High |
| F-06 | On/off 10⁶, stability confirmed | 2 | Partially Supported | Minor | Medium |
| G-01 | Crystal symmetry as degree of freedom | 2 | Partially Supported | Major | Medium |
| G-02 | Scalable, CMOS-compatible | 2 | Unsupported | Minor | High |
| G-03 | Ultralow-power memory route | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Liu et al., Nat. Commun. 13, 3539 (2022) [ref 32] | full_text | confirmed |
| C-002 | Liu et al., Nat. Nanotechnol. 16, 277 (2021) [ref 31] | abstract | confirmed |
| C-003 | Hou et al., Phys. Rev. Lett. 131, 027001 (2023) [ref 29] | full_text | confirmed |
| C-004 | Gutfreund et al., Nat. Commun. 14, 1630 (2023) [ref 30] | full_text | confirmed |
| C-005 | Li et al., Adv. Mater. 38, e11414 (2026) [ref 24] | abstract | confirmed |
| C-006 | Sawicki et al., Semicond. Sci. Technol. 26, 064006 (2011) | full_text | confirmed |

Paper references whose records only were checked (verify_citations.py, all match) are listed in `01_checklist_and_references.md`; they are not relied on as evidence and are therefore not in this table.

## Appendix C: Limits of this review

- Supporting Information not available (no ancillary files on arXiv): Figs. S1a–b, S2, S5, S8, S9, S10, S12 and Note 6. Five claims are Cannot Evaluate for this reason, and C-08/C-11 are judged without the replication and control data.
- Refs 31 and 24 were read at abstract level only (subscription and browser-check barriers). Medium-priority references 17, 35–42 were not opened.
- Values described as "read from the plot" were estimated from page renders at 110–500 dpi; no underlying data were available.
- The review was run in a single agent; no sub-agent tool was available, so Phase 7 was not done in a fresh context.
- Citation verification is `all` for the six sources the review relies on, but two of them (C-002, C-005) were confirmed at abstract level only. The paper's other references were checked at record level only and are not used as evidence.
