# Phase 3: Group A, Sample, data and resistive transition

### A-01: 96 K in the Sm series

**Claim (verbatim).** "Recently, superconductivity with an onset transition temperature (Tconset) up to 96 K has been observed in the La2−xSm1+xNi2O7−δ system under pressure" (Abstract)

**Check.** The record of the Nature paper carries the title "…up to 96 K…" [C-010], but only the record was read. The open arXiv v3 reports onsets up to 91 K [C-009] and is evidently an earlier version.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Cosmetic
- **Confidence:** Low
- **Basis:** C-009; C-010
- **Would settle it:** Reading the published Ref. [15].
- **Summary:** The open preprint of Ref. [15] gives 91 K; the 96 K title belongs to the Nature version, whose text could not be opened.

### A-02: Onset 92.5 K

**Claim (verbatim).** "Curves obtained at different magnetic fields exhibit a nearly common crossing point, from which the onset transition temperature is determined as Tconset = 92.5 K" (Sec. III, p. 2, Fig. 1a)

**Check.** In Fig. 1a the field curves merge with each other and with the normal-state line at about 92–93 K. It is a merging point more than a crossing, which does not change the value.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a
- **Summary:** Fig. 1a curves merge with the normal-state line near 92–93 K.

### A-03: Zero resistance at 82 K

**Claim (verbatim).** "under zero magnetic field, with Tczero = 82 K" (Sec. III, p. 2, Fig. 1a inset)

**Internal evidence.** Reading the 0 T curve of Fig. 1b gives log10 ρ(Ω·m) ≈ −5.1 at 82 K, −5.9 at 80 K, −7.9 at 75 K and −8.7 at 72 K (±0.2). The normal-state value is about 3.5×10⁻⁵ Ω·m. The vector curve of Fig. 1a gives ρ(82 K) ≈ 0.19 ρ(100 K) ≈ 7×10⁻⁶ Ω·m, so ρ(82 K)/ρn ≈ 0.2. Fig. 1a shows the same: the 0 T curve leaves zero near 79–80 K. The quoted 82 K matches, to about 1 K, where the red linear fit of the inset meets zero, which is an extrapolation and not zero resistance.

**Alternatives.** A different criterion (extrapolated or offset Tc) would explain the number, but the paper calls it Tc(zero).

**Effect.** No scaling or TAFF result uses this value.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1a, Fig. 1b
- **Would settle it:** A stated criterion, or the value at the resistance noise floor.
- **Summary:** At 82 K the zero-field resistivity is still about 7×10⁻⁶ Ω·m, roughly a fifth of the normal value; it reaches the noise floor near 70–72 K.

### A-04: Mean-field Tc 87.6 K

**Claim (verbatim).** "the mean-field transition temperature TcMF = 87.6 K is defined as the intersection of the extrapolated linear fits from the normal-state and transition regions, which coincides with the value obtained using the 90% ρn criterion" (Sec. III, p. 2)

**Check.** The two lines of the inset intersect near 87–88 K, and the 0 T curve is close to 90 % of the background there.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a inset
- **Summary:** The linear-fit intersection and the 90 % ρn point agree within reading accuracy.

### A-05: Raw data published earlier

**Claim (verbatim).** "Sample 1, which was annealed under these conditions, was selected for the transport measurements presented in this work, the raw data have been published in Ref. [15]" (Sec. II, p. 2)

**Check.** Fig. 4 of arXiv:2501.14584v3 [C-009] shows Crystal #1 in paraffin at 22.1 and 24.6 GPa and Crystal #2 in helium at 23.7 GPa. It does not show the 21.2 GPa data. The published article returned HTTP 503. Whether the data were published there is unknown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-009; paper: p. 2
- **Would settle it:** Figure or data-file reference within the published Ref. [15] for the 21.2 GPa run.
- **Summary:** The open version of Ref. [15] shows field data at 23.7 and 24.6 GPa, not the 21.2 GPa sweeps of Fig. 1; the Nature version could not be opened.

### A-06: Two dissipative regimes

**Claim (verbatim).** "The two-step decrease in the logarithmic resistivity reveals two distinct dissipative regimes." (Abstract; p. 2, Fig. 1b)

**Internal evidence.** Fig. 1b shows a shoulder near 10⁻⁵–10⁻⁶ Ω·m for 1–7 T. Differentiating the digitized Fig. 4a points gives a flat Uapp ≈ 1030 K (1 T) to 670 K (7 T) at higher temperature, then a rise to 1600–3100 K on cooling. At 0 and 0.2 T the structure is weak or absent; the paper states the 0.2 T exception on p. 6.

**Literature.** Two activated regimes have been reported in other superconductors [C-006, C-007].

**Alternatives.** A second, lower-Tc part of the sample or a weak-link network also gives two-step transitions. That concerns the cause, not the presence of two regimes.

**Standard practice.** A single crystal (P-11).

**Strongest reading.** At 1–7 T this crystal has two temperature ranges with different slopes d ln ρ/d(1/T). The claim as written is that, and it holds. What the second regime is like is judged under D-01 and D-02.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, Fig. 4b
- **Summary:** A shoulder in log ρ and a matching step in Uapp are visible at 1–7 T.

### A-07: Origin of broadening

**Claim (verbatim).** "Such behavior arises from the combined effects of critical superconducting fluctuations near the transition[16] and thermally activated flux motion[17–20]." (Sec. III, p. 2)

**Internal evidence.** The field broadens the foot of the transition strongly, which flux motion can do. The zero-field transition already spans from 92.5 K to below 80 K.

**Alternatives.** A spread of Tc from oxygen content, stacking intergrowths or pressure gradients, and weak links. At the 10⁻⁷ Ω·m level, 0.2 T alone moves the curve down by about 6 K (Fig. 1b), against about 13 K more from 0.2 to 7 T. That strong low-field sensitivity is what weak links produce. Nothing in the paper separates these (P-5).

**Strongest reading.** Fluctuations and flux motion contribute; they are not shown to be the whole cause.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a, Fig. 1b
- **Would settle it:** Current-density dependence of the foot at 0 and 0.2 T.
- **Summary:** Fluctuations and flux motion plausibly contribute, but inhomogeneity is not excluded and the zero-field width is already about 10 K or more.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
