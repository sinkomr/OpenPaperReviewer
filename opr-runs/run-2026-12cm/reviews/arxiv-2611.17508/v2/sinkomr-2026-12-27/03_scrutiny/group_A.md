# Scrutiny, group A: Model, processing and method

### A-01: Radial equation of motion

**Check.** The radial divergence of D∥ r̂r̂ + D⊥(1 − r̂r̂) in two dimensions is D∥' + (D∥ − D⊥)/ρ, and Itô's lemma adds D⊥/ρ, as written; Eq. (3) is consistent. It holds for coplanar, force-free spheres; how far that describes the data is judged in F-01 and E-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (1), Eq. (3); C-001
- **Summary:** The 2D radial reduction of α times the tensor divergence plus D⊥/ρ is correct for coplanar, force-free spheres.

### A-02: Cut of the first 60 frames

**Check.** No figure shows any estimate against time after release; Fig. S1 varies the lag, not the start frame (P-6). The cut is a reasonable precaution, but that it removes the transient is only asserted.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Results p. 2; no transient shown
- **Would settle it:** D and C plotted against the first retained frame.
- **Summary:** No trace of a transient against time after release is shown, nor any test of the cut length.

### A-03: Choice of sampling interval

**Claim (verbatim).** "The sampling interval is chosen as the shortest ∆t at which D∥ has reached its plateau at every temperature (Supplementary Fig. S1), following Magazzù et al. [11]. This rule selects ten frames, 16.7 ms." (Results, p. 2; Fig. S1)

**Internal evidence.** Fig. S1 shows mean D∥ rising from about 0.053 to 0.090 µm²/s by 8 ms, then falling to 0.076–0.086 at 50–100 ms (read from p. 12, ±0.002).

**Literature.** Magazzù et al. take the smallest lags giving almost lag-independent values, separately for D (3 frames) and drift (10 frames) [C-005]. A published correction exists for that paper; its content could not be read.

**Alternatives.** The later decline could be finite-time averaging over the position dependence or slow tracker wander; neither is tested.

**Standard practice.** A lag scan of D⊥, α and the widths would show the dependence (P-7, P-16).

**Strongest reading.** 16.7 ms lies on a broad region within about 10 % of its maximum.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S1; C-005
- **Would settle it:** Table 2 and Fig. 6 recomputed at 8, 33 and 75 ms.
- **Summary:** Fig. S1 peaks near 8 ms and then falls by 5–15 %, so there is no flat plateau; [11] chose separate lags for diffusion and drift.

### A-04: Lag used for the drift

**Check.** The same paragraph reports that drift plateau search does not converge, and no drift-versus-lag data are shown. That non-convergence is stated by the paper, hence Minor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Results p. 2
- **Would settle it:** A plot of Csp against lag at each temperature.
- **Summary:** The drift never converged with lag, so decay of a transient seen in D∥ does not show the drift is free of it. The text states the non-convergence.

### A-05: Covariance estimator targets

**Check.** E[Δₖ² + 2ΔₖΔₖ₊₁] = 2DΔt + 2σ² − 2σ² for white noise [C-010, abstract]. It says nothing about noise in the binning variable h (E-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Methods p. 9; C-010
- **Summary:** The squared displacement plus twice the lag-one product cancels white localisation noise; this is the established estimator.

### A-06: Citation for blinking tweezers

**Claim (verbatim).** "the traps are switched off, and the subsequent trajectories are recorded without optical forces [10, 11]." (Introduction, p. 2)

**Internal evidence.** The sentence and the later one ('The same blinking architecture underlies related pair experiments', p. 2) cite [10, 11].

**Literature.** Paladugu et al. state that all six traps were always switched on during the measurements [C-006]. Magazzù et al. do use blinking tweezers [C-005].

**Alternatives.** A different blinking measurement might have been meant; the cited paper has none.

**Standard practice.** A citation should contain the technique it is cited for.

**Strongest reading.** Blinking tweezers for pair diffusion are established by [C-005] and [C-007]; no result here changes.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2; C-006; C-005
- **Would settle it:** Replace [10] with a blinking-tweezers source.
- **Summary:** Ref. [10] kept all optical traps on during its measurements; only [11] uses blinking tweezers.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
