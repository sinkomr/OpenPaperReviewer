# Group B: Process dependence of the regime yields

### B-01: the three most influential variables

**Check.** Fig. 9 gives the mean maximum yield change over the seven regimes: r_wafer ≈ 15 %, t_SiOx ≈ 6 %, P_SiOx ≈ 5.5 %, then t_measure, t_deg, U_sweep ≈ 1.5–2 %, A_device ≈ 1 %, F_Ar/F_O₂ ≈ 0, so the three named variables are the top three in the paper's measure. The ranking depends on the ranges explored (r 0–50 mm, P 100–200 W, t 32–145 s) and on the marginal definition; the bars are spreads over the seven regimes, not statistical errors (P-21). Two process variables that vary in the Methods (Cu deposition time 1.3–1.9 s, p. 20; SiOx deposition pressure and flow, not stated) are not among the eight (P-33), so they could not rank.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The ranking follows from Fig. 9 as defined, with the caveats that it covers eight variables only and has no statistical error.

### B-02: variability within and across wafers

**Check.** Fig. S2 shows adjacent devices of different classes in panels a, b, d and e (speckled maps), and panels a and c, both stated as 125 W and 50 s, differ markedly: a is speckled with leakage at the centre, c is a large leakage disk with resistive devices at the edge. Fig. 5 shows mixed yields at every position. The statement holds for the variables P and t; whether other settings (Cu time, O₂ fraction, pressure, degradation time, device area and sweep protocol) were identical on those wafers is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. S2 and Fig. 5 show it, at the same nominal P and t.

### B-03: variability indicates a stochastic contribution

**Claim (verbatim).** "The pronounced within-wafer variability indicates a substantial stochastic contribution to the switching behavior." (Section II B, p. 8)

**Internal evidence.** The speckled maps (Fig. S2 a, b, d, e) show neighbouring devices in different classes. Wafer-level settings (Cu time 1.3–1.9 s, layer times, O₂ fraction, pressure) are common to neighbours on one wafer and cannot explain that; so within a wafer the spread between adjacent devices is not due to those hidden variables, and the reading that it is device-level variability stands. What is not separated is its origin: intrinsic switching randomness, the random island structure of a sub-monolayer Cu film (a discontinuous film of about 0.5–1 nm, C-001, Section 3; an earlier study of the stack finds that a nominal Cu thickness under 0.6 nm and an oxide under 12 nm are needed for analog switching, C-007, abstract), lithography and etch, or per-device measurement settings (U_sweep 1–1.8 V, t_measure). Fig. S2 c and f show large coherent domains of one class, which is spatial structure, and a and c (the same nominal P and t) differ at the wafer level, so wafer-level hidden variables do act between wafers and domains. The paper does not separate wafer-to-wafer, within-wafer systematic and device-to-device random components, and Fig. 9 shows only marginal sensitivities, so interactions are not examined.

**Literature.** The companion paper lists the factors that govern switching in oxides, including voltage amplitude and device size (C-001, Fig. 1); these are varied across the dataset.

**Alternatives.** (i) Hidden variables at wafer level (they explain wafer-to-wafer and domain differences, not neighbour-to-neighbour speckle); (ii) lithography and etch non-uniformity, random Cu island structure and per-device protocol differences; (iii) intrinsic stochastic switching. The paper's "stochastic" covers (ii) and (iii) as device-level variability.

**Standard practice.** P-6, P-8: a replicate under strictly fixed settings, or a variance decomposition, is the usual way to attribute scatter to randomness. P-28.

**Strongest reading.** Devices at nominally the same P, t and r fall into several classes, and adjacent devices on one wafer differ (Fig. S2), so the recorded process variables do not determine the class. That part of this is intrinsically stochastic is plausible and not shown. (Phase 7: severity lowered from Major to Minor; see 07_verification.md, section 5.)

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Fig. S2 (p. 40), Methods p. 20 (Cu 1.3–1.9 s) and p. 23 (the eight variables); C-001; C-007
- **Would settle it:** a variance decomposition (wafer, position, device) for wafers run with all recorded settings, including Cu time, held fixed.
- **Summary:** Device-level spread at fixed P, t and r is shown (adjacent devices differ); how much of it is intrinsic randomness rather than local fabrication or protocol variability is not separated.

### B-04: resistive fractions decrease with deposition time

**Check.** Reading Fig. 5 at 300 dpi (±2 points): resistive yield at r = 50 mm falls 29 → 26 → 23 % at 125 W (50, 75, 100 s) and 19 → 17 → 15 % at 200 W; at r = 0 it is 8–10 % in all cases. The decrease is clear at the edge and below the reading uncertainty at the centre. Yields are smoothed KDE estimates without bands (B-09).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** True at the edge at both powers; at the centre the change is below the reading error.

### B-05: "power induced inversion"

**Claim (verbatim).** "increasing deposition time shifts device populations toward capacitive regimes at 125 W, but toward memristive regimes at 200 W, revealing a power induced inversion of dominant switching pathways." (Section II B, pp. 8–9)

**Internal evidence.** Fig. 5, read at 300 dpi (±2 points). Capacitive yield versus t (50, 75, 100 s): at 125 W, r = 0: 28, 34, 45 %; r = 50 mm: 6, 9, 13 %. At 200 W, r = 0: 51, 53, 51 %; r = 50 mm: 7, 13, 21 %. The paper defines "memristive" in the same paragraph as "hysteretic-based, switching-based" and calls the capacitive and memristive behaviour "complementary" (p. 8), which is the family summed here. So at the edge the capacitive fraction rises with deposition time at both powers (by 14 points at 200 W against 7 at 125 W) and at the centre at 200 W it does not change. The sum of the memristive-family yields (hysteretic leakage, gradual, abrupt, hysteretic resistive) at r = 50 mm is 62 → 58 % at 200 W (50 → 100 s) and 60 → 49 % at 125 W, a decrease at both powers, smaller at 200 W. Gradual plus abrupt alone are 40 → 37 % at 200 W. A shift towards memristive regimes at 200 W is therefore not seen, and the direction of the capacitive shift is the same at both powers; the "inversion" is a difference in size. Phase 7 re-read of Fig. 5 (300 dpi) gave the same values (200 W, r = 50 mm: family 62.5 → 58.5 %, gradual alone 17.5 → 19.5 %, capacitive 7 → 21 %). The change of the family at 200 W (−4 points) is at the reading limit; the +14 points of capacitive yield is not, and it is what the "complementary" statement cannot accommodate.

**Literature.** None cited.

**Alternatives.** Not needed: the figure does not show the stated effect.

**Standard practice.** P-17, P-18: text should match what the figure shows.

**Strongest reading.** Longer deposition raises the capacitive fraction at the wafer edge at both powers, more at 200 W, and lowers the memristive-family fraction at both powers, less at 200 W.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5 (p. 9), readings above
- **Would settle it:** the yield values behind Fig. 5, with confidence bands, for the memristive-family sum against t at fixed r.
- **Summary:** In Fig. 5 the capacitive share also rises with time at 200 W and the memristive share does not; the stated inversion is not there.

### B-06: process conditions set occupation probabilities

**Check.** Fig. 5 shows regime yields that depend on r, P and t, and mixtures at every condition: conditions determine class probabilities, not a single class. The sentence says nothing more than that. Whether the residual is intrinsic is B-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** True as a description of Fig. 5.

### B-07: wafer position is the dominant systematic source

**Claim (verbatim).** "wafer position emerges as the dominant source of systematic variability" (Section IV, p. 18)

**Internal evidence.** Fig. 9: r_wafer has the largest maximum yield change (mean ≈ 15 %, RMS range ≈ 7–23 %), about 2.5 times t_SiOx and P_SiOx (≈ 6 % and 5.5 %). Fig. 5 shows the same: capacitive yield falls from 28 % to 6 % and resistive rises from 9 % to 29 % between r = 0 and 50 mm at 125 W, 50 s, while t and P move individual yields by about 5–20 points. The ranges of the variables differ (a factor 2 in power, 4.5 in time, the full wafer in radius), and the ranges overlap at the one-standard-spread level (r down to ≈ 7 %, t up to ≈ 10 %); the bars are spreads over the seven regimes and not errors; r_wafer is also a proxy for anything that varies with position (Cu layer, TiN layers, lithography and etch, thermal history) (E-01). The re-centring (B-11) assumes radial symmetry. Devices exist only inside an octagon (|x|, |y| ≲ 37 mm, Fig. S2), so r > 37 mm is reached only at the corners. Among the eight variables recorded, r_wafer is the largest.

**Literature.** The companion paper shows the same radial dependence as its Fig. 2c, from the same dataset (C-001).

**Alternatives.** Position stands for any radially varying cause, not only the SiOx plasma step (see E-01).

**Standard practice.** P-20, P-21, P-28.

**Strongest reading.** Among the eight recorded variables, radial position has the largest marginal effect on regime yields, about 2.5 times the next.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 9 and Fig. 5 show a radial effect larger than that of any other recorded variable; what position stands for is judged in E-01.

### B-08: weak sensitivity to the Ar/O₂ ratio

**Check.** Fig. 9 gives ΔY ≈ 0 for F_Ar/F_O₂ and Table II gives a bandwidth of 5.11 on a 0–1 scale, which means no dependence over 5–25 % O₂. The paper adds that this holds only inside the "poisoned-mode" window. The number of wafers at different O₂ fractions is not given. This observation is in tension with the stoichiometry mechanism (E-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 9 and Table II show no marginal effect of the gas ratio over 5–25 % O₂.

### B-09: KDE homogenization

**Claim (verbatim).** "To compensate for the resulting sampling bias and obtain statistically comparable cluster occupancies, a kernel-density-estimation (KDE)-based homogenization approach was applied." (Section V B, p. 23)

**Internal evidence.** The yield is Y(x) = P_cluster(x)/P_total(x), the ratio of two kernel density estimates in eight normalized dimensions with an exponential kernel and bandwidths 0.05–5.11 (Table II). A ratio of this kind estimates the conditional probability of a class given x, in which the sampling density cancels in the limit of enough data (the Nadaraya–Watson form; the one-sentence abstract of C-009 does not state it, so this rests on standard knowledge and is unverified). Three things are missing. (1) No uncertainty: the data come from about 50 wafers, and the process variables (P, t, F) are set per wafer, so the effective number of independent points for their effect is of order the number of wafers within the kernel width, not 50,000 devices; no bootstrap by wafer, band or hold-out error is reported (P-3, P-20, P-27). (2) The curves in Fig. 5 are smooth by kernel construction, so differences of a few points between the six panels cannot be told from smoothing. (3) The marginal yields in Fig. 5 average over the other five variables with an unstated weight; if they are averaged over combinations that were never measured (for example particular t_deg and U_sweep with a particular P and t), the estimate is an extrapolation. The cross-validated RMS error of the predicted yields, which would show the accuracy, is not given.

**Literature.** The density-ratio estimate is standard (C-009, abstract of one sentence, not confirmed). Dimensionality-related degradation of kernel estimators in eight dimensions is the standard caution (the paper's own bandwidths of 0.05–0.26 on a unit scale mean each kernel covers a small fraction of the box).

**Alternatives.** Direct per-wafer averages with wafer-level uncertainty.

**Standard practice.** P-20, P-27: report the units of replication and an interval from resampling wafers.

**Strongest reading.** Smoothed conditional class probabilities were estimated over the process space, with bandwidths chosen by cross-validation on held-out data (p. 23, Table II). Their accuracy is not stated. (Phase 7: severity lowered from Major to Minor. A missing uncertainty is a caveat; the radial effect is estimated within each wafer and is 2.5 times the next variable in Fig. 9, so B-07 and the headline radial result stand. Only the small power and time effects depend on the number of wafers.)

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 23–25, Table II, Fig. 5; C-009
- **Would settle it:** confidence bands for the Fig. 5 yields from resampling wafers, and the cross-validated error on held-out wafers.
- **Summary:** A reasonable estimator, but with no uncertainty or effective sample size; the small P and t effects in Fig. 5 cannot be separated from smoothing.

### B-10: weak dependence on device area

**Check.** Fig. 9 gives a maximum yield change for A_device of about 1 % with a small spread over regimes, across a factor of 25 in area. As a marginal yield effect this is shown. The companion paper writes that low-defect devices tend to be area dependent and higher-defect (filamentary) devices are not (C-001, Section 1), and the average over regimes can hide an effect in one class; the per-class numbers are not shown. Not discussed in Section II.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 9 shows a yield change of about 1 % over the area range, as a marginal average.

### B-11: wafer re-centring

**Check.** The centre is found by minimizing the azimuthal variance of the cluster distribution (SI p. 38–39). This is a standard way to fix a symmetry axis and it uses the assumption of radial symmetry; the data are then used to show radial dependence, so some bias towards radial structure is built in (small where the radial effect is large, Fig. S2). The crosses in Fig. S2 are displaced by about 5–10 mm from the wafer centre on every wafer shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The procedure is described and plausible; it presupposes radial symmetry.

## Group B summary

- Verdicts: 8 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-07, B-09
- Registry changes made in this phase: none
