# Phase 3: Group F, Quantum oscillations and topology

### F-01: Quoted SdH frequencies

**Claim (verbatim).** "F<45 = 836 ± 3 T and F>45 = 801 ± 8 T" (p. 8)

**Internal evidence.** In Fig. 6b the maxima and dashed markers are at about 809 T (28-44 T) and 773 T (46-60 T), ±10 T, both about 28 T below the text. The Fourier resolution, 1/Δ(1/B), is about 77 and 197 T, so ±3 and ±8 T are peak-fit precisions at best. The Fig. 6c fit agrees with the text values (I get 840 ± 9 and 805 ± 3 T). The caption gives 26-44 T, the text 28-44 T.

**Literature.** Not needed.

**Alternatives.** The plotted spectra may be from another window or processing version.

**Standard practice.** State padding, window and fit (P-5).

**Strongest reading.** A shift of about 35 T; absolute values 770 to 840 T depending on method.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6b
- **Would settle it:** Regenerate Fig. 6b from the analysis quoted.
- **Summary:** Figure peaks differ from the quoted values by about 28 T.

### F-02: Cross-sections from Onsager

**Claim (verbatim).** "suggests that S changes from 6.40 × 10^18 m−2 to 6.16 × 10^18 m−2" (p. 8)

**Internal evidence.** S = 2πeF/ħ gives 7.98e18 m^-2 for 836 T and 7.65e18 m^-2 for 801 T. The quoted 6.40e18 would correspond to F = 670 T. The relative change (4 %) is unaffected.

**Literature.** Not needed.

**Alternatives.** None: arithmetic.

**Standard practice.** Recompute.

**Strongest reading.** S of about 8.0 and 7.7e18 m^-2.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8, Onsager relation
- **Would settle it:** Correct the values.
- **Summary:** Quoted areas are about 20 % low.

### F-03: Slight Fermi-surface contraction

**Claim (verbatim).** "Shubnikov de Haas oscillations that suggest a slight Fermi-surface contraction as the metamagnetic transition is crossed" (Abstract; Fig. 6)

**Internal evidence.** Both the spectra (809 to 773 T) and the fan slopes (I get 840 ± 9 and 805 ± 3 T from the Fig. 6c points) give a drop of about 4 %.

**Literature.** Not needed.

**Alternatives.** Internal field: 1 µB/f.u. is about 0.05 T of µ0M, so a jump of 4 to 5 µB shifts B by about 0.2 T, too small to give 4 % through a constant offset. In a magnet, a field-dependent exchange splitting can change the apparent frequency without the same change of area; not excluded, and covered by 'suggest'.

**Standard practice.** Sliding-window frequencies and angle dependence would strengthen it.

**Strongest reading.** The measured frequency drops about 4 % across the transition.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b-c
- **Summary:** Two analyses show the same 4 % drop.

### F-04: Intercepts and unchanged phase

**Claim (verbatim).** "giving F = 838 ± 9 T and β = 0.69 ± 0.03 below 45 T, and F = 808 ± 3 T and β = 0.65 ± 0.06 above 45 T" (p. 8)

**Internal evidence.** I refitted the Fig. 6c markers (pixel positions): below 45 T (n = 20 to 24) F = 839 ± 10 T, β = 0.63 ± 0.25; above (n = 14.5 to 18.5) F = 805 ± 3 T, β = 0.70 ± 0.06. Slopes, their errors and the error on β above 45 T match the paper; the ±0.03 on β below 45 T does not. Extrapolating from 1/B ≈ 0.025 T^-1 to zero, an error of 9 T in F implies about 0.2 in β, so ±0.03 cannot accompany ±9 T.

**Defence.** The conclusion that neither side shows a significant phase change (p. 9) still holds with the larger error, and the β above 45 T that enters Table II is confirmed, so the correction changes no conclusion.

**Literature.** Not needed.

**Alternatives.** The fit may have used constraints not described.

**Standard practice.** Give fit errors and their method.

**Strongest reading.** Frequencies as quoted; the phase below 45 T is known only to about ±0.2, so 'no phase change' holds only at that level.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6c
- **Would settle it:** Publish extrema positions and the fit covariance.
- **Summary:** The uncertainty on β below 45 T is about eight times too small.

### F-05: Effective masses

**Claim (verbatim).** "yields m∗ /me = 2.01 ± 0.08 for µ0 H > 45 T and m∗ /me = 1.9 ± 0.3 for µ0 H < 45 T" (p. 8)

**Internal evidence.** With Bm = 52 and 34 T, Eq. 4 at m* = 2 and 1.9 reproduces the 4 K to base amplitude ratios (about 0.46 and 0.25). Each fit rests on only three or four points above the noise.

**Literature.** Standard Lifshitz-Kosevich damping.

**Alternatives.** Self-heating at low T; none indicated.

**Standard practice.** More temperatures between 1.5 and 10 K.

**Strongest reading.** m* of about 2 on both sides.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6d
- **Summary:** Reproduces from the plotted amplitudes.

### F-06: Non-trivial band topology

**Claim (verbatim).** "A phase analysis of the oscillations tentatively suggests non-trivial band topology" (Abstract; Introduction; Table II)

**Internal evidence.** Integers are assigned to ρxx maxima and Table II lists φ = 2π(β − δ) = 1.05π to 1.63π. The paper calls this tentative, says band calculations are needed and assumes g ≈ 2 (p. 8). The listing abstract drops "tentatively", and the introduction says "non-trivial band topology is maintained" without qualification. 1.63π is nearer to the trivial 2π than to π.

**Literature.** The index rule depends on the sizes of ρxx and ρxy [C-009]. For ρxx ≫ ρxy, as here, ρxx maxima are σxx minima [C-008], where the intercept gives the Berry term directly [C-008], so the paper's choice is consistent for a single band. The phase also contains a spin factor set by an unknown g [C-008].

**Alternatives.** The pocket holds only 1 to 2 % of the carriers. If ρxx oscillations follow it mainly through scattering of the other carriers, maxima of ρxx fall where its density of states peaks and φ shifts by π, to about 0.05π to 0.6π (reasoning of this review; no source opened). β below 45 T is uncertain by about 0.25 (F-04).

**Standard practice.** Justify the index assignment in a multiband model, with angle dependence and band calculations (P-13; the last is acknowledged).

**Strongest reading.** Under a single-band convention and g ≈ 2 the intercepts are compatible with a non-zero Berry phase; they do not establish it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6c, Table II; C-008; C-009
- **Would settle it:** Band-structure calculation with spin splitting and a multiband treatment of the SdH phase.
- **Summary:** Compatible with non-trivial topology only under assumptions the data do not test.

### F-07: Pocket carrier fraction

**Claim (verbatim).** "correspond to a carrier density of just under 10^26 m−3 , a factor ≈ 70 times smaller than the effective hole density estimated from the Hall effect" (p. 8; Discussion)

**Internal evidence.** With the Onsager areas (F-02), a spin-degenerate sphere holds k_F³/3π² = 1.3 to 1.4e26 m^-3, a factor of about 51 to 55 below 7e27; a single spin-split sheet holds half that. 'Just under 1e26' follows from the wrong areas.

**Literature.** Not needed.

**Alternatives.** The estimate is order-of-magnitude; the conclusion that the pocket is a small fraction stands.

**Standard practice.** Recompute.

**Strongest reading.** The pocket holds of order 1 to 2 % of the carriers.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8
- **Would settle it:** Correct the numbers.
- **Summary:** Numbers inherit the area error.

### F-08: Transition barely affects bands

**Check.** Frequency changes by about 4 % (F-03), mass is unchanged within errors (F-05) and ρxy shows no step at 640 mK (E-04). The σxy panel is coarse (E-07) and the phase comparison is loose (F-04), but the hedged statement stands.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Supported by SdH mass and frequency and by Hall data.

### F-09: High fields as a tuning parameter

**Check.** Field-driven transitions within one compound are shown directly by the magnetization.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown by the transitions observed.

## Group F summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
