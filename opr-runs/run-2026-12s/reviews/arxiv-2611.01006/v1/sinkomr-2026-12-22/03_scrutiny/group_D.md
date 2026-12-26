# Group D: Experiment

### D-01: Ground-state tunnel rate

**Claim (verbatim).** "We estimate a ground-state tunnel rate 𝛤𝐺 ≈ 2.93 ± 0.030 GHz, from the plateaus observed in the 𝐼𝑆𝐷 − 𝑉𝑆𝐷 curves near the charge degeneracy point" (III.D, p. 11; SM IV)

**Internal evidence.** Recomputed from S1-S2 with 400 and 257 pA: Γ_L = 8.5, Γ_R = 1.77 GHz, Γ_eff = 1.465 GHz, agreeing. The quoted inputs ±37 and ±3 pA propagate to δΓ_eff/Γ_eff = sqrt((0.391×37/400)² + (0.609×3/257)²) = 3.7 %, i.e. ±0.054 GHz (±0.11 GHz on Γ_G), not ±0.015. In Fig. S3 the positive branch keeps rising past the circled region (about 0.4 to 0.7 nA by 1.5 mV), so it is not a flat plateau. S1-S2 include spin degeneracy; the thermocurrent model does not.

**Literature.** [49] gives the same spin-degenerate expressions I+ = 2e γlγr/(2γr+γl) [C-006].

**Alternatives.** A second level or bias-dependent barriers would also raise the current above the first step.

**Standard practice.** Use one degeneracy convention in extraction and model (P-25).

**Strongest reading.** Γ_G is a few GHz; the quoted precision is not supported.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S3, SM IV; C-006
- **Would settle it:** Errors propagated, and the model redone with spin degeneracy.
- **Summary:** Value reproduces, but the ±1 % uncertainty does not follow from the inputs and the plateau is not flat.

### D-02: Lever arm

**Check.** Rough heights and widths of the two diamonds in Fig. 5b give 0.035 to 0.05, consistent with 0.0421. No uncertainty is given; it sets the energy axis used in Fig. 5d.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the diamond to reading accuracy.

### D-03: Excited-state lines

**Check.** Additional lines are visible in Fig. S4 away from the ground-state branches; attribution to N or N+1 rests on which branch they start from.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Extra spectroscopy lines are visible.

### D-04: Level spacing

**Check.** The construction in Fig. S4 gives about 0.23 meV along the black bar; the horizontal offset of the two drawn lines times their slope gives about 0.26 meV. No uncertainty is stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S4
- **Would settle it:** Fitted line positions with errors.
- **Summary:** About 0.23-0.26 meV; no uncertainty.

### D-05: Zero-drive thermocurrent shape

**Check.** Fig. 5d top shows about +3.4 and -3.1 pA, antisymmetric about zero. The paper does not explain the thermal difference with no drive (D-06).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Peak-dip shape is plain in the data.

### D-06: Zero-drive temperatures

**Claim (verbatim).** "The 𝐼𝑆𝐷 − 𝜀𝑔 curve at 𝑉𝑊𝑁 = 0 is fitted with ground-state TE-current (Eq. (5)), to obtain the electron temperatures as 𝑇𝐿 = 372 ± 16 mK and 𝑇𝑅 = 347 ± 15 mK" (III.D, p. 11)

**Internal evidence.** The recomputed Eq. (5) with these values gives ±3.65 pA at ∓0.048 meV, matching the data. The amplitude is set by the small difference T_L - T_R: changing (372, 347) to (388, 332) mK more than doubles it, and to (356, 362) reverses it. The paper identifies no source of heating at V_WN = 0 although T_L ≠ T_R; the base temperature is about 10 mK.

**Literature.** [32] fits similar temperatures and attributes the zero-drive difference to noise from the measurement circuit heating the source, checked by exchanging source and drain [C-003].

**Alternatives.** A preamplifier or bias offset gives a symmetric feature, not this shape; residual noise coupled through the source line could give heating (the explanation in [32]) or rectification.

**Standard practice.** State covariance of the two temperatures and check with the noise line disconnected.

**Strongest reading.** The width fixes a mean electron temperature near 0.36 K; the difference is an effective parameter.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d, III.D
- **Would settle it:** A zero-drive sweep with source and drain swapped, on this data set.
- **Summary:** Values reproduce the trace, but the paper does not explain the 25 mK zero-drive difference, on which the amplitude depends.

### D-07: Emergence and development of the features

**Claim (verbatim).** "Experimentally, as the source temperature increases, an additional extremum emerges in the thermocurrent which develops into a polarity reversal." (Abstract)

**Internal evidence.** Only two drive levels are shown, V_WN = 0 and 60 mVpp, one trace each, and no temperature is measured at 60 mVpp. At 60 mVpp the ε_g>0 side has -1.8, +1.2 and -3.4 pA with error bars near ±0.2 pA, so a sign change is resolved there. No intermediate drive shows an extremum emerging or developing into a reversal.

**Literature.** Sign reversals at high heating are reported before [C-005, C-004].

**Alternatives.** Noise rectification or a neighbouring charge transition also give structure that appears only with drive (D-09).

**Standard practice.** Several drive levels and repeated sweeps (P-17).

**Strongest reading.** At 60 mVpp the current has extra extrema and a sign change on the ε_g>0 side that are absent at zero drive.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5d
- **Would settle it:** The same sweep at several intermediate V_WN, repeated.
- **Summary:** Features are seen at one drive level; the described evolution is not shown.

### D-08: Noise drive as source heating

**Claim (verbatim).** "Another bias-tee at the source contact enables the application of white noise (𝑉𝑊𝑁 ) to induce heat and vary the electron temperature at the source." (III.D, p. 11)

**Internal evidence.** No thermometry at 60 mVpp. No bandwidth, attenuation or amplitude at the sample. The model holds T_R at its zero-drive value.

**Literature.** [32] (same group) applies white noise the same way and reports that the drain temperature rises nearly with the source: at 20 and 40 mVpp T_D reaches about 0.4-1.0 K for T_S about 0.45-1.25 K [C-003]. [32] also tests rectification by swapping source and drain, for the feature seen with no applied noise, and notes that unequal barriers can cause it [C-003].

**Alternatives.** (1) Rectification of the noise voltage across the asymmetric dot (Γ_L/Γ_R ≈ 4.8 from Fig. S3). At low noise frequency the rectified current goes as <δV²> d²I/dV² (this review's standard expansion, not taken from a source), which changes sign with gate voltage. Rectification of an ac drive in a dot is a known effect, studied for an open dot in [C-008]. Not addressed here; the swap check of [32] is not reported for this data. (2) Drain heating. (3) Gate-voltage smearing by noise coupling. None is excluded.

**Defence pass.** The paper's reply would be that the noise enters at the source and [32] shows source heating. [32] shows drain heating too, and its swap test does not cover the 60 mVpp trace.

**Standard practice.** Independent T_L, T_R at drive and a swap or frequency control (P-26, P-27).

**Strongest reading.** A noise drive on the source contact changes the zero-bias current; how much of it is a thermocurrent from source-only heating is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: III.D, SM VII; C-003; C-008
- **Would settle it:** Repeat at 60 mVpp with source and drain exchanged, and fit both temperatures.
- **Summary:** Source-only heating is assumed; the cited earlier work shows drain heating, and rectification is not excluded here.

### D-09: Assignment to the N-electron excited state

**Claim (verbatim).** "Since the features at 𝜀𝑔 > 0 correspond to the excited-state of the N-electron charge state, we inspect its role in the TE-current." (III.D, p. 13)

**Internal evidence.** The spectroscopy places an N-electron excited line; a resonance at about +ΔE is where a model reversal appears. The model that embodies the assignment does not match the data quantitatively (E-01, E-02).

**Literature.** Excited-state structure in thermopower is established [C-011].

**Alternatives.** Rectification (D-08), the next charge transition, or a combination of ground-state line shapes with different temperatures. Not tested by measurement.

**Standard practice.** A gate or drive dependence that tracks ΔE would test it.

**Strongest reading.** The features lie at energies of order ΔE on the side where an N-electron excited state would act: consistent with, not shown to be, its effect.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c-e; C-011
- **Would settle it:** Show that the feature position follows ΔE when ΔE is tuned (gate or magnetic field), with the contact-swap control.
- **Summary:** The assignment is plausible but rests on a model that does not fit the trace.

## Group D summary

- Verdicts: 3 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-04, D-06
- Registry changes made in this phase: none
