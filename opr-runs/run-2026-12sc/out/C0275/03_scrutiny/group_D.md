# Phase 3: Group D, Wafer A results

### D-01: Ic scales with corrected area, jc = 220 ± 5

**Claim (verbatim).** "it is proportional to the corrected junction area AJJ,corr with ∆wtot = −628 ± 118 nm as indicated by a linear fit to the complete data range. The fit results in a critical current density of jc = 220 ± 5 A/cm2" (4.1, p.8)

**Internal evidence.** Fig. 12 shows a systematic inner/outer split about the line. Δw is chosen to make the line pass through the origin, so proportionality is partly imposed. A ±118 nm change in Δw changes a 2-4.2 µm junction area by 6-20%, far more than ±2%. My joint fit of RN = ρ/(w+Δw)² to the deposited wafer A curves at 2-4.2 µm (33 junctions) [C-004] gives ρ = 704 ± 83 Ω µm², Δw = -0.47 ± 0.12 µm, correlation 0.96; since jc is proportional to 1/ρ here, its uncertainty is about 12%.

**Literature.** [C-001] fits the same form and reports much smaller Δw (-0.19 µm).

**Alternatives.** Position-dependent width loss mimics scatter.

**Standard practice.** P-15: joint fit with covariance.

**Strongest reading.** Ic grows with area roughly as expected; jc ≈ 200-220 A/cm² with about 10% uncertainty, times the uncertainty of κ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 12, p.8; C-004
- **Would settle it:** Widths measured by SEM on the fitted chips, or a joint fit with propagated covariance.
- **Summary:** Proportionality after a fitted offset is plausible, but ±5 ignores the Δw uncertainty and correlation; the data support roughly ±10%.

### D-02: Width corrections reflect smaller barriers

**Claim (verbatim).** "can be explained, as mentioned above, by fabrication-related deviations that lead to smaller effective areas of the tunnel barrier. The discrepancy between the corrections of the outer and inner wafer region of 408 nm roughly agrees with the difference observed in the SEM pictures" (4.1, p.8)

**Internal evidence.** Fig. 8 inner: 1060 x 1023 nm for a 1000 nm design (+40 nm), against Δw_in = -407 ± 61 nm (-279 from RN). Outer: 817 x 584 nm (-183, -416 nm) against -815 nm. The SEM differences (243, 439 nm) bracket the 408 nm difference. So each fitted correction is about 0.3-0.5 µm more negative than the one SEM image for that region. SEM sizes are single junctions of a design (1 µm) excluded from the fit, and show Nb line widths, not barrier width.

**Literature.** Not addressed by citations.

**Alternatives.** Edge dead zone of the barrier (Fig. 16b tapers; p.10 cites etch damage at trilayer edges), which would answer part of the mismatch; resist taper; or a fit that absorbs other size dependence.

**Standard practice.** Measured widths on several fitted junctions would decide.

**Strongest reading.** Edge junctions are narrower than centre junctions by a few hundred nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8, p.8
- **Would settle it:** SEM widths of 2-4.2 µm junctions on fitted chips.
- **Summary:** The inner-outer difference roughly matches SEM, but the absolute inner correction (-407 nm) does not: the inner SEM junction is at design size.

### D-03: Equal jc inner and outer shows uniform pressure

**Claim (verbatim).** "This uniformity confirms that the applied pressure of the membrane-type CMP carrier during polishing is sufficiently homogeneous" (4.1, p.8-9)

**Internal evidence.** jc·ρN should equal Vc. From the paper: inner 214 A/cm² x 731 Ω µm² = 1.56 mV, outer 227 x 843 = 1.91 mV, all 220 x 743 = 1.63 mV, against Vc = 1.39 ± 0.02 mV. (Wafer B: 549 x 269 = 1.48 mV against 1.47, consistent.) So the wafer A area corrections for Ic and RN disagree. The ordering is also odd: outer has both higher jc and higher ρN. My fit of deposited data [C-004] with separate region fits gives ρ = 690 ± 48 (inner) and 725 ± 56 (outer) Ω µm²; one common ρ fits both with 9% rms residual.

**Literature.** Stress insensitivity of subgap quality is reported for trilayer film stress [C-011]; it does not address polishing.

**Alternatives.** No pressure variation was applied, so insensitivity to pressure cannot be inferred from position alone. Wafer B, polished the same way, shows no inner/outer separation (Figs. 17-18), which supports the narrower conclusion.

**Standard practice.** P-5: vary polish pressure or time, or compare with unpolished.

**Strongest reading.** No inner/outer barrier difference larger than about 10-15% is resolved.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.8-9; C-004
- **Would settle it:** Joint Ic/RN fit with shared Δw, and a wafer polished with a different head pressure.
- **Summary:** The quoted jc and ρN values are mutually inconsistent; the data show barrier resistivity equal in both regions only to about 10-15% and do not test pressure.

### D-04: Normal-state resistivity of wafer A

**Claim (verbatim).** "the fit results in a normal state resistivity of ρN = 743 ± 26 Ω µm2 for a width correction of ∆wtot = 489 ± 185 µm" (4.1, p.9)

**Internal evidence.** Fig. 13 x positions imply Δw = -0.49 µm, so "489 ± 185 µm" should read -489 nm. A joint fit to the deposited data [C-004] gives ρ = 739 ± 165 (unweighted) or 704 ± 83 (relative weights) Ω µm², agreeing in value but with errors 3-6 times larger than ±26.

**Literature.** [C-001] uses the same model.

**Alternatives.** Δw and ρ are strongly correlated (0.96-0.99).

**Standard practice.** P-15.

**Strongest reading.** ρN ≈ 700-750 Ω µm² with about 10-20% uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 13; C-004
- **Would settle it:** Covariance of the fit.
- **Summary:** Value reproducible, but ±26 understates the uncertainty several-fold and Δw has wrong sign and unit.

### D-05: Edge resistivity higher because lines are narrower

**Check.** ρN is by definition RN times the corrected area, so narrower lines raise RN, not ρN. A residual 731 vs 843 Ω µm² difference means either a different barrier or an inadequate correction. Deposited data fitted separately give no significant difference (690 ± 48 vs 725 ± 56) [C-004].

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** Joint fit with covariance.
- **Summary:** Area-normalised resistance should not depend on width once the area is corrected.

### D-06: Width corrections from RN and Ic agree

**Check.** Recomputed differences: total 139 ± 219 nm, inner 128 ± 160 nm, outer 316 ± 135 nm. With Ic = κIgap the two data sets carry nearly the same information, so they should agree closely; the outer disagreement points to the fitting.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** Fit both with one Δw per region.
- **Summary:** Inner and total agree within errors; outer (-815 ± 94 vs -499 ± 97 nm) differs by 2.3 combined errors.

### D-07: Vc 1.39 mV shows CMP does not degrade homogeneity

**Claim (verbatim).** "resulting in an area-independent value of 1.39 ± 0.02 mV. This demonstrates consistency in tunnel barrier quality and indicates that the CMP process does not degrade homogeneity across the wafer" (4.1, p.9)

**Internal evidence.** No plot of the Ic-RN fit is shown. Constancy follows from Ic = κIgap (C-04). The value 1.39 mV (also Figs. 10, 11: 1.40) does not equal jc·ρN of the same section (1.63 mV).

**Literature.** The CMP-free process of [10] gave IcRN = 1.64-1.74 mV, about 1.7 mV, with κ = 0.60 from switching distributions [C-001]. The paper compares Rsg/RN with [10] but not IcRN.

**Alternatives.** A lower IcRN could be barrier damage, a different κ, or a different batch. The sentence speaks of homogeneity across the wafer, which Vc with one κ per wafer cannot test either.

**Standard practice.** P-14: compare all figures of merit with the baseline.

**Strongest reading.** Wafer A shows a size-independent κ·Igap·RN of 1.39 mV.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: p.9; C-001
- **Would settle it:** Independent Ic on CMP and CMP-free halves of one trilayer.
- **Summary:** Constancy is built into the Ic definition, and the value is 18% below the CMP-free 1.7 mV without comment.

### D-08: Resistance ratio of wafer A

**Check.** Fig. 14 (33 junctions, mean about 38.6 from the bins) and my analysis of the deposited curves [C-004] (medians 38 inner, 40 outer, none below 29) agree. The ±1.5 is the Gaussian width, not an uncertainty of the mean. The 1 µm junctions are not in it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The deposited curves give ratios of about 32-46 in both regions, matching the histogram.

### D-09: Lower ratio than CMP-free may reflect strain

**Check.** [10] reports 44.3 for one batch at jc = 607 A/cm² [C-001]; wafer A is at about 220 A/cm² and another run. The paper words this as a possibility. A split wafer would test it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** Split wafer with and without CMP.
- **Summary:** The comparison batch differs in jc and date; no control separates polishing from batch.

### D-10: CMP does not affect homogeneity (ratio spread)

**Claim (verbatim).** "the width of the distribution is very similar, indicating that the introduction of the CMP step does not affect the homogeneity" (4.2, p.9)

**Internal evidence.** No width of the CMP-free ratio distribution is quoted in the paper. Fig. 14 shows wafer A clustering near 38; the deposited curves give a standard deviation of about 3 [C-004].

**Literature.** [10] (arXiv v2) quotes no width either, but its Fig. 7 plots individual ratios of the wet-etched, non-anodized junctions (about 28-53) and Table 1 gives size means of 37-48 for one batch [C-001]. Wafer A is not visibly broader.

**Alternatives.** Different batches and jc; wafer B, also polished, has a low tail (Fig. 19).

**Standard practice.** P-4.

**Strongest reading.** Wafer A ratios are spread no more widely than those of an earlier CMP-free batch; across batches this cannot isolate the polishing step.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.9; C-001
- **Would settle it:** Both distributions with the same definitions, side by side, on a split wafer.
- **Summary:** Wafer A's spread is comparable to or narrower than the CMP-free data plotted in [10], but a cross-batch comparison cannot isolate the CMP step.

### D-11: Gap voltage matches bulk Nb; no proximity effect

**Claim (verbatim).** "2.84 ± 0.03 mV, which is in good agreement with BCS theory for bulk Nb with a transition temperature of Tc = 9.25 K. It also agrees very well with the measured values for bulk niobium [23], suggesting that the proximity effect is negligible" (4.2, p.9)

**Internal evidence.** Weak-coupling BCS with Tc = 9.25 K gives 2Δ/e = 2.81 mV at T = 0 and about 2.69 mV at 4.2 K, so the measured 2.84 mV does not match that theory closely. Nb is not weak-coupling.

**Literature.** For bulk Nb, [C-002] calculates Δ0 = 1.55 meV and cites tunnelling values of 1.5 meV. With the BCS temperature factor of about 0.96 at 4.2 K (recollection), 2Δ/e is about 2.87-2.97 mV. [23] could not be opened [C-009]. [10] made the same "negligible" statement [C-001].

**Alternatives.** An Al/Nb proximity layer lowers the gap slightly; a deficit of 1-4% against bulk would be hidden by this comparison.

**Standard practice.** P-8.

**Strongest reading.** The gap voltage is within a few percent of bulk Nb values; any proximity reduction is small, not shown to be absent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.9; C-002
- **Would settle it:** Stated gap definition and comparison with Nb/Nb-oxide or bulk tunnelling data at 4.2 K.
- **Summary:** 2.84 mV is within a few percent of bulk Nb values, which does not show that the proximity effect is negligible.

## Group D summary

- Verdicts: 1 Supported, 7 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
