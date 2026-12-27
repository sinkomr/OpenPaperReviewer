# Phase 3: Group B: Transverse (TA) cut

### B-01: TA phonon identified

**Check.** Figs. 1a and 2a show a strong narrow peak moving from 3.25 to 9.75 meV between q = 0.1 and 0.5, as an acoustic branch does. (2+q,0,4-q) is within about 1 degree of perpendicular to (2,0,4) for the orthoferrite lattice constants, so it probes a transverse mode.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1a, 2a
- **Summary:** A strong peak disperses from 3.3 to 9.8 meV.

### B-02: Two CF peaks at 300 K

**Check.** Fitted positions are 5.0-5.35 and 12.0-12.7 meV (Fig. 2a), close to the known 5.8 and 13.4 meV levels [C-002, C-001], which were measured at low temperature. No |Q| dependence is shown, so the magnetic character rests on the energy match.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1a, 2a; C-002
- **Summary:** Weakly dispersing features at 5.0-5.35 and 12.0-12.7 meV match known Er3+ levels.

### B-03: Softening of the second CF level

**Claim (verbatim).** "the second CF excitation undergoes a noticeable softening for q ≥ 0.3, shifting from approximately 12.5 meV to 11.8 meV at q = 0.5." (§III.A, pp. 4-5)

**Internal evidence.** Fig. 2a gives 12.6, 12.7, 12.7, 12.0, 12.05 meV for q = 0.1-0.5 (± 0.15 reading). There is no softening at q = 0.3, and the value at 0.5 is 12.05, not 11.8. The step between q = 0.3 and 0.4 is about 0.7 meV.

**Literature.** No source bears on it.

**Alternatives.** The feature is 3-5 meV wide and sits on a background that the fits describe imperfectly (A-08), next to the TA peak which moves through 8.9-9.8 meV. A shift of 0.7 meV is about a sixth of the width. No alternative fit is shown.

**Standard practice.** Fit uncertainties and a background test (P-3, P-8).

**Defence pass.** The fitted points at q = 0.4 and 0.5 have small error bars and lie below those at q ≤ 0.3, so the softening at large q is in the paper's own fit (Fig. 2a). What needs correcting is where it starts (q = 0.4, not 0.3) and the end value (12.05, not 11.8 meV).

**Strongest reading.** The fitted second CF position is about 0.6-0.7 meV lower at q = 0.4-0.5 than at q ≤ 0.3, at 300 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Would settle it:** Higher-statistics scans at q = 0.3-0.5 with a stated background, or the same scans at a second Q where the phonon is weak.
- **Summary:** Lower values appear at q = 0.4 and 0.5 (about 12.0 meV), not at q = 0.3 (12.7 meV).

### B-04: Narrowing at 300 K

**Claim (verbatim).** "Simultaneously, its linewidth becomes narrower." (§III.A, p. 5)

**Internal evidence.** Fig. 2c, 300 K: 3.4, 4.5 ± 1.1, 4.7 ± 0.85, 4.4, 3.2 ± 0.55 meV. At q = 0.3, where the paper says the change begins, the width is the largest. Only q = 0.5 is lower than q = 0.2, by 1.3 ± 1.2 meV, and it equals the q = 0.1 value within error.

**Literature.** None cited.

**Alternatives.** Fit scatter on a weak broad peak.

**Standard practice.** A difference should exceed its uncertainty (P-13).

**Strongest reading.** The width at q = 0.5 may be smaller than at q = 0.3; the data do not show a trend with q.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Would settle it:** Better statistics on the 12 meV feature at q = 0.2-0.5.
- **Summary:** Widths at 300 K are 4.5, 4.7, 4.4, 3.2 meV with errors of 0.5-1.1; no significant narrowing is shown.

### B-05: Interaction with TA at 300 K

**Claim (verbatim).** "These observations suggest an interaction between the second CF excitation and the TA phonon branch in this momentum range." (§III.A, p. 5)

**Internal evidence.** The inputs are B-03 (partly shown) and B-04 (not shown). The TA phonon stays at least 2 meV below the CF level and keeps the same energy at 300 and 750 K.

**Literature.** Demonstrations of this kind show an anticrossing or a split CF level compared with an uncoupled model [C-005, C-010].

**Alternatives.** Background-dependent fit of a broad peak; an unresolved optical phonon near 12 meV; a q dependence of the CF level from Er-Er exchange, reported for the lowest excitation at 1.5-6 K with a bandwidth of 0.25 meV [C-003], which is smaller than the shift seen here and may not apply at 300 K. None is excluded.

**Standard practice.** Comparison with an uncoupled model (P-16).

**Strongest reading.** The second CF peak position differs by under 1 meV between small and large q.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: Fig. 2a, 2c
- **Would settle it:** A coupled-mode fit that gives a coupling constant different from zero by more than its uncertainty.
- **Summary:** A 0.7 meV shift in a broad weak peak, without a significant width change, does not identify an interaction.

### B-06: Thermal suppression of CF peaks

**Claim (verbatim).** "At 650 K and 750 K, thermal population effects strongly suppress the intrinsic CF transitions" (§III.A, p. 5)

**Internal evidence.** No estimate is given. With the Er3+ doublets 0, 5.79, 13.43, 20.47, 25.64, 49.38, 76.00, 131.31 meV (lowest five in [C-001], all eight in [C-002]) and p_i = exp(-E_i/kT)/Z (kT = 25.9, 56.0, 64.6 meV at 300, 650, 750 K), the ground-doublet population is p0 = 0.292, 0.209, 0.199. Both ground-state excitations are proportional to p0, so their neutron energy-loss intensity at 650 and 750 K is 0.72 and 0.68 of the 300 K value. This is a moderate reduction. Level softening with temperature or omitted higher levels would change p0 by little, because the levels above 25 meV carry most of the sum. The paper's own longitudinal scans still show peaks near 5.3 and 10-12 meV at 650 and 750 K (Fig. 3b, c).

**Literature.** The level scheme is from the paper's reference [14] [C-001].

**Alternatives.** A Debye-Waller factor, not given in the paper and not estimated here, would lower the expected high-temperature intensity somewhat further.

**Defence pass.** The sentence (§III.A, p. 5; also §III.C, p. 10) names no reference temperature. Relative to a full ground doublet at low temperature, p0 = 0.21-0.20 is a strong (about 80%) suppression, so the sentence is true read that way. It does not hold as a change from 300 K (p0 = 0.29), which is the comparison the argument for anomalous persistence and enhancement needs.

**Standard practice.** Compare intensities with the population factor (P-15).

**Strongest reading.** At 650-750 K ground-state CF intensities are strongly reduced relative to low temperature (to about 20% of a full ground doublet), but only to about 70% of their 300 K values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; C-002; paper: Fig. 3b, 3c
- **Would settle it:** Plot fitted CF intensities divided by p0(T).
- **Summary:** The ground-state suppression is strong relative to low temperature but only about 30% relative to 300 K, the comparison the argument uses.

### B-07: First CF peak disappears

**Claim (verbatim).** "The main thermal impact causes the disappearance of the first CF excitation peak at 5.5 meV at these two temperatures." (§III.A, p. 5)

**Internal evidence.** Fig. 4a reports the first CF excitation at 5.3-5.45 meV at q = 0.2 for 650 and 750 K, and Fig. 3b, c show it. The population estimate of B-06 predicts about 0.7 of the 300 K intensity, which in Fig. 1a was fitted at 1800-2500 counts. In the transverse high-temperature scans, data lie above the fitted curve at 2-7 meV (A-08), so intensity there was not modelled.

**Literature.** Level energies and scheme [C-001].

**Alternatives.** A broadened first CF peak absorbed in or left above the background; overlap with the TA phonon at q = 0.1-0.2. Neither is tested.

**Standard practice.** An upper limit on the intensity from a fit that includes the peak (P-8).

**Defence pass.** The sentence sits in §III.A, on the transverse scans, where no distinct maximum near 5.5 meV is resolved at 650 or 750 K (Fig. 1b, 1c). That observation holds; the attribution to thermal population does not. The paper treats the longitudinal behaviour separately (§III.B, p. 8), and no headline conclusion rests on this causal statement, so the correction leaves the conclusions as written.

**Strongest reading.** A distinct first CF maximum is not resolved in the transverse scans at 650 and 750 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1c, 3b, 3c; C-001
- **Would settle it:** Fit the transverse high-temperature scans with a 5 meV component and report its intensity with an upper limit.
- **Summary:** No distinct 5.5 meV peak is resolved on the transverse line, but a 28-32% depopulation does not explain that, and the level is fitted on the longitudinal line.

### B-08: Second CF remains visible

**Check.** The peak is plain in Fig. 1b, c at the stated q. Fig. 2a puts it at 11.1, 11.15, 11.55 meV (650 K, q = 0.3-0.5) and 10.9, 11.35 meV (750 K, q = 0.4, 0.5).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 1b, 1c, 2a
- **Would settle it:** Quote the fitted values.
- **Summary:** The peak is visible, at fitted energies of 10.9-11.55 meV rather than 11.8.

### B-09: Sharper at high temperature

**Claim (verbatim).** "Remarkably, this peak becomes sharper" (§III.A, p. 5)

**Internal evidence.** Fig. 2c: 300 K widths 4.7, 4.4, 3.2 meV at q = 0.3-0.5; 650 K 2.05 ± 0.65, 1.45 ± 0.35, 1.5 ± 0.4; 750 K 2.2 ± 1.6, 1.9 ± 0.75, 1.55 ± 0.1. The differences at q = 0.4 and 0.5 at 650 K are larger than the errors. At q = 0.3 the fall (4.7 ± 0.85 to 2.05 ± 0.65) is also larger than the errors. The sentence concerns the transverse line; the longitudinal widths are judged under E-05.

**Literature.** None cited.

**Alternatives.** The high-temperature fits have visible background misfit (A-08), which trades off against width; the 300 K peak may contain a second component that loses weight on heating.

**Standard practice.** Show the result survives a different background (P-8). Thermal broadening is the usual expectation, so narrowing needs this check.

**Defence pass.** The narrowing from 3.2-4.7 to 1.45-2.2 meV is large, and the sharper peak at 11-11.5 meV is visible by eye in Fig. 1b, 1c against the broad 300 K feature in Fig. 1a. A background test would be an optional robustness check, so it is recorded as a caveat.

**Strongest reading.** The transverse 11-12 meV peak is narrower at 650-750 K than at 300 K at the q where the paper says so.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1b, 1c, 2c
- **Would settle it:** Refit all temperatures with one stated background and report the widths with resolution.
- **Summary:** Fitted transverse widths fall from 3.2-4.7 to 1.45-2.2 meV and the sharpening is visible in the scans; the background model is a caveat.

### B-10: More intense than at 300 K

**Claim (verbatim).** "more intense than that observed at 300 K." (§III.A, p. 5)

**Internal evidence.** Fig. 2b, q = 0.3, 0.4, 0.5: 300 K 2350, 2500, 2400 counts; 650 K 1150, 1450, 1550; 750 K 650, 1300, 1550 (± 100 reading; fit errors 120-500 at high temperature). The ratios to 300 K are 0.49, 0.58, 0.65 (650 K) and 0.28, 0.52, 0.65 (750 K). The population estimate of B-06 gives 0.72 and 0.68, so the fitted intensity is at or below what depopulation alone predicts. The narrower peak is taller, which is what Figs. 1b, c show. 'Intensity' in Fig. 2b behaves as an integrated area: at q = 0.5, heights above background of about 450 (300 K) and 650 counts (650 K) read from Fig. 1, times pi/2 times the widths 3.2 and 1.5 meV, give about 2260 and 1530, close to the plotted 2400 and 1550.

**Literature.** Population from [C-001].

**Alternatives.** Peak height against integrated intensity: the paper's sentence holds for height only. A Debye-Waller factor (not estimated here) would lower the expected ratio, and the ratio of 0.65 at q = 0.5 has an error of about ±0.2, so the data show no enhancement beyond depopulation rather than a deficit.

**Defence pass.** 'More intense' can be read as peak height, which does rise (Fig. 1). The paper reports a quantity it calls intensity (Fig. 2b) and it falls at every q = 0.3-0.5, and §III.A (p. 6) speaks of 'enhanced spectral intensity' as borrowing from the phonon, which height alone would not show. The verdict stands.

**Standard practice.** Compare integrated intensities (P-11, P-15).

**Strongest reading.** The transverse 11-12 meV peak is taller and narrower at 650 K than at 300 K, with less integrated intensity.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** State which quantity is meant and define Fig. 2b's intensity.
- **Summary:** The fitted intensity at 650 and 750 K is lower than at 300 K for q = 0.3-0.5; only the peak height is larger.

### B-11: Beyond thermal effects

**Claim (verbatim).** "Such momentum-dependent behaviour cannot be explained by thermal effects alone and is consistent with enhanced CF-phonon coupling when the phonon and CF excitation energies become comparable." (§III.A, p. 5)

**Internal evidence.** The text contrasts a sharp peak at large q with a broad or absent one at small q. At 650 and 750 K the fitted intensity at q = 0.1 (650 K, 2650 ± 900) and q = 0.2 (750 K, 2600 ± 1200) is as large as or larger than at q = 0.3-0.5 (650-1550). The small-q widths are 5.65 and 6.2 ± 2.2 meV. At q = 0.1-0.2 the strong TA peak and its tails also reduce the contrast of a weak feature. The energies match best near q = 0.5, but the phonon (9.4-9.75 meV) is still 1.6-2 meV below the CF peak.

**Literature.** None cited.

**Alternatives.** Lower visibility at small q from the intense TA peak; a q-dependent background; an optical phonon near 11 meV. None is excluded.

**Standard practice.** A |Q| or zone comparison to separate CF from phonon (P-14).

**Defence pass.** Thermal population does not depend on q, so it cannot by itself make the width depend on q; the fitted widths at q = 0.1-0.2 (5.65, and 6.2 ± 2.2 meV) are far larger than at q = 0.3-0.5 (1.45-2.2), a difference of about two errors where errors are shown. 'Consistent with' coupling is a weak statement that the data allow. What is not shown is that the contrast is robust or that coupling is its cause.

**Strongest reading.** The 11 meV peak is better defined at large q than at small q, which population alone does not produce; the data are compatible with coupling and do not single it out.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, 2b, 2c
- **Would settle it:** The same scans at a Q with weak phonon structure factor, where an uncoupled CF peak would show no q dependence.
- **Summary:** A q dependence is not a population effect, but the small-q contrast rests on large errors and other causes are not excluded.

### B-12: CF follows the TA dispersion

**Claim (verbatim).** "In this range, the CF excitation develops a weak but distinct dispersion that follows the trend of the TA phonon dispersion (Fig. 2(a))." (§III.A, p. 5)

**Internal evidence.** 650 K: CF 11.1, 11.15, 11.55 meV at q = 0.3, 0.4, 0.5; TA 7.1, 8.45, 9.4. 750 K: CF 11.25, 10.9, 11.35; TA 7.6, 8.85, 9.75. The paper's range is q > 0.3, that is the points at 0.4 and 0.5: both temperatures show a rise of about 0.4 meV there, on a peak 1.5 meV wide with fit errors up to about 0.2 meV. From 0.3 to 0.4 the value is flat or falls.

**Literature.** None.

**Alternatives.** Fit scatter; background. A q-dependent CF level without phonon mixing.

**Standard practice.** P-13.

**Strongest reading.** The fitted 11 meV position is about 0.4 meV higher at q = 0.5 than at q = 0.4.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Would settle it:** Intermediate q points (0.35, 0.45) with better statistics.
- **Summary:** In q > 0.3 the only evidence is a rise of about 0.4 meV between two points, about twice the fit error.

### B-13: Comparable slopes

**Claim (verbatim).** "the second CF excitation acquires a dispersion with a slope comparable to that of the TA phonon" (§III.A, p. 6)

**Internal evidence.** The paper's range is q > 0.3, so the points at q = 0.4 and 0.5. From Fig. 2a: at 650 K the CF peak rises from 11.15 to 11.55 meV (4 meV per r.l.u.) and the TA phonon from 8.45 to 9.4 (9.5 meV per r.l.u.), a ratio of 0.4; at 750 K 10.9 to 11.35 (4.5) against 8.85 to 9.75 (9.0), a ratio of 0.5. Each CF slope rests on two points whose difference is about twice the fit error. Including q = 0.3, outside the stated range, would lower the ratios to 0.2 and 0.05.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Quote the slopes (P-11).

**Defence pass.** Read in the stated range, q > 0.3, the two slopes have the same sign and the same order of magnitude (ratio 0.4-0.5). That supports a weaker statement, so the verdict is not Contradicted.

**Strongest reading.** Between q = 0.4 and 0.5 the fitted CF position rises at about half the rate of the TA phonon, with a large relative uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Would settle it:** Fit both slopes and compare them.
- **Summary:** Between q = 0.4 and 0.5 the CF peak rises at about half the phonon rate, from two points with a difference near twice the error.

### B-14: Strong CF-TA hybridization

**Claim (verbatim).** "Thus, the second CF excitation and the TA phonon undergo strong hybridization in this specific q region, resulting in pronounced modifications of both the CF and phonon excitations." (§III.A, p. 6)

**Internal evidence.** The TA positions at 300 and 750 K agree to 0.25 meV at every q (Fig. 2a), so no modification of the phonon is seen; the 650 K values differ with both signs (B-16). The two branches never come closer than about 1.6 meV and no gap or repulsion is shown: the paragraph before this claim describes what an avoided crossing would look like, conditionally. The second CF energy is lower at 650-750 K than at 300 K by about 0.5-1.6 meV at all q where fitted, including small q where the phonon is far away, so that shift does not single out hybridization. The crossing that does occur in the data, TA with the first CF level near q = 0.2 (both about 5.75 meV at 300 K), shows a single peak and is not analysed.

**Literature.** Accepted demonstrations show a split level or an anticrossing against a calculated uncoupled response [C-005, C-010].

**Alternatives.** Temperature softening of the CF level; background-dependent fits; an optical phonon near 11-12 meV; exchange dispersion (small at low temperature [C-003]). None is excluded.

**Standard practice.** P-16.

**Defence pass.** The authors can point to the narrowing (Fig. 2c), the softening and the small positive slope (Fig. 2a). The first two are present in the data, but the softening also occurs far from the phonon and the slope rests on two points; none is compared with an uncoupled model, so strong hybridization is not established in any narrower form.

**Strongest reading.** Some fitted properties of the 11 meV peak change with temperature and q. The data are compatible with weak coupling and do not establish it.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-10, B-13
- **Basis:** paper: Fig. 2a; C-005; C-010
- **Would settle it:** Constant-Q scans across the TA/first-CF crossing on a fine q grid with resolution good enough to show or bound a gap.
- **Summary:** No anticrossing, no change of the phonon, no coupling constant and no uncoupled model are shown.

### B-15: Small-q peak hardly seen

**Check.** Fig. 1b lists q = 0.2 at 650 K in its legend but draws no such trace, and Fig. 2 has no 650 K point at q = 0.2. The statement about 650 K at q = 0.2 cannot be checked.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1b
- **Would settle it:** Restore the missing scan or say why it is absent.
- **Summary:** Shown for q = 0.1 and, at 750 K, q = 0.2; the 650 K, q = 0.2 scan is missing from Fig. 1b.

### B-16: Phonon intensity rises

**Check.** At q = 0.3 the height above background goes from about 1150 to 2150 counts and at q = 0.4 from 450 to 1250. The Bose factor at 7-9 meV rises by about 2.0 from 300 to 650 K. A separate point: the 650 K phonon at q = 0.1 is at 4.35 meV against 3.25 (300 K) and 3.5 meV (750 K) in Fig. 2a, an unexplained jump that suggests checking the 650 K alignment.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1a, 1b
- **Summary:** Peak heights roughly double or more, as the Bose factor predicts.

## Group B summary

- Verdicts: 4 Supported, 8 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-06, B-09, B-10, B-14, B-16
- Registry changes made in this phase: none
