# Group C: ac susceptibility and dynamic scaling

Passages re-read: Sec. III C (p. 4); Fig. 3 (p. 4). Fig. 3(b) and 3(c) were cropped at 800 dpi; marker centres and the drawn lines were located by pixel position against the tick marks. Reading uncertainty: ±0.003 in log t, ±0.02 K in Tf.

Values used throughout this group, from Fig. 3:

- Fig. 3(c): Tf = 46.42, 46.60, 46.65, 46.70, 46.80, 47.00, 47.40 K for f = 1, 3, 10, 30, 100, 300, 999 Hz. The abscissa is 1/log10(f0/f) with f0 = 5 × 10¹² Hz.
- Fig. 3(b): log t = −1.685, −1.588, −1.550, −1.492, −1.461, −1.409, −1.334 for the same frequencies; drawn line of slope −8.6 and intercept −14.4.

### C-01: The χ′ maximum moves up with frequency

**Claim (verbatim).** "gradually shifts to higher temperature side with increase in frequency" (Sec. III C, p. 4)

**Internal evidence.** Fig. 3(a) shows seven χ′(T) curves that coincide above about 50 K and fan out below, with the maximum moving to the right and falling in height as f rises. Fig. 3(c) gives the maxima: 46.42 K at 1 Hz rising monotonically to 47.40 K at 999 Hz, a shift of 0.98 K. The shift is small against the data spacing (about 0.5 K near the maximum), and 0.40 K of it comes from the last step, 300 to 999 Hz; the ordering of the seven values is nonetheless monotonic and the spread of the curves below the maximum is plain. χ″ is not shown.

**Literature.** None needed for the observation.

**Alternatives.** A frequency-dependent thermal lag between thermometer and sample would shift all curves together, not order them by frequency at fixed temperature; the fan below the maximum is not produced by it.

**Standard practice.** State how the maximum was located and its uncertainty (P-8); show χ″ (optional for this claim).

**Strongest reading.** The claim as written: the maximum moves up by about 1 K over three decades.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(a); paper: Fig. 3(c)
- **Summary:** Fig. 3(a) and 3(c) show the maximum rising monotonically from 46.4 K at 1 Hz to 47.4 K at 999 Hz.

### C-02: The shift indicates a spin-glass state

**Claim (verbatim).** "Such a frequency-dependent peak shift indicates the presence of a spin-glass state" (Sec. III C, p. 4)

**Internal evidence.** C-01 gives the shift. Its size, about 0.005 to 0.007 per decade (C-03), is far below the ≈ 0.28 quoted for a non-interacting superparamagnet and within the values quoted for spin glasses [C-013]. The paper later shows a memory dip after a zero-field stop (E-02), which independent moments do not give [C-001]. So two independent kinds of measurement point the same way (P-12).

**Literature.** [C-013] gives the comparison values; [C-001] the meaning of the ZFC memory test.

**Alternatives.** (a) A conventional ferromagnetic or antiferromagnetic transition: it would show no shift of this kind at 1 to 999 Hz; excluded by Fig. 3(a). (b) Blocking of independent superparamagnetic moments: excluded by the size of the shift and by E-02. (c) A cluster glass, or glassy freezing inside a ferromagnetically correlated state: not excluded, and still a spin-glass-like state in the sense of this sentence; whether the glass is "canonical" is judged in C-11 and F-01.

**Standard practice.** χ″(T), the dc-field dependence of the maximum, and a non-linear susceptibility are the usual further tests (P-7). They are optional for "indicates the presence".

**Strongest reading.** The frequency shift, together with the memory result, indicates a collectively frozen, spin-glass-like state below about 46 K. That is the claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a); paper: Fig. 8; C-001; C-013
- **Summary:** A small frequency shift of the χ′ maximum, backed by ZFC memory, indicates spin-glass-like freezing; the kind of glass is a separate question.

### C-03: Mydosh parameter 0.0072

**Claim (verbatim).** "Mydosh parameter δTf is found to be 0.0072" (Sec. III C, p. 4)

**Internal evidence.** Recomputed from Fig. 3(c) with Eq. 1: (47.40 − 46.42)/(46.42 × log10 999) = 0.98/139.2 = 0.0070. With the dc value 45.5 K in the denominator and three decades, 0.98/136.5 = 0.0072, the stated value. Without the 999 Hz point, (47.00 − 46.42)/(46.42 × 2.477) = 0.0050. An error of ±0.1 K on each end value changes δTf by about ±0.001. No uncertainty is given, and the way Tf was located on curves sampled every 0.5 K is not described (P-3, P-8).

**Literature.** None needed for the number.

**Alternatives.** Not applicable.

**Standard practice.** An uncertainty on Tf(f) and on δTf, and the value over sub-ranges of frequency (P-3). The paper's use of δTf, that it is of the size found for canonical spin glasses, holds for any value between 0.005 and 0.007, so the gap does not change a conclusion.

**Strongest reading.** δTf ≈ 0.005 to 0.007, reproducible from Fig. 3(c).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(c); paper: Eq. 1, p. 4
- **Would settle it:** Tf(f) with uncertainties from a stated peak-finding procedure, on data taken in finer temperature steps.
- **Summary:** Fig. 3(c) reproduces 0.0070 to 0.0072; no uncertainty is given and the value falls to 0.0050 without the 999 Hz point.

### C-04: Comparable to canonical spin glasses

**Check.** The values quoted for AuMn (0.0045) and CuMn (0.005) are confirmed in a secondary source opened in this run, the paper's Ref. [19] [C-013]; those for AgMn (0.006) and AuFe (0.01) agree with the reviewer's recollection of the standard table in Ref. [41], which was not opened [C-012]. A value of 0.005 to 0.007 (C-03) is comparable to all four. The comparison is also made, with the opposite outcome, for the cluster glass of [C-013] (0.017), so the criterion is applied here as the cited literature applies it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III C, p. 4; C-013
- **Summary:** δTf of 0.005 to 0.007 is of the size quoted for canonical spin glasses; two of the four comparison values were confirmed in a source opened here.

### C-05: τ0 = 2 × 10⁻¹³ s

**Claim (verbatim).** "using the power law reveals the single spin flip relaxation time τ0 =2×10−13 s" (abstract; Sec. III C, p. 4; Fig. 3b)

**Internal evidence.** By Eq. 2, log τ = log τ0 − zν log t, so τ0 is the intercept of the line in Fig. 3(b). Read from the figure: (1) the 1 Hz point (log τ = 0) sits at log t = −1.685, so with the stated zν = 8.1, log τ0 = 8.1 × (−1.685) = −13.65 and τ0 = 2.2 × 10⁻¹⁴ s; (2) the drawn line has slope −8.6 and intercept −14.4, τ0 ≈ 4 × 10⁻¹⁵ s. For the stated pair the line would cross log τ = 0 at log t = −12.70/8.1 = −1.568, where the plotted line is at log τ ≈ −0.9. The stated τ0 exceeds the plotted one by a factor of 9 to 50 (reading uncertainty of the intercept ±0.03). Neither TSG nor an uncertainty is given (P-2, P-3). Fitting Eq. 2 to the Tf values of Fig. 3(c), τ0 runs from 4 × 10⁻¹⁸ s (TSG = 45.5 K) to 6 × 10⁻¹¹ s (46.2 K), and no TSG returns both stated values (methods Topic 3; P-10, P-23).

**Literature.** Eq. 2 is the standard form.

**Alternatives.** A mislabelled axis, or a figure from a different fit than the text. Either way figure and number disagree, and the figure is the only evidence offered.

**Standard practice.** The claim needs TSG, uncertainties, and the dependence of τ0 on TSG (P-23).

**Strongest reading.** Critical slowing down with a microscopic τ0 describes the shift; τ0 is not fixed to within several decades. Not flagged headline: the abstract's thesis rests on C-11.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b); paper: Fig. 3(c); paper: Eq. 2, p. 4
- **Would settle it:** the table of Tf(f) with uncertainties, the TSG used, and a three-parameter fit with confidence intervals.
- **Summary:** Fig. 3(b) as plotted gives τ0 of 10⁻¹⁴ to 10⁻¹⁵ s, not 2 × 10⁻¹³ s; TSG is not stated and τ0 moves by decades with it.

### C-06: zν = 8.1

**Claim (verbatim).** "the power law reveals ... critical exponent zν=8.1" (abstract; Sec. III C, p. 4; Fig. 3b)

**Internal evidence.** The drawn line in Fig. 3(b) has slope −8.6; a least-squares line through the plotted points has −9.1. Fitting the Tf values of Fig. 3(c) directly gives zν from 12.5 (TSG = 45.2 K) to 6.3 (TSG = 46.0 K); zν = 8.1 corresponds to TSG ≈ 45.8 K, for which the abscissae would not be those plotted. No uncertainty and no TSG are given (P-3, P-23).

**Literature.** The paper states that "generally zν lies between 4-12" for spin glasses, a window [C-013] also quotes.

**Alternatives.** Not applicable.

**Standard practice.** As for C-05. The paper uses zν only to say that it lies between 4 and 12, which every value above satisfies, so the missing uncertainty leaves that use standing.

**Strongest reading.** zν ≈ 8 to 10 for the TSG implied by Fig. 3(b), with an uncertainty of at least ±1; inside the generic window either way.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b); paper: Fig. 3(c)
- **Would settle it:** the same disclosure as for C-05.
- **Summary:** The plotted line has slope 8.6 and the points give 9.1; with no TSG or uncertainty stated, zν is known only to about 8 to 10.

### C-07: τ0 and zν within the canonical range

**Claim (verbatim).** "The estimated values of τ0 and zν for ... lie within the range expected for canonical spin glass systems." (Sec. III C, p. 4)

**Internal evidence.** The paper's windows are zν between 4 and 12 for spin glasses generally, and τ0 of 10⁻¹² to 10⁻¹³ s for canonical against 10⁻⁷ to 10⁻¹⁰ s for cluster glasses. zν (C-06) is inside its window, which the paper itself does not restrict to canonical systems. The stated τ0 is inside the canonical window, but the τ0 that Fig. 3(b) shows, 10⁻¹⁴ to 10⁻¹⁵ s, is below it, and τ0 crosses both windows as TSG runs from 45.8 to 46.3 K (C-05).

**Literature.** The windows are quoted correctly from Ref. [19] [C-013], where they are given as ranges collected from earlier reports.

**Alternatives.** Not applicable.

**Standard practice.** A value has to be known to better than the width of the window it is placed in (P-24); τ0 is not.

**Strongest reading.** zν lies in the range common to spin glasses; τ0 is short, of microscopic order, but is not determined well enough to be placed in a one-decade window.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: Fig. 3(b); paper: Sec. III C, p. 4; C-013
- **Would settle it:** τ0 with a confidence interval from a three-parameter fit; if the interval spans the windows, the criterion cannot be applied.
- **Summary:** zν is inside a window that is generic to spin glasses; τ0 as plotted lies outside the canonical window and is not fixed to within decades.

### C-08: Vogel-Fulcher parameters

**Claim (verbatim).** "the linear fitting shown in FIG. 3(c) yields Ea /kB = 81 K and T0 = 43 K" (Sec. III C, p. 4)

**Internal evidence.** The abscissa of Fig. 3(c) matches 1/log10(f0/f) with f0 = 5 × 10¹² Hz for all seven points, so f0 was fixed at 1/τ0 from C-05; the text does not say so (P-2). A least-squares fit of Eq. 4 to the plotted points with that f0 gives Ea/kB = 81 ± 11 K and T0 = 43.6 ± 0.4 K (from the 0.10 K rms scatter of the points). The stated slope is reproduced. The stated T0 is not the intercept: with 81 K and 43 K, Eq. 4 gives Tf(1 Hz) = 43 + 81/ln(5 × 10¹²) = 45.77 K, 0.65 K below the plotted 46.42 K. The drawn line has an intercept of 43.9 K and a slope equivalent to 72 to 73 K. With f0 = 5 × 10¹³ Hz (reading 1 of C-05) the fit gives 96 K and 43.4 K (P-10). No uncertainties are quoted (P-3).

**Literature.** Ref. [48], reached as an abstract [C-011], proposes a criterion to choose between the Vogel-Fulcher and power laws; the paper applies none.

**Alternatives.** Not applicable.

**Standard practice.** State which parameters were fixed, and give uncertainties (P-23). The paper's use of these numbers (C-09, C-10) is loose enough that the gaps change no conclusion by themselves.

**Strongest reading.** With f0 fixed at 5 × 10¹² Hz, Ea/kB ≈ 80 ± 11 K and T0 ≈ 43.6 ± 0.4 K; both depend on the assumed f0.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(c); paper: Eq. 4, p. 4
- **Would settle it:** the fit with its fixed and free parameters stated, and uncertainties on Ea and T0.
- **Summary:** The slope is reproduced with f0 fixed at 1/τ0, which is not stated; the fitted intercept is 43.6 to 43.9 K, not 43 K; no uncertainties.

### C-09: Tholence parameter 0.055

**Check.** (45.5 − 43)/45.5 = 0.055, so the stated value uses the dc Tf and T0 = 43 K; with the 1 Hz ac value and the fitted intercept of C-08 it is (46.42 − 43.6)/46.42 = 0.06. The paper does not state the expected range and Refs. [49], [50] were not opened; Ref. [19] reports 0.06 and 0.076 for two cluster glasses [C-013], so a value of 0.055 to 0.06 is within what is reported for spin glasses, which is all the sentence claims. It does not separate kinds of glass, and the paper does not say it does.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III C, p. 4; C-013
- **Summary:** α of 0.055 to 0.06 follows from the paper's numbers and matches values reported for spin glasses of more than one kind.

### C-10: Ea/kBT0 = 1.88, around 2 to 3

**Claim (verbatim).** "is estimated to be 1.88, which again lies around the range 2-3, expected for canonical spin glasses" (Sec. III C, p. 4)

**Internal evidence.** 81/43 = 1.88, as stated. With the fitted intercept of C-08 the ratio is 81/43.6 = 1.86, with an uncertainty of about ±0.3 carried from Ea (P-4); the drawn line gives about 1.65 (72 to 73 K over 43.9 K). All of these are below the window of 2 to 3 that the paper quotes; "around" is the paper's own word for that. With f0 ten times larger the ratio becomes 96/43.4 = 2.2, so the position relative to the window depends on the unresolved τ0 of C-05.

**Literature.** Refs. [51] and [52], cited for the window, were not opened. By their titles they concern La0.9Sr0.1CoO3 and SrFe0.90Co0.10O3. Whether they give 2 to 3 as a range for canonical spin glasses could not be checked.

**Alternatives.** Not applicable.

**Standard practice.** A ratio compared with a window needs its uncertainty (P-4, P-24).

**Strongest reading.** Ea/kBT0 ≈ 1.7 to 1.9 with an uncertainty of about 0.3, close to but below the quoted window.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III C, p. 4; paper: Fig. 3(c)
- **Would settle it:** the ratio with its uncertainty, and the passage of [51] or [52] that gives the window.
- **Summary:** The arithmetic is right; the ratio (1.65 to 1.88, ±0.3) lies below the quoted 2 to 3 window, whose source was not opened.

### C-11: Characteristic parameters well within the canonical range

**Claim (verbatim).** "The obtained values of these characteristic parameters lie well within the range associated with a canonical spin glass." (abstract; Sec. III C, p. 4; Sec. IV, p. 9)

**Internal evidence.** Taking the parameters in turn against the windows the paper itself quotes:

- δTf (C-03, C-04): 0.005 to 0.007, of the size quoted for canonical spin glasses. Holds.
- zν (C-06): about 8 to 10, inside 4 to 12, a window the paper gives for spin glasses in general. Holds, but does not single out a canonical glass.
- τ0 (C-05, C-07): stated as 2 × 10⁻¹³ s, inside 10⁻¹² to 10⁻¹³ s; Fig. 3(b) as plotted gives 10⁻¹⁴ to 10⁻¹⁵ s, outside it; the value moves across both the canonical and the cluster window as TSG changes by 0.5 K. Does not hold.
- Ea/kBT0 (C-10): 1.65 to 1.88, below the 2 to 3 window. "Well within" does not hold; "near" does.
- α (C-09): generic to spin glasses.

So of the four parameters named in the abstract, one is inside a canonical window, one is inside a generic window, one is outside its window on the paper's own figure, and one is just below its window. None carries an uncertainty (P-3).

**Literature.** The windows for δTf, zν and τ0 are as given in Ref. [19] [C-013]. They are empirical ranges collected from reported fits; [C-013] presents them that way.

**Alternatives.** A cluster glass with strong inter-cluster coupling, or freezing within a ferromagnetically correlated state, is not excluded by a small δTf alone; the remaining parameters, which would be needed to exclude it, are the ones that are not determined (P-7).

**Standard practice.** Each value known to better than the width of its window, from fits whose fixed parameters are stated (P-23, P-24), and at least one test that does not rest on the same seven Tf values (P-12).

**Strongest reading.** The frequency shift is small, of the size reported for canonical spin glasses, and is compatible with critical slowing down with a microscopic attempt time. The fitted parameters do not all lie within the quoted canonical windows, and τ0, the most discriminating one, is not determined.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: Fig. 3(b); paper: Fig. 3(c); paper: Sec. III C, p. 4; C-013
- **Would settle it:** Tf(f) with uncertainties over a wider frequency range (for example 0.1 Hz to 10 kHz), a three-parameter power-law fit with confidence intervals, and the Vogel-Fulcher fit with its fixed parameters stated.
- **Summary:** Only δTf sits in a canonical window; zν is generic, τ0 as plotted lies outside its window and is undetermined, and Ea/kBT0 is below its window.

## Group C summary

- Verdicts: 4 Supported, 6 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-11 (F-01); C-05 blocks C-07 and C-11
- Registry changes made in this phase: none
