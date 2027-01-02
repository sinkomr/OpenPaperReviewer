# Group B: Shortcut loading

### B-01: transfer from s to p

**Claim (verbatim).** "we implement a shortcut-to-adiabaticity (STA) protocol to transfer population from the ground band (s-band) to the first excited band (p-band), with a phase shift applied during the loading sequence." (Abstract)

**Internal evidence.** Fig. 2(b) shows the p zones dominant after the sequence; Fig. 3(c) shows p rising from about 12% to 45% and s falling from about 80% to 22%.

**Literature.** The design comes from the group's theory paper [C-001].

**Alternatives.** Heating would broaden the profile without producing the zone structure or the dip at zero momentum in Fig. 6(b).

**Standard practice.** A run without the phase step would show what the phase contributes (P-4); it is not needed for the claim that the transfer occurs.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Band-mapped data show a clear p-band transfer.

### B-02: sequence optimized for p fraction

**Claim (verbatim).** "using optimized piecewise-constant control of the lattice depth and phase developed in Ref. [24] to maximize the final p-band population." (p.2)

**Internal evidence.** App. B states L-BFGS "within prescribed bounds"; bounds are not given. In the stated model (s = 80, φ = 0.57, Eq. B3, segments off/on/off/on/off) [22,15,5,9,9] µs gives 51.3% p. It is not a local maximum: a search started there, with each duration kept between 5 and 30 µs, reaches 57.6% ([30,15,8.8,5,7.8]); bounds of 5–22 µs give 54.5%.

**Literature.** The theory paper [C-001] (preprint) reports much higher efficiencies, up to about 90% with one phase, from a pure s-band start and with a different sequence layout. The present paper does not mention the gap to its 51%.

**Alternatives.** Tighter bounds or an extra constraint could make the quoted durations optimal; neither is stated.

**Strongest reading.** The durations are a good sequence found by numerical optimization; optimality under the stated model is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. B, Eqs. B1–B7; recalculation in 05_methods.md
- **Would settle it:** the bounds, objective and initial state used in the optimization.
- **Summary:** A nearby sequence does better under the stated model unless unstated bounds forbid it.

### B-03: model maximum of 51%

**Check.** The recalculation gives 51.3% p at the end of the unscaled 60 µs sequence. For the ×0.9 sequence that was run, the same model gives 46.3%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced for the unscaled sequence.

### B-04: 45.1% p at 54 µs

**Claim (verbatim).** "increases the p-band fraction within the lowest five bands to 45.1 ± 1.1% at the effective sequence endpoint of 54 µs." (Conclusion)

**Internal evidence.** Fig. 3(c) reads 45.4 ± 0.5% at 54 µs. Zone areas estimated from Fig. 2(b2) give about 41% p, consistent for a rough estimate. The claim states the five-band normalization.

**Literature.** Not needed.

**Alternatives.** The uncertainty is from one fit to a 16-shot average; run-to-run scatter and the template model are not in it (P-2, P-9). The neighbouring points (41%, 39.5%) suggest a few points of variation, partly real time dependence. The factor 0.9 was chosen among three for giving the highest value, so 45.1% is a selected maximum.

**Standard practice.** Repeated averages and a propagated template uncertainty would be expected; the conclusion does not turn on the last percent.

**Strongest reading.** About 45% of the five-band population is in p at the end of the sequence.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Matches the figures; the quoted error covers the fit only.

### B-05: scaling-factor comparison

**Check.** Only the ×0.9 time series is shown. The 0.8 and 1.0 values have no figure or profile, 36% has no uncertainty, and ±0.17% is six times smaller than ±1.1% without explanation (P-9). Ref. [40] rescales a theory time axis by 0.87 to match data [C-003]; it is not a method for rescaling a control sequence.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.3, no figure; C-003
- **Would settle it:** the band-mapped profiles and fits for all three factors.
- **Summary:** Two of the three values are given with no data.

### B-06: cause of the improvement with rescaling

**Claim (verbatim).** "The global time rescaling provides an empirical correction for the effective timing mismatch between the nominal control sequence and its experimental implementation." (p.3)

**Internal evidence.** No pulse waveform is shown. The only stated switching time, 0.8 µs (App. A), is a fixed time, not a 10% scale. If nominal ×0.9 executed as the design sequence, nominal ×1.0 and ×0.8 would act as ×1.11 and ×0.89, for which the model gives 49.5% and 45.5% p; the measured values are about 36% and 42.7%.

**Literature.** [40] applies a theory-side time factor and attributes it to parameter uncertainty [C-003].

**Alternatives.** Lattice-depth error (see C-04), finite edges with fixed delays, or inhomogeneity.

**Strongest reading.** Scaling by 0.9 gave the highest p of three settings; why is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-05
- **Basis:** paper: p.3, App. A; recalculation in 05_methods.md
- **Would settle it:** photodiode traces of the pulses and the phase step, fed into the model.
- **Summary:** No measurement of a timing mismatch, and a global factor does not fit all three values.

### B-07: loading dynamics described by the model

**Claim (verbatim).** "The loading dynamics are quantitatively described by a mixed-state model that accounts for the initial band composition and occupied quasimomentum distribution." (Abstract)

**Internal evidence.** The plotted curves are for the unscaled sequence (see B-08). A recalculation for the comparison that should have been made, either the ×0.9 durations or the design sequence evaluated at t/0.9, still follows the 13 data times with an rms deviation of about 4 points and Fpop ≥ 0.97 at every time.

**Literature.** Not needed.

**Alternatives.** The model has no free parameter fitted to these data apart from the choice of scaling factor. Inhomogeneity, which it omits, can explain residuals of this size.

**Standard practice.** Curves for the sequence run, with a residual measure (P-8, P-12).

**Strongest reading.** The claim as written, at the level of a few percentage points, once the curves are replotted.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Agreement holds under a consistent time base, to about 4 points rms.

### B-08: what the Fig. 3(c) curves are

**Claim (verbatim).** "Time evolution of the extracted populations in the lowest five bands. The lower-right panel shows Fpop between experiment and simulation. Open circles denote experimental data, and solid lines denote mixed-state model calculations." (Fig. 3 caption)

**Internal evidence.** The text calls this the rescaled sequence, with the phase step at about 38 µs. The curves have their kinks at about 22, 37 and 42 µs and end at 60 µs, which are the unscaled boundaries. The Fig. 6 theory has its kinks at 19.8, 33.3 and 37.8 µs, the scaled ones. An overlay of the recalculated unscaled sequence falls on the Fig. 3(c) curves (figures/fig3c_overlay.png). So the model and data in Fig. 3(c) are on different time bases: at the 54 µs endpoint the model state shown is 6 µs short of its own sequence end.

**Literature.** Not applicable.

**Alternatives.** A plot of the design sequence against commanded time would look like this; it would need the axis to say so and the data to be mapped by t/0.9, which the text and Fig. 6 do not do.

**Strongest reading.** The curves are model calculations for the unscaled sequence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(c) against Fig. 6 and p.3; recalculation in 05_methods.md
- **Would settle it:** Fig. 3(c) and its Fpop recomputed with the sequence that was run.
- **Summary:** Fig. 3(c) theory uses unscaled durations against data from the ×0.9 sequence.

### B-09: overlap above 96%

**Check.** The plotted values (lowest about 96.8%) were computed against the unscaled curves; the rescaled calculation also stays above 96% (lowest about 97%). Fpop is insensitive: a flat 20% in every band scores 90–93% against the post-jump data, and sequences whose final p differs by 5 points both pass. It does not by itself show "good quantitative agreement".

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (5), Fig. 3(c)
- **Would settle it:** residuals per band against their uncertainties.
- **Summary:** The number holds; the metric says little about agreement.

### B-10: s fraction 21.6%

**Check.** Fig. 3(c) reads about 22.5 ± 0.5% at 54 µs (21.6% matches the 50 µs marker); markers overlap and the five fractions must sum to 100%, so this is within what the figure can decide.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the figure within reading limits.

### B-11: ramp back preserves populations

**Check.** The fifth segment has the lattice off; how fast it returns to s = 80 sets the band populations, and the duration and shape are not given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.2, Fig. 1(b)
- **Would settle it:** the ramp waveform and a simulation of it.
- **Summary:** Ramp not specified, so preservation cannot be checked.

### B-12: redistribution during τ1–τ3

**Check.** Fig. 3(c): s falls from 79% to 59–71%, d rises to about 20%, p stays at or below 12%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Read directly from the data.

### B-13: jump after the phase step

**Check.** p goes from 7.7% at 37 µs to 36.6% at 43 µs, and the images change between the same columns.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Read directly from the data.

### B-14: inhomogeneity may contribute

**Check.** No estimate of the depth spread or its effect is given. It is plausible; it has not been shown. The remaining gap is also partly an artefact of comparing 45% with the unscaled maximum of 51% (the ×0.9 model gives 46%).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp.3–4
- **Would settle it:** a depth-averaged simulation using the measured cloud and beam sizes.
- **Summary:** Hedged explanation with no estimate.

### B-15: no radial heating

**Check.** 0.510 ± 0.003 to 0.497 ± 0.003 µK is a small decrease, so there is no heating seen. Radial temperature says little about axial excitation on a 60 µs scale.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The two values show no increase.

### B-16: axial energy 12 to 32 ER

**Check.** The first measured point is 14.3 ER (4 µs), the peak 34 ER and the end about 30 ER; 12 ER is the model's start. The trend matches, but measured values sit 1–5 ER above the theory curve, beyond the plotted error bars (at the end 30 against 25 ER). Recomputing energies from the Fig. 3(c) fractions reproduces the data points.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Would settle it:** uncertainties that include the fit model, and a discussion of the offset.
- **Summary:** Trend holds; quoted numbers mix model and data and the offset is not discussed.

### B-17: bimodal direct-release profile

**Check.** Fig. 6 inset (b) shows two lobes with a shallow central minimum, absent initially, as expected for substantial odd-parity population; heating would not split the peak. "Pronounced" is generous.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The insets show the stated structure.

### B-18: rapid preparation

**Check.** The data show about 45% five-band p population within 54 µs, which is what the sentence says. It is partial preparation: s keeps about 22%.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A p-enriched Fermi gas is prepared within 60 µs.

## Group B summary

- Verdicts: 10 Supported, 4 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: none
