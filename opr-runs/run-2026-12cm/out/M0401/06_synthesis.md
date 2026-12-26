# Review of "Magnetic Control of Stochastic Spin Selection in a Trapped Polariton Condensate"

| | |
|---|---|
| Paper | arXiv:2611.35705v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports single-shot Stokes polarimetry of an optically trapped polariton condensate in a magnetic field. The central observation holds: the condensate picks one of two circular polarizations at random, pump ellipticity biases the choice, and a field up to about 1 T moves the ellipticity at which the two outcomes are equal. What goes beyond the data is the explanation and the boundaries. The compensation is assigned to the reservoir spin imbalance without measuring it, and under the paper's stated conventions the pump's own contribution to the reservoir term in Eq. (1) has the wrong sign to cancel the Zeeman splitting. The limits of the bistable regime rest on one scan line per field and disagree between figures. The statement that the data show vanishing linear polarization at high power is contradicted by Fig. 4a. The model matches the maps only qualitatively, and its supplement is not available. No finding is Critical: each headline claim survives in some form.

**In plain language.** A tiny cloud of light-matter particles "chooses" to spin one way or the other each time it forms. The experiment shows that a magnet and the polarization of the laser can tilt that choice, and can be set against each other to make it fair again. Why this happens, and exactly where it stops happening, is less certain than the paper says.

## 2. What the paper establishes

- Random selection of circular polarization above threshold at zero field (B-02), and its bias by pump ellipticity (B-03), consistent with earlier work (G-04).
- A monotonic shift of the balance point with field, with the sign reversing with the field (C-01), so that a chosen ellipticity restores balanced outcomes at a given power (C-03). Balance points extracted from Fig. 3b are −0.087, −0.036, −0.001, +0.017 and +0.042 at +0.75, +0.5, 0, −0.5 and −0.75 T (±0.005 up to 0.5 T, about ±0.015 at 0.75 T).
- Loss of the two branches and of total polarization at high power, most clearly at low field (E-03).
- A field dependence of the condensation threshold in Fig. 2b (D-01) and an exciton calibration that reproduces from the plotted points (A-03).

Methods done well: per-shot measurement of the full Stokes vector, which separates random selection from an unpolarized average; two-dimensional maps in ellipticity and power; a field-reversal comparison.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The compensation is not shown to act through the reservoir (C-04, C-05)

No reservoir polarization and no condensate Zeeman splitting is measured. The splitting in trapped condensates can be suppressed or inverted [C-004], so the exciton g factor does not fix it. In Eq. (1), with Δ taking the sign of the measured exciton splitting (negative for B > 0) and α1r > α2r, the negative pump ellipticity that restores balance contributes a reservoir term of the same sign as Δ: the pump's share adds to the Zeeman term rather than cancelling it, unlike the wording "pump induced reservoir spin imbalance" compensates the splitting. The net reservoir term, which includes the field-driven imbalance, would oppose Δ only if less than about 9% of the pump ellipticity reaches the reservoir (equilibrium estimate: imbalance 0.0077 at 0.75 T and 9 K against a compensating pump ellipticity of 0.087). The paper does not say which is the case. Balance may instead come from gain compensation between the two spin reservoirs, a different account. The parameter table and each term at a simulated balance point would settle it.

#### I-2: The high-power mechanism is stated more firmly than shown, and one comparison with data fails (E-02, E-04, E-05)

Precession, limit cycles and switching are written as what the condensate does (with a pointer to the theory section), but every measurement integrates over a 1 ms shot and the trajectories are simulated. Incoherent or multimode emission, spatial averaging and heating are not tested. The text also says the linear polarization vanishes with ρc ≈ ρ0 and that the data agree. In Fig. 4a the highest-power points have ρc ≈ 0.1–0.19 with ρ0 up to about 0.36, which leaves a linear component of up to about 0.3. The intermediate-power branches are nearer the lines but still inside them.

![Fig. 4a,b: experiment and simulation of circular against total polarization](figures/fig4ab.png)

*What to look at: the red highest-power points in (a) lie inside the dashed lines ρc = ±ρ0; in (b) they lie on them. From Fig. 4 of Niu et al., arXiv:2611.35705v1; cropped to panels a and b, reproduced for comment.*

A time-resolved polarization measurement, and Sx, Sy against power with the polarimeter noise floor, would resolve it.

#### I-3: The model comparison is qualitative and cannot be checked (F-01, F-02, F-03)

The supplement that holds the equations, noise terms and parameters is not posted. The simulated balance points are −0.091, −0.059, +0.060 and +0.089 at +0.75, +0.5, −0.5 and −0.75 T, against −0.087, −0.036, +0.017 and +0.042 measured: up to 3.5 times larger (the 0.75 T values move with power and are less certain), and symmetric where the data are not. The bimodal power ranges differ, and Fig. 4b differs from Fig. 4a at both low and high power. The simulation runs 200 ns against 1 ms shots; flip rates in such condensates span GHz to below 1 Hz [C-002], so a 200 ns run does not show that a chosen state lasts a shot.

#### I-4: The boundaries of the bistable regime are not firm (D-02, D-03, G-05)

Fig. 2b fixes one ellipticity per field. Its two-branch ranges are about 1.5, 2.1, 0.8, 0.6 and 0.4 mW from 0 to 1 T, so the narrowing is not monotonic, and Fig. 3a shows no narrowing up to 0.75 T. The balance point moves with power, so a fixed-ellipticity scan can leave the bistable region early. At 1.25 T one branch is seen, but the ellipticity used is not given and no ellipticity scan is shown. A map over ellipticity and power at 1 and 1.25 T would settle it.

## 4. Minor and cosmetic points

- The 0 T power window is 15–18 mW in Fig. 1e and about 14.1–15.6 mW in Fig. 2b (B-04).
- The dip maps mark no null level; for 100 uniform samples the 95th percentile is about 0.051. The Fig. 1e colour bar reads "BC" (B-05).
- ρ0 below threshold is not shown to be zero within a stated noise floor, and does not start from zero in Fig. 2c (B-01, E-01).
- The role of the reservoir in the direction of the bias is asserted (C-02).
- The claim on near-zero ρ0 from switching depends on unavailable parameters (F-04); Ref. [15] could not be read (G-01).
- Fig. 3 x axes read −0.1 at both ends and power ticks repeat.
- α and g carry no uncertainty; a fit to the plotted points gives g = −0.267 ± 0.013.
- The text cites Fig. 4(b) for limit cycles shown in Fig. 4(d); "Ones" for "Once"; a doubled full stop.
- Ref. [11]'s link resolves to an unrelated Science paper [C-009]; Ref. [26]'s DOI link returns no record; Ref. [18] lacks its volume.

## 6. References

Refs. [12], [13], [20] and [28] support the uses checked [C-001, C-002, C-003, C-004]. Ref. [14] was read only as an abstract, which supports stochastic pinning [C-005]. Ref. [18] defines the dip test [C-008]. Ref. [15] could not be read [C-007]. A possibly relevant uncited work reports spin inversion and collapse with pump ellipticity in trapped condensates, linked to small energy differences between spin components [C-006, abstract only].

## 7. Methods

Per-shot polarimetry and the exciton calibration are sound. Gaps: no detector calibration or noise floor; no dip significance level; regime boundaries from one scan line; model averaging time unlike the experiment's; no measurement of the quantity said to be compensated; no data, code or supplement.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Post the supplement with signs and values of all constants, and evaluate each term of Ωz and the gain imbalance at a simulated balance point.
2. Measure reservoir polarization and condensate Zeeman splitting at the balance points.
3. Map dip statistic over ellipticity and power at every field, including 1.25 T, with a significance contour.
4. Time-resolve the polarization, or measure cross-polarization correlations, at high power.
5. Show Sx and Sy against power with the noise floor.
6. State the pump ellipticity used for each panel of Fig. 2b and correct the Fig. 3 axes.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: random circular polarization above threshold | established |
| B-03: ellipticity biases the selection | established |
| C-01: field shifts the balance point | established |
| C-03: ellipticity restores balance | established |
| C-04: compensation through the reservoir imbalance | established in part |
| D-02: bistable range narrows with field | established in part |
| D-03: bistability vanishes at 1.25 T | established in part |
| E-03: bimodality and polarization fall at high power | established |
| F-02: model reproduces the maps | established in part |
| G-05: compensation established and regime defined | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | sample and excitation | 1 | Supported |  | Medium |
| A-02 | four Stokes parameters per shot | 1 | Supported |  | Medium |
| A-03 | diamagnetic coefficient and exciton g factor | 1 | Supported |  | High |
| B-01 | unpolarized emission below threshold | 1 | Partially Supported | Minor | Medium |
| B-02 | random circular polarization above threshold | 1 | Supported |  | High |
| B-03 | ellipticity biases the selection | 1 | Supported |  | High |
| B-04 | bistability window of 15–18 mW | 2 | Partially Supported | Minor | High |
| B-05 | dip statistic as measure of bimodality | 1 | Partially Supported | Minor | High |
| C-01 | the field shifts the balance point | 2 | Supported |  | High |
| C-02 | why a negative ellipticity balances a positive field | 2 | Partially Supported | Minor | Medium |
| C-03 | ellipticity restores balanced selection | 2 | Supported |  | High |
| C-04 | compensation through the reservoir imbalance | 2 | Partially Supported | Major | Medium |
| C-05 | the reservoir term can oppose the Zeeman splitting | 2 | Partially Supported | Major | Medium |
| D-01 | threshold falls with field | 2 | Supported |  | Medium |
| D-02 | the bistable range narrows with field | 2 | Partially Supported | Major | Medium |
| D-03 | bistability vanishes at 1.25 T | 2 | Partially Supported | Major | Medium |
| E-01 | build-up of polarization | 1 | Partially Supported | Minor | High |
| E-02 | precession, limit cycles and switching in the condensate | 2 | Unsupported | Major | Medium |
| E-03 | bimodality vanishes and polarization falls at high power | 2 | Supported |  | High |
| E-04 | temporal averaging as the cause of the lower ρ0 | 2 | Unsupported | Major | Medium |
| E-05 | linear polarization vanishes and ρc ≈ ρ0 in the data | 2 | Contradicted | Major | High |
| F-01 | equations and parameters in the supplement | 1 | Cannot Evaluate | Major | High |
| F-02 | the model reproduces the maps | 2 | Partially Supported | Major | Medium |
| F-03 | the model reproduces the (ρc, ρ0) behaviour | 2 | Partially Supported | Major | High |
| F-04 | noise-induced switching lowers ρ0 to near zero | 2 | Cannot Evaluate | Minor | Medium |
| G-01 | strong fields thought necessary | 1 | Cannot Evaluate | Minor | Low |
| G-02 | predicted weak-field bias | 1 | Supported |  | High |
| G-03 | Zeeman splitting can vanish or reverse | 1 | Supported |  | High |
| G-04 | pump ellipticity biases selection | 1 | Supported |  | High |
| G-05 | compensation established and regime defined | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ohadi et al., PRX 5, 031002 (2015) | full_text | confirmed |
| C-002 | del Valle-Inclan Redondo et al., NJP 20, 075008 (2018) | full_text | confirmed |
| C-003 | Bochin et al., JETP Lett. 119, 917 (2024) | full_text | confirmed |
| C-004 | Sawicki et al., PRB 109, 125307 (2024) | full_text | confirmed |
| C-005 | Balas et al., PRL 128, 117401 (2022) | abstract | confirmed |
| C-006 | del Valle-Inclan Redondo et al., PRB 99, 165311 (2019) | abstract | confirmed |
| C-007 | Dreismann et al., Nat. Mater. 15, 1074 (2016) | metadata | unverified |
| C-008 | Hartigan and Hartigan, Ann. Stat. 13, 70 (1985) | abstract | confirmed |
| C-009 | Raviv and Klein, Science 297, 1540 (2002) | abstract | confirmed |

## Appendix C: Limits of this review

- The Supplemental Material was not available; the model was judged from the main text and figures.
- Ref. [15] was not reached. Refs. [14] and [18] and the uncited 2019 paper were read as abstracts. Refs. [20] and [28] were read as arXiv versions, [12] as arXiv v1.
- Background references were checked only for their records.
- Values read from figures carry the uncertainties stated; balance points come from a colour-map inversion of the rendered figure.
- Raw data are not available.
