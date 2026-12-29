# Group B: Edge kinetics under LED illumination

### B-01: Edge speed under LED

**Claim (verbatim).** "Under uniform 385 nm illumination, degradation advances from the flake edges at 80–100 nm/s and slows to below 50 nm/s as the front progresses" (Abstract, p. 1)

**Internal evidence.** Fig. 2b (from 10 s, ±10 nm/s): both channels start near 110 nm/s, the Deal-Grove curve near 90 nm/s, and after about 75 s values are mostly 20–40 nm/s. In the first few seconds Fig. 2a shows a slower onset (about 0.3 µm in 5 s), so 'immediately' (p. 5) is loose. Fig. 4b gives about 35–46 nm/s as fitted linear speeds for two bare flakes. The LED irradiance, humidity and temperature are not stated, so the numbers cannot be transferred (P-13).

**Literature.** None needed.

**Alternatives.** Stage drift or focus change; none is visible in Fig. 1.

**Standard practice.** Irradiance and ambient conditions should accompany a degradation rate (P-13).

**Strongest reading.** In the flake shown, the front starts near 100 nm/s and falls below 50 nm/s.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; paper: Fig. 4b
- **Summary:** Fig. 2b shows the stated slowdown for one flake; irradiance is not given.

### B-02: Front decelerates

**Check.** Fig. 2a is concave for both channels: about 4 µm by 60 s and about 3 µm more in the next 100 s. The instantaneous speed in Fig. 2b is not monotonic (it even turns negative), so 'monotonically' holds only for a long-window average.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** The displacement curve is clearly concave; the running speed is noisy.

### B-03: Square-root law rejected

**Claim (verbatim).** "this model does not reproduce the measured slowdown and clearly overestimates the initial speed of the iSCAT front (Figure 2a,b, dashed lines)" (Results, p. 5)

**Internal evidence.** The dashed curve lies about 1 µm above the iSCAT points near 10–25 s. The data have a slow onset in the first seconds, which a √t law pinned at the origin cannot follow. Over the whole record the dashed and solid curves differ by less than the excursions of the data.

**Literature.** None.

**Alternatives.** Delayed onset (induction) followed by √t; a power law with exponent between 0.5 and 1.

**Standard practice.** Residuals and a common offset for competing models (P-7).

**Strongest reading.** A √t law with zero onset fits the early iSCAT data worse than the Deal-Grove curve.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Would settle it:** Fit sqrt(t - t0) and a free power law t^n, with residuals.
- **Summary:** A square-root law starting at t = 0 overshoots early; one with a free onset was not tried.

### B-04: Deal-Grove, transport-limited edge kinetics

**Claim (verbatim).** "a behavior captured by a Deal–Grove model of oxidation limited by transport through the degraded layer" (Abstract, p. 1)

**Internal evidence.** One flake's iSCAT and PL traces are fitted. No residuals, goodness of fit, A, B or uncertainty on τ are given, although D values carry errors (p. 7). The iSCAT fit gives τ ≈ 30 s and the PL fit of the same front τ ≈ 2 s, where Deal-Grove and √t cannot be told apart (p. 6). Check of scale, with D = B/2 = 0.25 µm²/s so B = 0.5 µm²/s and A = √(τB) = √(30 s × 0.5 µm²/s) = 3.9 µm: x(200 s) = (A/2)[√(1+4Bt/A²) - 1] = 8.3 µm, matching Fig. 2a. So the fit is self-consistent.

**Literature.** [35] derives x² + Ax = B(t+τ) for silicon oxidation [C-006, abstract]; it applies when a reactant crosses a layer to react at its far face. [36] finds oxygen- and light-induced degradation of MAPbI3 films with fast oxygen ingress [C-004]; it does not report a lateral Deal-Grove front.

**Authors' reply.** Coated edges lose the deceleration (Fig. 4), as expected if supply from outside sets it. That contrast is between unmatched groups (D-02, E-01) and does not probe transport through the degraded strip.

**Alternatives.** Other causes of deceleration: irradiance non-uniformity across the flake; accumulation of volatile products at the front; thickness varying away from the edge; loss of light reaching the front through the roughened layer. None is excluded.

**Standard practice.** A transport-limited mechanism is normally shown by scaling with reactant pressure or layer properties, not by curve shape alone (P-6, P-7).

**Strongest reading.** The edge front in the flake shown decelerates in a way a Deal-Grove curve can describe, which is consistent with, but does not show, supply through the degraded strip.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b; C-006; C-004
- **Would settle it:** Residual-based comparison of Deal-Grove with other decelerating laws over several flakes, plus the dependence of B and B/A on oxygen partial pressure and irradiance.
- **Summary:** The curve describes one trace; transport through the degraded layer is not independently tested.

### B-05: PL crossover difference due to SNR

**Claim (verbatim).** "We attribute this to the lower signal-to-noise ratio of the PL channel (10× longer exposure, Methods) and to PL changes that are not tied to the structural front" (Results, p. 6)

**Internal evidence.** τ differs by a factor of 15 between channels viewing the same front, while Fig. 2a shows the two position traces close to each other for 150 s. A longer PL exposure by itself raises PL signal to noise, and the reported PL jitter is the smaller (72 vs 126 nm). Differences in the first 25 s, not noise, can move τ.

**Literature.** [19] supports that PL brightens under illumination in MAPbI3 films [C-009].

**Alternatives.** τ is poorly constrained by these data in either channel, so the two values are both within its uncertainty.

**Standard practice.** Confidence intervals on τ (P-8).

**Strongest reading.** The two channels give very different τ; why is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI p. 21; paper: p. 6
- **Would settle it:** Refit iSCAT after degrading it to the PL noise and frame rate, and see whether τ moves from 30 s to 2 s.
- **Summary:** Neither a lower PL signal-to-noise ratio nor a PL-specific bias of the front is demonstrated.

### B-06: Diffusivity lower bound

**Claim (verbatim).** "DP L = 0.17 ± .02 µm2 s−1 , and Discat = 0.25 ± 0.03 µm2 s−1 ) which can be used to estimate a lower bound for the diffusion of the reactive species as D = B/2" (Results, p. 7)

**Internal evidence.** In Deal-Grove, B = 2 D C*/N1 (C*: reactant concentration in the layer; N1: reactant molecules consumed per unit volume). So B/2 = D·C*/N1, which is below D only if C* < N1. For O2 from air (about 9 mol/m³) against a solid of several thousand mol/m³ this holds comfortably. The paper states neither the relation nor the condition. The ± values appear to be fit errors of one flake.

**Literature.** [35] defines B [C-006, abstract; the expression for B is recalled from the model and was not read in this run].

**Alternatives.** If the slowdown has another cause, B is not a diffusivity.

**Standard practice.** Uncertainty including model choice (P-8).

**Strongest reading.** Given the Deal-Grove assumption, the reactant diffusivity is at least a few tenths of µm²/s.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7; C-006
- **Would settle it:** State the assumption C*/N1 < 1, the origin of the error bars and the flake-to-flake spread.
- **Summary:** A bound only if the Deal-Grove picture holds and the species is dilute; neither condition is stated.

### B-07: Comparison with ionic diffusion

**Check.** 0.25 µm²/s = 2.5×10⁻⁹ cm²/s; [37] estimates 10⁻¹² cm²/s for iodide ions at 320 K [C-005], a ratio of 2.5×10³. The reference value is a calculated estimate for a different (3D) compound.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-005
- **Summary:** 0.25 µm²/s is 2500 times the cited 1e-12 cm²/s.

### B-08: Transport through porous degraded region

**Claim (verbatim).** "This suggests that reactive species transport occurs through the degraded, more porous, regions rather than through the perovksite lattice" (Results, p. 7)

**Internal evidence.** The rough, strongly scattering texture behind the front (Fig. 1b) and the large D fit this. Conversion to PbI2 removes the bulky organic cations: with a 1.63 nm layer spacing [C-001] and an assumed in-plane period of 0.63 nm (recalled, not checked), the formula volume is about 0.65 nm³ against 0.12 nm³ for PbI2, so most of the volume is lost or reorganised.

**Literature.** None further.

**Alternatives.** Transport along the layer planes of the crystal; [34] assigns faster lateral degradation to easier diffusion "along the inorganic layers" [C-001].

**Standard practice.** Imaging of the degraded layer.

**Strongest reading.** Transport is much faster than lattice ion diffusion, so some other path is involved.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b
- **Would settle it:** AFM or electron microscopy of the degraded strip.
- **Summary:** Plausible and worded as a suggestion, but porosity is not measured.

## Group B summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-04, B-06
- Registry changes made in this phase: none
