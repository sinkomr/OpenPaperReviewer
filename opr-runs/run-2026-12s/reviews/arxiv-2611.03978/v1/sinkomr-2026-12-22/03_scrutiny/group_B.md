# Group B: Tip-height dependence and decay rate

### B-01: Exponential tip-height dependence

**Claim (verbatim).** "the differential conductance approximately follows an exponential dependence on tip–sample separation" (p.5)

**Internal evidence.** Fig. 2a shows 13 distinct curves between 0 and -140 pm but not their z positions. **If** they are equally spaced, ln G at -22 mV (±2 mV average, extracted from the vector paths) rises by 0.49, 0.42, 0.43, 0.47, 0.68, 0.30, 0.38, 0.36, 0.27, 0.23, 0.21, 0.26 per step: the local slope is about half as large at the closest heights as at the farthest, so κN would depend on the window. If the steps are unequal this says nothing.

**Standard practice.** z values, fit window and residuals (P-13).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, p.6
- **Would settle it:** The z list and ln G(z) with fit residuals at several biases.
- **Summary:** The test is in Fig. S6; Fig. 2a gives no z values to check it.

### B-02: Andreev scaling in weak transmission

**Claim (verbatim).** "In the weak-transmission limit, the Andreev conductance scales approximately as the square of the normal-state tunneling conductance" (p.6)

**Check.** For a normal–superconductor contact at zero energy each channel gives G = (4e²/h) τ²/(2−τ)² [C-010], which scales as τ² for small τ, so κA = 2κN [C-005]. Whether the data are in this limit is a separate question (B-07).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-005; C-010
- **Summary:** Standard result: Andreev is a two-electron process.

### B-03: Method separates processes

**Claim (verbatim).** "the dependence of the tunneling conductance on tip–sample separation allows us to distinguish conventional quasiparticle tunneling from Andreev reflection, providing information that cannot be extracted from the spectral lineshape alone.29-32" (p.3)

**Check.** [30] and [32] use κ/κN to identify Andreev processes [C-005, C-007]; [31] shows κ is a conductance-weighted average [C-006]. The separation is in principle; it is model-dependent near contact and for sign-changing gaps (see B-07).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-005; C-006; C-007
- **Summary:** The cited works establish κ as a measure of the charge-transfer order.

### B-04: κ near unity above 13 meV

**Claim (verbatim).** "the normalized decay rate κ/κN remains close to unity above approximately 13 meV" (p.6, Fig. 2b)

**Check.** From the vector curve, median κ/κN for 13 ≤ |V| < 24.8 mV is 0.92 (range 0.79–1.07; the values above 1.02 are noise points beyond 22 mV). The departure reaches -0.2 near +24 mV, which is larger than several of the positive excesses read as Andreev weight at 6–13 mV (B-08).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Summary:** Plotted κ/κN lies between about 0.8 and 1.0 above 13 mV.

### B-05: Rise to nearly two

**Claim (verbatim).** "increases at lower energies, reaching nearly twice its normal-state value below approximately 6 meV." (p.6, Fig. 2b)

**Internal evidence.** Read from the vector curve: κ/κN exceeds 1.8 only for |V| ≤ 2.3 mV. It dips to 1.07 near +2.8 and 1.28 near -2.7 mV, is 1.45–1.75 at ±3.5–4, about 1.3 at ±4.5, 1.15–1.20 at ±5 and 1.13–1.16 at ±6. For 4 ≤ |V| < 6 mV the median is 1.18.

**Alternatives.** None needed: this is what the plotted curve shows.

**Strongest reading.** κ/κN rises to about 2–2.3 inside |V| ≈ 2 mV, with further structure up to about 5 mV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** Quote the bias range over which κ/κN is ≈2.
- **Summary:** κ/κN reaches about 2 only for |V| below about 2.3 mV, not throughout below 6 mV.

### B-06: κ constant near two below the gap

**Claim (verbatim).** "at small tip–sample separations, the conductance exhibits a nearly constant normalized decay rate κ/κN ≈ 2, consistent with Andreev reflection dominating the tunneling response." (p.6)

**Internal evidence.** The sentence refers to the strongly suppressed region below ~6 meV. Fig. 2b there is not constant: 2.0–2.45 (|V| ≲ 2), minima 1.07 (+2.8) and 1.28 (-2.7), maxima ≈1.72 (±3.5), then 1.3 → 1.15 (4.5–6). About a third of the |V| < 6 mV points are below 1.3.

**Literature.** Dips in κ/κN at conductance peaks, with peaks between them, occur for higher-order and resonant Andreev processes [C-007], so the oscillation may be physical; it is still not a constant ≈2, and it is not discussed.

**Alternatives.** The dips near ±3 mV nearly coincide with small conductance peaks near ±2.8 mV in Fig. 2a (top curve 0.87 µS against 0.21 µS at zero bias). **Strongest reading.** κ/κN ≈ 2 holds for |V| ≲ 2 mV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** Show κ(V) with error bars below 6 mV and account for the minima.
- **Summary:** The paper's own curve oscillates between about 1.1 and 2.3 below 6 mV.

### B-07: Andreev-dominated below 6 meV

**Claim (verbatim).** "Andreev-reflection-dominated tunneling below 6 meV" (Abstract; p.6; Fig. 2 caption)

**Internal evidence.** See B-05. In the authors' favour: over all |V| < 6 mV the median is 1.65, and κ/κN exceeds 1.5 (more than half Andreev) to ±2.5 mV and again at about ±3.3–4.1 mV. But the median is 1.18 at 4–6 mV, against 1.07 for 6–13 mV. There is no step at 6 mV (1.13–1.16 at ±6). By the weighted-average relation κ = κe Ge/G + κA GA/G [C-006], with κe ≈ κN and κA ≈ 2κN, κ/κN = 1.18 means an Andreev fraction of about 0.18: quasiparticles dominate there.

**Re-analysis (calculation).** 13 spectra taken from the vector paths of Fig. 2a, assumed equally spaced in z, fitting ln G against step. Fitting all 13 curves gives κ/κN ≈ 1.5 at |V| ≤ 2 mV, 1.1 at 4.5 mV; fitting only the closest six gives ≈2.2 and ≈1.4. At |V| ≤ 1 mV six of the 13 curves are at the zero line, so the value at the centre rests on the closer heights and depends on the fit window.

**Alternatives.** At the closest height GN ≈ 26 µS ≈ 0.34 G0, beyond the ≈0.1 G0 at which higher-order terms matter [C-006]; the weak-transmission reading is not automatically valid. The measured zero-bias conductance there is 0.21 µS; a single-channel s-wave junction with τ = 0.34 would give 2G0τ²/(2−τ)² ≈ 6.5 µS [C-010], about 30 times more. N equal channels would lower that roughly as 1/N. Multiple weak channels or suppression of lowest-order Andreev reflection by a sign-changing gap [C-007] would lower it; the paper addresses neither.

**Standard practice.** No above-Tc or normal-state control (P-4); fit window, noise floor and z values not in the main text (P-13); GN/G0 not discussed (P-14).

**Strongest reading.** Up to about ±4 mV, apart from dips near ±3 mV, the decay rate indicates mainly a two-electron process (κ≈2 within ±2.5 mV); from 4 to 6 mV it is mainly single-particle.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; C-006; C-007
- **Would settle it:** κ(V) with a stated noise floor and fit window, plus the same measurement above Tc.
- **Summary:** Andreev dominance extends to about ±4 mV with dips (κ≈2 only within ±2.5 mV); at 4–6 mV κ is near the quasiparticle value.

### B-08: Mixed tunneling 6–13 meV

**Claim (verbatim).** "mixed Andreev and quasiparticle tunneling between 6 and 13 meV" (Abstract; p.6-7)

**Internal evidence.** κ/κN falls smoothly from about 1.16 at 6 mV to about 1.0 near 11–12 mV and 0.92–0.99 at 13 mV (median 1.07 for 6–13). The excess is comparable to the deficit (down to 0.8) seen above 13 mV, where no second process is invoked. The faint error bars in Fig. 2b (about ±0.02 here) are smaller than the excess but are not defined. No uncertainty on κN or on the energy-dependent barrier is given. Neither boundary marks a break in slope that the paper quantifies.

**Alternatives.** Energy and position dependence of κN, fit-range dependence (stated by the paper, p.6), resonant processes.

**Strongest reading.** κ/κN is modestly above 1 between about 5 and 11 mV, compatible with a minor Andreev share (at most ~15 % if the weighted-average relation and κA = 2κN hold).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; C-006
- **Would settle it:** κ uncertainties including κN, and a criterion that defines the two boundaries.
- **Summary:** κ is only slightly above unity there, and the 6 and 13 mV boundaries are not features of the curve.

### B-09: Quasiparticle tunneling above 13 meV

**Claim (verbatim).** "predominantly quasiparticle tunneling above 13 meV" (Abstract; Fig. 2 caption)

**Check.** For |V| ≥ 13 mV the median κ/κN is 0.92, and it exceeds 1.02 only at noise points beyond 22 mV. This is consistent with single-particle tunneling. It does not by itself locate a gap, since κ is equally near 1 in much of 4–12 mV. 'Above 13' should not be read as 'only above 13'.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Summary:** κ/κN is at or below unity there, as expected for single-electron tunneling.

### B-10: Reproducibility of the κ scales

**Claim (verbatim).** "The characteristic energy scales and overall bias dependence of the normalized decay rate are reproduced at different surface locations and over different fitting intervals" (p.7)

**Check.** No second location or fit interval is shown in the main text; the number of locations, tips and films is not stated.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.6-7, p.12
- **Would settle it:** Figs. S7 and S8 with the location count.
- **Summary:** Both supporting figures are missing.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: B-07, B-08
- Registry changes made in this phase: none
