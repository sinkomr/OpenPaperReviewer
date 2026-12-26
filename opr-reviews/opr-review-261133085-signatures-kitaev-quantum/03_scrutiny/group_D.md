# Group D: Thickness dependence and two-component relaxation

### D-01: Thicker flake, shorter T1

**Claim (verbatim).** "its T1 values are lower than those of flake-1 (thickness of ~8 nm), consistent with a larger magnetic-noise contribution from the thicker flake in the paramagnetic regime43." (p.6)

**Internal evidence.** Fig. S8 and the printed values: flake-2 vs flake-1 (ms) at 250 K 2.44 vs 3.93; 150 K 5.56 vs 6.25; 100 K 5.83 vs 6.66; 60 K 3.72 vs 5.81. So above ~50 K flake-2's T1 is shorter. Below 45 K the slow component of flake-2 (6–8 ms, 15.1 ms at 4.3 K) is longer than flake-1's T1 (3.3–5.8 ms), so the statement holds only where a single T1 is defined.

**Literature.** Ref. [43] (not opened) is the authors' prior room-temperature thickness study.

**Alternatives.** The two flakes sit on different NV spots; spot-to-spot differences in intrinsic T1 (Q-1) are not controlled, and there is one flake per thickness.

**Standard practice.** P-15 (one flake per thickness), P-6 (no flake-free reference next to each flake).

**Strongest reading.** Above ~50 K the NVs under the 95 nm flake relax faster than those under the 8 nm flake, consistent with more noise from the thicker flake; below 50 K the comparison is ambiguous because the slow component is longer.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. S7, S8
- **Would settle it:** Several flakes of each thickness on the same diamond region, each with an adjacent off-flake reference.

### D-02: Two-component decay below ~50 K

**Claim (verbatim).** "Figure 3a shows the evolution of the NV T1 from a single-exponential decay at higher temperatures to a two-component decay below ~50 K." (p.6)

**Internal evidence.** In Fig. 3a and Figs. S7, S9, S11 the raw curves for flakes 2 and 3 at ≤ 45 K show a drop of roughly half the signal within the first ~10–100 µs, a shoulder, and a second decay at ms times; this two-step shape is visible by eye. At 50 K the curve already shows an early drop but was fitted with a stretched exponential (η = 0.37). The temperature at which the description switches from Eq. 5 to Eq. 6 (between 50 and 45 K) is the analyst's choice; no goodness-of-fit comparison is shown, and η falls continuously from ~100 K (D-04). The fast time constant is 8–100 µs (Figs. S7, S9, S11), with the first τ point at ~10 µs, so below ~20 K the fast decay is sampled by one or two points (P-32).

**Literature.** Not needed for the observation.

**Alternatives.** None for the existence of a fast-decaying fraction; the "below ~50 K" onset is set by the model switch rather than by a test.

**Standard practice.** P-29, P-31: residuals and a model-comparison criterion at each temperature; P-32: start τ at ≤ 1 µs if the fast component is to be quantified.

**Strongest reading.** Under flakes 2 and 3, a fast-decaying fraction (time constant tens of µs or shorter) appears on cooling and is clearly separated from the slow decay below ~45 K; its onset is gradual (η falls from ~100 K).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a; Figs. S7, S9, S11

### D-03: Thick flakes bi-exponential, thin flake and off-flake single (headline)

**Claim (verbatim).** "Below 50 K, thicker (> 90 nm) flakes exhibit a distinct bi-exponential T1 decay, unlike the single-exponential behavior observed for off-flake and thinner (8 nm) flake measurements" (Abstract)

**Internal evidence.** Fig. 3b (10 K, 9.59 mT) shows the contrast directly; Figs. S4 and S6 show single-step decays for flake-1 and off-flake at 9.59 mT down to 4.3–5 K. This is one flake at 8 nm, two flakes at 95 and 150 nm, and one off-flake spot. At 27.86 mT, flake-1 curves at ≤ 12 K have a starting amplitude of ~0.006 versus ~0.04 above 80 K (Fig. S5), i.e. most of the contrast is gone by the first τ point; a decay component faster than 10 µs would be invisible, so "single-exponential" for the thin flake is established only within the sampled τ window. (At 9.59 mT, flake-1 and off-flake both lose roughly half their amplitude at low T, so the 9.59 mT comparison is less affected.)

**Literature.** Not needed.

**Alternatives.** (i) Thickness is confounded with everything else that differs between flakes: position on the diamond, contact and bubbles (thicker flakes conform less), lateral size relative to the 23 µm laser spot, residue. (ii) A fast component under the thin flake that is faster than the first τ point.

**Standard practice.** P-15 (one flake per thickness), P-27 (coverage and contact of the probed spot), P-32.

**Strongest reading.** At 9.59 mT and 10 K, NVs under the 95 nm and 150 nm flakes show a resolved fast (~10–50 µs) plus slow (~ms) decay, while NVs under the 8 nm flake and off flake show a single ms-scale decay within the sampled window. That thickness controls this is not established from one thin and two thick flakes.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; Figs. S4, S5, S6, S7, S9
- **Would settle it:** Several flakes per thickness (including 20–60 nm), with τ starting at ≤ 1 µs, measured in one cooldown.

### D-04: Stretching exponent falls below ~100 K

**Check.** Fig. 3d (flake-2): η ≈ 0.7–0.8 from 100 to 250 K (with scatter down to ~0.6 at 210 K), ~0.67 at 70 K, ~0.55 at 60 K, ~0.37 at 50 K. Fig. S10b (flake-3) shows the same fall from ~0.75 at 100 K to ~0.3 at 45 K. The stated numbers agree with the figures; "sharp" describes a fall over ~50 K. One reading: η falls mainly below ~70 K for flake-2 and below ~100 K for flake-3.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-05: Fast component falls; slow component rises then falls

**Claim (verbatim).** "The fast component decreases continuously upon cooling, whereas the slow component increases toward the antiferromagnetic ordering temperature before decreasing at lower temperatures." (p.6)

**Internal evidence.** Flake-2 (Fig. S7): T1_f falls from 48.5 µs (45 K) to ~8–10 µs below 10 K — but values below ~15 µs are at or below the first sampled τ (~10 µs), so the low-T part of the trend is near the measurement floor. T1_s: 5.50 (45 K), 4.77 (40 K), 6.4–6.7 (18–30 K), 8.16 (15 K), 6.6–7.7 (5–14 K) and 15.12 ± 0.18 ms at 4.3 K. The rise toward ~15 K is present; the "decrease" below it is ~1–2σ and is reversed by the 4.3 K value, which Figs. 3c and S8 do not appear to show (both show ~7 ms at the lowest temperature; Q-9). Flake-3 (Fig. S9) T1_s scatters between 6.4 and 10.3 ms below 20 K without a clear trend.

**Literature.** Not needed.

**Alternatives.** Correlated fit parameters (amplitudes vs. time constants not reported, P-30); resolution floor for T1_f.

**Standard practice.** P-30, P-32.

**Strongest reading.** The fast time constant shortens on cooling from ~50 µs at 45 K toward the ~10 µs sampling floor; the slow component rises from ~5 to ~8 ms between 45 and 15 K; its behaviour below 15 K is not resolved.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; Figs. S7, S8, S9
- **Would settle it:** Fits with reported amplitudes and parameter correlations, using τ starting below 1 µs, and the 4.3 K point plotted.

### D-06: Increasingly heterogeneous magnetic-noise environment (headline)

**Claim (verbatim).** "We therefore attribute the emergence of two resolvable relaxation components to an increasingly heterogeneous magnetic-noise environment in the thicker α−RuCl3 flakes." (p.6; abstract wording "suggesting an increasingly heterogeneous magnetic noise environment")

**Internal evidence.** A two-component decay in an ensemble means the probed NVs fall into (at least) two groups with very different relaxation rates: ~10–50 µs and ~5–15 ms. The slow group's T1 below 45 K (flake-2: 5–8 ms, 15 ms at 4.3 K; flake-3: 5–11 ms) is comparable to the off-flake T1 (8–13 ms) and longer than T1 under the thin flake (3–5 ms) (Figs. S6, S7, S8, S9). The fast group relaxes ~100–1000 times faster than NVs under the thin flake. The amplitudes of the two groups are not reported, though from Fig. 3a they are roughly equal.

**Literature.** Refs. [60]–[62] (not opened) are cited for heterogeneity in ensembles.

**Alternatives.** (i) Spatially heterogeneous coupling between NVs and the flake rather than heterogeneous dynamics in the flake: part of the ~23 µm laser spot not covered by the flake, bubbles or gaps under a stiff thick flake, or edges and steps (Figs. S2, S3 show flake edges near the AFM-imaged regions). Any fixed spread in coupling becomes visible as two components once the flake's noise grows on cooling (B-04), without any change in the flake's dynamics at 50 K. The near-equality of the slow T1 with the off-flake T1 is what one would expect if the slow group were weakly coupled or uncovered NVs. Nothing in the paper excludes this: the collection volume, the coverage of the spot and the flake–diamond contact are not reported (P-27). (ii) NV–NV cross-relaxation: argued against (A-03). (iii) Charge-state dynamics: argued against without a test (A-04).

**Standard practice.** P-8, P-27: confocal maps or a spot-position series across the flake; P-29: physical justification for two components.

**Strongest reading.** Under the two thick flakes the probed NVs experience strongly unequal relaxation below ~45 K: a "heterogeneous noise environment" in the sense of a spread of rates among NVs is shown. Whether the heterogeneity is in the flake's magnetism or in the NV–flake geometry is not determined.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3a–c, S6, S7, S8, S9; Methods p.10 (23 µm spot)
- **Would settle it:** A confocal T1 map (or a series of spots at increasing distance from the edge, well inside the flake) under a thick flake at 10 K, with the collection volume stated, showing whether the fast and slow fractions are spatially segregated.

### D-07: Evidence for heterogeneous low-temperature magnetic dynamics

**Claim (verbatim).** "Thus, the bi-exponential response provides evidence for heterogeneous low-temperature magnetic dynamics." (p.6)

**Internal evidence.** As D-06. The step from "NVs see a spread of relaxation rates" to "the magnet's dynamics are heterogeneous" requires excluding geometric and coverage heterogeneity, which is not done.

**Literature.** None specific.

**Alternatives.** As D-06 (i); also inhomogeneity of the flake itself (stacking faults, thickness steps, strain from transfer) would be "heterogeneous" but not intrinsic low-temperature dynamics (P-23).

**Standard practice.** As D-06.

**Strongest reading.** The NV ensemble under thick flakes experiences heterogeneous noise below ~45 K; heterogeneous magnetic dynamics is one possible cause.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.6; Figs. 3, S7, S9
- **Would settle it:** As D-06.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02 (F-10, F-11), D-07 (F-13)
- Registry changes made in this phase: none
