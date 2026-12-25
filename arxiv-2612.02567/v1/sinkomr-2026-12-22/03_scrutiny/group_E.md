# Phase 3: Group E, Spin transport

### E-01: ZZ slower than XX in H3

**Claim (verbatim).** "This hierarchy is indeed borne out by the data for our high-density three-dimensional sample H3" (p.5, Fig. 3c)

**Internal evidence.** Fig. 3c: at 0.3–2 µs C^ZZ exceeds C^XX by factors of a few, above the scatter.

**Literature.** No outside source is needed.

**Alternatives.** None material.

**Standard practice.** No further control is needed for the claim as judged.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Summary:** C^ZZ lies well above C^XX.

### E-02: Transport distinguished from decay

**Claim (verbatim).** "Our measurements of the local autocorrelations distinguish transport of the conserved component of the spin magnetization from the decay of the transverse components." (Abstract)

**Internal evidence.** Fig. 13 (L3, <1 ppm, where the paper says interaction dynamics are negligible): C^XX reaches ~0 while C^ZZ stays ~0.2 at 1 µs and ~0.15 late. There C^ZZ decays by pulse errors and dynamic disorder only. Dense H3 C^ZZ (~0.045 at 1 µs) is lower than L3 (~0.2), but H3's spin-lock envelope is also much lower (~0.25 against ~0.68, Fig. 16), so the comparison alone does not isolate interactions. The H3 model C1·C2·C3, with C2 measured, does fit C^ZZ; its no-interaction curve C1·C2 is not shown.

**Literature.** No outside source is needed.

**Alternatives.** Anisotropy of pulse errors and dephasing (ZZ is protected against transverse noise without any transport).

**Standard practice.** Divide dense by dilute or per-sample background and test against C3 (P-5, P-18). Checklist: P-5, P-18.

**Strongest reading.** In H3, C^ZZ decays more slowly than C^XX and follows a model with a simulated interaction term and a measured envelope, consistent with transport on top of extrinsic decay.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 13; Fig. 16
- **Would settle it:** Show C1·C2 without C3 beside the H3 data, or the background-corrected C^ZZ against DTWA.
- **Summary:** The non-interacting dilute control shows the same ZZ-over-XX hierarchy, so the hierarchy alone does not show transport.

### E-03: Slower transport in 2D

**Claim (verbatim).** "The transport is substantially slower in two-dimensional flakes than in three-dimensional ensembles." (Abstract; Fig. 3d)

**Internal evidence.** At 1 µs, Fig. 3d gives H2 ~0.18 and H3 ~0.045, a ratio of about 4 (2.5–6 from scatter). Fig. 17 intrinsic simulation gives 0.58 and 0.34, ratio ~1.7. Comparing the model curves with these intrinsic values, the extrinsic factor is ~0.34 for H2 and ~0.13 for H3. H3's spin-lock factor alone is ~0.25 at 1 µs (Fig. 16). No H2 spin-lock measurement is shown, the envelope used for the H2 curve is not stated, and H2 is extracted with H3's coefficients (Sec. VI.C.3). Simulated transport is slower in 2D, so the direction is supported by theory.

**Literature.** Diffusive t^-d/2 decay with disorder-delayed onset is reported in [C-004], consistent with the slower 2D expectation.

**Alternatives.** Different dynamic disorder or pulse-error factor in the 3 nm flake.

**Standard practice.** Measure the background per compared sample (P-18). Checklist: P-18.

**Strongest reading.** The conserved-spin autocorrelation measured in the 2D sample decays more slowly; the intrinsic part of the difference is expected from simulation but not isolated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; Fig. 16; Fig. 17
- **Would settle it:** A spin-lock measurement on H2 (and a check of its coefficients), then compare corrected C^ZZ.
- **Summary:** C^ZZ is higher in H2, but H2's extrinsic decay is not shown to be measured and the observed ratio is about twice the simulated intrinsic one.

### E-04: Model agrees with experiment

**Claim (verbatim).** "This agreement demonstrates that the measured signals capture the local spin autocorrelation associated with interaction-driven transport dynamics." (Supplement Sec. VI.C.3, p.33)

**Internal evidence.** Fig. 3c: C^XX data lie well below the curve at 0.3–0.6 µs and above it beyond 1.5 µs; C^ZZ follows the curve. The H3 model uses the measured spin-lock envelope.

**Literature.** No outside source is needed.

**Alternatives.** None material.

**Standard practice.** No further control is needed for the claim as judged. Checklist: P-10.

**Strongest reading.** The model reproduces the H3 C^ZZ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Would settle it:** Explain the C^XX discrepancy.
- **Summary:** C^ZZ agrees; C^XX departs by factors of several.

### E-05: Dilute sample shows no interaction effect

**Check.** Fig. 13a curves follow the data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 13a
- **Summary:** Model without interactions follows the L3 data; density is <1 ppm.

### E-06: Diffusive regime only at long times

**Claim (verbatim).** "our DTWA simulations recover the expected diffusive power-laws only at times t ≳ 100 µs, beyond the experimentally accessible evolution times for both H2 and H3" (p.5)

**Internal evidence.** Read from Fig. 17: the guide slope is met from ~30 µs (H3) and ~300 µs (H2). Both exceed the ~3 µs window, so the main point holds.

**Literature.** No outside source is needed.

**Alternatives.** None material.

**Standard practice.** No further control is needed for the claim as judged.

**Strongest reading.** Diffusion is not reached in the experimental window.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 17
- **Would settle it:** State the two onset times.
- **Summary:** H3 reaches t^-3/2 near 30 µs, H2 near 300 µs.

### E-07: Consistent with spin diffusion

**Claim (verbatim).** "The conserved S z density relaxes more slowly than the transverse S x spin components, consistent with spin diffusion" (p.2)

**Internal evidence.** The paper itself says the diffusive regime is beyond reach, so the data cannot test diffusion.

**Literature.** No outside source is needed.

**Alternatives.** None material.

**Standard practice.** No further control is needed for the claim as judged.

**Strongest reading.** The ordering is what conservation predicts.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.5; Fig. 17
- **Would settle it:** Longer-time data showing a power law.
- **Summary:** Slower relaxation follows from conservation; no diffusive law is observed.

## Group E summary

- Verdicts: 2 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03
- Registry changes made in this phase: none
