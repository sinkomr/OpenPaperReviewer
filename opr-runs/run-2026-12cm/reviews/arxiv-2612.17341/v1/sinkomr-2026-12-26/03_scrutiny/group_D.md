# Group D: Temporal dynamics

### D-01: asPL fluctuates ten times more

**Claim (verbatim).** "Baseline analysis (Figure 3c, SI Figure S10) gives a fluctuation standard deviation nearly ten times larger for asPL (Figure 3d). Its reproducibility across NPoMs supports an intrinsic origin." (p. 4; Fig. 3c,d)

**Internal evidence.** Fig. 3c (one NPoM; 100 µW at 785 nm against 1 µW/µm² at 633 nm) gives by eye a ratio of roughly 2–3. Fig. 3d (seven NPoMs, both pumps at 130 µW/µm²) gives, digitising the histogram bars from the rendered page, a standard deviation of about 2.0 kcts for asPL against 0.32 kcts for sPL, a ratio near 6 (uncertain, because the narrow sPL distribution is read from few bins). The text says "nearly ten". No mean count rates or shot-noise floor are given; a ratio of normalised fluctuations could differ. The histogram axis of Fig. 3d reads "# of NPoMs", but its counts sum to about 160 for seven NPoMs.

**Literature.** None.

**Alternatives.** Different detected count rates and noise floors under the two pumps; SI S10 (not seen) may normalise differently.

**Standard practice.** Matched detected rates and normalised noise (P-9). (P-9, P-12, P-13)

**Strongest reading.** asPL fluctuates several times more than sPL on the NPoMs shown, including at matched pump intensity (Fig. 3d).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a–d and caption
- **Would settle it:** σ/mean for both pumps on the same NPoMs at matched detected count rates, with the shot-noise floor.
- **Summary:** asPL fluctuates clearly more than sPL, but the plotted distributions give about six-fold or less, not nearly ten; no conclusion uses the factor.

### D-02: Fluctuations grow with power

**Check.** Fig. 3e rises from about 2×10² to 10⁴ cts/s with log–log slope about 1.25. The caption calls the line a quadratic fit, which a pure P² law does not match, and the axis unit (µW/µm²) conflicts with the mW/µm² scale of Fig. 2a; both are labelling points. p. 6 cites Fig. 3e for fluctuations rising "in asPL but not sPL", but the panel contains asPL data only; the sPL power dependence is not shown in the main text.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3e
- **Summary:** σF rises monotonically over more than a decade of power.

### D-10: Temperature independence and 0.2 Hz

**Claim (verbatim).** "but is temperature-independent … Characteristic fluctuation frequencies remain approximately 0.2 Hz across NPoMs and the measured temperatures, powers and excitation wavelengths." (p. 4)

**Internal evidence.** No main-text figure shows either. Methods (p. 9) say all measurements were at room temperature.

**Literature.** None.

**Alternatives.** A 60 s record limits how well a 0.2 Hz feature is defined.

**Standard practice.** Power spectra with the record length. (P-7)

**Strongest reading.** Nothing beyond the statement.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, p. 9
- **Would settle it:** Supplementary Section S10.
- **Summary:** No temperature or frequency data are in the main text.

### D-03: Single-QD dominance

**Claim (verbatim).** "these fluctuations suggest emission dominated by a single QD near the gap centre … although measurements do not establish the number of contributing emitters." (p. 4)

**Internal evidence.** No correlation measurement is shown, although the photon records exist. The paper states the limitation.

**Literature.** Ref. 24 abstract concerns single-QD coupling [C-002].

**Alternatives.** Up to three QDs, or modulation of the cavity itself, give fluctuating traces.

**Standard practice.** g²(0) is the usual test. (P-4)

**Strongest reading.** One emitter may dominate; not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** Photon antibunching g²(0) from the time-tagged records under both pumps.
- **Summary:** Fluctuations do not count emitters, as the paper itself says.

### D-04: Lifetime values

**Claim (verbatim).** "The sPL components shorten from 22.9 ± 0.2 ns and 64.5 ± 0.3 ns on glass to 2.1 ± 0.2 ns and 6.9 ± 0.3 ns in the NPoM … For asPL in the NPoM, the components are 0.9 ± 0.2 ns and 8.8 ± 0.3 ns" (p. 4; Fig. 4a)

**Internal evidence.** Methods describe only a "520 nm" pulsed source and a 550 nm long-pass, which would transmit 780 nm; no source, power or rejection filter for the 780 nm traces is given. The 0.9 ns component is close to the 0.67 ns response and is fitted to the tail without reconvolution; the 780 nm trace falls about fivefold from its peak before the fit begins. The points at 2–4 ns lie well above the measured response, so the decay is not simply the instrument response. The stated source model "LDH-P-C-400B" could not be checked; by recollection that series number indicates a violet head.

**Literature.** None.

**Alternatives.** Residual pump light, Au emission or Raman photons arriving with the pulse would shorten the apparent prompt component. The paper may have used a notch filter as for CW data; it does not say so.

**Standard practice.** Instrument response, reconvolution and background controls (P-20). (P-2, P-5, P-6, P-20)

**Strongest reading.** A fast, roughly nanosecond, decay is recorded under 780 nm pulses that is faster than the 520 nm decay, if the filtering was adequate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a and caption; Methods p. 9
- **Would settle it:** Describe the 780 nm pulsed source and filters; show a pump-scatter and QD-free nanocavity decay under the same settings; reconvolution fits.
- **Summary:** The 780 nm measurement is not described in Methods and the fast component is close to the instrument response, although the trace does extend beyond it.

### D-05: Prompt decay indicates charged exciton

**Claim (verbatim).** "The shorter prompt component is consistent with charged-exciton emission. Conventional band-edge negative trions can have approximately twice the neutral-exciton radiative rate" (p. 4; Abstract)

**Internal evidence.** 2.1/0.9 ≈ 2.3 between two excitation wavelengths, powers not stated. In an NPoM the decay rate depends on emitter position, Purcell factor and quenching; the slow component instead lengthens (6.9→8.8 ns). The paper itself says lifetimes do not distinguish the configurations (p. 6), and its proposed state is not a band-edge trion.

**Literature.** The main text of ref. 61 as read contains no statement that the trion radiative rate is twice the exciton rate; its Table 1 differences (kX⁻ − kAuger) are close to kX, though that split is an inference here and its supplement was not read [C-006]. A factor near two is a common statistical expectation.

**Alternatives.** Different emitter subset excited at 780 nm; quenching by Au; residual pump light (D-04); power-dependent charging.

**Standard practice.** A charge-state control (P-4). (P-4, P-15)

**Strongest reading.** As worded ("consistent with"), a shorter prompt asPL decay is compatible with a trion; it does not discriminate one, as p. 6 says, and the factor of two is not given by the cited text as read.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, p. 6; C-006
- **Would settle it:** Lifetimes against electrochemical or photochemical charging of the same QDs, or a positive charge-state signature.
- **Summary:** The wording is only "consistent with", but the prompt component rests on an undescribed 780 nm measurement and the cited text does not give the factor of two.

### D-06: Comparable mean photon delays

**Claim (verbatim).** "The fluorescence-lifetime intensity distribution (FLID) map (Figure 4b) resolves bright and dim populations with comparable mean photon delays of ~2 ns." (p. 4; Fig. 4b; Abstract)

**Internal evidence.** In Fig. 4b the densest bright region sits near 1–2 ns and the dim region near 1.5–2.5 ns with a tail to 4–6 ns. No mean or uncertainty per population is given. The map is densest at 7–8 kcts/s with a second group at 4–5 kcts/s, whereas the Fig. 4c histogram peaks near 11–12 and 7–8 kcts/s with the threshold at 9.1 kcts/s; on the map's scale that threshold could not make 69 % of the time "bright". The caption gives the same 10 ms bins for both and states no different intensity definition. One NPoM.

**Literature.** Ref. 10 defines B-type blinking as intensity changes without significant change in PL dynamics [C-005].

**Alternatives.** Background diluting dim bins shifts mean delay; wide per-bin noise (≈40–100 photons) hides differences.

**Standard practice.** Decays gated on intensity state (P-21). (P-7, P-12, P-13)

**Strongest reading.** The two states do not differ greatly in mean delay; a difference of order 1 ns is not excluded.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,c
- **Would settle it:** Intensity-resolved decay curves for bright and dim bins, with a corrected FLID axis and background level, on several NPoMs.
- **Summary:** Dim bins reach longer delays, and the map's count-rate scale does not match the trace.

### D-07: Fluctuations modulate access

**Claim (verbatim).** "The absence of a substantial photon delay change suggests that intensity fluctuations primarily alter access to the emitting state, rather than its subsequent decay." (p. 4; Abstract)

**Internal evidence.** Rests on D-06. Dwell-time statistics are cited as also favouring this, but power-law-like dwell times do not identify excitation against decay modulation.

**Literature.** Galland et al. attribute B-type blinking to surface sites that capture hot electrons before they reach the emitting state, under above-gap excitation [C-005]; the paper says only that its data "resemble" this.

**Alternatives.** A change in collection or out-coupling efficiency (junction rearrangement, as Fig. 6 invokes) would change detected intensity at nearly constant lifetime without changing access to the state; a change in pump in-coupling would be a form of altered access, but not one tied to charge. A second emitter or background would also contribute. The Abstract words the inference more strongly ("indicating") than p. 4 ("suggests").

**Standard practice.** A test separating optical coupling from QD state (P-4). (P-4, P-15)

**Strongest reading.** The data disfavour a large Auger-type lifetime change as the main cause of dimming.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; C-005
- **Would settle it:** Simultaneous monitoring of a cavity reference (Au emission or Raman) with intensity-gated decays.
- **Summary:** Unchanged delay also fits changes in collection efficiency, the delay comparison itself is not quantified, and no cavity reference is monitored.

### D-08: Dwell-time fit parameters

**Claim (verbatim).** "The bright state has α = 1.2 ± 0.2 and tc = 1.2 s; the dim state has α = 1.3 ± 0.3 and tc = 0.44 s (Figure 4d)." (p. 4–5; Fig. 4d)

**Internal evidence.** About 1.5–2 decades of dwell time, 107 and 89 dwells from one 60 s record. Alternating two states should give counts differing by at most one, so dwells were evidently filtered (the curves start near 50 ms); the rule is not stated in the main text. tc has no uncertainty.

**Literature.** Binning and threshold can change apparent truncated power-law exponents and cut-offs [C-007] (abstract).

**Alternatives.** Threshold noise splitting long dwells.

**Standard practice.** Change-point analysis or a threshold/bin scan (P-21). (P-11, P-21)

**Strongest reading.** Dwell times are broad and fitted acceptably by the stated form for this record.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c,d; C-007
- **Would settle it:** Fits repeated over several bin widths, thresholds and minimum dwell times.
- **Summary:** The values depend on bin, threshold and minimum dwell, and no robustness test is in the main text.

### D-09: Exponents near 3/2

**Claim (verbatim).** "Our observed α are close to α = 3/2, and may be understood in terms of a 1D diffusive first-passage or anomalous diffusion universality class." (p. 5)

**Internal evidence.** 1.2 ± 0.2 is 1.5 standard errors below 1.5, 1.3 ± 0.3 within one; both are also consistent with 1.

**Literature.** Ref. 62 abstract-level text reports exponents from 1.0 to 2.0 from distributed trapping rates [C-008].

**Alternatives.** Distributed trapping and detrapping rates.

**Standard practice.** Model comparison. (P-15)

**Strongest reading.** A suggestion, worded as one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** Exponents with robustness tests on many NPoMs, compared against alternative trap-rate distributions.
- **Summary:** The exponents do not single out 3/2 or any model.

## Group D summary

- Verdicts: 1 Supported, 6 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: D-10 split off from D-02
