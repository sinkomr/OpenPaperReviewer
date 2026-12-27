# Group D

### D-01: Delocalized noise near Tc

**Claim (verbatim).** "near the critical temperature, we observe spatially delocalized magnetic noise" (Abstract)

**Internal evidence.** Fig. 4b shows a 0.5 G Γ1 peak of about 0.49 kHz at 94 K. The vortex-minus-far excess ΔΓ1 (about 4–30 Hz) is plotted only from 75 to 92 K. No far-region rate and no ΔΓ1 is shown at 93–96 K, where the peak is. The masks come from static imaging at 70 K (Fig. 4a); vortices are mobile near Tc (the fitted line puts T* at 93.4 K for 0.5 G), so positions at 70 K need not mark them at 94 K. The mask circles are about 2.8 µm across, which matches neither the 0.5 µm nor the 1.6 µm radius in the text.

**Literature.** A prior NV study saw supercurrent-related T1 noise near Tc in a BSCCO film [C-006, full text].

**Alternatives.** Mobile vortices near Tc would give noise everywhere in a time average; diverging penetration depth also spreads vortex fields.

**Standard practice.** The far-region rate through the peak is the direct control (P-6, P-10).

**Strongest reading.** A Γ1 peak near Tc far larger than the vortex-localized excess measured below 92 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b; Methods IX
- **Would settle it:** Plot Γ1 for the far region alone from 90 to 100 K, with masks checked at those temperatures.
- **Summary:** The vortex-versus-far comparison stops at 92 K, below the peak.

### D-02: Residual field of 0.5 G

**Claim (verbatim).** "Without an applied field, we image a low superconducting vortex density consistent with a ∼0.5 G residual field" (Sec. V, p. 3)

**Internal evidence.** Counting the circles in a 600 dpi crop of Fig. 4a gives 85 ± 8 in 39.4 × 30.6 µm (scale bar 10 µm): n = 0.070 ± 0.007 µm⁻², so n Φ0 = 1.46 ± 0.15 G. A 0.5 G field would give about 29 vortices in that area.

**Literature.** Flux quantization; no source needed.

**Alternatives.** A wrong scale bar (a factor 1.7 in length) or a mask drawn from another data set would remove the discrepancy; the paper states neither, though Methods I gives a 20 × 20 µm illuminated area, smaller than the 39 × 31 µm field drawn, so the scale is worth checking. Antivortices would add to the count at zero net field.

**Standard practice.** The residual field would be measured from the NV splitting and compared with the count (P-27).

**Strongest reading.** The field in Fig. 4a is low, of order 1 G.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** State the measured residual field, the vortex count and the field of view behind Fig. 4a.
- **Summary:** The imaged vortex density implies about 1.5 G, not 0.5 G.

### D-03: Peak amplitude against field

**Claim (verbatim).** "The amplitude of the excess noise peak decreases slightly with field" (Sec. V, p. 4)

**Internal evidence.** Peak data read from Fig. 4c (±0.05 kHz): 0.49 (0.5 G), 0.57 (13 G), 0.72 (40 G), 0.62 (57 G), 0.6 (91 G), 0.6 (129 G, bars about ±0.4). The height is higher at every finite field than at 0.5 G.

**Literature.** None.

**Alternatives.** A decrease from 40 G upward is possible within the errors.

**Standard practice.** Fitted peak heights with errors per field would be tabulated (P-3).

**Strongest reading.** The height changes by less than a factor of 1.5 across fields.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Would settle it:** Table of peak heights with errors.
- **Summary:** Plotted peak heights rise from 0.5 to 40 G, then stay level.

### D-09: Peak position against field

**Claim (verbatim).** "the peak lies just below Tc at zero field and shifts downward by ∼10 K in a 129 G field." (Sec. V, p. 4)

**Internal evidence.** The data peak moves from 94 K (0.5 G) to about 88 K (91 G). At 129 G the data are noisy, the fit peaks near 87 K and the Fig. 5b marker is near 84 K.

**Literature.** None.

**Alternatives.** Subtraction of the hop term, which is largest at high field, can move the residual peak.

**Standard practice.** The 129 G value should carry an uncertainty (P-3).

**Strongest reading.** The peak shifts down by about 6 K up to 91 G, and by 7–10 K at 129 G.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c, Fig. 5b
- **Would settle it:** A higher signal-to-noise 129 G sweep.
- **Summary:** A downward shift is clear; its size at 129 G is poorly fixed.

### D-04: Ascription to supercurrent fluctuations

**Claim (verbatim).** "that can be ascribed to supercurrent fluctuations" (Abstract)

**Internal evidence.** The model y/(1+y²) with fitted A(T) and rate follows the peaks at 0.5–91 G in position. It misses the 40 G peak height (data about 0.72, curve about 0.52 kHz) and at 129 G puts about 0.15–0.3 kHz at 90–92 K where the data are about zero. The text states that at zero field the experiments cannot quantitatively distinguish candidate models, yet Sec. VI says the capability was used to disambiguate hopping and jitter from supercurrent fluctuations.

**Literature.** Thermally generated vortices relaxing the phase are supported in underdoped films [C-021, full text]; critical fluctuations are reported for a BSCCO film [C-006].

**Alternatives.** Critical (3D-XY or Gaussian) fluctuations, a distribution of local Tc, or vortex motion near Tc. Table III argues against several without computed curves (D-05).

**Standard practice.** A measurement that separates the mechanisms (frequency or distance dependence) is needed (P-8, P-13).

**Strongest reading.** The residual near-Tc peak is compatible with supercurrent relaxation by mobile vortices.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; Methods IX, XII, XIII
- **Would settle it:** Measure the peak temperature at two or more NV frequencies; the model predicts how Tx moves.
- **Summary:** One consistent model, not a unique one, and it misses at 129 G.

### D-05: Alternatives ruled out

**Claim (verbatim).** "We rule out models that are inconsistent with our empirical observations [33, Table III]" (Sec. V, p. 4)

**Internal evidence.** Table III is a list of verdicts. The exclusion of vortex-density-proportional mechanisms is supported by Fig. 4c (the peak exists at the lowest field and barely grows with field). 'Too small', 'too broad' and 'wrong peak shape' come with no curve or number, and the hysteresis data used against quenched pairs are not shown.

**Literature.** The cited alternatives [C-007, C-008, C-016, C-017] were read at abstract level.

**Alternatives.** A broadened Gaussian or XY fluctuation peak was not fitted.

**Standard practice.** Each rejected model would be overlaid on the data (P-8).

**Strongest reading.** Mechanisms whose noise scales with the number of field-induced vortices are disfavoured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table III
- **Would settle it:** Plot each alternative against the 0.5 G and 57 G data with stated parameters.
- **Summary:** Several exclusions are qualitative or rest on data not shown.

### D-06: Field-induced vortices alone are insufficient

**Claim (verbatim).** "near zero applied field (the 0.5 G dataset), we find that considering only field-induced vortices is insufficent to capture the magnitude and temperature dependence of the noise near Tc" (Sec. V, p. 4)

**Internal evidence.** ED Fig. 15 and Table IV: M1 and M2 give χ² 144 and 94 at 0.5 G against 7. The result uses B = 0.5 G for the field-vortex density; Fig. 4a implies about 1.5 G (D-02), which would raise that term three-fold. M1 and M2 are two particular choices of mobility.

**Literature.** None.

**Alternatives.** A different mobility law, or 1.5 G, may reduce the deficit, and materially: in y/(1+y²) a peak 3–6 times too low means y ≈ 0.08–0.17; tripling y (y ∝ B, Eq. S32) gives 47–81% of full height. This is a rough estimate with other parameters held; only a refit settles it.

**Standard practice.** Repeat with the measured field (P-11).

**Strongest reading.** With B = 0.5 G and the two mobility forms tried, a field-independent term is needed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 15; Table IV; Fig. 4a
- **Would settle it:** Repeat the fits with the residual field taken from the image, or free.
- **Summary:** Holds for two chosen forms, at an assumed field that Fig. 4a disputes.

### D-07: BKT temperature

**Claim (verbatim).** "Adding this term to the fit for the full field-dependent dataset yields TBKT = 91.4 ± 0.5 K. The ratio TBKT /Tc = 0.96 (Tc = 95.4 K) is consistent with values measured in transport and magnetization experiments [49–51]." (Sec. V, p. 4)

**Internal evidence.** The fit returns the value. The flake is about 500 nm thick: with the paper's λ(T) the Kosterlitz–Thouless condition kT = Φ0² d/(8π μ0 λ²) for d = 500 nm is met at about 10⁴ K rather than 91 K, so the number can only refer to nearly decoupled layers (d = 1.5 nm gives about 40–70 K), which the paper does not argue. Methods IX also writes D = kBT/η with η a drag per unit length, which has units m³/s, not m²/s.

**Literature.** Magnetization studies give TKT = 84 K for Tc = 86 K [C-019] and 89.5 K for 91.2 K [C-020], ratios 0.98; the latter reports a 2D-to-3D crossover and no KT signature in the superfluid density.

**Alternatives.** The step Θ(T − TBKT) may stand in for any field-independent mobile-excitation onset.

**Standard practice.** A thickness dependence would test a 2D transition (P-26).

**Strongest reading.** The fit needs a field-independent rate switching on near 91 K; its ratio to Tc is near literature values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods IX; C-019; C-020
- **Would settle it:** Compare flakes of different thickness, or justify the two-dimensional treatment.
- **Summary:** A fit parameter of a model the paper calls one possibility.

### D-08: Data collapse

**Claim (verbatim).** "The shape of the renormalized data is independent of the applied field, showing that the temperature at which the peak appears results from the characteristic frequency associated with the supercurrent decay intersecting with the NV sensing band." (Sec. V, p. 4)

**Internal evidence.** Fig. 4e divides by the fitted A(T) and plots against the fitted y(T, B), after subtracting fitted hopping and jitter terms. If the fit is adequate the points must lie near y/(1+y²); the collapse cannot show what the fit assumed. It does test that one A(T) and a two-term rate with shared parameters serve all six fields (Methods IX states the test this way), which is consistency, not proof of the cause. The scatter is large (values from below zero to about 0.7 at similar y).

**Literature.** None.

**Alternatives.** Any peak that moves with field could be collapsed by a fitted field-dependent coordinate.

**Standard practice.** An independent determination of τSC or a second NV frequency would test it (P-9, P-11).

**Strongest reading.** The fit is roughly self-consistent over the plotted range.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c,e; Methods IX, X
- **Would settle it:** Change the sensing frequency and show that the peak moves as y = 1 predicts.
- **Summary:** The rescaling uses A(T) and rate fitted to the same data.

## Group D summary

- Verdicts: 0 Supported, 6 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: D-03 split into D-03 (amplitude) and D-09 (position)
