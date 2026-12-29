# Group D: Figure of merit and comparisons

### D-01: power sensitivity

**Claim (verbatim).** "From the intercept of the square root scaling in figure 3b, we can determine that this corresponds to a figure of merit of 1.2 × 10−22 W/ Hz." (Sec. IV, p. 6)

**Internal evidence.** Fig. 3b shows n_w,limit ∝ 1/t, not a square-root law, so a power threshold in W/√Hz is not a time-independent constant. One reconstruction gives the printed value: 5.42e-6 (Fig. 13f, t = 1 s) × ħω (4.10e-24 J) × 5.2 MHz = 1.16e-22. That uses κ without its 2π; with κ_a = 2π × 5.2 MHz the result is 7.3e-22. This reconstruction is the reviewer's, not the paper's.

**Literature.** Ref. [32] defines sensitivity as ħω√α/η from dark-count rate and efficiency [C-003], a counting quantity with √t scaling.

**Alternatives.** Another product of constants may have been used; the paper does not say.

**Standard practice.** P-2: the derivation of a benchmark figure must be shown.

**Strongest reading.** No power sensitivity is established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3b, 13f; Eq. (12)
- **Would settle it:** Give the formula from threshold to W/√Hz and recompute it with a signal-to-noise-one threshold.
- **Summary:** No formula or uncertainty is given, and the threshold behind it is about ten times optimistic.

### D-02: similar to single-photon detectors

**Claim (verbatim).** "This is similar to what has been recently found for single photon detectors [32]" (Sec. IV, p. 6)

**Internal evidence.** The number compared is D-01's, which is not derived.

**Literature.** Ref. [32] reports 1e-22 W/√Hz for a counter that detects itinerant photons regardless of their waveform, with η = 0.43 and 85 s⁻¹ dark counts [C-003]. The quoted number is correct.

**Alternatives.** Matching numbers follow from different definitions: here the phase reference is the signal generator itself and the integration is coherent.

**Standard practice.** P-24: unlike detectors must be compared on a common task.

**Strongest reading.** The two numbers are numerically close; they do not measure the same capability.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-003; paper: Fig. 3b
- **Would settle it:** Compare both for the same signal (coherence time, unknown phase) at the same signal-to-noise.
- **Summary:** Ref. [32] counts incoherent photons of unknown phase; this measures a phase-locked tone.

### D-03: two orders better than qubit counting

**Claim (verbatim).** "about two orders of magnitude better than single photon detection schemes used recently in dark matter quantum sensing setups[33]." (Sec. IV, p. 6)

**Internal evidence.** The paper gives no value for [33].

**Literature.** Ref. [33] reports background occupation 7.3e-4 per cavity lifetime of 546 µs, efficiency 0.409 and 65 % duty [C-004]. Reviewer's conversion with the definition of [32] [C-003]: rate 1.34 s⁻¹, ħω√α/η = 3.98e-24 × 1.16/0.409 = 1.1e-23 W/√Hz (1.4e-23 with duty). That is about ten times below 1.2e-22.

**Alternatives.** [33] counts photons inside a cavity, not itinerant ones, so any conversion is approximate; no reasonable conversion was found that makes it a hundred times worse than the value here. The authors could point to Ref. [32], which gives 2-9e-21 W/√Hz for earlier qubit-based itinerant counters, 17-75 times worse than 1.2e-22 [C-003]; those are not the work cited as [33].

**Standard practice.** P-17: a superiority claim needs both numbers.

**Strongest reading.** No advantage over Ref. [33] is shown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-004, C-003
- **Would settle it:** State which number was taken from Ref. [33] and how it was converted.
- **Summary:** Ref. [33]'s measured background implies a power sensitivity near 1e-23 W/√Hz, better than claimed here.

### D-04: both benchmark detectors used TWPAs

**Check.** Ref. [32] uses a TWPA [C-003]. Ref. [33] states that its Josephson parametric amplifier was not in operation and that noise is set by the first-stage HEMT [C-004]; no TWPA appears.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003, C-004
- **Would settle it:** Correct the sentence for Ref. [33].
- **Summary:** Ref. [33] used a HEMT with its Josephson amplifier switched off.

## Group D summary

- Verdicts: 0 Supported, 0 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
