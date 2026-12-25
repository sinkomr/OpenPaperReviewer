# Review of "Josephson diode effect in an artificially asymmetric superconducting interferometer"

| | |
|---|---|
| Paper | arXiv:2612.38608v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-25 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Verification (Phase 7) was done by a separate agent.

## 1. Summary

The paper reports a Josephson diode made from one two-arm superconducting loop on Ta2Pd3Te5 with arms of different width. The dc result holds, and it shows by itself that higher harmonics are present: the two switching currents differ, the difference reverses periodically with magnetic field, and its efficiency reaches about 17 %. Half-integer Shapiro features appear under microwaves. What is weaker is the explanation and the microwave analysis: the paper does not show that the width difference sets the current asymmetry, the half-integer features are not shown to come from the equilibrium current-phase relation, and some microwave data disagree with the dc data or are described in a way the figures do not bear out. The most important reason for caution is that the design argument, which is the paper's stated advance, has no dimensions, reference junction or control behind it.

**In plain language.** A superconducting circuit that lets current flow without resistance more easily one way than the other was built and it works, at very low temperature. The paper says an intentional difference in width causes this, but it does not test that. Part of the microwave data needs to be reconciled or explained.

## 2. What the paper establishes

- A flux-tunable diode effect in this interferometer, seen in line traces and maps (B-01, B-07, B-08), with half-wave rectification (B-02), an efficiency of 14 % at 1 Oe (B-06) and up to about 17 % (B-08), falling with temperature (B-04).
- The arms differ visibly in width (A-01), and the loop inductance is too small to matter (B-09).
- Higher harmonics in the current-phase relation, required by the dc diode effect at negligible inductance (C-04), with a temperature trend consistent with their weakening (B-05).
- Half-integer features under microwaves at several fields, clearest near half a flux quantum (C-01, C-06, C-07, D-05, D-06).
- Under microwaves, no diode effect at half flux, a robust one at -0.36 Oe up to moderate power, and a smooth periodic one at 15 dBm (D-01, D-02, D-09).

Methods done well: switching currents are taken from zero-start sweeps, which avoids mistaking retrapping for switching; the field dependence is mapped over several periods; microwave behaviour is mapped against both power and flux.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The width-asymmetry design is not shown to be what produces or simplifies the effect (A-02, A-03, E-02)

No width, single-junction critical current, symmetric control or second shown device is given. The micrograph suggests a width ratio near 1.45. The paper's own fit needs first-harmonic currents in the ratio 3.1 (168 and 54 nA), with second-harmonic ratios of 0.97 and 0.1. With purely sinusoidal junctions the measured range of about 248 to 348 nA would need a ratio near 6, and a ratio of 1.45 would give a much deeper interference minimum than observed. The arms are therefore inequivalent, but the reason is not established (A-02). On simplicity, the design needs no gate, but the authors' cited edge-state device was made without a gate or designed asymmetry and reported a larger efficiency (73 % by a definition twice this one, about 36 % in this paper's units) [C-001] (A-03). The closing claim of an effective strategy for quantum electronics therefore rests on one shown device at millikelvin temperature (E-02). Reference junctions, stated dimensions and a few devices with chosen width ratios would settle it.

#### I-2: Half-integer features do not by themselves detect the harmonics unambiguously (C-03)

The features are present (Figs. 4a, 5j). But they are measured under microwave drive at one temperature. Half-integer steps in highly transmissive InSb junctions have been attributed to a non-equilibrium state [C-004], and other origins are known [C-011]. Fluxoid switching, which gives half-integer steps in inductive SQUIDs [C-009], is disfavoured here by the small inductance. The word "unambiguously" needs temperature-dependent step widths or a direct current-phase measurement. The presence of higher harmonics does not depend on this: the dc diode effect requires them [C-002] (C-04 is judged Supported). Their size in each junction is not measured, and the fitted ratio of 0.97 is above the 0.4 limit of a short junction, so it cannot be read as a junction property (B-10).

#### I-3: The microwave evolution has inconsistencies and an unreported sign reversal (D-04, D-07)

At the lowest powers Fig. 4(c) shows zero non-reciprocity at -0.07 and 0.06 Oe, while Fig. 4(b) at the same fields shows about +20 and -28 nA. The thresholds used differ, and the paper does not reconcile the two.

![Fig. 4(b) and 4(c): dc switching currents and the power dependence](figures/fig4bc.png)

*What to look at: at the green and purple dashed lines in (b) the two currents differ, while the green and purple curves in (c) start at zero. From Fig. 4 of Li et al., arXiv:2612.38608v1; cropped.*

Between 15.0 and 18.2 dBm the flux positions of the Ic+ and |Ic-| maxima swap sides of the integer flux values, so the diode polarity at a given flux reverses. The text does not mention this, although it matters for any use under microwaves. A flux-axis offset between runs is not excluded, because no axis calibration is given.

![Fig. 5(f) and 5(i): switching currents against flux at 15.0 and 18.2 dBm](figures/fig5fi.png)

*What to look at: the magenta maxima lie left of each integer at 15.0 dBm and right of it at 18.2 dBm. From Fig. 5 of Li et al., arXiv:2612.38608v1; cropped to panels f and i.*

## 4. Minor and cosmetic points

- A-04: no measurement shows that annealing or the wider loop gives bulk transport.
- A-06, B-12: the transparency estimate and the second device are only in the missing supplement.
- B-10: the stated model and parameters give about 11.5 % peak efficiency against 17 % measured.
- C-02: the reduced-frequency formula has an extra factor of 2 pi; it should be f Phi0/(Ic R).
- C-05, D-03: the boundary weakening and the jumps are called non-intrinsic without a test; the cited work points to heating [C-007, C-008].
- D-08: the cause of the jumps near integer flux is not established.
- D-10: the minima at 12.5 and 18.2 dBm are stated to be substantially asymmetric; the plotted values agree within a few nA, although their flux positions differ (Contradicted).
- D-11: the inference that power modulates the harmonic content rests on D-10.
- E-03: the design recommendation is untested.
- Cosmetic: dashed boxes are in Figs. 4(f),(g), not 4(e),(g); the Fig. 4 caption refers to panels (d-k) that run only to (g); "read line" (Fig. 2 caption) should be "red line"; "Asymmetic" in Fig. 1(a); the supplement link is the placeholder "[URL]"; "Nat. Common." in ref. 5.

## 6. References

References 30, 49, 46 (abstract only) and 8 support their use. Reference 29 supports it in part: its efficiency definition is twice this paper's and its temperature mechanism is itself an inference. References 47 and 48 support the boundary-weakening remark in part and point to heating. Reference 43 (preprint read, published version not) supports in part: it explains a vanishing diode effect by a current-phase relation becoming sinusoidal, without measuring this against temperature. All identifiable records match; reference 3 carries a publisher correction that no claim here depends on.

## 7. Methods

- Device: unequal arms visible; dimensions, process parameters and controls missing.
- Switching currents: dc effect robust; two thresholds and no uncertainties.
- Microwave processing: broad data set; extraction and conversion not described.
- Harmonics: features visible, inductive origin disfavoured; non-equilibrium origin untested.
- Calibration: field offset and flux axis not described.
- Availability: data on request; supplement missing.

## 8. What would settle the open questions

No Critical findings. In order of weight:
1. Junction dimensions and single-junction or symmetric-device reference data (I-1).
2. Fig. 4(c) and Fig. 5 re-extracted with one threshold, with flux-axis calibration and a statement of the polarity against power (I-3).
3. Temperature dependence of half-integer and integer step widths (I-2).
4. The supplement, with the second device.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: two junctions of different width | established |
| A-02: width asymmetry breaks the symmetry as designed | established in part |
| A-03: simpler fabrication | established in part |
| B-01: diode effect in this interferometer | established |
| B-08: induced by a small field | established |
| C-03: unambiguous detection by half-integer steps | established in part |
| C-04: higher harmonics easily generated | established |
| D-07: systematic microwave study | established in part |
| E-02: effective strategy with potential | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Two junctions of different width | 1 | Supported | none | Medium |
| A-02 | Width asymmetry breaks the symmetry | 2 | Partially Supported | Major | Medium |
| A-03 | Simpler fabrication | 2 | Partially Supported | Major | Medium |
| A-04 | Bulk-mediated transport by design | 2 | Unsupported | Minor | Medium |
| A-05 | Transition temperature | 1 | Supported | none | High |
| A-06 | Transparency from the I-V curve | 2 | Cannot Evaluate | Minor | High |
| B-01 | Diode effect in this interferometer | 2 | Supported | none | High |
| B-02 | Half-wave rectification | 1 | Supported | none | High |
| B-03 | Switching power | 1 | Supported | none | High |
| B-04 | Non-reciprocity falls with temperature | 1 | Supported | none | High |
| B-05 | Cause of the temperature dependence | 2 | Supported | none | Medium |
| B-06 | Efficiency of 14 percent | 1 | Supported | none | High |
| B-07 | Interfering diode effect | 2 | Supported | none | High |
| B-08 | Small field, efficiency to 17 percent | 2 | Supported | none | High |
| B-09 | Inductance negligible | 1 | Supported | none | High |
| B-10 | Two-harmonic model | 2 | Partially Supported | Minor | High |
| B-11 | Non-identical junctions give a diode | 2 | Supported | none | Medium |
| B-12 | Second device | 2 | Cannot Evaluate | Minor | High |
| B-13 | Three conditions | 1 | Supported | none | High |
| C-01 | Frequency and step visibility | 1 | Supported | none | Medium |
| C-02 | Reduced-frequency formula | 1 | Partially Supported | Minor | High |
| C-03 | Half-integer steps as unambiguous signature | 2 | Partially Supported | Major | Medium |
| C-04 | Higher harmonics in the junctions | 2 | Supported | none | Medium |
| C-05 | Boundary weakening is an artefact | 2 | Unsupported | Minor | Medium |
| C-06 | Half-integer features at several fields | 1 | Supported | none | Medium |
| C-07 | Strongest near half flux | 2 | Supported | none | Medium |
| D-01 | No diode effect at half flux | 1 | Supported | none | High |
| D-02 | Stable maximum at -0.36 Oe | 2 | Supported | none | High |
| D-03 | Near-zero-flux jumps are non-intrinsic | 2 | Unsupported | Minor | Medium |
| D-04 | Power dependence of the non-reciprocity | 2 | Partially Supported | Major | Medium |
| D-05 | Non-canonical steps at 12.5 dBm | 2 | Supported | none | Medium |
| D-06 | Power dependence of half-integer steps | 2 | Supported | none | Medium |
| D-07 | Microwave evolution studied systematically | 2 | Partially Supported | Major | Medium |
| D-08 | Enhancement near integer flux | 2 | Partially Supported | Minor | Medium |
| D-09 | Well-defined effect at 15 dBm | 2 | Supported | none | High |
| D-10 | Asymmetric minima at other powers | 2 | Contradicted | Minor | Medium |
| D-11 | Harmonic content modulated by power | 2 | Unsupported | Minor | Medium |
| E-01 | Challenges for adoption | 1 | Supported | none | Medium |
| E-02 | Effective strategy with potential | 2 | Partially Supported | Major | Medium |
| E-03 | Design recommendation | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Y. Li et al., Nat. Commun. 15, 9031 (2024) | full_text | confirmed |
| C-002 | R. S. Souto et al., Phys. Rev. Lett. 129, 267702 (2022) | full_text | confirmed |
| C-003 | Ya. V. Fominov, D. S. Mikhailov, Phys. Rev. B 106, 134514 (2022) | full_text | confirmed |
| C-004 | A. Iorio et al., Half-integer Shapiro steps in highly transmissive InSb nanoflag Josephson junctions (2023) | full_text | confirmed |
| C-005 | C. Baumgartner et al., Nat. Nanotechnol. 17, 39 (2022) | full_text | corrected |
| C-006 | B. Raes et al., Phys. Rev. B 102, 054507 (2020) | abstract | confirmed |
| C-007 | A. De Cecco et al., Phys. Rev. B 93, 180505 (2016) | full_text | confirmed |
| C-008 | D. S. Kalashnikov et al., Phys. Rev. B 112, 144504 (2025) | full_text | confirmed |
| C-009 | C. Vanneste et al., Shapiro steps on current-voltage curves of dc SQUIDs, J. Appl. Phys. (1988) | abstract | confirmed |
| C-010 | C. Ciaccia et al., Phys. Rev. Res. 5, 033131 (2023) | full_text | confirmed |
| C-011 | P. Zhang et al., Large second-order Josephson effect in planar superconductor-semiconductor junctions (arXiv 2022) | full_text | confirmed |

## Appendix C: Limits of this review

- The supplementary material (Figs. S1-S3, fabrication and setup) was not available.
- No raw data were available; values were read from figures, with the uncertainties given in 00_extraction.md.
- Reference 46 was read as an abstract only and Vanneste et al. likewise; the published version of reference 43 was not read. Preprint (arXiv) versions of several sources were read. For other sources only the passages bearing on the claims were read.
- Background references were checked for their records only.

## Citation verification

All: each outside source the review relies on was opened (abstract only for refs. 46 and C-009; preprint versions where noted) and is confirmed, or, for C-005, corrected. The publisher correction noted for reference 3 rests on the registry record only; the notice itself could not be opened and no finding uses it.
