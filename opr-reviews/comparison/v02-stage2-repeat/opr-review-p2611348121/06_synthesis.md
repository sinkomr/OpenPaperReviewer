# Review of "Localization of an Individual Charge Fluctuator in a Si/SiGe Spin Qubit Device"

| | |
|---|---|
| Paper | arXiv:2611.34812, v1 (25 Nov 2026) |
| Notices on the paper | none found on the arXiv landing page (checked 2026-12-17); no published version found |
| Review | standard; 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0-dev (commit 90b5089) |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high (Phases 0 to 6); Phase 7 by a separate agent, Sonnet 5.5 (claude-sonnet-5-5), effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial (six sources confirmed; JCGM 100:2008 and three record notices unverified) |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Phase 7 (verification) was done by a separate agent that had the files but not the reasoning; its log is in `07_verification.md`.

## 1. Summary

The paper re-analyses data from an earlier study of one two-level fluctuator (TLF) in a Si/SiGe device [15]. It simulates the device electrostatics and searches a grid of point-charge TLF positions, orientations (x, y, z) and displacements (1 to 10 Å) for those whose simulated sensor shift and five detuning lever arms overlap the measured values. The surviving set is a region of 1 nm by 31 nm by 4 nm in the ALD oxide, for a vertical dipole of 3 to 4 eÅ. What holds: the inputs match [15], one observable alone cannot fix the position, the lever arms are what restrict orientation, dipole and depth, and within the model the survivors are in the oxide and vertical. What does not: the quoted dimensions are the extent of a consistency set on a 1 nm grid, not a positional uncertainty, and the model's systematic errors (gate stack, the temperature model that sets the lever-arm scale, the sensor tolerance, the monopole approximation) are not propagated; the synthetic tests use the same model on both sides and five cases; no independent check exists. The single most important reason is that a nanometre-scale, tier-3 localization is presented with no stated confidence level and no systematic error budget. No finding reaches Critical; the five headline claims are each established in a narrower, model-conditional form (Major).

**In plain language.** The authors use a computer model of a quantum-dot device to ask where a single tiny charged defect could sit, given how it responds to the voltages on several gates and how strongly it shifts a nearby sensor. They find a very small region inside the aluminium-oxide layer that fits all six numbers. The reasoning is clear and the arithmetic is right, but the tiny size of the region comes from the way the search was set up and from taking the model as exact. Until the method is tested against a defect whose position is known, or with the model's uncertainties included, the result is better read as "probably in the oxide, probably a vertical dipole" than as a position known to a nanometre.

## 2. What the paper establishes

- The experimental inputs are those of Ref. [15]: the five detuning lever arms and their 95% bounds match its Table I (B-04), the layer stack and gate layout match its device (B-01, in part).
- One observable (the sensor shift) cannot fix a position, orientation and dipole; the figures show a large allowed set (D-02).
- Adding the lever arms is what restricts the set, and the vertical orientation survives adding or removing T1, S and SS2 once P and T2 are included; the dipole discrimination comes from S and SS2 (D-03, D-06 in part; Fig. 8). This stepwise display is a clear and checkable presentation.
- Within the model and its 1 nm grid, the survivors lie in the oxide, not in the SiGe spacer (D-05 in part).
- The synthetic tests show, candidly, that localization is loose for horizontal dipoles and for larger errors, and good only for tight errors and vertical dipoles (E-02, E-03).
- Order-of-magnitude checks pass, as checks of scale only: a 3.5 eÅ vertical dipole at that depth gives a sensor shift of about 13 µeV unscreened, against 10.6 µeV measured (unscreened, so not a test of the simulation), and a plausible gate coupling for the lever arm (Topic 8 of the methods review).
- The background statements about prior work ([3], [14], [16]) match the cited papers (A-01 to A-03), and the point-charge model follows the cited precedent (B-03).

## 3. Main problems

### 3.1 Critical

No finding rises to Critical: for each headline claim, a narrower statement conditional on the paper's model stands.

### 3.2 Major

**M-1. The localization has no stated confidence and no systematic error budget (D-04, D-05, D-01; B-06; C-02).** The region (x = -157 to -156 nm, y = 230 to 261 nm, z = 6 to 10 nm) is the intersection of six pass/fail overlap tests on a 1 nm grid (p.3; Fig. 2(c)). "1 nm in x" is two grid points; dipoles were tried in whole 1 Å steps. Each test is at 95% but the intersection has no stated level (about a 26% chance that the true configuration fails at least one, if the tests were independent and the model exact: an order of magnitude, as they are correlated). Appendix B varies ε_r and electron number along one linecut and applies the result over the volume; geometry, other materials, the lever-arm scale (M-2) and the monopole approximation are not varied, interpolation error is not quantified (B-06), and the sensor-shift tolerance used for the real data is not stated (C-02). The region lies about 3 nm inside the P gate edge (read from Fig. 2(d), ±5 nm), so the 1 nm x-width depends on how well the model's gate edge matches the real one. The claim that it lies in "the bulk of the ALD" oxide (D-05) rests on the same model, with the real gate stack (four overlapping layers per [15]) not described (B-01). A benchmark of electrostatic triangulation [14] gives a probability density with stated confidence regions and checks the prediction against independent data. What would resolve it: the localization repeated over geometry, material, Teff and tolerance variations and reported as a probability region; and a test on a defect of known position.

**M-2. The lever-arm scale depends on a TLF-temperature model the paper does not mention (C-01).** Every λ is proportional to the TLF's effective temperature. In [15] it comes from a model with TLF temperature set only by mixing-chamber temperature and sensor conductance, with heating parameters fitted separately for three datasets (differing by a factor of 20), and [15] notes that other heating sources "may contribute". The paper's 95% bounds are conditional on this, and a rescaling moves the dipole and position because the sensor constraint does not rescale with it. Resolve by repeating the search with the lever arms scaled by ±20% or a separate TLF temperature measurement.

**M-3. The dipole value 3 to 4 eÅ is a grid statement sitting at the top of the measured range (D-07, B-07).** Only integer 1 Å steps were tried (so the allowed range is probably about 2.5 to 4.5), the discrimination comes from the S and SS2 lever arms (wide and near-zero bounds), and [15]'s own rate fit used S = 1.2 and T1 = −0.8 µeV/mV, outside the Table I bounds used here. The cited alumina measurements [18] reach 16 D (3.3 eÅ) at the most; 3 to 4 eÅ (14 to 19 D) is at or beyond that and the paper does not say so. Resolve by finer dipole steps, both lever-arm sets, and a comparison with microscopic candidates.

**M-4. The synthetic validation does not test what the localization needs (E-01).** Five synthetic fluctuators; the same model on both sides; assumed random errors that do not match the experimental ones; no count of attempts, no coverage, no mismatched-model test; the true position of the Fig. 3 case is not given. Resolve by many synthetic TLFs at experimental error levels with data generated from a perturbed model.

**M-5. The charge-trap exclusion is not shown (F-01).** Fig. 5 gives 2.4 mV for a trap 0.1 nm below a gate and 2.6 to 3.1 mV at 1 nm, nearly uniform over the area. By the paper's own TLF numbers (0.35 e·nm giving 200 µV) a trap of about 0.2 e·nm should give about 0.1 mV, and [16] reports shifts of order 10 µeV for a defect within 0.2 nm of the metal. The shift needs to be checked against the analytic charge-near-a-plane limit. [15] argues independently, from temperature dependence, that the TLF is not a simple trap, so the conclusion may stand.

**M-6. "A route" to identifying materials and interfaces (G-01).** The method has been applied once and is unvalidated. The exact interface planes are skipped in the search (p.2), though points 1 nm either side are searched; the paper does not show how an interface host would be told from a nearby bulk position at that resolution.

## 4. Minor and cosmetic points

- B-01: the multi-layer gate stack of the real device (four overlapping layers [15]) is not described in the model.
- B-02: occupations (1 electron under P3, 0 under P4) may be reversed relative to [15] ("0 (1) electron in dot 3 (4)"), and the 18-electron count has no source.
- B-05: αP = 0.053 eV/V has no source or uncertainty; I could not find the number in [15].
- B-06: interpolation accuracy asserted without a test.
- D-06: only axis-aligned orientations were tested; signs and state labels are not described.
- E-04: "generally more effective" for vertical dipoles rests on five cases; the lever arm figure cited (Fig. 6(b)) does not compare orientations.
- E-05: "much more likely" is a detectability ratio of about 1.3 on the Fig. 4(d) counts; "most ... 1 eÅ" is about 40% in that figure; the 20 µV threshold has no source.
- G-02: "establish a framework" outruns one application.
- Fig. 7 caption and Appendix D refer to "Fig. 6(a)" and "Fig. 6(b)", where Fig. 3(a) and a lever-arm comparison appear to be meant; the Fig. 6 caption does not name the dipole and orientation of its linecut.
- References [19] to [36] are never cited in the text.
- No data or code availability statement.

## 5. Concerns raised at intake

Not applicable (standard review; the request listed no concerns).

## 6. References

Six references were deep-dived, each opened in full text in this run. [15] (C-001): values, device and TLF identity as cited; supports in part, because the extraction is simplified and its temperature-model dependence is not carried. [18] (C-002): supports in part; the measured range reaches 3.3 eÅ and the paper's searched range reaches 10 eÅ, and the inferred 3 to 4 eÅ is at or above the top. [3] (C-003) supports; [14] (C-004) supports; [17] (C-006) supports; [16] (C-005) supports for the point-charge model and bears on the trap exclusion. [8] and [2] were not read (background, low priority); [9], [31] and [33] carry correction notices on their records and no claim rests on them.

## 7. Methods

The review of the methods found sound practice in: transparent use of published inputs that match their source; a clear stepwise display of how each dataset narrows the set (Fig. 8); honest synthetic cases that show large volumes for horizontal dipoles; and consistent order-of-magnitude results. Gaps: the gate stack and material parameters (Topic 1); the lever-arm scale, sensor tolerance and αP (Topic 2); a 1 nm grid, whole 1 Å dipole steps, three orientations and no interface test (Topic 3); no stated joint level for six overlapping intervals (Topic 4); one-linecut error budget (Topic 5); same-model synthetic validation only (Topic 6); the trap shifts (Topic 7); no data or code statement (Topic 9).

## 8. What would settle the open questions

In order of how decisive each is; the first three together are the smallest set that would resolve the Major findings on the headline claims.

1. The localization repeated with the model varied (real multi-layer gate stack, oxide thickness and permittivity, Teff scale of the lever arms ±20%, sensor tolerance ±30%, both sets of S and T1 values) and reported as a probability region with a stated level.
2. A validation on many synthetic TLFs at experimental error levels with data from a perturbed model, reporting coverage; ideally a check against a defect of known position or a second TLF.
3. A finer search: dipole steps below 1 Å, tilted orientations with the sign convention stated, a finer grid with the interpolation error quoted, and a synthetic TLF placed on an interface to show how it is recovered.
4. The Appendix A trap shifts compared with the analytic charge-plus-image limit across depths from 0.05 to 5 nm.
5. A statement of the origin of αP, the 18-electron estimate, the 20 µV threshold, the dot-to-gate numbering, and the source of the simulation code and data.
6. A comparison of the inferred dipole with measured alumina dipoles [18] and with microscopic defect models.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: a spatial triangulation method combining lever arms and sensor shift is demonstrated | established in part |
| D-04: the TLF is localized to 1 nm by 31 nm by 4 nm | established in part |
| D-05: the TLF is in the bulk of the ALD oxide, identifying the host material | established in part |
| D-07: the dipole is 3 to 4 eÅ, vertically oriented | established in part |
| G-01: the approach provides a route to identifying materials and interfaces | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Location estimates depend on assumptions [3] | 1 | Supported | none | High |
| A-02 | Electrostatic triangulation of donors [14] | 1 | Supported | none | High |
| A-03 | Earlier attempts used correlations or chemical-potential shifts [3, 16] | 1 | Supported | none | Medium |
| B-01 | "The exact device" is simulated | 2 | Partially Supported | Minor | Medium |
| B-02 | Occupations tuned "for consistency with experiment" | 1 | Partially Supported | Minor | Medium |
| B-03 | Point-charge monopole model | 1 | Supported | none | Medium |
| B-04 | The five detuning lever arms | 1 | Supported | none | High |
| B-05 | αP = 0.053 eV/V | 1 | Cannot Evaluate | Minor | Medium |
| B-06 | Spline interpolation keeps the accuracy needed | 2 | Unsupported | Minor | Medium |
| B-07 | The searched dipole range is "consistent with" measurements [18] | 1 | Partially Supported | Minor | High |
| C-01 | Lever-arm extraction | 2 | Partially Supported | Major | Medium |
| C-02 | Matching the simulated and measured sensor shift | 2 | Partially Supported | Major | Medium |
| C-03 | Interval-overlap consistency criterion | 1 | Supported | none | Medium |
| D-01 | A triangulation method combining lever arms and sensor shift is demonstrated | 2 | Partially Supported | Major | Medium |
| D-02 | The sensor shift alone leaves the problem underconstrained | 1 | Supported | none | High |
| D-03 | The lever arms were critical to localizing the TLF | 2 | Supported | none | Medium |
| D-04 | The TLF is localized to 1 nm by 31 nm by 4 nm | 3 | Partially Supported | Major | Medium |
| D-05 | The TLF lies in the bulk of the ALD oxide | 2 | Partially Supported | Major | Medium |
| D-06 | The TLF is vertically oriented | 2 | Partially Supported | Minor | Medium |
| D-07 | The dipole magnitude is 3 to 4 eÅ | 2 | Partially Supported | Major | Medium |
| E-01 | Synthetic fluctuators show the method is robust | 2 | Partially Supported | Major | Medium |
| E-02 | Large volume at the higher error level | 1 | Supported | none | High |
| E-03 | Tight errors leave only vertical TLFs | 1 | Supported | none | Medium |
| E-04 | Vertical fluctuators are localized better | 2 | Partially Supported | Minor | Medium |
| E-05 | A vertical fluctuator is much more likely to be measured | 2 | Partially Supported | Minor | Medium |
| F-01 | Charge traps are ruled out | 2 | Unsupported | Major | Medium |
| F-02 | A trap must be within tunnelling distance of a reservoir or gate | 1 | Supported | none | High |
| G-01 | A route to determining which materials and interfaces host fluctuators | 2 | Partially Supported | Major | Medium |
| G-02 | A framework for quantum dots as local probes | 2 | Partially Supported | Minor | Medium |

Totals: 11 Supported, 15 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate. Severity: 9 Major, 9 Minor, 0 Critical. Headline claims: D-01, D-04, D-05, D-07, G-01 (all Partially Supported, Major).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [15] Ye et al., Phys. Rev. B 110, 235305 (2024); arXiv:2401.14541v2 with supplement | full_text | confirmed (supports in part) |
| C-002 | [18] Hung et al., Phys. Rev. Applied 17, 034025 (2022); arXiv:2107.04131v3 | full_text | confirmed (supports in part) |
| C-003 | [3] Rojas-Arias et al., Phys. Rev. Lett. 136, 027001 (2026); arXiv:2505.05875v2 | full_text | confirmed (supports) |
| C-004 | [14] Asaad et al., Nature 579, 205 (2020); arXiv:1906.01086v1 | full_text | confirmed (supports) |
| C-005 | [16] Kępa et al., Appl. Phys. Lett. 123, 034005 (2023); arXiv:2303.13968v2 | full_text | confirmed (supports; bears on F-01) |
| C-006 | [17] Sarabi et al., Phys. Rev. Lett. 116, 167002 (2016); arXiv:1501.05865v3 | full_text | confirmed (supports) |
| C-007 | JCGM 100:2008 (GUM), named as the benchmark for P-26 | none (host not reachable from this run) | unverified |
| C-008 | [9] Paquelet Wuetz et al., Nat. Commun. 14, 1385 (2023): record carries an Author Correction | metadata | unverified (record only; no claim rests on it) |
| C-009 | [31] Bilmes et al., Sci. Rep. 10, 3090 (2020): record carries a Publisher Correction | metadata | unverified (record only; no claim rests on it) |
| C-010 | [33] Burkard et al., Rev. Mod. Phys. 95, 025003 (2023): record carries a correction notice | metadata | unverified (record only; no claim rests on it) |

## Appendix C: Limits of this review

- The electrostatic simulations were not reproduced; no simulation code or data are available. Region sizes, counts and figure readings are taken by eye from the figures (±0.2 × 10^6 for Fig. 4(d); ±5 nm for the Fig. 2(d) zoom).
- The order-of-magnitude estimates (sensor shift of a dipole, trap shift by a charge-plus-image dipole, lever-arm coupling, detectability fractions) are my own and use ε = 10 throughout and a sensor-dot depth of about 71 nm; they are checks of scale, not substitutes for a simulation. F-01 rests on one of them together with [16]; its confidence is Medium.
- Ref. [15] was read as the arXiv preprint v2 with its supplement, not the published PRB pages. The number αP = 0.053 eV/V was not found in it.
- [8] and [2] were not read. JCGM 100:2008 was not opened, so P-26's benchmark is an unverified judgement. The correction notices on [9], [31], [33] were not read.
- The paper's reference list has no titles or DOIs; DOIs were found by a Crossref search on authors, journal, volume, page and year and the records checked for first author and year; titles could not be compared. [27] and [35] were not looked up.
- No ancillary files or published version exist for the paper; the appendices inside the PDF were read.
- Phase 7 could not open JCGM 100:2008 (the host was not reachable) and did not open the correction notices on [9], [31] and [33]; no verdict rests on them. The paper's other references were checked only as bibliographic records in Phase 1 and are not relied on by any claim.
