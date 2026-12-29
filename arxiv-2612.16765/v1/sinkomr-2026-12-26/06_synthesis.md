# Review of "Quantification of ionic losses in perovskite solar cells by experimentally determining the "ion-free" voltage"

| | |
|---|---|
| Paper | arXiv:2612.16765v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper proposes reading the "ion-free" voltage V_IF of a perovskite solar cell from the knee in the initial transient ion current against preconditioning voltage, then measuring pulsed J-V after holding at that voltage to obtain the ionic efficiency change. The knee is real in the data, the drift-diffusion validation holds to about 0.1 V in the simulated space, and the two large effects stand: omitting both interfacial layers lowers the knee by about 0.5 V, and omitting the SAM or the BCP changes the ionic efficiency term in opposite directions. What is not shown is that the experimental knee-derived value is accurate enough to compare contacts: there is no independent measurement of V_IF, the 100 ms preconditioning sits at an unexplained maximum, the 5 ms pulse is comparable to the ionic transient, and the V_IF shift on removing the SAM alone is not resolved. No finding is Critical; the headline claims that are not fully established survive in a narrower form.

**In plain language.** Charged atoms inside these solar cells move and change how well the cell works. The authors offer a simple electrical way to find the voltage at which those atoms are spread out evenly, and use it to say how much efficiency they cost. The idea works in computer models and shows large effects in real cells, but the real-cell timing and accuracy are not yet demonstrated, so small differences between cell designs should not be relied on.

## 2. What the paper establishes

- The ion-free voltage is distinct from V_BI and V_OC (A-02, A-03), and the earlier slope-at-V_OC method depends on recombination (A-04, A-05).
- With transport layers the slope of J_initial gives only an apparent conductivity, and a constant factor does not affect the extraction (B-01, B-02).
- In simulation the steepening of J_initial(V_pre) brackets V_IF and grows with the injection barrier (B-03, B-05, B-09). Over 182 random devices the half-maximum estimator has an RMSE of 0.08 V, and the two-line intersection 0.10 V with 70 % within 0.1 V (B-07, B-08). The latter statistics reproduce from the plotted points.
- In the offset and V_BI sweeps V50% stays within about 0.11 V of V_IF (B-06), though it does not always keep their order (I-3).
- The knee is visible in the raw experimental points of all four stacks (C-04), and omitting both layers moves it from 0.84 to 0.34 V (C-07, C-10).
- The pulsed curves keep a clear memory of the preconditioning voltage (Fig. 4), so much of the ionic distribution is held during the pulse.
- Under the protocol used, reference cells show no ionic loss above 0.2 % (D-03), cells without SAM lose 5.7 % absolute (D-04, D-06), cells without BCP gain 1.2 % (D-07), and the two layers' removal gives opposite signs (D-12, E-04).
- All per-device V_IF and efficiency differences are plotted, and pulsed curves are shown at every preconditioning voltage, which is what allows the sensitivities below to be computed.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The two timing conditions of the measurement are not demonstrated (C-02, D-01, D-02)

*Equilibration.* J_initial at 1 V is 0.070, 0.180, 0.069 and 0.033 mA/cm^2 after 10 ms, 100 ms, 1 s and 10 s (Fig. S2c, one device). This is a peak, not a plateau. The paper argues that the maximum marks equilibration of the fast ions and that the later fall is a separate, unexplained process; with one point per decade, neither is shown.

*Frozen ions.* The pulses are 5 ms wide. In the 100 ms transient of Fig. S2b, the current is down to 36 % of its initial value at 5 ms and 55 % of the drift charge has moved. The read instant is not stated. Hart et al. report 0.8 ms ramp and 1 ms dwell for the cited Hill protocol (C-003, preprint). The dark 0 V timescale need not equal that under illumination.

*Consequence.* The ionic efficiency change has no uncertainty. In the representative devices, a 0.09 V change of V_pre changes it by about 0.6 % (no BCP) to 1.4 % (no SAM) absolute, comparable to the effect in the no-BCP case. A pulse-width series, a t_pre series per stack and an error bar on V_IF carried into the efficiency would resolve this.

#### I-2: No experimental test that the knee is V_IF (C-05, E-01)

The assignment rests on resemblance to simulation. Some experimental σ_app curves show renewed rises, repeated peaks and negative values that the simulated curves do not (Fig. S4), and injection, slow charge release or a contact process above a threshold voltage could also give an upturn. Sweep direction shifts the curve by about 0.05 V (C-03, Minor). "Simply" stands; "reliably" needs a second, independent determination of V_IF on the same devices.

#### I-3: The estimator does not rank contacts reliably, and V_IF is not V_BI (C-11, E-02, E-03)

In the paper's own offset sweep at fixed V_BI = 1.0 V (Fig. 2b, values taken from the vector drawing):

| ΔE_TL (meV) | 50 | 100 | 150 | 200 | 250 |
|---|---|---|---|---|---|
| V_IF (V) | 0.98 | 0.93 | 0.85 | 0.76 | 0.66 |
| V50% (V) | 0.89 | 0.93 | 0.95 | 0.87 | 0.76 |

From 50 to 150 meV the estimator rises while the true value falls. In the V_BI sweep (Fig. 2c), V_IF changes by only about 0.01 V between 1.1 and 1.4 V, although it follows V_BI closely below 1.0 V. So a shift of V50% between stacks mixes offsets and V_BI and need not have the sign of the V_IF shift when it is of order 0.1 V. The 0.5 V drop without both layers is large enough to survive this as a knee shift, but its share due to V_BI or electrode work function is not measured, and the no-SAM, no-BCP stack still contains C60. Work-function or V_BI measurements on the four stacks would settle it.

#### I-4: The V_IF shift on removing the SAM is not resolved (C-08)

Per-device values (mean ± s.d.): reference 0.836 ± 0.072 V (n = 6), no SAM 0.769 ± 0.053 V (n = 5), no BCP 0.698 ± 0.043 V (n = 6). Reference minus no SAM is 67 ± 38 mV (permutation p = 0.13); reference minus no BCP is 138 ± 34 mV (p = 0.006). Two of the no-SAM curves have only a shoulder or small peak near 0.9 V and keep rising. Taking the highest σ_app instead of the "first observed peak" moves them to 1.14 and 1.29 V and the stack mean to 0.96 V, above the reference. The no-BCP shift from the reference holds under either rule; the SAM shift, and so the ordering of the two single-layer stacks, does not (C-09, Minor).

![Apparent conductivity of reference and no-SAM devices](figures/figS4_peak_rule.png)

*Compare the circles (chosen peaks) in b with the curves to their right: two no-SAM curves keep rising far above the chosen peak. From Fig. S4 of Torre Cachafeiro et al., arXiv:2612.16765v1, CC BY 4.0; cropped to panels a and b.*

## 4. Minor and cosmetic points

- C-03 (Minor): forward and reverse sweeps differ by about 0.05 V in the device shown; the methods say reverse first, the Fig. S3 caption says forward first.
- C-06 (Minor): the intersection cross-check is shown for one device per stack.
- C-09 (Minor): the step from the no-SAM to the no-BCP value inherits I-4; the drop against the reference holds, and no conclusion uses the order.
- C-12 (Minor): no electrode work function was measured, and the stack without SAM and BCP still has C60; the sentence is hedged.
- C-14 (Minor): the n-i-p / p-i-n explanation is untested.
- D-05 (Minor): recombination at bare ITO is not measured.
- D-08 (Minor): in the plotted no-BCP device the gain comes mainly from fill factor (ln-ratio 0.058) rather than V_oc (0.020), with J_sc opposing (-0.030). Other devices are not shown.
- D-11 (Minor): a current-loss versus voltage-gain balance omits the fill factor.
- Table S1 lists two mobile species, which would give σ_ion = 1.28e-9 S/cm; Fig. 1e marks 6.4e-10 S/cm (Methods, topic 4).
- Table S2 counts 183 samples against 182. The arXiv abstract says "ion-induced" where the PDF says "ion-dependent". V_IF is defined by potential change in the abstract and by net ionic charge in the text.
- No data or code statement; no table of absolute PCE, J_sc, V_oc, FF.

## 6. References

All 18 reference records match, with no notices reported. [3], [8], [10], [12] and [18] were read in full ([8] and [10] as arXiv versions) and support their use; [10] shares authors with this paper, so it is not independent support. [17] supports its background use from the abstract. [9] was read as abstract only; it supports the technique, and its pulse timing is known here only through [8]. The abstract of [4] does not settle which preconditioning voltage it used.

## 7. Methods

Sound: wide, tabulated simulation sweeps with reproducible error statistics; calibrated illumination; raw J_initial points plotted; per-device results shown; rest periods between TIC steps. Gaps: no t_pre plateau; extraction rule and curve smoothing not fully specified; pulse width against ion timescale; one fabrication batch with two substrates per stack; no uncertainty on differences; no data or code.

## 8. What would settle the open questions

1. **Smallest set for the Major findings:** an independent V_IF or V_BI/work-function measurement on the four stacks; pulsed J-V at several pulse widths with the read delay stated; V_IF at several t_pre.
2. V_IF from every device under first-peak, global-peak and intersection rules, with sweeps extended until σ_app peaks.
3. Simulated offset sweeps at several V_BI and TL thicknesses reporting rank agreement, with noise and a parasitic process.
4. A per-device table of J_sc, V_oc, FF and PCE for both protocols, and more than one batch.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-07: Random sweep accuracy | established (in simulation) |
| B-09: Slope change identifies V_IF (simulations) | established (in simulation, about 0.1 V) |
| C-10: Removing both layers lowers V_IF strongly | established |
| D-01: Route to ionic PCE changes | established in part |
| D-12: SAM and BCP removal give opposite trends | established |
| E-01: TIC gives V_IF simply and reliably | established in part |
| E-02: Comparing contacts independently of recombination | established in part |
| E-03: Influence of SAM and BCP on V_BI and V_IF | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Need for an ion-free reference | 1 | Supported | none | High |
| A-02 | V_IF differs from V_BI | 1 | Supported | none | High |
| A-03 | V_IF differs from V_OC | 1 | Supported | none | Medium |
| A-04 | Prior method from the slope at V_OC | 1 | Supported | none | High |
| A-05 | Prior method may depend on device architecture | 1 | Supported | none | Medium |
| B-01 | Only an apparent conductivity with transport layers | 1 | Supported | none | High |
| B-02 | V_IF extraction does not need the true conductivity | 1 | Supported | none | Medium |
| B-03 | Slope changes around V_IF | 2 | Supported | none | Medium |
| B-04 | Thin transport layers degrade the estimator | 1 | Supported | none | Medium |
| B-05 | Slope change grows with injection barrier | 2 | Supported | none | High |
| B-06 | V50% stays close to V_IF in the sweeps | 2 | Supported | none | Medium |
| B-07 | Random sweep accuracy | 2 | Supported | none | Medium |
| B-08 | Linear intersection gives comparable accuracy | 2 | Supported | none | High |
| B-09 | Slope change identifies V_IF (simulations) | 2 | Supported | none | Medium |
| C-01 | Choice of preconditioning time | 1 | Supported | none | High |
| C-02 | 100 ms is long enough to equilibrate | 2 | Unsupported | Major | Medium |
| C-03 | Hysteresis is small | 1 | Partially Supported | Minor | High |
| C-04 | Change of slope seen in experiment | 2 | Supported | none | High |
| C-05 | Knee assigned to polarity switch | 2 | Partially Supported | Major | Medium |
| C-06 | Intersection method agrees on data | 2 | Partially Supported | Minor | High |
| C-07 | Reference has the highest V_IF | 2 | Supported | none | Medium |
| C-08 | Removing the SAM lowers V_IF slightly | 2 | Unsupported | Major | Medium |
| C-09 | Removing BCP lowers V_IF further | 2 | Partially Supported | Minor | Medium |
| C-10 | Removing both layers lowers V_IF strongly | 2 | Supported | none | Medium |
| C-11 | Drop indicates lower built-in voltage | 2 | Partially Supported | Major | Medium |
| C-12 | Bare contacts have little work-function difference | 2 | Partially Supported | Minor | Medium |
| C-13 | Potential drop can exceed electrode difference | 1 | Supported | none | High |
| C-14 | Explains both n-i-p and p-i-n on ITO | 2 | Unsupported | Minor | Medium |
| D-01 | Route to ionic PCE changes | 2 | Partially Supported | Major | High |
| D-02 | Pulsed curves are measured fast enough | 2 | Partially Supported | Major | Medium |
| D-03 | Negligible ionic loss in reference devices | 2 | Supported | none | Medium |
| D-04 | QSS efficiency falls without the SAM | 1 | Supported | none | High |
| D-05 | Cause is recombination at bare ITO | 2 | Unsupported | Minor | Medium |
| D-06 | Current-dominated ionic loss without SAM | 2 | Supported | none | Medium |
| D-07 | Small gain without BCP | 2 | Supported | none | Medium |
| D-08 | Gain attributed to open-circuit voltage | 2 | Contradicted | Minor | Medium |
| D-09 | Both protocols poor without both layers | 1 | Supported | none | High |
| D-10 | Typical direction of ion effects | 2 | Supported | none | Medium |
| D-11 | Direction set by current loss versus voltage gain | 2 | Partially Supported | Minor | Medium |
| D-12 | SAM and BCP removal give opposite trends | 2 | Supported | none | Medium |
| E-01 | TIC gives V_IF simply and reliably | 2 | Partially Supported | Major | High |
| E-02 | Comparing contacts independently of recombination | 2 | Partially Supported | Major | High |
| E-03 | Influence of SAM and BCP on V_BI and V_IF | 2 | Partially Supported | Major | High |
| E-04 | Do not overestimate ionic losses | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [4] Le Corre et al., Solar RRL 2022 | abstract | confirmed |
| C-002 | [3] Torre Cachafeiro and Tress, ACS Energy Lett. 2025 | full_text | confirmed |
| C-003 | [8] Hart et al., Energy Environ. Sci. 2024 (read as arXiv:2407.04523v1) | full_text | confirmed |
| C-004 | [9] Hill et al., Adv. Mater. 2023 | abstract | confirmed |
| C-005 | [12] Diethelm et al., Energy Environ. Sci. 2025 | full_text | confirmed |
| C-006 | [10] Jiao et al., arXiv:2609.10438 | full_text | confirmed |
| C-008 | [18] Angus et al., J. Phys. Chem. Lett. 2024 | full_text | confirmed |
| C-009 | [17] Nguyen et al., Adv. Energy Mater. 2025 | abstract | confirmed |
| C-010 | JCGM 100:2008, Guide to the expression of uncertainty in measurement | full_text | confirmed |

## Appendix C: Limits of this review

- [4], [9] and [17] were read as abstracts only; the network policy refused the repository hosts tried for [9] and [4]. [1], [2], [5], [6], [7], [11], [13]-[16] were checked as records only and nothing in the review rests on their content.
- [8] and [10] were read as preprints.
- No raw data are available. Values marked as taken from the vector drawing are the plotted values, not the measured files; the representative J-V curves cover one device per stack.
- The peak-rule and pulse-timing analyses are the review's own recomputations from plotted curves.
- No person has checked this draft.
