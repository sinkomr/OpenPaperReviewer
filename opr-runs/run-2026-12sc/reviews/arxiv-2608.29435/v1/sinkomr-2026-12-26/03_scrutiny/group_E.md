# Group E: Model

### E-01: Agreement between the model and the measured spectrum

**Claim (verbatim).** "we show agreement between the Kerr non-linear oscillator model and the measured transmission spectrum" (Abstract)

**Internal evidence.** Fig. 4(c) reproduces the jump pump frequency (model 5.62587 GHz, data about 5.62586 GHz), the tracking of the two features and the growth of gain, with a −5 dB offset. Running Eqs. 3–6 with the caption's parameters (my calculation) shows where it fails: near the jump the model signal dip is only about 0.5 dB below baseline, while Fig. 4(b) shows it 10–15 dB below; at 15 dB peak gain the model −3 dB width is about 165 kHz against 316 kHz measured. The fading of the dip is visible in Fig. 4(c) against Fig. 4(a). No residuals or overlaid line cuts are given.

**Literature.** Eqs. 2–5 follow the standard Kerr-cavity treatment [C-001, C-002]; [C-002] also reports quantitative mismatches in the switching region.

**Alternatives.** Extra pump-dependent loss, which the paper's own 'increase in the linewidth' suggests, could explain the broader data; raising the loss in the same model narrows the gain feature and does not fix it (the Fig. 1(d) linewidths, κint/2π = 76 and κext/2π = 125 kHz, give 76 kHz width at 15 dB).

**Standard practice.** Overlay measured and model line cuts with the same parameters (P-4).

**Strongest reading.** The Kerr model reproduces the jump location and the qualitative shape of the pumped spectrum; it does not reproduce the signal-dip depth or gain bandwidth at the operating point.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(a)–(c), Fig. 4 caption
- **Would settle it:** Model and data line cuts at several pump frequencies, with a fitted pump-dependent loss if needed.
- **Summary:** Qualitative agreement only; dip depth and bandwidth disagree.

### E-02: Quantitative reproduction

**Claim (verbatim).** "The measured responses are quantitatively reproduced by the established theoretical framework for driven Kerr nonlinear oscillators" (Sec. 1)

**Internal evidence.** Sec. 3.3 itself claims only 'the same qualitative features'. At the maximum-gain point the model with the paper's parameters gives a signal dip of about 0.5 dB against 10–15 dB in Fig. 4(b), and about half the measured bandwidth at equal gain (see E-01).

**Literature.** No outside source is needed.

**Alternatives.** A different parameter set might do better; the paper gives no other set, and the caption's set is the one claimed to apply.

**Standard practice.** Residuals or overlays (P-4).

**Strongest reading.** The low-power Stark-shift data are fitted quantitatively (B-04); the gain-regime spectra are reproduced qualitatively.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(a)–(c); Sec. 3.3
- **Would settle it:** An overlay at matched pump frequency showing agreement within stated uncertainties.
- **Summary:** The paper's own figures differ by large factors at the operating point.

### E-03: Linearised signal and idler frequencies

**Check.** I re-derived det(iΩI − M) = 0 from Eq. 2: Ω = iκ/2 ± √((Δp − Knc)(Δp − 3Knc)), as Eq. 5 states and as [C-002] gives. The text writes 'k' for κ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Derivation checks.

### E-04: Initial estimate of nc

**Check.** The paper writes nc = Q²Pp/(πħf0²Qext) citing [33]. The source [C-006], Eq. 1, gives ⟨n⟩ = 2Q²P/(ħQcωr²), which equals Q²P/(πhf²Qc), with Planck's h, not ħ. As printed the guess is 2π too large. It only seeds an iteration.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-006; paper: Sec. 3.1
- **Would settle it:** Correct the formula.
- **Summary:** ħ written where h is needed.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
