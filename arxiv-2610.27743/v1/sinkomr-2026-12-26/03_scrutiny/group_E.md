# Group E: added noise

### E-03: calibration of N_rest

**Claim (verbatim).** See registry (p. 5).

**Internal evidence.** The description is incomplete. Supplement III.A says the losses of the PCB and cryogenic components "were measured independently" and that cable losses "were estimated from manufacturer data and extrapolated to cryogenic temperatures"; the split is not given. Eq. S21 refers the noise to the 50 Ω source plane, the main text to the SPA input plane; the paper does not say these coincide. The supplement says the N_rest uncertainty includes the Y-factor fit and the loss correction, and Fig. 4(c) propagates it, but no value of N_rest, L_line, T_MXC, the source temperatures or that uncertainty is given.

**Literature.** [C-010], a cited source for this kind of measurement, calibrates its chain with a shot-noise tunnel junction.

**Alternatives.** A loss error at 20–25 GHz moves every noise value in the same direction.

**Standard practice.** A calibrated source switched in at the device input plane, or a measured line loss with stated uncertainty, and a Y-factor plot (P-11).

**Strongest reading.** A Y-factor calibration was made and corrected with a partly modelled line loss; its accuracy is not known from the paper.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4–5; supplement III.A
- **Would settle it:** the N_rest curve with its loss budget and uncertainty, with one consistent reference plane.
- **Summary:** Line loss partly measured, partly modelled; reference planes unclear; no values or uncertainty figure.

### E-04: gain-sweep extraction

**Claim (verbatim).** See registry (p. 4).

**Internal evidence.** The algebra is right: from the stated N_off and N_on, b = H_off(N_sig + N_add)/N_off and a = (N_rest − N_add)/N_off. It follows that a = 1 − b/H_off ≤ 1 − b. This review fitted the points of Fig. 4(a) from a 600 dpi render: a = 0.985 (scatter error 0.0013), b = 0.0288, so a + b = 1.014, while the model requires a ≤ 0.971. Possible causes: G_rel (undefined) differs from G by at least 1.4%, or the model's (H_off G − 1) N_add term, which does not return N_off at G = 1, is inexact. Neither moves the intercept b, so N_add is unaffected.

**Literature.** The method of comparing gain and SNR improvement appears in [C-010].

**Alternatives.** Reading error; the tick positions are exact to about a pixel, so it is unlikely to explain 1.4%.

**Standard practice.** Define G_rel and give H_off for the plotted point.

**Strongest reading.** The intercept gives N_add under the stated assumptions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 4(a)
- **Would settle it:** the fitted a, b, H_off and definition of G_rel.
- **Summary:** The intercept method holds; the plotted slope does not match the stated model.

### E-01: 0.73 quanta, 20–22 GHz

**Claim (verbatim).** See registry (abstract).

**Internal evidence.** Digitising Fig. 4(c) gives 26 points from 20 to 22 GHz with mean 0.73 and standard deviation 0.14, reproducing the paper. The absolute value is another matter. N_add + N_sig = b (N_sig + N_rest)/H_off, so it scales with N_rest + 1/2: a 0.5 dB error in the chain calibration changes N_add by about ±0.14 quanta and 1 dB by +0.32/−0.25. The drawn error bars, mostly hidden inside the markers (below about 0.1 quanta), imply a few per cent on N_rest; the supplement says they include its uncertainty, but gives no budget (E-03). One point near 20.65 GHz reads 0.4, below the 0.5 limit by about the bar size. The window also matters: all 7–3 points average about 0.88 and all points of both branches about 1.27, with a maximum of 4.2. The paper says the absolute values are subject to systematics (p. 5), but the abstract quotes the number without any.

**Literature.** Cited K-band devices give similar or higher values: [C-001] about two photons, stated as conservative (about 1.1 after cable-loss correction); [C-002] at most 1.4 quanta, 0.7 at its nominal loss estimate; [C-004] about 0.6 quanta at one resonance. So 0.73 is not anomalous, but other devices cannot calibrate this chain.

**Alternatives.** Underestimated chain loss, pump-induced change of the chain, or H_off error.

**Standard practice.** Absolute calibration with systematic uncertainty (P-11, P-2).

**Strongest reading.** Under the authors' calibration, the 7–3 average over 20–22 GHz is 0.73 quanta, with an unquantified common systematic of plausibly a few tenths.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: Fig. 4(c), p. 4–5, supplement III
- **Would settle it:** a calibration with a source at the SPA input, or a full N_rest uncertainty budget.
- **Summary:** The average reproduces from the figure; its absolute accuracy is not established.

### E-02: 1.83 ± 0.91 quanta, 22–25 GHz

**Check.** The 17 points of Fig. 4(c) in that window give 1.83 and 0.91, matching. The same calibration limits apply, and the three 8–2 points below 22 GHz (2.4–3.4) lie outside the window.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: Fig. 4(c)
- **Would settle it:** as E-01.
- **Summary:** Reproduces from the figure; absolute scale unestablished.

### E-05: near-quantum-limited at selected points

**Claim (verbatim).** See registry (conclusion).

**Internal evidence.** Much of the 7–3 branch lies between 0.5 and 1 quantum. Even a 1 dB calibration error would leave the better points below about 1.3 quanta. The claim is limited to "selected operating points".

**Literature.** The limit of 1/2 quantum is standard.

**Alternatives.** A larger (2 dB or more) calibration error would weaken it; nothing suggests one.

**Standard practice.** As E-03.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Holds at the better 7–3 points under plausible calibration error.

## Group E summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-03
- Registry changes made in this phase: none
