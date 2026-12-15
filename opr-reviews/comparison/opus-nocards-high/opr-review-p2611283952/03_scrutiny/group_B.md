# Phase 3: Group B: Resonant diffraction: magnetic order and critical exponents

Passages, figures, tables and SM items were re-read before writing each block. Single agent; date 2026-12-15.

### B-01: Two components in the (1 2 0) rocking curve

**Check.** Fig. 1(g) at 110 K shows a maximum near 6.33° with a shoulder near 6.40°, fitted by two Gaussian-like components; the raw rocking curves in SM Fig. 4(a) show the same two features and their different temperature evolution.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(g); SM Fig. 4(a)

### B-02: Pk2 vanishes above 225 K, Pk1 survives to 240 K

**Check.** SM Fig. 4(a) shows the low-|ω| feature gone by about 220–225 K while a feature near −6.40° persists to about 240 K, and the 3D term of the fit in Fig. 2(a) reaches zero near 225 K. Fig. 2(b), however, plots Pk2 widths up to about 237 K; that inconsistency is treated under B-11.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SM Fig. 4(a); Fig. 2(a)

### B-03: Transition temperatures and exponents of Table I

**Claim (verbatim).** "Fitting the (1 2 0) integrated intensity profile (Fig. 2(a)) via Eq. 3 … yielding TN ≈ 240 K and T3D ≈ 225 K." (Sec. IV.A.1, p. 4; Table I)

**Internal evidence.** Table I gives TN = 244 ± 0.8 K and T3D = 225 ± 0.03 K for (1 2 0), and T3D = 227 ± 0.03 K for (3 2 4̄); the text and the rest of the paper use TN ≈ 240 K and T3D ≈ 225–226 K. A ±0.03 K uncertainty from data spaced by about 2–10 K (Fig. 2(a)), with TN and T3D both free, is far below the TN uncertainty of the same fit; its origin is not stated. Intensities carry no error bars. The seven-parameter fit runs over 100–250 K (reduced temperature up to about 0.56), and only about six points lie between 225 and 244 K.

**Literature.** Vale et al. fit the same order parameter over 10⁻³ < 1 − T/TN < 10⁻¹ with a temperature precision of ±0.01 K and examine χ² against the chosen TN [C-002] (P-24).

**Alternatives.** Exponents from a fit extending far below the transition are effective exponents that absorb non-critical behaviour; correlations between TN, T3D and the exponents in a seven-parameter fit can make the quoted uncertainties too small.

**Standard practice.** Stated uncertainties, critical-region fits and robustness to the fit range (P-3, P-19, P-24) are needed before exponents can be compared with universality classes.

**Strongest reading.** The (1 2 0) intensity vanishes near 240–244 K and its larger component near 225 K; the fitted exponents are effective values over a wide range, with uncertainties of unknown origin.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I; Fig. 2(a); Sec. IV.A.1; C-002
- **Would settle it:** Fits restricted to the critical region with stated temperature steps, data error bars, χ² against TN and T3D, and exponents as a function of the fit range.

### B-04: Eq. 3 decouples 2D and 3D correlations

**Claim (verbatim).** "Fitting the (1 2 0) integrated intensity profile (Fig. 2(a)) via Eq. 3 accurately decouples the quasi-2D-like and 3D-like magnetic correlations of the bulk system [25]" (Sec. IV.A.1, p. 4)

**Internal evidence.** Eq. (3) is fitted to the total integrated (1 2 0) intensity, and the 2D and 3D parts in Fig. 2(a) come out of the fit, not from separate peak areas. Yet the two components are resolved in angle (Fig. 1(g), SM Fig. 4(a)) and are fitted separately for the FWHM in Fig. 2(b). The fitted weights (0.29 for 2D at 110 K) agree roughly with the Pk1 area fraction read from Fig. 1(g) (about 0.3), so the decomposition is plausible as bookkeeping, but labelling the parts 2D and 3D is an assumption of the model, not a result of the fit.

**Literature.** Vale et al. [C-002], cited for this, report a single 3D ordering at TN = 226.80(6) K with β = 0.195(4) and a sharp second component only for TN < T < TN + 5.5 K, "presumably due to extrinsic, defect mediated scattering"; they do not decompose the order parameter into 2D and 3D terms.

**Alternatives.** Two crystallites or regions with different ordering temperatures would produce the same two-term intensity; nothing in the fit distinguishes this from two dimensionalities (see B-08).

**Standard practice.** Separate integration of each resolved component, and a test that discriminates dimensionality (P-26), would be the standard route (P-8).

**Strongest reading.** The (1 2 0) intensity can be described as a sum of two power laws vanishing at about 244 K and 225 K.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(g); Fig. 2(a, b); Eq. (3); C-002
- **Would settle it:** Order-parameter curves from the separately integrated Pk1 and Pk2 areas, together with L-scans establishing which component is 2D.

### B-05: (3 2 4̄) exponent is 3D XY

**Claim (verbatim).** "The temperature-dependent (3 2 4̄) integrated intensity (Fig. 2(a)-inset) yields a critical exponent consistent with the 3D XY universality class." (Sec. IV.A.1, p. 4; Table I)

**Internal evidence.** β = 0.334 ± 0.007 lies 2.1σ below the 3D XY value 0.3485 and 1.1σ above 3D Ising 0.3265 (and 5σ below Heisenberg 0.3689); against the paper's own quoted 3D XY value 0.345 it is 1.6σ away. The fit spans about 100–227 K (reduced temperature up to about 0.56) with about 13 points and visible scatter (for example the 150 K point, Fig. 2(a) inset). SM Fig. 4(b) shows the (3 2 4̄) rocking curve shifting by about 0.2° and changing shape (several sub-peaks at 100 K) with temperature.

**Literature.** Accepted values: 3D XY β = 0.3485(2), Ising 0.3265(3), Heisenberg 0.3689(3) [C-004]. Vale et al. measured the 3D order parameter of Sr2IrO4 and found β = 0.195(4), in the 2D XYh4 window [C-002], which the paper does not discuss.

**Alternatives.** An effective exponent from a wide fit range; a different true class (Ising-like or 2D XYh4 as in [C-002]).

**Standard practice.** Class assignment should weigh all candidate classes against the quoted uncertainty, within the critical region (P-24, P-25).

**Strongest reading.** The (3 2 4̄) effective exponent over 100–227 K is about 0.33, of the size expected for 3D classes; it does not single out 3D XY.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; Fig. 2(a) inset; SM Fig. 4(b); C-004; C-002
- **Would settle it:** A fit confined to the critical region with χ² compared across classes, and a discussion of the β = 0.195 found for the same order in [25].

### B-06: β2 confirms 3D criticality

**Claim (verbatim).** "The critical exponent β2 extracted from this analysis falls within the standard limits of 3D XY (β ≈ 0.345), and 3D Heisenberg (β ≈ 0.365) behaviors, essentially confirming 3D criticality [30, 32]." (Sec. IV.A.1, p. 4)

**Internal evidence.** β2 = 0.36 ± 0.08 (Table I). Its ±1σ interval, 0.28–0.44, spans every 3D class; the 2D XY effective value 0.23 is 1.6σ away, so the value does not exclude 2D behaviour either. A value whose interval spans the classes being compared cannot "confirm" one of them.

**Literature.** 2D XY effective β ≈ 0.23 [C-003]; 3D values [C-004]. [32] is a study of Sr3Ir2O7, checked as a record only.

**Alternatives.** Any class with β between about 0.2 and 0.45 fits within 2σ.

**Standard practice.** P-25: the assignment must allow for the quoted uncertainty and the alternatives.

**Strongest reading.** β2 is compatible with 3D criticality but does not discriminate between 3D and 2D classes.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I; C-003; C-004
- **Would settle it:** An exponent with an uncertainty small enough to separate 2D from 3D classes, from a critical-region fit of the separately integrated Pk2.

### B-07: β1 ≈ 0.25 is close to 2D XY

**Claim (verbatim).** "Remarkably, the (1 2 0) component (orange dashed fit in Fig 2(a)) that persists above T3D is well described by an exponent of β1 ≈ 0.25. This value is close to the 2D XY (β ≈ 0.26) universality class [24, 30, 33]." (Sec. IV.A.1, p. 4; Table I)

**Internal evidence.** β1 = 0.25 ± 0.06 (Table I). The 2D term is constrained mainly by about six points between 225 and 244 K (Fig. 2(a)), with no error bars. The value is 0.3σ from the 2D XY effective exponent 0.23, but also only 1.6σ from 3D XY (0.3485) and within 2σ of 2D XYh4 values down to about 0.13; it does not single out 2D XY. The paper's quoted 2D XY value, 0.26, is not the accepted one. Elsewhere the paper assigns the structural exponent 0.186 to 2D XYh4 (C-06), so two different 2D classes are invoked for what is described as the same order.

**Literature.** The 2D XY effective exponent is β̃ = 3π²/128 ≈ 0.23 [C-003]; Vale et al. likewise give "0.231 for 2D XY" [C-002]. Kosterlitz (cited [33]) states for the 2D XY model that "the mean magnetization is zero for all temperatures" [C-006], so it cannot be the source of a β value. Fujiyama et al. (cited [24]) concluded that the paramagnetic correlations follow the isotropic 2D Heisenberg model, not XY [C-001].

**Alternatives.** An effective exponent of a second region or crystallite with a higher TN (B-08); a 3D class within 2σ; finite-range rounding near TN.

**Standard practice.** P-24 and P-25 (critical-region fit; comparison with all classes); P-10 (a second method, such as critical scattering above TN, would test 2D XY independently).

**Strongest reading.** The component that persists to about 244 K has an effective exponent compatible with, but not specific to, 2D XY behaviour.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I; Fig. 2(a); C-003; C-006; C-001
- **Would settle it:** Separately integrated Pk1 intensity fitted in the critical region, with an uncertainty small enough to separate 2D XY from 3D classes, plus L-scans showing that this component is 2D.

### B-08: Two-stage ordering: in-plane order at 240 K, 3D order at 225 K

**Claim (verbatim).** "Below TN ≈ 240 K, the system establishes long-range in-plane antiferromagnetic (AFM) order, while weak interlayer coupling drives a subsequent bulk 3D AFM order below T3D ≈ 225 K." (Sec. I, p. 2; Sec. IV.A.1, p. 4)

**Internal evidence.** The evidence is the (1 2 0) rocking curve: two components offset by about 0.09° in ω (Fig. 1(g)), one vanishing near 225 K and one near 240–244 K (SM Fig. 4(a)). The persisting component has a sharp, temperature-independent width (Fig. 2(b)) and coexists with the other down to 110 K with a weight of about 0.29. No L-scan, polarization analysis or spatial mapping across the crystal is shown. The paper itself raises the possibility of "structurally tilted domains" and of "local strain, local structural distortions, or interstitial defects" (p. 4), and notes a similar component attributed to defects [25].

**Literature.** Fujiyama et al. find a single 3D ordering at TN = 228.5 K, with 2D correlations above it appearing as diffuse scattering streaked along l, which collapses into the Bragg peak at TN [C-001]. Vale et al. find a single TN = 226.80(6) K and attribute a sharp extra component just above TN to "extrinsic, defect mediated scattering" [C-002]. Cao et al. report weak ferromagnetism below 240 K in their crystals [C-014], so ordering temperatures between about 226 and 240 K are reported for different crystals.

**Alternatives.** (i) Two crystallites or regions of the sample, slightly misoriented (the 0.09° offset) and with different ordering temperatures, each with ordinary 3D order; the spread of reported TN values across crystals [C-001, C-002, C-014] makes this an ordinary explanation. (ii) A defect-related component, as in [C-002]. Nothing in the paper tests either: a sharp, angularly distinct component persisting down to 110 K is what a separate region would give, whereas critical 2D correlations would be expected to merge into the Bragg peak below the 3D transition.

**Standard practice.** A tier-3 departure from the accepted single transition needs tests aimed at the ordinary explanations (P-9, P-8): L-scans (P-26), spatial mapping with the focused beam, a second crystal (P-20), and magnetization of the same crystal.

**Strongest reading.** The crystal shows two angularly distinct magnetic components whose intensities vanish at about 244 K and about 225 K; whether they are two dimensionalities of one ordered phase or two regions is not established.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(g); Fig. 2(a, b); SM Fig. 4(a); p. 4; C-001; C-002; C-014
- **Would settle it:** L-scans and real-space maps (beam position scans) of both components, repeated on a second crystal with its magnetization measured.

### B-09: Crossover at T2D−3D ≈ 210 K

**Claim (verbatim).** "Our analysis identifies a crossover temperature (T2D−3D ≈ 210 K), below which enhanced interlayer magnetic coupling favors predominantly 3D correlations [14, 24]." (Sec. IV.A.1, p. 4; Table I)

**Internal evidence.** T2D−3D = 210 K appears in Table I with no uncertainty and is not a parameter of Eq. (3). It coincides with the gap in the Pk2 FWHM data between 200 K (0.35°) and 210 K (0.68°) (Fig. 2(b)) and with a single-point dip in α(Ir–O1) (C-05). Fig. 3(b)'s caption calls the same temperature "T3D ≈ 210 K", while T3D is 225–227 K everywhere else.

**Literature.** [14] is a theory paper; Fujiyama [C-001] reports no crossover below TN.

**Alternatives.** A change of fit behaviour of the Pk2 width (the jump between 200 and 210 K) rather than a physical crossover.

**Standard practice.** A crossover temperature should be defined by a stated criterion with an uncertainty (P-3) and named consistently (P-13).

**Strongest reading.** The Pk2 width changes its temperature dependence somewhere between 200 and 210 K.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; Fig. 2(b); Fig. 3(b) caption
- **Would settle it:** A stated criterion for the crossover, with an uncertainty, and FWHM data between 200 and 210 K.

### B-10: Pk1 width is temperature independent

**Check.** Fig. 2(b) shows the Pk1 width between about 0.06° and 0.08° from 110 K to about 237 K. No uncertainties are plotted, but the flatness is clear.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(b)

### B-11: Correlation-length exponent ν ≈ 0.69

**Claim (verbatim).** "The power-law critical exponent ν ≈ 0.69, extracted from the temperature-dependent FWHM of the fluctuating magnetic domains near the critical temperature TN (Fig. 2(b)), lies between the theoretical 3D XY (ν ≈ 0.67) and 3D Heisenberg (ν ≈ 0.71) values." (Sec. V, p. 9; Fig. 2(b))

**Internal evidence.** The fit uses about six Pk2 widths between 210 and about 237 K (Fig. 2(b)). The text (p. 3) and the fit in Fig. 2(a) say Pk2 "disappears above 225 K", so the widths plotted above 225 K belong to a component the paper elsewhere reports as absent. No uncertainty is given for ν. The quantity fitted is a rocking width (degrees) of a Bragg reflection below the transition; ν is defined by the divergence of the correlation length of critical fluctuations, normally from diffuse scattering above TN, and the fit is referred to TN although Pk2's own transition is T3D.

**Literature.** 3D XY ν = 0.6717, Heisenberg ν = 0.7112 [C-004]; Fujiyama et al. extract ν from the out-of-plane correlation length of diffuse scattering above TN [C-001].

**Alternatives.** A broadening from domain misorientation or from mixing with Pk1 as Pk2 weakens; a fit artefact near the component's disappearance.

**Standard practice.** ν should come from critical scattering above the transition, with resolution correction and uncertainties (P-3, P-25).

**Strongest reading.** The Pk2 rocking width increases steeply above about 210 K.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(b); Sec. IV.A.1, p. 3; Sec. V; C-004
- **Would settle it:** Critical diffuse scattering above T3D with resolution-corrected correlation lengths and a fitted ν with uncertainty.

### B-12: Qx correlation length of Pk2 shows weakening interlayer coupling

**Claim (verbatim).** "In contrast, Peak 2 shows a pronounced reduction in the Qx correlation length above ∼ 180 K, coinciding with the onset of FWHM broadening (black dashed line in Fig. 2(b)), consistent with a gradual weakening of inter-layer magnetic coupling." (Sec. IV.A.1, p. 4; Fig. 2(b) inset)

**Internal evidence.** The lower inset shows a Pk2 correlation length falling from roughly 150–170 nm at 110 K to roughly 50 nm near 210 K, with error bars on some points. Qx is a detector-plane direction (caption), which the paper does not relate to the c-axis; an in-plane width does not measure interlayer coupling. ξ = 2π/FWHM is used without stating the profile shape or the resolution correction values.

**Literature.** No source is cited for this inference.

**Alternatives.** In-plane domain size or strain changes; reduced intensity making widths less reliable.

**Standard practice.** Interlayer coupling is normally probed through the L-width of the magnetic peak (P-26).

**Strongest reading.** Pk2's detector-plane correlation length decreases above about 180 K.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b) inset; Sec. IV.A.1
- **Would settle it:** The correlation length along c* (L-scan widths) of Pk2 against temperature.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 6 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04, B-07, B-08, B-09
- Registry changes made in this phase: none
