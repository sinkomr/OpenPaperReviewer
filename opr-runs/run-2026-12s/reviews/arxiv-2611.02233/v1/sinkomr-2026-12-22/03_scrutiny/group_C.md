# Group C: Coercive field and ramp rate

### C-01: Forward coercive field under standard conditions

**Check.** The zero crossing of the Fig. 5a forward branch reads 32.2 ± 0.5 kV/mm. The ±0.3 equals 1 kV/mm divided by √12, a resolution term only; the paper states that it omits the E = U/d systematic. Device-to-device scatter is not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a, p.11
- **Summary:** The value matches the plotted loop; the uncertainty is resolution only, as stated.

### C-02: Range of coercive field with ramp rate

**Claim (verbatim).** "the coercive field varies between 24 and 40 kV/mm with the voltage ramp rate" (Abstract; Fig. 9)

**Internal evidence.** Fig. 9c gives about 24, 32, 36 and 40 kV/mm. At 4×10^3 the loop (Fig. 9b) reaches about +1.13 and −1.3 C/m^2, 1.6–1.8 times P_S, from drift. At 4×10^5 the pulse peaks at about 1.7 kV (42.5 kV/mm, Fig. 9a) and the loop crosses zero at +41 and −40 kV/mm: polarization still changes from about −0.9 to +0.2 C/m^2 at the voltage peak and saturates only on the way down.

**Literature.** The rise of E_C with ramp rate is established for bulk MgO:LN (11–21 kV/mm) [C-001].

**Alternatives.** At 4×10^5 the 'coercive field' can be set by the pulse amplitude: a higher peak would likely move it. At 4×10^3 the zero crossing depends on how the drift and centring are handled.

**Standard practice.** P-17: repeat with a higher peak voltage until E_C stops changing. P-10: P far above P_S marks the loop as unreliable.

**Strongest reading.** E_C,f is about 32 kV/mm at 4×10^4 and 36 kV/mm at 1×10^5 kV/(mm s), and is lower at the slowest rate; the values 24 and 40 are indicative only. The paper calls both extremes 'at the limits' of the setup but quotes them without that caveat.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 9a, b, c, pp.16–17
- **Would settle it:** Repeat 4×10^5 with a peak of 2.5 kV or more, and 4×10^3 with drift-free charge measurement.
- **Summary:** Both ends of the 24–40 range come from compromised loops.

### C-03: Peak voltage does not matter

**Claim (verbatim).** "However, the ramp rate or switching behavior itself is not influenced by the maximum voltage." (p.16)

**Internal evidence.** Asserted without data. In Fig. 9b the 4×10^5 loop (peak about 1.7 kV, as at 4×10^4) has not completed switching when the voltage turns round: the zero crossing sits at the peak and saturation is reached on the falling flank. On a linear ramp the peak cannot change the response before it is reached, but here the reading falls at the turnaround.

**Literature.** None cited.

**Alternatives.** The authors can reply that the ramp up to the peak is the same for any peak. That does not show that a coercive field read at the turnaround is independent of it. The paper reports that this loop is distorted (p.17), without tying this to amplitude.

**Standard practice.** P-17: an amplitude series at fixed ramp rate.

**Strongest reading.** Peak voltage does not affect the response before the peak, and is unimportant once switching is complete on the rising flank. The fastest measurement does not meet that condition.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 9a, b; p.16
- **Would settle it:** An amplitude series at 4×10^5 kV/(mm s).
- **Summary:** Asserted without an amplitude series; the fastest loop turns round while still switching, so independence cannot be assumed.

### C-04: Single power law over five orders of magnitude

**Claim (verbatim).** "Together with bulk data, the coercive field follows a single power law of the ramp rate over five orders of magnitude" (Abstract; p.17, Fig. 9d)

**Internal evidence.** A fit of digitised Fig. 9d points reproduces α = 0.112 and stays at 0.115 without the 4×10^5 point. Fitting bulk alone gives 0.132 and predicts 37.5 kV/mm at 4×10^4, 13–21 % above the TFLN points; TFLN subsets give 0.095–0.129. The data do not overlap (none between 5×10^2 and 4×10^3; the paper states this on p.18, but not in the abstract or conclusion), and only 4×10^4 and 1×10^5 are unaffected by setup limits.

**Literature.** Bulk data are from ref. 107 [C-001], whose abstract gives 11–21 kV/mm.

**Alternatives.** Two data sets with different cut, electrodes and field estimate (E = U/d) can fall near one line by partial cancellation of offsets.

**Standard practice.** P-3, P-14: fit weighting, E_C uncertainties and subset sensitivity are not reported; P-18: waiting time and history are not matched.

**Strongest reading.** Bulk and TFLN data are compatible with a common slope of about 0.1–0.13, to within roughly 20 % in field.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 9d, p.18; C-001
- **Would settle it:** TFLN data between 10^2 and 10^4 kV/(mm s), overlapping the bulk range.
- **Summary:** A common trend is plausible; a single law over five decades is not tested.

### C-05: Exponent within the congruent-LN range

**Claim (verbatim).** "…yields α = 0.11 ± 0.01. This value lies within the range of 0.1–0.3 reported for congruent bulk LN" (p.17)

**Internal evidence.** The fitted α is compared with 0.1–0.3 for congruent bulk LN.

**Literature.** The abstracts of the three cited works report a MgO-doped stoichiometric lithium tantalate crystal [C-003], a theory of hysteresis loops naming no material [C-004] and triglycine sulphate [C-005]. None gives a congruent-LN exponent.

**Alternatives.** The range may exist elsewhere; this review does not say it is wrong.

**Standard practice.** P-11: a comparison needs a source for the compared range. The ±0.01 also understates the subset spread (0.095–0.13).

**Strongest reading.** α ≈ 0.11 is of the size common for ferroelectric coercive-field scaling; the stated congruent-LN range is not supported by these sources.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-004; C-005; paper: p.17
- **Would settle it:** Cite a measurement of α on congruent LN.
- **Summary:** The cited works concern other materials or theory.

### C-06: No exponent reported for MgO bulk LN or TFLN

**Claim (verbatim).** "to our knowledge, no values have been reported for MgO-doped bulk LN or TFLN so far." (p.17)

**Internal evidence.** Asserted as 'to our knowledge'.

**Literature.** Ref. 93, cited by the paper, reports a power-law dependence of E_c on frequency with exponent 0.253 for +E_c in 43 nm Y-36 LN films [C-006]. The full text of ref. 107 on bulk MgO:LN was not reachable.

**Alternatives.** The authors may mean MgO-doped x-cut films only.

**Standard practice.** P-11.

**Strongest reading.** No exponent for MgO-doped x-cut TFLN was found; exponents for another thin-film LN exist.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; paper: p.17
- **Would settle it:** State the scope as MgO-doped x-cut TFLN and compare with ref. 93.
- **Summary:** A thin-film LN exponent is reported in the paper's own ref. 93.

### C-07: Dynamics, not intrinsic film properties

**Claim (verbatim).** "showing that the high fields are dominated by switching dynamics rather than by intrinsic thin-film properties." (Abstract; pp.18, 20)

**Internal evidence.** TFLN fits alone extrapolate to 8.8–12.5 kV/mm at 1.8 kV/(mm s), depending on the points used, against 10.7 kV/mm measured on the bulk crystal. That is real support, and the bulk-only fit predicts more, not less, than the film values, so no subset tried shows a large film excess. The paper states the rate gap and geometry terms (p.18); the abstract does not. The extrapolation spans four decades from about one decade of reliable data.

**Literature.** The ramp-rate dependence of bulk MgO:LN is reported in ref. 107 [C-001]. The long-pulse poling results of refs. 61 and 62 are congruent films and recipes, not coercive fields.

**Alternatives.** A film-specific offset of either sign of order 20 % cannot be excluded given E = U/d, geometry and the gap in rates. The fit sets the quasi-static term to zero.

**Standard practice.** P-5: the decisive control is TFLN at bulk-like ramp rates.

**Strongest reading.** Most of the difference between TFLN fields and slow-ramp bulk fields can be explained by ramp rate; no large intrinsic thin-film excess is required.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 9d, p.18; C-001
- **Would settle it:** A TFLN measurement near 10–100 kV/(mm s), or a bulk crystal measured at 4×10^4.
- **Summary:** The direction is well supported; the quantitative separation rests on extrapolation.

### C-08: Fitted curve as a practical lower bound

**Claim (verbatim).** "Almost all of them lie on or above the fitted curve. … The fitted curve thus provides a practical lower bound for the field required for poling typical TFLN at a given ramp rate." (p.18, Fig. 9d)

**Internal evidence.** In Fig. 9d two recipes (about 25 kV/mm at 1×10^5 and 1.36×10^5) lie some 30 % below the curve (about 35–37 kV/mm there). The paper acknowledges them and offers explanations.

**Literature.** Recipe values are from Table I.

**Alternatives.** The explanations offered (long tail, thin film, temperature) are not tested; one is inconsistent with Table I (C-09). Several plotted values are upper limits ('≤'), which also weakens reading them as above the line.

**Standard practice.** P-11.

**Strongest reading.** Most listed MgO recipes with a ramp rate apply peak fields at or above the fitted curve. The paper's wording ('Almost all', 'typical TFLN') and its account of the two exceptions (p.18) allow this, not a demonstrated bound.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9d, Table I, p.18
- **Would settle it:** Drop 'lower bound' or restrict it with stated, tested conditions.
- **Summary:** Most recipes lie on or above the curve, but two succeed well below it, so no lower bound is shown.

### C-09: Elevated temperature explains the low Yawen point

**Check.** Table I lists two ridge-waveguide recipes from ref. 75: about 25 kV/mm without cladding, with no temperature stated, and about 40 kV/mm through cladding at 250–300 °C. The point below the curve is the 25 kV/mm one; the one listed as heated lies above it. Table I does not say that the uncladded recipe was at room temperature, and ref. 75 (titled as poling at elevated temperature) was not opened.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. 9d, p.18
- **Would settle it:** Check ref. 75 for the temperature of each recipe.
- **Summary:** Table I gives a raised temperature only for the recipe above the curve, so the explanation is not shown.

### C-10: Bulk coercive-field range and its sources

**Check.** The abstract of ref. 107 [C-001] gives 11–21 kV/mm for bulk MgO:LN depending on ramp speed, outside the 4.5–10 kV/mm it is cited for here (and for 4.5 kV/mm on p.19). The range may rest on refs. 45, 54 and 121, which were not confirmed for these numbers. The paper's own bulk value is 10.7 kV/mm, and the ref. 107 points plotted in Fig. 9d all lie above 10 kV/mm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: p.11, p.19, Fig. 9d
- **Would settle it:** Give the ramp rate with each bulk value and cite each source for its own number.
- **Summary:** Ref. 107 reports higher, rate-dependent values than those it is cited for.

## Group C summary

- Verdicts: 1 Supported, 6 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-07
- Registry changes made in this phase: added C-10
