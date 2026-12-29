# Phase 3: Group E, Chirp-MEOW sequence

### E-01: Scission reduces τ on each MEOW

**Claim (verbatim).** "Specifically, we show an example where chain scission dramatically reduces the relaxation time of the fluid on each MEOW." (Abstract)

**Internal evidence.** Sec. V calls the cause 'hypothesized'; the abstract states it. No chirp follows MEOW 2, so no second reduction is measured. Post-scission G' is lower than before at the measured frequencies (≥ 4 rad/s), so something changed.

**Literature.** No outside source used.

**Alternatives.** Sample ejection or edge fracture after the 20 N overload (images stop at ε = 10.78; MEOW 1 runs to 16.25); incomplete relaxation or reversible structure; trapped bubbles. The unchanged G'' argues against large loss, but G'' is dominated by solvent. Scission itself is plausible and not excluded.

**Standard practice.** P-4 departs: no control. n of the sequence is not stated (P-10).

**Strongest reading.** After one MEOW run that overloaded the transducer, the high-frequency elastic response of the sample was lower.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Fig. 5, Fig. 7, Table I
- **Would settle it:** Chirp after MEOW 2; chirp-chirp control; molar-mass measurement (GPC) of recovered sample against unsheared fluid.
- **Summary:** Only one post-MEOW characterization exists, its τ rests on extrapolated data, and scission is not tested.

### E-02: Relaxation time falls from 0.71 to 0.077 s

**Claim (verbatim).** "relaxation time with each subsequent stretch (cycle 1: 0.71 s, cycle 2: 0.077 s; see appendix)." (Sec. V, Table I)

**Internal evidence.** For a generalized Maxwell model τ̄η = Σηiτi/ηp and Σηiτi = lim G'/ω² (ω→0). Table I: pre 0.712 × 0.329 = 0.234 Pa s²; post 0.0771 × 0.159 = 0.0122 Pa s². Fig. 7 shows post-scission G' below ≈4 rad/s as 'x' symbols, 'necessary extrapolation ... matching the shape of the pre-scission data'; the post fit passes through them. So the reported τ follows the chosen extrapolation. The vertical placement rule is not given.

**Literature.** Identity derived here from G'(ω) = Σ Gi(ωτi)²/(1+(ωτi)²).

**Alternatives.** A smaller change of τ is compatible with the measured points alone.

**Standard practice.** P-14 departs; no uncertainty on either τ (P-2).

**Strongest reading.** The elastic modulus at 4-170 rad/s decreased; the size of the change in τ̄η is not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7 and caption, Table I
- **Would settle it:** Measure post-MEOW G' at low enough frequency, or give τ with the range allowed by different extrapolations.
- **Summary:** The post-scission τ is fixed by the low-frequency G' limit, which was extrapolated, not measured.

### E-03: Rate updated after each chirp

**Check.** Fig. 5(a): 11.52 s for ε = 16.25 (α = 1.41 s⁻¹) and 0.914 s for ε = 11.86 (α = 13.0 s⁻¹), equal to 1/τ for each. Whether τ is right is E-02.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 5(a): 11.52 s for ε = 16.25 (α = 1.41 s⁻¹) and 0.914 s for ε = 11.86 (α = 13.0 s⁻¹), equal to 1/τ for each. Whether τ is right is E-02.

### E-04: Waveform shape changes between cycles

**Claim (verbatim).** "the waveform amplitude and shape both change in response to how the sample mutates" (Sec. V (also abstract))

**Internal evidence.** Eq. (6) depends only on Wi and ε; Eq. (A34) gives γ(ε, Wi). With Wi = 1 in both cycles γ(ε) is the same; γ̇ scales with α. Not marked headline: the abstract's result rests on the rate update (E-03), not on a change of shape.

**Literature.** Not needed.

**Alternatives.** 'Shape' could mean shape against clock time, where a time compression changes slopes; the abstract's wording 'shape of the MEOW' is then a restatement of the rate change.

**Standard practice.** Recomputable.

**Strongest reading.** Rate amplitude, time constant and duration change; the strain history in ε does not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. (4), (6), (A34)
- **Would settle it:** Say that the rate and duration change, or show the two γ(ε) curves differ.
- **Summary:** Rate amplitude and time constant change; at fixed Wi = 1 the strain history as a function of ε is identical.

### E-05: Sample free of fracture and secondary flow

**Claim (verbatim).** "This experiment also clearly depicts that the sample is homogeneous and free of edge-fracture or other secondary flows that might be indicators of experimental artifacts" (Sec. V, Fig. 5(c,d))

**Internal evidence.** Frames at ε = 7.96-10.78 show a smooth two-lobed pattern. The 20 N limit starts at ε ≈ 10.2 (MEOW 1) and ≈ 10.6 (MEOW 2). MEOW 1 continues to 16.25, where ∆σ/α falls. Images are ratios to early frames; the rim is at the field edge.

**Literature.** The imaging method (refs. 30, 31) is a patent application and an unpublished paper; not available.

**Alternatives.** Fracture or ejection after the last frame shown, or during cessation before chirp 2.

**Standard practice.** P-12 met only up to ε ≈ 10.8; no detection sensitivity for edge defects is shown (P-15).

**Strongest reading.** No gross inhomogeneity is visible in the frames shown, up to about the force limit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b-d)
- **Would settle it:** Show frames or edge video to the end of each MEOW, including the Fig. 4 runs, and after cessation.
- **Summary:** Images cover only ε ≤ 10.78 of one sequence; the rest of MEOW 1 after force overload is not shown.

### E-06: Similar birefringence at equal strain

**Check.** The frame pairs look alike; this is a qualitative statement and no retardance is extracted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The frame pairs look alike; this is a qualitative statement and no retardance is extracted.

### E-07: Same constant Wi achieved each cycle

**Claim (verbatim).** "we are truly achieving our target of selecting the same constant Weissenberg number for each cycle (Wi = 1)." (Sec. V)

**Internal evidence.** Fig. 4(c) Wi = 1 data give αeff/α ≈ 1.7-2.9 (A-01). MEOW 2 lies below the UCM curve in Fig. 5(b). Similar images do not measure a rate.

**Literature.** [C-002] for the effective-rate definition.

**Alternatives.** Matching images could follow from matching principal stresses at similar strain, whatever the rate.

**Standard practice.** P-13, P-14 depart. Not marked headline: the abstract claims the update of rate and waveform (E-03, E-04), not the achieved effective rate, which only Sec. V asserts.

**Strongest reading.** Each MEOW was commanded at α = 1/τ with τ taken from the preceding fit.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-02, A-01
- **Basis:** paper: Fig. 4(c), Fig. 5(b), Table I
- **Would settle it:** Compute αeff/α from measured stresses in both cycles and determine τ from measured data.
- **Summary:** Neither the second-cycle τ nor the effective rate is verified; at Wi=1 the computed rate is well above target.

### E-08: Sequences drive path-dependent states

**Claim (verbatim).** "we demonstrate how sequences of alternating characterization (chirps) and large-amplitude actuation (MEOWs) drive polymeric liquids through path-dependent microstructural states." (Abstract)

**Internal evidence.** Chirp 2 differs from chirp 1 (Fig. 5(b), Fig. 7). Only one history was run.

**Literature.** Not needed.

**Alternatives.** Irreversible damage or loss from a single overload, with no dependence on path.

**Standard practice.** P-4, P-10 depart.

**Strongest reading.** A chirp-MEOW loop can be run without unloading, and the fluid changed after the first MEOW.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Fig. 7
- **Would settle it:** Replicate, and compare different orders or histories reaching the same total strain, with a chirp-only control.
- **Summary:** One two-cycle sequence shows a change after MEOW 1; path dependence is not tested.

## Group E summary

- Verdicts: 2 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
