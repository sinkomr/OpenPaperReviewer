# Phase 3: Group B, Comb observations

### B-01: Comb emerges near the sum frequency

**Claim (verbatim).** "As ωd approaches the sum of the independently measured linear-response eigenfrequencies, ωd ≈ ω+ + ω− , the spectral response near both modes increases sharply and regularly spaced peaks emerge" (p. 3; Figs. 2a, 3a)

**Internal evidence.** Fig. 3a upper panel shows dense equidistant lines; Fig. 3b shows the locked state up to 30.48 kHz. The onset is not plotted: the range stops at 30.48 kHz, below ω++ω− = 30.97 kHz.

**Literature.** Phononic combs from mode mixing are established [C-002].

**Alternatives.** Readout nonlinearity (Gaussian spot) creates harmonics and intermodulation lines of any large motion; it cannot create the lock Ω++Ω− = ωd but can add teeth. No test separates it from mechanical mixing.

**Standard practice.** P-3, P-9: a low-amplitude or second-detector check would be normal.

**Strongest reading.** A regular multi-line spectrum exists in the sum-locked interval.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Summary:** Fig. 3a shows regularly spaced lines under drive near 30–30.5 kHz; the onset itself is above the plotted range.

### B-02: Sum of carriers locks to the drive

**Claim (verbatim).** "Over a finite interval of the sweep, their sum tracks the drive frequency within experimental resolution, Ω+ + Ω− = ωd , whereas outside this interval, Ω± return toward ω±" (p. 3; Fig. 3b)

**Internal evidence.** Fig. 3b: Δω = 0 from 30.03 to 30.49 kHz; below it ≈ −0.96 kHz, which equals ωd − (ω++ω−) = 30.0 − 30.97 = −0.97 kHz. The two agree.

**Literature.** Sum-frequency parametric resonance is standard.

**Alternatives.** A lock is expected for any sum-frequency parametric process; it would not arise for two free modes.

**Standard practice.** P-6.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** Δω is zero above 30.03 kHz and −0.96 kHz below, matching 30.0 − 30.97.

### B-03: Comb spacing varies continuously with drive

**Claim (verbatim).** "The additional spectral peaks form regularly spaced sequences with spacing ωcomb ≡ |Ω+ − Ω− |, which varies continuously during the sweep." (p. 3; Fig. 3a,c)

**Internal evidence.** From Fig. 3c the spacing runs from 30.08/15 = 2.005 to 30.49/16 = 1.906 kHz, a 5 % tuning; the upper value equals ω+−ω− = 1.91 kHz.

**Literature.** —

**Alternatives.** —

**Standard practice.** P-6.

**Strongest reading.** Tunable by about 5 % over the plotted sweep.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a,c
- **Summary:** ωd/ωcomb runs from 15.0 to 16.0, so spacing changes smoothly from about 2.00 to 1.91 kHz.

### B-04: Linear ratio with slope changes at rationals

**Claim (verbatim).** "the ratio ωd /ωcomb increases approximately linearly with ωd , while weak slope changes occur near several rational frequency ratios marked in Fig. 3(c)." (p. 3; Fig. 3c)

**Internal evidence.** The linear rise is evident. Point spacing in the ratio is ≈0.025 and marked values are spaced 0.07–0.17; no fit or residual shows slope changes.

**Literature.** —

**Alternatives.** Point scatter, or choosing fractions after seeing the data.

**Standard practice.** P-7: a residual plot with a selection rule.

**Strongest reading.** Approximately linear, with a clear plateau at 15.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Would settle it:** Plot residuals from a linear fit with the extraction uncertainty.
- **Summary:** The linear trend is clear; slope changes at five chosen rationals are not tested.

### B-05: Plateau at ratio 15

**Check.** Fig. 3c shows the ratio at 15.0 over roughly 30.04–30.10 kHz, consistent with 70 Hz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Summary:** Points sit at 15.0 from about 30.04 to 30.10 kHz.

### B-06: Fine structure at half the spacing

**Claim (verbatim).** "additional spectral peaks emerge between neighboring primary-comb teeth, producing a finer spacing of approximately ωcomb /2 ≈ 2π × 1 kHz" (p. 3; Figs. 2b, 3a)

**Internal evidence.** Fig. 3a shows extra lines appearing at low ωd; Fig. 4b (blue) has lines near multiples of 1.0 kHz; Fig. 2b has about 1.0 kHz spacing (its frequency-axis problem is B-08).

**Literature.** —

**Alternatives.** Period doubling from another mode, readout intermodulation; see C-07.

**Standard practice.** P-9.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; paper: Fig. 4b
- **Summary:** Lines at about 1 kHz spacing appear below 30.09 kHz in Fig. 3a and in Fig. 4b.

### B-07: More than 60 resolved teeth

**Claim (verbatim).** "The resulting spectrum contains more than 60 resolved, evenly spaced teeth above the noise floor." (p. 3; Fig. 2b)

**Internal evidence.** Fig. 2b spans 2–50 kHz; (50 − 2)/0.996 ≈ 48 grid positions, and about 46 of them carry a line in the PDF's plotted data. Fig. 3a extends to 100 kHz and shows further lines, so more than 60 is plausible but is not shown as one counted spectrum; no detection threshold is given.

**Literature.** —

**Alternatives.** —

**Standard practice.** P-4: state the threshold and range.

**Strongest reading.** About 48 teeth below 50 kHz, with more above.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** Show the 0–100 kHz spectrum at 30.06 kHz with the counting threshold.
- **Summary:** The cited panel spans 2–50 kHz, which holds about 48 teeth at 1 kHz spacing.

### B-08: Fig. 2b as the spectrum at 30.06 kHz

**Claim (verbatim).** "Photon-count-rate spectrum for the same drive power at ωd /2π = 30.06 kHz during the downward sweep in Fig. 3." (Fig. 2b caption)

**Internal evidence.** Read from the line data in the PDF, with the axis ticks checked (10–50 kHz evenly spaced): the 22 strong narrow lines from 9.76 to 48.60 kHz fit 0.80 + n × 0.995 kHz (residuals ≤ 0.06 kHz). A comb locked to 30.06 kHz at ratio 15 needs multiples of ωd/30 = 1.002 kHz and a line at 30.06 kHz; nothing stands above the floor there (nearest strong line 30.67 kHz), while Fig. 3a shows a drive line. No single shift repairs this: the best one (0.6 kHz) still leaves up to 0.15 kHz. An axis calibration with both an offset and about 0.7 % scale error would roughly restore it, as would another acquisition; the paper does not say which.

**Literature.** —

**Alternatives.** An axis-calibration slip in making the panel (the strongest defence); data taken at another drive or run. The fine structure itself appears at integer-kHz positions in the lower rows of Fig. 3a and in Fig. 4b (blue), so the comb does not depend on this panel.

**Standard practice.** P-6, P-9.

**Strongest reading.** A dense spectrum spaced about 1 kHz exists; this panel does not show it at the frequencies its caption implies.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b; paper: Fig. 3a,c; paper: Fig. 4b
- **Would settle it:** Replot Fig. 2b from the raw data with its drive line marked.
- **Summary:** No line at 30.06 kHz and the grid does not match a comb locked to that drive; Figs. 3a and 4b still show the structure, so a replot suffices.

### B-09: Primary-comb spectrum in Fig. 2a

**Claim (verbatim).** "We refer to this initial comb state, associated predominantly with the x-like and y-like modes, as the primary comb" (p. 3; Fig. 2a)

**Internal evidence.** Fig. 2a's strong teeth are spaced 1.52 kHz (14.16, 15.68, 17.20, 18.73, 20.25 kHz). In the plotted window of Fig. 3c (30.0–30.49 kHz) the spacing is 1.91–2.00 kHz. The panel's ωd is not stated; the sweep starts well above this window (p. 3), so the panel may come from there, but nothing shows it.

**Literature.** —

**Alternatives.** Different drive frequency, field or cooldown.

**Standard practice.** P-6, P-7.

**Strongest reading.** A regular comb is shown; its relation to the Fig. 3 sweep is not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; paper: Fig. 3c
- **Would settle it:** State ωd and the run for Fig. 2a.
- **Summary:** Fig. 2a's 1.52 kHz spacing differs from the 1.9–2.0 kHz of the plotted sweep window, and its drive frequency is not given.

### B-10: Rectangular spatial envelope

**Check.** Consistent with two incommensurate near-orthogonal motions; the inset has no scale bar.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a inset
- **Summary:** The inset shows a filled, roughly rectangular distribution.

### B-11: Comb ends below 30.03 kHz

**Check.** Shown in Fig. 3a (lowest rows) and 3b.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a,b
- **Summary:** Fig. 3b jumps to the unlocked value and Fig. 3a's lines disappear.

## Group B summary

- Verdicts: 7 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
