# Review of "Disentangling geometric contributions to critical current oscillations in ring-shaped Josephson junction arrays"

| | |
|---|---|
| Paper | arXiv:2612.10985, v1 (7 Dec 2026), main text and bound-in supplementary material |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the field-dependent critical current of square Nb-island Josephson junction arrays with a central hole, on topological-insulator (BST) and Au films, and sorts the features into three regimes: plaquette frustration at tens of mT, hole-vortex oscillations below a few gauss, and an aperiodic intermediate regime. The qualitative picture holds: integer-frustration peaks sit at the predicted Φ0/a² fields, the low-field oscillations come from flux entering the hole and shrink in period as the hole grows, and the measured period is about three times shorter than the bare hole area implies. The quantitative explanation does not hold as presented. The analytic effective hole size (Eq. 1), added to a flux-focusing area whose inputs are not given, reproduces the period of one device, but the paper's own RCSJ simulations of the same model give an effective area 1.5–2 times smaller than Eq. 1. In addition, the device-series comparison in Fig. 3(c) does not match the per-device values in Fig. S7. That conflict between the paper's analytic model and its own numerical model is the single most important reason.

**In plain language.** The authors built grids of tiny superconducting islands with a large empty square in the middle and measured how much current they can carry as a magnetic field is turned up. At very small fields the current wiggles each time one more flux quantum fits into the empty square, and the wiggles get closer together as the square gets bigger, as expected. The authors propose a formula for the exact spacing, but their own computer simulations of the same physics give a different spacing, and a summary graph of all devices does not agree with the numbers shown for each device. No sign of the exotic "fractional charge" effect the devices were built to look for was found.

## 2. What the paper establishes

- **Simulations (A-01 to A-08, all Supported).** For small arrays with βL = 0, vortices in the hole add oscillations, the expected 4/5 and 2/3 drops at f = 0 appear, and configurations with plaquette vortices overtake hole-only configurations beyond f ≈ 0.2, cutting the number of clean hole oscillations (A-04, A-05). For larger arrays with hole-only vortices the period approaches the bare-hole value Δf ≈ 1/M² (A-06, Fig. S1), and finite βL up to 1 does not change the period (A-08).
- **High-field regime (C-02, C-03 Supported; C-01 Partially Supported).** The f = 1 and f = 2 features of the Au N = 40, M = 20 device fall at 51.7 and 103 mT, within a few percent of Φ0/a²; this also calibrates the field scale for the rest of the paper. Fractional-f peaks are at most faint in the figure.
- **Geometric attribution, qualitative part (D-12 Partially Supported).** The high-field features belong to the plaquette area and the low-field oscillations to flux in the hole; the decomposition of the hole's effective area is not established (Section 3.2).
- **Low-field origin (D-01, D-02 Supported).** The low-field oscillations are hole-vortex oscillations: the period falls from ≈0.44 G at M = 20 to ≈0.13 G at M = 46, one Au device shows ≈49 regular periods (D-10), and the period for M = 20 (0.44 G) is ≈2.9× shorter than the 1.29 G of the bare hole.
- **Flux focusing (D-09 Supported).** The COMSOL map shows that the current leads raise the field in and around the hole.
- **Intermediate regime (E-01, E-03, E-05, E-06 Supported).** Ic is maximal near zero field in all devices; some devices show flat plateaus and others peaks; one strongly disordered TI device shows a plateau despite βL ≪ 1; partially dissipative states with a higher next switching current appear in Au devices.
- **Context (F-04, F-05 Supported).** The cited theory [17] (full text read) predicts a 4× period, and plaquette vortex entry limits how many periods are available to see it.
- **Practice.** The paper shows SEM images of every device and names the disordered ones, provides per-device Ic(B) traces and dV/dI maps, includes Au reference devices of the same geometry as the TI devices, and names the public simulation code.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**(a) The effective-area formula is contradicted by the paper's own simulations (D-04; affects D-03, D-05, D-06, D-12, E-08, F-02).** Eq. 1 treats the array as independent concentric rings and gives, for N = 40, M = 20 and R = 10, Neff ≈ 29.4 and an effective area ≈2.2 × (Ma)². The RCSJ simulations of the same geometry in the supplement, with hole-only vortices and βL = 0 (the conditions of the derivation), give a period of Δf ≈ 0.0019 (labels in Fig. S10: nhole = 5 at f = 0.0098, nhole = 8 at f = 0.0144), i.e. ≈1.3 × (Ma)². For N = 66, M = 46 the simulated period (Fig. S11b) is ≈1/M², against 1.5 M² from Eq. 1, and App. B states that the simulated period scales with the inverse hole area (Fig. S1). The paper does not compare Eq. 1 with these simulations. The measured period then cannot be taken as evidence for Eq. 1: the "good correspondence" (0.42 vs 0.44 G, D-06) combines Eq. 1 with a flux-focusing area from lead dimensions L, W and angle α that are not stated, so the prediction cannot be recomputed. Using the simulated Aeff would require a flux-focusing area nearly twice as large to match. *Resolve by:* tabulating simulated, Eq. 1 and measured periods per geometry, and stating L, W, α and Aff per device.

**(b) The device-series comparison does not match the supplementary data (D-07, D-08; affects D-12).** Fig. 3(c), the main evidence that the model works across devices, plots measured periods at M = 18 (≈0.60 and 0.30 G), 24 (≈0.30 G) and 50 (≈0.12 G); Fig. S7, which App. G says supplies these points, gives 0.46 G for M = 18, 0.42 G for M = 24, no oscillations for M = 50, and a value (0.36 G) for an M = 16 device absent from Fig. 3(c). The main text names the M = 18 disordered device as the 0.3 G outlier, but Fig. S7(b) gives it 0.46 G. On the Fig. S7 values, the M = 16 and M = 24 devices disagree with the prediction and the M = 18 device agrees. Only M = 20, 30, 34 and 46 agree in both figures. No period carries an uncertainty, and the extraction method is not stated. *Resolve by:* a device table with ΔB, uncertainty and extraction method, and a corrected Fig. 3(c).

**(c) The screening parameter invoked for the Au devices is not supported by the paper's numbers (B-03; affects E-04, E-09).** The paper calls βL "significant" for the Au devices and says βL > 1 is consistent with App. I, which gives only L ≈ 1.9 pH. βL = 1 would need a junction Ic of ≈173 µA; the Au arrays carry ≈580 µA in total over at least 20 parallel rows, so βL ≲ 0.17 for the N = 40, M = 20 device and less for the others. The plateau explanation and the conclusion that intermediate-field features are "most prominent when ... the inductance parameter is large" therefore lack support; the link to disorder rests on one device. Heating at mA-scale bias, film and temperature differences between Au and TI devices are not separated. *Resolve by:* junction Ic and the relevant inductance (plaquette, hole loop, kinetic) per device, giving numerical βL.

**(d) The null topological result is narrower than stated (F-01).** In the low-field Ic oscillations, TI and Au devices of the same geometry have the same period (0.44 G at M = 20; 0.19 G at M = 34), which is a fair null for a 4× period there. The abstract's "do not show signs of any topological signals" is broader: no expected signal size or detection limit is given, TI traces show few low-contrast periods, the flux-flow differential resistance where [17] places the prediction is not analysed, and the topological character of the BST surface under Nb is not characterised in this paper.

**(e) The framework claim is qualitative only (F-02).** The three-regime classification stands; the quantitative period rule does not, for the reasons in (a) and (b).

## 4. Minor and cosmetic points

- Neff = 29.63 (Sec. V) cannot be reproduced from Eq. 1 with ring sides 22–40, which give 29.36 (D-05).
- Fractional-f peaks in Fig. 3(a) are barely visible; an Ic(B) line cut would show them (C-01).
- The plateau's attribution to plaquette vortex entry and the intermediate-field period are not quantified (E-02, E-07, E-08).
- "Representative" device: one device (Fig. S7g) shows no oscillations, and the number of devices made and measured is not given (D-11).
- The a/M² guide in Fig. 3(c) is described as incorporating the effective area and flux focusing in the text, and as not taking them into account in the caption.
- App. I refers to a main-text value of "about 2 pH" that the main text does not contain.
- The Fig. 3(b) simulation is rescaled in field by an unstated factor.
- Digitiser named NI PCI-5992 (Sec. IV) and PXI 5922 (App. C).
- Fig. 4 caption/text: "numerically computed differential resistance maps" are numerically differentiated measurements, not simulations.
- App. D Eq. S29 has N1 where N2 is meant in the second denominator.
- References: [16] is given as "arXiv:2025.06334v2", which is not valid (the record is arXiv:2505.06334); [4] gives Physics Reports volume 335 instead of 355; [S6] gives the issue number (18) instead of the page (12690); [24] carries a published correction (not relevant to any claim here).
- Field offsets of up to ≈2 G (e.g. −1.67 G in Fig. S11a) and sweep directions are not discussed.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- [17] Nogueira et al. 2018 (full text read): supports in part the 4Φ0 statement; it predicts an 8π period in the differential resistance in the flux-flow regime.
- [18] Brevoord et al. 2021 (abstract read): supports the earlier observation of hole-related interference in Au and TI arrays and a null topological result.
- [20] pyJJAsim (package description read): supports the simulation capabilities used.
- [27] Kasaei et al. 2019 (abstract only): could not access the content cited (a screening-induced plateau); the abstract does not mention it.
- [S6] Shea, Itzler, Tinkham 1995 (abstract only): could not access the inductance formula used for L = 1.9 pH.
- Not read beyond their records: [15], [16], [19], [22], [23] (abstracts of [16], [22], [23] read), [25] (thesis, no identifier).

## 7. Methods

- **Ic and period extraction (Topic 1):** Ic criterion, period-extraction method and uncertainties not stated; large effects are robust, per-device values are not.
- **Field calibration (Topic 2):** sound for scale, via the f = 1, 2 features; offsets and sweep directions not discussed.
- **Simulations (Topic 3):** sound as a qualitative tool; their periods for the measured geometries contradict Eq. 1, and the rescaling in Fig. 3(b) is not stated.
- **Consistency of area estimates (Topic 4):** analytic, numerical and geometric routes are not reconciled.
- **Device series (Topic 5):** Fig. 3(c) and Fig. S7 disagree; totals not given; disordered devices identified openly.
- **Fabrication (Topic 6):** SEM for every device; junction parameters not given.
- **Temperature and heating (Topic 7):** sample temperature and self-heating not addressed; relevant to Au switching features.
- **Availability (Topic 8):** simulation code public; data and analysis not available.

## 8. What would settle the open questions

1. A table, for every measured geometry, of the RCSJ-simulated period, the Eq. 1 period and the measured period (decides D-04 and D-03).
2. A per-device table of film, N, M, Ic, ΔB with uncertainty and extraction method, and predicted ΔB with stated L, W, α and Aff, with Fig. 3(c) regenerated from it (decides D-06, D-07, D-08).
3. Junction Ic and the relevant inductance per device, giving βL (decides B-03, E-04, E-09).
4. Fourier analysis of long TI Ic(B) and dV/dI(B) traces with an expected 4Φ0 amplitude and detection limit (decides F-01).
5. An Ic(B) line cut over the high-field range with fractional peaks marked (C-01).

No finding is Critical. Items 1 and 2 together are the smallest set that would resolve the Major findings on the period model.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: crossover from hole-only to plaquette vortices (simulation) | established |
| C-03: plaquette physics unchanged; B0 agrees | established |
| D-01: low-field periodicity from vortices entering the hole | established |
| D-02: ΔB = 0.44 G, not the 1.29 G of the bare hole | established |
| D-12: oscillations attributed to the device's geometric areas | established in part |
| E-09: plaquette vortices cause multiple switching; prominent for large βL or disorder | established in part |
| F-01: no signs of any topological signals | established in part |
| F-02: a framework for analysing complex-shaped JJAs | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | nhole = 1 peak at f ≈ 0.13 | 1 | Supported | none | High |
| A-02 | nhole = i and M² − i mirror about f = 0.5 | 1 | Supported | none | High |
| A-03 | Ic(0) drops to 4/5 and 2/3 | 1 | Supported | none | High |
| A-04 | crossover hole-only → plaquette vortices | 2 | Supported | none | High |
| A-05 | 8 expected oscillations reduced to 4 | 2 | Supported | none | Medium |
| A-06 | simulated period ∝ M⁻² for M ⪆ 10 | 2 | Supported | none | High |
| A-07 | current distribution below/above kink | 1 | Supported | none | Medium |
| A-08 | βL shifts kink, not period | 2 | Supported | none | Medium |
| B-01 | setup and temperatures | 1 | Supported | none | High |
| B-02 | plaquette inductance 1.9 pH | 1 | Supported | none | Medium |
| B-03 | βL > 1 for Au devices | 2 | Unsupported | Major | Medium |
| B-04 | COMSOL excess < 1% mid-array | 1 | Supported | none | Medium |
| C-01 | Ic peaks at fractional f = p/q | 1 | Partially Supported | Minor | Medium |
| C-02 | B0 = 51.7 mT | 1 | Supported | none | High |
| C-03 | B0 agreement despite hole | 1 | Supported | none | Medium |
| D-01 | low-field period from hole vortices | 2 | Supported | none | Medium |
| D-02 | ΔB = 0.44 G vs 1.29 G for bare hole | 2 | Supported | none | High |
| D-03 | Atot = Aff + Aeff | 2 | Unsupported | Major | Medium |
| D-04 | concentric-ring effective area, Eq. 1 | 2 | Contradicted | Major | Medium |
| D-05 | Neff = 29.63 | 1 | Unsupported | Cosmetic | Medium |
| D-06 | theory 0.42 G vs measured 0.44 G | 2 | Unsupported | Major | Medium |
| D-07 | all devices match except outlier | 2 | Contradicted | Major | Medium |
| D-08 | outlier is disordered device (b) | 1 | Partially Supported | Minor | Medium |
| D-09 | flux focusing into the hole | 1 | Supported | none | Medium |
| D-10 | ≈50 oscillations in N = 66, M = 46 | 1 | Supported | none | Medium |
| D-11 | shown device is representative | 1 | Partially Supported | Minor | Medium |
| D-12 | oscillations attributed to geometric areas (abstract) | 2 | Partially Supported | Major | Medium |
| E-01 | maximum near zero field | 1 | Supported | none | Medium |
| E-02 | periodicity lost once plaquettes fill | 2 | Partially Supported | Minor | Medium |
| E-03 | peaks and plateaus | 1 | Supported | none | High |
| E-04 | plateau from large βL | 2 | Unsupported | Minor | Medium |
| E-05 | TI plateau with βL ≪ 1 | 1 | Supported | none | High |
| E-06 | next switching current above plateau | 1 | Supported | none | Medium |
| E-07 | intermediate oscillations, slightly larger period | 2 | Unsupported | Minor | Medium |
| E-08 | outer rings stop contributing | 2 | Unsupported | Minor | Medium |
| E-09 | multiple switching; large βL or disorder | 2 | Partially Supported | Major | Medium |
| F-01 | no signs of topological signals | 2 | Partially Supported | Major | Medium |
| F-02 | framework for complex-shaped JJAs | 2 | Partially Supported | Major | Medium |
| F-03 | crucial for fractional-charge detection | 2 | Partially Supported | Minor | Medium |
| F-04 | 4Φ0 period from fractional charges [17] | 2 | Supported | none | High |
| F-05 | plaquette vortices hamper long-period detection | 2 | Supported | none | Medium |

Counts (41 claims): 23 Supported, 9 Partially Supported, 7 Unsupported, 2 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Brevoord et al., Nanotechnology 32, 435001 (2021) [18] | abstract | confirmed |
| C-002 | Nogueira, Nussinov, van den Brink, PRL 121, 227001 (2018) [17] | full_text | confirmed |
| C-003 | Kasaei et al., IEEE TAS 29(5) (2019) [27] | abstract | confirmed |
| C-004 | Shea, Itzler, Tinkham, PRB 51, 12690 (1995) [S6] | abstract | confirmed |
| C-005 | pyJJAsim package description (PyPI) [20] | abstract | confirmed |
| C-006 | Teitel & Jayaprakash, PRL 51, 1999 (1983) [22] | abstract | confirmed |
| C-007 | Tinkham, Abraham, Lobb, PRB 28, 6578 (1983) [23] | abstract | confirmed |
| C-008 | de Wit et al., arXiv:2505.06334 [16] | abstract | confirmed |
| C-009 | Fazio & van der Zant, Physics Reports 355, 235 (2001) [4] | metadata | unverified |
| C-010 | Panghotra et al., Commun. Phys. 3, 53 (2020) [24], correction notice | metadata | unverified |

## Appendix C: Limits of this review

- Full texts of [18], [27] and [S6] could not be opened (publisher hosts returned 403 or were not reachable); only abstracts were read. The formula behind L = 1.9 pH is therefore unverified, and whether [27] attributes a plateau to screening is unknown.
- The pyJJAsim repositories on GitHub were not reachable; the package description on PyPI was read instead. No simulation was rerun.
- Values read from figures (Fig. 3c points, Fig. S1, Fig. S11b peak counting) carry reading uncertainty of a few percent; the Fig. S10 period comes from printed panel labels.
- No raw data were available. The lead dimensions needed to recompute Aff are not in the paper.
- C-009 and C-010 were checked only as bibliographic records; they support no claim verdict.
- The review ran in a single agent with no sub-agents (the tool offered none), so Phase 7 was not done in a fresh context.
