# Review of "Local Spin Dynamics in the Triangular-Lattice Spin Supersolid Candidate Na2BaCo(PO4)2"

| | |
|---|---|
| Paper | arXiv:2612.28133v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports zero-field µSR on aligned Na2BaCo(PO4)2 crystals down to about 20 mK, and says the relaxation rate is enhanced near a transition at 0.15 K, tracking the specific-heat peak. The plotted spectra do show fast relaxation at base temperature and no oscillation or recovery, and the fits give a slow component that is flat below about 0.9 K and a fast one that rises on cooling. They do not show the enhancement. No single measurement run has a maximum or excess between 0.1 and 0.3 K; the run that covers the whole window is constant from 0.053 to 0.3 K while the specific heat peaks and falls (E-01, E-02). The feature comes from placing three runs that differ by up to tenfold on one curve with scale factors, and comparing the points with a hand-drawn line. The explanation of the two fitted components by a site splitting in the ordered state also does not work as written (D-03, D-04). Separately, the paper's table of model-independent asymmetry losses cannot be reconciled with its own plotted spectra (B-02).

**In plain language.** The experiment implants short-lived particles (muons) in a magnetic crystal to sense how its spins move. The authors report a bump in the signal at the temperature where the material is expected to change state. Looking at each measurement run separately, there is no bump. The data still show that something in the crystal relaxes the muons strongly at very low temperature, but not clearly whether the spins are moving or frozen in a disordered way.

## 2. What the paper establishes

- The plotted spectra decay without oscillation or Kubo–Toyabe recovery down to 0.021 K (B-01).
- The spectra of Fig. 2 show a fast early loss at base temperature, large in Measurement I and smaller in II and III; the numbers in Table 1 do not match them (B-02).
- With the 2:1 fit model, λ2 is constant within errors from 0.021 to 0.9 K in all three runs (B-06).
- Within Measurements II and III, λ1 rises strongly on cooling from about 0.9 K to 0.3 K, and it is far larger at low temperature than at 1.75 K, about 15.6 µs^-1 at 0.02–0.03 K in Measurement I (E-06, in part).
- The earlier powder study found no static magnetism (A-03), and the paper rightly says zero-field data alone cannot identify the excitations (E-09).
- The static dipole-field map is reproducible: an independent sum gives the same 2:1 split of site I in a frozen Y state and a ratio near 22 at one moment angle (D-02, in part). The weak translate stays weak at every in-plane angle.
- At 1.75 K the relaxation is motionally narrowed (B-05, in part).

## 3. Main problems

### 3.1 Critical

#### I-1: No enhancement or specific-heat synchronization in the data (E-01, E-02, E-03)

Measurement III reads 13.0, 13.8, 14.0, 13.7 and 13.1 µs^-1 at 0.053, 0.066, 0.118, 0.158 and 0.299 K (scaled values read from Fig. 3a, about ±0.2 reading uncertainty; plotted errors ±0.4 to ±1.05). This is consistent with a constant (χ² = 3.5, 4 degrees of freedom), and one scale factor cannot create or remove structure within a run. Measurement II falls monotonically. Measurement I has no point between 0.1 and 1.75 K. Cm/T meanwhile peaks at 0.155 K and drops by a factor 2.6 by 0.3 K. The claimed excess is measured from a dashed "guide" that no data fix in that window. Critical slowing down therefore has no observed anomaly to explain. The rise from 0.9 to 0.3 K is real but stops above the transition, so it is not an excess near TN. In addition, the theory cited for the Y state ties the 150 mK peak tentatively to the longitudinal (Sz) transition and puts the in-plane one near 54 mK [C-002].

![Scaled relaxation rate and specific heat](figures/fig3a.png)

*Follow the blue triangles (Measurement III) from 0.05 to 0.3 K: they are level, while the purple Cm/T peaks at 0.15 K. From Fig. 3a of Wang et al., arXiv:2612.28133v1; cropped and enlarged, no other change.*

#### I-2: The site-splitting account of the two components (D-03, D-04)

The splitting needs three-sublattice order, but the same fixed 2:1 fractions are used up to 0.9 K and at 1.75 K, far above 0.15 K, and λ2 is unchanged from 0.02 to 0.9 K. The statement that the form factor vanishes at Q for the weak site cannot hold: sites related by a lattice translation have identical |F(q)|². A weak static field on one translate reflects the phase of F(Q) relative to the frozen moments, not a zero of F(Q). The strongest reply is that, once order fixes which sublattice is which, the anti-aligned moments do cancel at one translate for any in-plane angle, so it couples weakly to phase rotations. That holds only below the ordering temperature, while the two components and the flat λ2 extend far above it.

### 3.2 Major

#### I-3: The table of asymmetry losses does not match the spectra (B-02)

Table 1 is offered as evidence independent of any fit. The early share of the total loss does not depend on normalization or background. Table 1 gives 0.55 at 1.753 K and 0.60–0.69 in Measurement III at 0.053–0.158 K; the spectra of Fig. 2, and Eq. (1) with the fitted rates, give about 0.14 and 0.26–0.28. Measurement II differs in the same direction; the closest case is Measurement I at 0.021 K (0.81 against 0.71). Either the windows are not those stated or the values come from other data. The statement that early loss of 0.11–0.15 is seen universally and dominates cannot be kept. Publishing the raw asymmetries at the three times, with the windows used, would settle it.

#### I-4: Runs are combined by factors that are not supported (C-04, C-05)

The direct overlap of Measurements I and II (0.1 and 0.099 K) requires a factor 4.6 ± 0.3, not 5.5. With 4.6, the Measurement II point at 0.233 K drops from 11.85 to 9.9 µs^-1. No uncertainty on the factors is carried into Fig. 3a. The paper calls the scaled curve illustrative of overall trends (p. 4), but draws the enhancement from it.

#### I-5: The depth and surface-defect explanation (C-01, C-02, C-03)

Table S1 puts Measurements II and III at 275–320 µm inside crystals under 300 µm thick, not near the front surface. A rear face is also a surface, but the same table puts Measurement I, treated as bulk, deeper still; the paper says SRIM overestimates the range without giving a corrected value. λ1 does not order with momentum, and the two-foil broadening offered for Measurement III applies to Measurement I too. The two works cited for a defect-induced gap do not report one: [35] finds the Goldstone mode stays gapless with its (symmetry-preserving) impurities [C-006]; [34] is about Ising spin glasses [C-007].

#### I-6: Static versus dynamic relaxation is not decided (B-05, D-06, E-07)

The motional-narrowing estimate holds at 1.75 K but cannot set the regime at 0.02 K. A broad static field of about 18 mT would give a rate of this size; frozen in-plane moments of 1 µB give about 30 mT at the calculated site. Sz order can also make static transverse fields there if the layers are not stacked identically, and neutron work reports incommensurate stacking [C-001]. No longitudinal field was applied. The earlier powder study did apply one and concluded that spins fluctuate with no static magnetism down to 80 mK [C-003, abstract], and the preprint of [12] reads its diffraction as showing strongly fluctuating in-plane components [C-001], so dynamics has some outside support.

#### I-7: Saturation is weakly shown (E-06)

Measurement I gives 15.55 and 15.6 µs^-1 at 0.021 and 0.031 K and is still changing between 0.1 and 0.031 K. Measurement III is level from 0.053 to 0.3 K, which supports a plateau but where Measurement I is rising.

#### I-8: Specific-heat peak "established" as vortex unbinding (E-04)

The arXiv version of [12] does not appear to say this [C-001], and [25] says only that the peak "may be related" to a BKT transition [C-002].

## 4. Minor and cosmetic points

- XRD along one direction does not establish crystal quality or surface condition (A-01).
- The 154 mK value should be tied to the component that orders (A-02).
- The powder-averaging explanation is asserted only (A-04).
- The NMR T^3 law was not found in the preprint of [13] (A-05).
- Two-window losses do not by themselves require two components (B-03); the free-fraction fits are not shown (B-04).
- The static ratio of 22 (9–23 with moment angle) is large, as is the measured λ1/λ2, but the measured values (about 61, 10 and 6 in the three runs) show no numerical agreement (D-05).
- "Quantum zero-point fluctuations are revealed" (p. 2) overstates what p. 7 itself says (E-08).
- No data between 0.9 and 1.75 K fix the 1.70 K onset (B-07).
- The muon-site calculation is under-described (D-01); the ratio 22.2 depends on the moment angle and stacking (D-02).
- The broadening explanation is untested (E-05).
- Attribution slips: "Xiang et al. [11]"; the Cm/T source; squares versus diamonds; year of [26] [C-010]; the source cited for the rate–field relation (methods, Topic 6).

## 6. References

[17] and [25] support their uses (abstract and preprint respectively); [25] also undercuts the reading of the 150 mK peak as the in-plane transition. [12] supports the 154 mK onset but not the statement about the Cm/T peak. [34] and [35] do not support a defect-induced gap. [24] is a weak source for the rate–field relation [C-008]. [11] (abstract only) and [13] (preprint only) could not be judged for the values cited. [16] was not read.

## 7. Methods

Sound: direct presentation of spectra, post-run XRD, and a dipole map that can be reproduced. Gaps: a loss table that does not match the spectra (Topic 6); run-to-run scaling (Topic 1); fixed fit parameters without reported tests or fs (Topic 2); no longitudinal field (Topic 3); static fields used to argue about rates (Topic 4); stopping ranges at odds with the surface explanation (Topic 5); no data statement (Topic 6).

## 8. What would settle the open questions

The first two would resolve the Critical findings about the enhancement.

1. One cooldown at Measurement I settings with dense points from 0.02 to 0.8 K, shown unscaled.
2. Fit tables with free fractions and fs through 0.15 K, and rates computed from a fluctuation spectrum rather than static fields.
3. Longitudinal-field spectra at 0.02 K and 0.15 K.
4. A momentum scan at fixed temperature to test the depth explanation.
5. Dipole fields for the measured incommensurate structure.
6. The raw asymmetries behind Table 1, with the windows used.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: enhancement of λ1 at 0.1–0.3 K | not established |
| E-02: synchronized with the Cm/T anomaly | contradicted |
| E-03: consistent with BKT critical slowing down | not established |
| E-06: rate saturates at a large value | established in part |
| E-07: persistent low-energy spin dynamics | established in part |
| D-03: site splitting accounts for 2:1 | not established |
| D-04: form factor vanishes, decoupling λ2 | contradicted |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | XRD shows high crystal quality | 1 | Partially Supported | Minor | High |
| A-02 | BKT TN of 154 mK | 1 | Partially Supported | Minor | Medium |
| A-03 | Powder study: no static magnetism | 1 | Supported | none | Medium |
| A-04 | Powder averaging explains discrepancy | 2 | Unsupported | Minor | Medium |
| A-05 | NMR shows T^3 law | 1 | Cannot Evaluate | Minor | Low |
| B-01 | No static KT features | 1 | Supported | none | Medium |
| B-02 | Early loss 0.11–0.15 (Table 1) | 1 | Contradicted | Major | High |
| B-03 | Table 1 needs multi-component fit | 1 | Partially Supported | Minor | High |
| B-04 | Fractions fixed from free fits | 1 | Cannot Evaluate | Minor | High |
| B-05 | Motional narrowing satisfied | 2 | Partially Supported | Major | High |
| B-06 | λ2 flat below 1 K | 1 | Supported | none | High |
| B-07 | Both rates rise below 1.70 K | 1 | Partially Supported | Minor | High |
| C-01 | Signal near surface in M II, III | 2 | Unsupported | Major | Medium |
| C-02 | Surface defects explain λ1 differences | 2 | Unsupported | Major | High |
| C-03 | Defects open pseudo-Goldstone gap | 2 | Unsupported | Major | High |
| C-04 | Scale factors 5.5 and 9.5 | 2 | Partially Supported | Major | High |
| C-05 | Scaling gives bulk rate | 2 | Unsupported | Major | High |
| D-01 | Muons occupy site I | 2 | Cannot Evaluate | Minor | Medium |
| D-02 | Static field ratio 22.2 | 1 | Partially Supported | Minor | High |
| D-03 | Splitting accounts for 2:1 | 2 | Unsupported | Critical | Medium |
| D-04 | Form factor vanishes at Q | 2 | Contradicted | Critical | High |
| D-05 | Ratio underlies λ1/λ2 | 2 | Partially Supported | Minor | High |
| D-06 | Blind to Sz order | 1 | Partially Supported | Major | Medium |
| E-01 | Enhancement at 0.1–0.3 K | 2 | Unsupported | Critical | High |
| E-02 | Synchronized with Cm/T | 2 | Contradicted | Critical | High |
| E-03 | BKT critical slowing down | 2 | Unsupported | Critical | High |
| E-04 | Cm/T peak is vortex unbinding | 2 | Unsupported | Major | Medium |
| E-05 | Reasons for broad window | 1 | Unsupported | Minor | High |
| E-06 | Saturates at large value | 2 | Partially Supported | Major | High |
| E-07 | Persistent spin dynamics | 2 | Partially Supported | Major | Medium |
| E-08 | Zero-point fluctuations revealed | 3 | Unsupported | Minor | High |
| E-09 | ZF alone cannot distinguish | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [12] Xiang et al. 2024 | full_text (preprint) | confirmed |
| C-002 | [25] Gao et al. 2022 | full_text (preprint) | confirmed |
| C-003 | [17] Lee et al. 2021 | abstract | confirmed |
| C-004 | [11] Sheng et al. 2022 | abstract | confirmed |
| C-005 | [13] Xu et al. 2025 | full_text (preprint) | confirmed |
| C-006 | [35] Huang et al. 2025 | full_text | confirmed |
| C-007 | [34] Shen et al. | full_text | confirmed |
| C-008 | [24] Foronda et al. 2015 | full_text (preprint) | corrected |
| C-009 | [16] Hillier et al. 2022 | metadata | unverified |
| C-010 | [26] Moriya 1956 | metadata | unverified |

## Appendix C: Limits of this review

- Published versions of [12], [13], [24], [25] were not opened; arXiv copies were read. [11] and [17] were read as abstracts only; repository copies were blocked by the network. [16] was not read; [26] was checked only as a record, for its year [C-010].
- The published version of the paper under review was not opened.
- No raw data are available; values come from reading Figs. 2 and 3 (about ±0.2 µs^-1 for scaled λ1). The Table 1 comparison uses Fig. 3 rates in Eq. (1) and a visual reading of Fig. 2.
- The dipole sums are this review's own: lattice constants a = 5.32 Å, c = 7.01 Å, Co at z = 1/2 taken as standard values, point dipoles, no muon-induced distortion or contact field; the stacking modulation is a stand-in, not the refined structure.
- Textbook statements on powder averaging and specific heat at BKT transitions were not checked against a source.
