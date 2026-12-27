# Group C scrutiny

### C-01: two timescales at (1 2 0), 100 K

**Internal evidence.** Fig. 4(e-g) show a step near 10-20 s, a plateau, and a later fall. The slow times (about 1000-3000 s, Fig. 4i) reach or exceed the 1800 s record, so they rest on the assumed baseline of 1. SM Fig. 7 gives contrasts g2-1 of only 0.003-0.012 and, for the outer ROIs, curves that have not clearly reached 1. The same paper finds (3 2 -4) nearly static at 170-190 K (C-04), hotter than 100 K. With lambda=1.105 A, distance 1.5 m and a 50 um beam, the speckle size lambda*D/d is about 3.3 um against 75 um pixels (about 500 speckles per pixel), for an expected contrast of order 0.002 if the beam size is the coherent illuminated size (assumption).

**Literature.** [C-004] shows two timescales for an antiferromagnet by XPCS and reports checking a static lattice speckle pattern over 5 h.

**Alternatives.** Beam or sample drift, cryostat vibration, a background-subtraction residue, or beam heating would each decorrelate on 10-1000 s; no static reference or two-time map excludes them (P-23).

**Strongest reading.** The ROI intensity autocorrelation at 100 K falls in two stages; that the stages are two magnetic domain processes is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(e-g,i), SM Fig. 7, Sec. II; C-004
- **Would settle it:** Repeat with a structural Bragg reflection as static reference, two-time correlation maps and a longer record.
- **Summary:** Two-step decay is plotted, but stability, speckle resolution and baseline are not established.

### C-02: fast weight grows from Q1 to Q3

**Check.** The fitted fast weights in Fig. 4(e-g) rise from about 0.2 through 0.5 to 0.6, as stated. In Q1 the fast part remains a minority. Whether the decay itself is magnetic is judged in C-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(e-g)
- **Summary:** The fitted weights change as described.

### C-03: slow is 3D, fast is 2D

**Internal evidence.** The three ROIs are adjacent detector windows a few pixels wide on one rocking position; each contains both fitted components (Fig. 4c). The paper itself calls the assignment 'highly suggestive rather than definitive' (Sec. IV.C.1).

**Alternatives.** A gradient of intensity or background across the peak changes the weight of any fast noise-like term.

**Strongest reading.** The fast weight is larger on the side where the broader component is relatively stronger.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Fig. 4(c,d); Sec. IV.C.1
- **Would settle it:** XPCS at rocking angles where only one component diffracts.
- **Summary:** A correlation with ROI position only; the paper states the limitation.

### C-04: (3 2 -4) static at 170-190 K

**Check.** SM Fig. 9(a-c) show g2 nearly flat to about 1000 s, with a small fall at the longest lags.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: SM Fig. 9(a-c)
- **Summary:** The raw g2 curves are nearly flat.

### C-05: complete decorrelation at 190-200 K

**Internal evidence.** SM Fig. 9(d) shows g2 at 200 K falling from 1.0936 to 1.0847, so g2-1 keeps about 90 % of its initial value; at 210 K (1.0846 to 1.0728) 86 % is kept. The printed 'Beta' is exactly g2(1) minus the printed g2(infinity) (0.008862), so |F|^2 in SM Fig. 11 describes only the part that decays. At 190 K there is only a small late fall (Fig. 9(c), about 20 % of the excess).

**Defence.** The plotted curves at 200-220 K level off at their ends (SM Fig. 9(d-g)), and the main text uses unity only where there is no plateau (Sec. IV.C). Taking the plateau as the baseline is then consistent with the stated rule. It does not rescue this claim: a plateau at 1.085 means that most of the correlation persists, which is incomplete decorrelation. The plotted lags at 200 K also stop near 500 s although each series lasted 30 min (Sec. II), so what happens later is not shown.

**Strongest reading.** About a tenth of the excess correlation at 200 K decays within a few hundred seconds and then appears to level off.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SM Fig. 9(c,d), SM Fig. 11, Sec. IV.C
- **Would settle it:** g2 over the full record and longer ones, with an independently measured contrast and baseline.
- **Summary:** The raw g2 keeps about 90 % of its excess at 200 K; only the minority part that decays reaches zero.

### C-06: exponent 1.7-2.1 at (3 2 -4)

**Internal evidence.** SM Fig. 11 fits the decaying part, rescaled between g2(1) and the value where each plotted curve ends, with baseline fixed at 0. The curves do level off (SM Fig. 9(d-g)), and the falls at 210-220 K are visibly much steeper than a simple exponential, which would spread from 10 % to 90 % over a factor of about 20 in lag, against about 4 in these data (read). The exponent values depend on the plateau taken from curves that stop at different lags. At 200 K the early points rise roughly linearly and the fit misses them. Quoted errors of about 0.02 are fit errors only. At 215 K the printed g2(1)=1.006483 and g2(inf)=1.003855 disagree with the plotted curve (about 1.0094 and 1.0056).

**Alternatives.** Drift can also steepen a decay; no static reference.

**Strongest reading.** The part of the (3 2 -4) correlation that decays in the plotted windows falls more steeply than exponential, with fitted exponents 1.7-2.1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: SM Figs. 9 and 11
- **Would settle it:** Refit over the full record with a measured baseline and a static reference.
- **Summary:** Steep partial decays are visible; exponent values describe a minority part with a plateau chosen from truncated curves.

### C-07: compressed-exponential relaxation

**Internal evidence.** For (3 2 -4) see C-06: the decaying part is steeper than exponential. For (1 2 0) at 100 K the fitted exponents are 1.3-2.4 with error bars reaching 3.1 (Fig. 4(j)), and the slow ones rest on a baseline assumed to be 1 for a decay that ends at or beyond the record. At 200 K, SM Fig. 6 prints exponents 3.5+/-1.4 and 1.88+/-1.88, and Q1 has amplitudes summing to 0.58 and a slow time of exactly 2000.000 s, apparently a bound, so the stated form a+(1-a) was not the one fitted.

**Defence.** The steep shape is visible without any fit: in SM Fig. 9(g), and in the central region of SM Fig. 8, where g2 changes little to about 500 s and then falls quickly. The forced zero does not create it.

**Alternatives.** Drift or motion of the beam on the sample can also make decays steeper than exponential (judgement). No static reference is reported, so the shape is not secured as a property of the magnetic fluctuations.

**Strongest reading.** Several measured correlation curves fall in part more steeply than a simple exponential; exponent values and their magnetic origin are not secured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-06
- **Basis:** paper: SM Figs. 6, 8, 9, 11; Fig. 4(j)
- **Would settle it:** Long records with a static-reference control and fits with a measured baseline.
- **Summary:** Steep partial decays are visible in raw g2; exponents depend on baselines, and instrumental origins are not excluded.

### C-08: critical slowing down toward 225 K

**Internal evidence.** The fitted times are 217.5, 361.3, 399.7 and 658.5 s at 200-220 K (SM Fig. 11). The raw curves show the same direction: the fall sits at longer lags at 220 K than at 200 K (SM Fig. 9(d,g)). But the fraction of the excess that falls changes from about 10 % (200 K) to 14, 40 and 72 % (220 K), so the four times do not describe the same share of the signal. The plotted curves stop at about 500, 800, 900 and 1400 s although each series lasted 30 min (Sec. II), unexplained, and tau is 0.42-0.45 of the plotted range each time.

**Defence.** The curves level off before they stop, so the plateau-based times are consistent with the paper's baseline rule (Sec. IV.C). This answers the objection that the baseline of 1 should have been used, under which the trend would have no meaning as a relaxation time.

**Alternatives.** Drift, or a second decay beyond the plotted lags. No static reference.

**Standard practice.** Equal lag ranges, a measured baseline and a critical-scaling test (P-24).

**Strongest reading.** The time of the partial decay seen in the plotted (3 2 -4) curves increases from 200 to 220 K; that this is critical slowing down of the magnetic fluctuations is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SM Figs. 9 and 11; Sec. II; Sec. IV.C
- **Would settle it:** Equal, full lag ranges at 200-225 K with a static reference and a scaling test against T3D.
- **Summary:** The partial decay lengthens on warming, but it covers a changing fraction of the signal in curves cut at different lags.

### C-09: (3 2 -4) comparable to 3D (1 2 0)

**Internal evidence.** The values compared are at 200-220 K for (3 2 -4) (tau 220-660 s) and at 100 K for (1 2 0) (slow tau about 1000-3000 s), so temperatures do not overlap, and tau differs by up to an order of magnitude.

**Strongest reading.** Both sets of fitted times are of order 100-1000 s or longer.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(i)
- **Would settle it:** Both reflections measured at the same temperatures.
- **Summary:** Compared values come from non-overlapping temperatures.

### C-10: Q dependence above 200 K

**Check.** SM Fig. 6(a) and (f) show the fitted 3D part weaker relative to the 2D part toward higher pixel number, and very small at 205 K. This is a statement about the static decomposition, which holds as fitted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: SM Fig. 6(a,f)
- **Summary:** The fitted profiles show the described weighting.

### C-11: multi-component fluctuations resolved at 205 K

**Internal evidence.** SM Fig. 6(j) is g2 scattered about 1.000 with no visible decay. The printed fit has a=0.0038+/-0.0021, b=0.0005+/-0.0002, slow time 2000+/-2893 s and exponent 3.0+/-14.5.

**Strongest reading.** No correlation above noise is resolved.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM Fig. 6(j)
- **Would settle it:** Higher-count data with visible contrast.
- **Summary:** The plotted curve is flat noise and the fit parameters are unconstrained.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-07, C-08 (D-01, D-02, D-05)
- Registry changes made in this phase: none
