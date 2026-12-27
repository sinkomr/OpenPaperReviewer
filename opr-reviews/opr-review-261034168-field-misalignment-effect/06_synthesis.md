# Review of "Field misalignment effect on the in-plane magnetoresistance in the high-temperature superconductor FeSe/SrTiO3"

| | |
|---|---|
| Paper | arXiv:2610.34168v1 (related DOI 10.1103/cnsg-z5kp, Phys. Rev. B) |
| Notices on the paper | none found (arXiv abstract page and Crossref record checked) |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the in-plane angular magnetoresistance R(φ) of FeTe-capped FeSe/SrTiO3 films at 14 T within the superconducting transition. It shows that the low-temperature lineshape (one or two minima per turn) changes when a sample is remounted, derives a general geometric expression for the out-of-plane field angle during rotation with both a sample tilt and a field tilt, and fits one sample with this model plus a twofold term, obtaining sub-degree tilts. The qualitative conclusion holds: the single- and double-dip shapes are produced by mounting-dependent misalignment (B-03, B-05, D-09), and the model is correct (C-01 to C-04). What does not yet hold is the quantitative and methodological part: the fit is described too thinly to reproduce or to judge (no free-parameter list, uncertainties, residuals, or account of how the polar R(θ) data, which are on a different resistance scale from the R(φ) data, were used), it is shown for one sample only, and the residual twofold term the framework isolates is labelled intrinsic without separating it from the current direction or the FeTe capping layer. The single most important reason the framework claim is only partly established is that the procedure is demonstrated once, without uncertainties or an independent check of the fitted angles.

**In plain language.** Ultrathin superconducting films are far more easily destroyed by a magnetic field pointing out of the film than along it. So when a field is spun around "in the plane" of the film, a tilt of a fraction of a degree changes the measured resistance a lot. The authors show this directly by taking a sample out and putting it back, which changes the pattern, and they give a correct formula for the effect. Their claim that the formula provides a ready procedure to tell real symmetry breaking from this artefact is only partly demonstrated, because the fitting is not fully described and was tested on one sample.

## 2. What the paper establishes

- **Remounting changes the lineshape (B-03, B-04).** Sample 3 at 25 K turns from one broad minimum to two minima after remounting with a ~33° in-plane rotation, while its zero-field transition is unchanged (Fig. 2(d),(e), Fig. S3). Sample 4 shows a comparable change after remounting (Fig. S4(b),(c)), which replicates the observation on a second film.
- **The low-temperature shapes come from misalignment (B-05, D-09).** Beyond the paper's own argument, its data show a large component with a 360° period in the single-dip curves, which a tilted field produces and an intrinsic in-plane response does not; and the low-temperature shape of sample 4 changes on remounting while its 30 K twofold curve keeps its phase. This agrees with the earlier remounting study of the same material, reference [13] [C-001].
- **The geometric model is correct and general (C-01 to C-04, C-06, D-02, D-05).** Eq. (1) was rederived and checked numerically; θsample < θfield gives one dip and θsample > θfield gives two equal dips for any R increasing with |θ|; unequal dips need an additional in-plane term. The derivation in the Supplemental Material is complete and clear.
- **Sub-degree tilts are the right size (D-07, strongest reading).** The fitted tilts reproduce the θ(φ) range of Fig. 4(c) (0° to 0.86°), and the polar scan slope of Fig. S4(a) (about 10 Ω per degree at 17 K) makes such tilts sufficient to produce the observed 13 Ω modulation.
- **Background and citations.** The characterizations of [12], [13], [14], [15], [23] and [24] were checked against their full texts and are accurate (A-04, A-05, E-01 to E-03, E-05, E-06).
- **Methods done well.** The growth recipe is complete; the derivation is fully given; raw R(φ) curves are shown at many temperatures for four samples; the remount control is a direct test of geometry whose outcome differs between the two explanations.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**The fit to sample 4 cannot be assessed or reproduced (D-04).** Fig. 4(a) shows close visual agreement, but the paper does not state which parameters were free, whether the tilt angles and φ0 were shared across temperatures, the values of the twofold amplitude and phase, the objective function, residuals or uncertainties. The measured R(θ) used as input is also not on the same scale as the R(φ) data it is combined with: at the same nominal temperature, the polar-scan minima in Fig. S4(a) (about 27, 70, 98 and 183.5 Ω at 17, 19, 20 and 25 K) lie well above the R(φ) curves of Fig. S4(b) (about 10–23, 35–50, 55–70 and 161.4–161.8 Ω), although R(φ) passes through θ = 0 in this mounting. The polar scan must therefore come from a different mounting or cooldown and must have been rescaled; how is not described (Topic 5). With six or more parameters and a temperature-dependent R(θ) input, a smooth curve with one- and twofold harmonics is expected to fit well, so the agreement on its own is weak evidence. Resolution: a table of parameters with uncertainties per temperature, residuals, the exact R(θ) used, and the code.

**Quantitative reproduction is shown for one sample and one lineshape (E-08).** The paper states that the model "quantitatively reproduces the observed single-dip and double-dip R(φ) line shapes and identifies the corresponding misalignment conditions" (p. 10), but only sample 4's double-dip curves are fitted. The single-dip curves (samples 2 and 3 before remounting, sample 4 after) and, above all, the remounting pair of sample 3 on which the headline rests are not fitted (AH-4). Resolution: fit both mountings of sample 3 (and of sample 4) with a shared intrinsic term and report the angles with uncertainties.

**The framework claim is partly established (E-11).** As a means of identifying intrinsic rotational symmetry breaking, the procedure has three gaps: (i) the residual twofold term it isolates is called intrinsic, but in this four-probe geometry the current runs along the crystal axis from which φ is measured, so field-to-current and field-to-axis dependences coincide, and the conducting FeTe capping layer is not ruled out as its source (D-03; parent FeTe is antiferromagnetic [C-006], abstract only); the term persists above Tc^onset with the same phase after remounting; (ii) the fitted angles are not checked against an independent measurement or a deliberately set tilt (AH-1; compare the canting control of [15] [C-003] and the two-axis mapping of [14] [C-002]); (iii) the procedure is not specified fully enough for others to apply (Topic 4, Topic 8). Resolution: a validation on one film with a deliberate, measured tilt recovered by the fit, and R(φ) with two orthogonal current directions or a Corbino disk on the same film.

## 4. Minor and cosmetic points

- A-03: Tc^zero of sample 1 is labelled 21.1 K, but the plotted curve in Fig. 1(b) and Fig. S2 reaches zero near 24–26 K, and the arrow points at about 24 K. The Fig. 1(b) inset reads "1UC FeSe" while Fig. S2 lists sample 1 as 3 UC.
- A-02: the STM image is of a film on Nb-doped STO, not on the insulating STO used for transport.
- C-05: the quadratic R(θ) assumed for Fig. 3 differs from the cusp-like R(θ) measured in Fig. S4(a); the qualitative argument is unaffected.
- D-07: θfield = 0.34° and θsample = 0.52° carry no uncertainties and are not checked independently; their size is plausible.
- D-08: "vanishingly small" twofold amplitude at T ≤ 20 K is given no value; at those temperatures a term of the 25 K size would be under 1% of the modulation, so "not resolved" and "absent" are not distinguished.
- D-03: the "intrinsic" label of Eq. (2) is not tested (see 3.2).
- E-04: earlier work is described as "mainly … qualitative or … a simple projection model", but [14], which the paper cites only for its two-axis procedure, already gives an analytic θ(φ) for a canted sample and subtracts a fitted 0.78° canting [C-002]; [13] fitted a misalignment angle with the Tinkham formula [C-001]. The novelty of Eq. (1) is the added field tilt.
- E-03: [13] had already used a remount with in-plane rotation as its control in the same material; the paper's description of [13] does not say so.
- E-07: the "approximately 30 times as long" figure has no stated basis.
- E-09: applicability to other device geometries is asserted; the Corbino data are not modelled.
- Fig. S4(c) (sample 4 after remounting) is about 30% more resistive than Fig. S4(b) at 30 K; the reason (sample change, temperature calibration, contacts) is not stated (Topic 5).
- Excitation, contact layout, angular step, rotator calibration and mounting method are not stated (Topic 1).

## 6. References

Four references were read in full in Phase 4 and two more in Phase 3. [13] supports its use: it attributed the in-plane anisotropy of FeSe/STO to mounting misalignment after a 45° remount (C-001). [14] supports its use for the two-axis procedure, and its Methods contain a geometric θ(φ) expression that bears on the paper's novelty statement (C-002). [15] supports its use for excluding misalignment by an angle estimate, and also reports a deliberate canting test (C-003). [24] supports in part: it shows the Hc2 anisotropy qualitatively, without a ratio (C-004). [12] supports its use (C-005). [23] supports the localization of superconductivity in the first unit cell (C-007). All 30 reference records with identifiers match; no notices were found. The FeTe antiferromagnetism source (C-006) was read as an abstract only and is used only to raise an alternative.

## 7. Methods

- Angular transport (Topic 1): standard, but excitation, contacts, angular step and calibration are unstated; which axis carried the current is not given.
- Samples (Topic 2): full growth recipe; thickness calibration and one Tc label inconsistent.
- Controls (Topic 3): the remount is the right control and was done; there is no independent measurement of the misalignment.
- Model and fitting (Topic 4): derivation sound; fit undocumented.
- Consistency between data sets (Topic 5): the polar and azimuthal scans of sample 4, and its two mountings, are on different resistance scales without explanation.
- Extrinsic twofold sources (Topic 6): current direction and capping layer not separated.
- Replication (Topic 7): four films, one deliberate remount; no uncertainties anywhere.
- Availability (Topic 8): data on request; no code.

## 8. What would settle the open questions

No finding is Critical. In order of decisiveness:

1. A full account of the Fig. 4 fit: free and shared parameters, values and uncertainties per temperature, residuals, and the exact R(θ) input with its temperature and scaling (D-04, D-07, D-08).
2. Fits of both mountings of sample 3 (and sample 4), with the intrinsic term shared and the angles reported (E-08).
3. A validation in which the tilt is set deliberately and measured independently (polar scans at two azimuths in the same mounting, or a known shim), recovered by the fit (E-11, D-07).
4. R(φ) with current along a and along b (or a Corbino disk) on the same film, and a FeTe-only control film, to test whether the twofold term is intrinsic (D-03).
5. Corrected Tc^zero for sample 1 and the scan parameters behind the "30 times" figure (A-03, E-07).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: remounting turns a single dip into a double dip | established |
| B-05: single and double dips originate from mounting-related misalignment | established |
| C-01: Eq. (1) for θ(φ) | established |
| C-03: θsample < θfield gives a single dip | established |
| C-04: θsample > θfield gives a symmetric double dip | established |
| D-02: asymmetric dips cannot come from misalignment alone | established |
| D-04: excellent agreement of the model with sample 4 | established in part |
| D-09: features near Tc^zero primarily from misalignment | established |
| E-08: model quantitatively reproduces single- and double-dip lineshapes and identifies misalignment conditions | established in part |
| E-11: practical framework for disentangling misalignment and investigating rotational symmetry breaking | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | MBE growth of 1–3 UC FeSe on insulating STO | 1 | Supported | none | Medium |
| A-02 | STM shows atomically flat terraces | 1 | Supported | none | High |
| A-03 | Tc^onset ≈ 40.6 K, Tc^zero ≈ 21.1 K (sample 1) | 1 | Partially Supported | Minor | Medium |
| A-04 | Superconductivity localized in first UC [23,31] | 1 | Supported | none | High |
| A-05 | Strong critical-field anisotropy [24] | 1 | Supported | none | High |
| B-01 | Twofold R(φ) around or above Tc^onset | 1 | Supported | none | High |
| B-02 | Double dip in sample 1, single dip in sample 2 | 1 | Supported | none | High |
| B-03 | Remount turns single dip into double dip | 2 | Supported | none | High |
| B-04 | Rs(T) of sample 3 unchanged by remount | 1 | Supported | none | High |
| B-05 | Dips originate from mounting misalignment | 2 | Supported | none | Medium |
| C-01 | Eq. (1) for θ(φ) | 1 | Supported | none | High |
| C-02 | θsample = 0 gives constant R | 1 | Supported | none | High |
| C-03 | θsample < θfield gives single dip | 1 | Supported | none | High |
| C-04 | θsample > θfield gives symmetric double dip | 1 | Supported | none | High |
| C-05 | Quadratic R(θ) assumed | 1 | Partially Supported | Minor | High |
| C-06 | 90° phase shift from φ0 | 1 | Supported | none | High |
| D-01 | Asymmetric double dip below Tc^onset | 1 | Supported | none | High |
| D-02 | Asymmetry not from misalignment alone | 1 | Supported | none | High |
| D-03 | Added twofold term is intrinsic | 2 | Unsupported | Minor | Medium |
| D-04 | Excellent agreement with sample 4 | 2 | Partially Supported | Major | Medium |
| D-05 | Simulation reproduces asymmetric dip | 1 | Supported | none | High |
| D-06 | Double dips at T ≤ 20 K | 1 | Supported | none | High |
| D-07 | θfield = 0.34°, θsample = 0.52° | 2 | Partially Supported | Minor | Medium |
| D-08 | Twofold amplitude vanishingly small at T ≤ 20 K | 2 | Unsupported | Minor | Medium |
| D-09 | Features near Tc^zero primarily from misalignment | 2 | Supported | none | Medium |
| E-01 | R(φ) as a probe of rotational symmetry breaking | 1 | Supported | none | High |
| E-02 | Slight misalignment alters in-plane MR | 1 | Supported | none | High |
| E-03 | Previous study [13] ascribed anisotropy to misalignment | 1 | Supported | none | High |
| E-04 | Earlier treatments mainly qualitative or projection | 2 | Partially Supported | Minor | High |
| E-05 | Misalignment ruled out by large required angle [11,12,15] | 1 | Supported | none | High |
| E-06 | Two-axis alignment by polar scans [14] | 1 | Supported | none | High |
| E-07 | Two-axis procedure ~30 times as long | 1 | Unsupported | Minor | Medium |
| E-08 | Model quantitatively reproduces both lineshapes | 2 | Partially Supported | Major | High |
| E-09 | Model applicable to other device geometries | 2 | Partially Supported | Minor | High |
| E-10 | Corbino measurements also affected | 1 | Supported | none | Medium |
| E-11 | Practical framework for disentangling misalignment | 2 | Partially Supported | Major | Medium |

Counts: 25 Supported, 8 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Li et al., Phys. Rev. Mater. 5, 034802 (2021) [paper ref. 13] | full_text | confirmed |
| C-002 | Wan et al., Nature 619, 46 (2023) [paper ref. 14] | full_text | confirmed |
| C-003 | Hamill et al., Nat. Phys. 17, 949 (2021) [paper ref. 15] | full_text | confirmed |
| C-004 | Zhang et al., Chin. Phys. Lett. 31, 017401 (2014) [paper ref. 24] | full_text | confirmed |
| C-005 | Zhang et al., Nat. Commun. 14, 3046 (2023) [paper ref. 12] | full_text | confirmed |
| C-006 | Bao et al., Phys. Rev. Lett. 102, 247001 (2009) | abstract | confirmed |
| C-007 | Wang et al., Chin. Phys. Lett. 29, 037402 (2012) [paper ref. 23] | full_text | confirmed |

## Appendix C: Limits of this review

- References [11], [16], [17], [31] and the background references were not opened; only their records were checked. No verdict rests on them.
- C-006 was read as an abstract only; it supports only the existence of antiferromagnetic order in bulk FeTe, raised as an alternative, not as evidence against any claim.
- The underlying data are not public, so values were read from the figures (rendered at 100–300 dpi); read-off values carry an uncertainty of a few per cent of the axis range.
- The Supplemental Material was supplied with the arXiv PDF; nothing was missing.
- The review was run in a single agent without sub-agents (no sub-agent tool was available), so Phase 7 was not done in a fresh context.
