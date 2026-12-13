# Group B: Vertical scaling

Re-read: Sec. 3.1 (pp. 7–8), Fig. 2a–d (viewed at 300 dpi), SI S3 (Eqs. 1–4), Fig. SI-1, Table 1.

### B-01: resistances unchanged after thinning

**Claim (verbatim).** "Despite the twofold reduction in thickness, the longitudinal and Hall resistances remain essentially unchanged (Figs. SI-1a,b)." (Sec. 3.1, p. 7)

**Internal evidence.** Figs. SI-1a,b show Rxx and Rxy only for the thinned 14 at.% Hall bar. No as-grown trace, geometry or sheet resistance is given in this paper, so the comparison cannot be made from the figures cited. If true, the statement has a consequence the paper does not discuss: an unchanged Hall slope means an unchanged sheet carrier density, so removing half the doped layer removed no carriers (see B-03).

**Literature.** The as-grown values are in ref. 18 [C-001], reached only as abstract, which gives no resistances.

**Alternatives.** Different Hall-bar geometry, or conduction partly outside the thinned layer (buffer, P-51), could produce similar resistances.

**Standard practice.** Show as-grown and thinned data, with geometry, on the same axes (P-6, P-18).

**Strongest reading.** The thinned layer has Rxx ≈ 285–360 Ω and Rxy ≈ ±75 Ω at ±9 T (Fig. SI-1a,b); the comparison with the as-grown layer is asserted.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. SI-1a,b; C-001
- **Would settle it:** As-grown and thinned Rxx, Rxy and sheet density on the same Hall-bar geometry.

### B-02: SdH persist after thinning

**Check.** Fig. 2a shows oscillations in dRxx vs 1/B with about four periods (extrema #1–#6 between 1/B ≈ 0.12 and 0.30 T⁻¹), damped smoothly from 2 to 10 K; the raw Rxx (Fig. SI-1a) shows the oscillations as kinks. The comparison of "number of periods" with the as-grown layer is to ref. 18 and is not plotted, but the persistence itself is plain.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-03: Γ density 3 × 10¹⁷ vs 8 × 10¹⁶ cm⁻³

**Claim (verbatim).** "The oscillation frequency of 24.8 T corresponds to a Γ-electron concentration of approximately 3×1017 cm-3, compared with 8×1016 cm-3 for the as-grown heterostructure18." (Sec. 3.1, p. 7)

**Internal evidence.** Recomputed with SI Eq. 1 (n2D = f e/h, n3D = n2D/t): n2D = 6.0 × 10¹¹ cm⁻², and with t = 20 nm (SI) n3D = 3.0 × 10¹⁷ cm⁻³; with the main-text t = 25 nm, 2.4 × 10¹⁷ cm⁻³. The arithmetic agrees with the SI. Three problems: (i) Eq. 1 is the 2D conversion without spin degeneracy, divided by a thickness; for the three-dimensional Fermi surface the paper itself claims (C-04), a spin-degenerate sphere gives n = (2eF/ħ)^{3/2}/(3π²) = 7.0 × 10¹⁷ cm⁻³, independent of t. (ii) The thickness (20 vs 25 nm) is inconsistent and its measurement is not stated (P-50). (iii) The as-grown 8 × 10¹⁶ cm⁻³ with t = 50–56 nm corresponds to F ≈ 16.5–18.5 T; so the frequency rose by about 1.3–1.5×, while the quoted density rose 3.75×. Most of the quoted increase comes from dividing by a halved thickness, not from the data.

**Literature.** Ref. 18 [C-001] abstract only; the as-grown frequency is not given there.

**Alternatives.** Not applicable (a conversion).

**Standard practice.** T-QUANTUM-OSCILLATIONS 4 (P-33): state the Fermi-surface shape and degeneracies; compare with Hall data.

**Strongest reading.** The SdH frequency of the thinned 14 at.% layer (24.8 T) is about 1.3–1.5 times the as-grown value implied by the paper's own numbers; the 3D density for an isotropic Γ pocket would be ≈7 × 10¹⁷ cm⁻³.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.1 p. 7; SI Eq. 1; SI S1 Table 1; Sec. 3.2
- **Would settle it:** The as-grown SdH frequency and a density conversion consistent with the claimed 3D Fermi surface.

### B-04: increase attributed to reduced buffer p-density

**Claim (verbatim).** "Although the origin of this moderate increase cannot be determined unambiguously from the present measurements, a possible explanation is attributed to reduced p-type buffer density in this particular sample, which leads to an increased n-type carrier concentration." (Sec. 3.1, p. 7)

**Internal evidence.** No buffer measurement on this thinned sample is given; Table 1 lists one buffer value per composition. The claim is hedged by the authors. As noted in B-03, part of the increase is a consequence of the thickness used in the conversion.

**Literature.** None cited.

**Alternatives.** The thickness conversion (B-03); sample-to-sample variation in doping; nonuniform P profile, so that the remaining 20–25 nm has a different local density.

**Standard practice.** An explanation would be tested by measuring the buffer or the doping profile of the same piece (P-8).

**Strongest reading.** A possibility, untested.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: Sec. 3.1 p. 7; SI S1 Table 1
- **Would settle it:** ECV or SIMS profile of the thinned piece and its buffer.

### B-05: effective mass 0.061 m0, smaller than L-valley mass

**Claim (verbatim).** "yields an average effective mass of 0.061 m0, identical within experimental uncertainty to that reported for the as-grown heterostructure18 and significantly smaller than the expected L-valley effective mass (~0.08 m0)." (Sec. 3.1, p. 8)

**Internal evidence.** Fig. 2b gives meff-avg = 0.061 ± 0.01 m0 from LK fits of five extrema over 2–10 K; the field used for each extremum is not stated (P-34). A rough check: with 0.061 m0 at B ≈ 8 T the thermal factor X/sinh X falls from 0.99 (2 K) to 0.82 (10 K); Fig. 2a peak #1 falls from ≈0.26 to ≈0.17 Ω (ratio ≈0.65), somewhat steeper, i.e. compatible with a mass at or above the quoted value. The separation from the L reference, (0.08 − 0.061)/0.01 ≈ 1.9 standard uncertainties, is not "significant" in a strong sense (P-21). The ~0.08 m0 L-valley mass is uncited; it is close to the transverse L mass of Ge, whereas the cyclotron mass of L electrons for a field along [001] combines transverse and longitudinal masses and is larger, which would widen the gap. Whether that applies to GeSn is not discussed. The as-grown value in ref. 18 is quoted in this paper as a range 0.034–0.061 m0.

**Literature.** Ref. 18 [C-001] abstract states that SdH give "direct access to the effective mass of the Γ-valley electrons"; the numerical value was not reachable.

**Alternatives.** A light mass from an L pocket at a particular field orientation is not excluded by the 0.08 comparison as stated; the low SdH frequency (24.8 T, far below what 4 × 10¹⁹ cm⁻³ L electrons would give) is in practice the stronger argument for a minority pocket, and the paper does not use it.

**Standard practice.** Mass with uncertainty and comparison with a cited reference mass for the relevant orbit (P-31, P-34).

**Strongest reading.** The oscillating carriers have a mass of 0.061 ± 0.01 m0, lighter than the uncited 0.08 m0 at about 2σ; together with the low frequency this is consistent with a minority light-electron (Γ) pocket.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b; Sec. 3.1 p. 8; C-001
- **Would settle it:** A cited cyclotron mass for L electrons in GeSn for this field orientation, and LK fits at stated fields with fit uncertainties per extremum.

### B-06: τq ≈ 11 ps and μq = 3500 cm²/Vs

**Claim (verbatim).** "Field-dependent damping (Fig. 2c) gives a quantum scattering time of τq ~ 11 ps (SI-Eq 2), corresponding to a quantum mobility of (3500 ± 600) cm² V⁻¹·s⁻¹." (Sec. 3.1, p. 8)

**Internal evidence.** Fig. 2c is labelled τq = 1.1 × 10⁻¹³ s = 0.11 ps, a factor 100 below the text. Recomputed μq = eτq/meff: with 0.11 ps and 0.061 m0, 3170 cm²V⁻¹s⁻¹ (consistent with 3500 ± 600); with 11 ps, 3.2 × 10⁵ cm²V⁻¹s⁻¹. The text value is therefore inconsistent with the paper's own figure and mobility; the figure value is consistent. SI Eq. 2 is printed with the Dingle exponent exp(−πBmeff/eτq), i.e. B in the numerator; the standard form has B in the denominator, and the plotted decay of amplitude with 1/B (Fig. 2c) follows the standard form. The Dingle fit uses six extrema with visible scatter (the 1/B ≈ 0.165 point lies well below the curve) and no residuals (P-40).

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** P-13, P-35.

**Strongest reading.** τq ≈ 0.11 ps and μq ≈ 3200–3500 cm²V⁻¹s⁻¹ from Fig. 2c.

- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 2c label; Sec. 3.1 p. 8; SI Eq. 2
- **Would settle it:** Correcting the text to 0.11 ps and SI Eq. 2 to exp(−πmeff/eτqB).

### B-07: thinned 12 at.% sample also shows SdH

**Check.** Fig. SI-1d shows oscillations (in dRxy) for the thinned 12 at.% layer, with meff = 0.044 m0 and μq = 2400 cm²V⁻¹s⁻¹ noted (no uncertainties), comparable in magnitude to 0.061 m0 and 3500 cm²V⁻¹s⁻¹. One device per composition (P-20).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-08: vertical scaling preserves Γ-electron Landau quantization (headline)

**Claim (verbatim).** "demonstrating that vertical scaling preserves the Landau quantization of the Γ-electron transport channel across independently grown direct-bandgap GeSn heterostructures." (Sec. 3.1, p. 8; Abstract)

**Internal evidence.** Light-mass SdH oscillations are observed in thinned 14 at.% (Fig. 2a–c) and 12 at.% (Fig. SI-1d) layers, with masses (0.061, 0.044 m0) in the range the paper attributes to Γ electrons and quantum mobilities of 2400–3500 cm²V⁻¹s⁻¹. "Preserves" is a comparison with as-grown layers whose data are in ref. 18; the persistence after thinning is shown directly. Each composition is one Hall bar (P-20). "Independently grown" refers to the two compositions; no second wafer of the same composition was thinned.

**Literature.** Ref. 18 [C-001] (abstract) reports SdH access to Γ-electron masses in GeSn Hall bars up to 14 at.%, so persistence after thinning extends a known observation.

**Alternatives.** The Γ attribution rests on mass and low frequency (B-05). An alternative light pocket is not identified by the paper or by this review. Strictly two-dimensional interface states are addressed in C-03.

**Standard practice.** Replication on a second device per composition would be usual but is optional for a persistence claim.

**Strongest reading.** In 20–25 nm thinned 12 and 14 at.% layers, SdH oscillations of a light (0.04–0.06 m0) minority electron population with μq ≈ 2400–3500 cm²V⁻¹s⁻¹ persist; one device per composition.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-09: L-valley density 4 × 10¹⁹ cm⁻³ and mobility 248 cm²/Vs

**Claim (verbatim).** "Combining the SdH-derived Γ-electron parameters with a two-channel analysis of the Hall response (Fig. SI-1c) yields an L-valley carrier concentration of 4×1019 cm-3 and a mobility of 248 cm2 V-1·s-1, consistent with previous reports of multivalley transport in high-Sn GeSn." (Sec. 3.1, p. 8)

**Internal evidence.** Fig. SI-1c shows a two-channel fit (Eq. 3) at 2 K that follows the slightly nonlinear Rxy, with Γ parameters fixed at 3 × 10¹⁷ cm⁻³ and 3500 cm²V⁻¹s⁻¹. SI Eq. 3 is written with p1, p2 although the text calls them n1, n2. The L density is a 3D density obtained with the same thickness (≈20 nm) as B-03, so the "somewhat higher" L density relative to as-grown follows from the thickness if the sheet density is unchanged (B-01). The Γ density used as a fixed input is itself convention-dependent (B-03); with ≈7 × 10¹⁷ cm⁻³ the fitted L values would change. No fit uncertainties or correlations are given (P-39, P-41). Fig. SI-1b shows the Hall slope changing with T between 2 and 10 K, which a two-channel fit at one temperature does not address.

**Literature.** Ref. 18 abstract only [C-001].

**Alternatives.** A third (buffer) channel; the paper later shows buffer conduction is substantial at 14 at.% (Fig. SI-2a), which is not included in this fit.

**Standard practice.** T-TRANSPORT 4 (P-27), T-MODEL-FITTING 2, 6.

**Strongest reading.** A two-channel model with a dominant low-mobility electron channel (~10¹⁹ cm⁻³ scale, ~250 cm²V⁻¹s⁻¹) describes the 2 K Hall curve; the specific values depend on fixed inputs and thickness.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. SI-1b,c; SI Eq. 3; Fig. SI-2a
- **Would settle it:** A fit with uncertainties at several temperatures, including a buffer channel, using sheet densities.

### B-10: lφ ≈ 250 nm at 2 K in thinned layers

**Claim (verbatim).** "Weak-localization analysis using the Hikami–Larkin–Nagaoka (HLN) formalism24 yields an electronic phase-coherence length of approximately 250 nm at 2 K (Fig. 2d) for both Sn concentrations, compared with ~150 nm reported for the as-grown heterostructure." (Sec. 3.1, p. 8)

**Internal evidence.** Fig. 2d gives ≈270–290 nm at 2 K for both samples (slightly above "approximately 250"), falling to ≈90–110 nm at 10 K with scatter and non-monotonic points (4 K above 3 K for 14 at.%). The HLN fits (Fig. SI-1e,f) use the reduced expression (SI Eq. 4) with no amplitude prefactor and spin–orbit neglected, over ±0.5 T and ±0.2 T. The 14 at.% fits deviate visibly from the data at 2 K, and the 3 K data lie below 4 K. No uncertainties on lφ (P-3). The following sentence's claim that a "stronger weak-localization signal enables a more robust determination" is not quantified; the WL amplitude of the 14 at.% sample (≈0.1 × 2e²/h) is smaller than that of the 12 at.% sample. lφ (250 nm) > t (20–25 nm) justifies a quasi-2D formula.

**Literature.** The HLN formula itself (ref. 24) was not opened; it is standard. The as-grown comparison is to ref. 18, abstract only [C-001].

**Alternatives.** A fixed unit prefactor in a multivalley film with several conducting channels (Γ, L, buffer) can bias lφ; nothing tests this.

**Standard practice.** T-QUANTUM-TRANSPORT 4 (P-36), P-41 (fixed prefactor), P-40 (residuals).

**Strongest reading.** Fixed-prefactor HLN fits give lφ of order 250–290 nm at 2 K in both thinned layers, without uncertainties.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; Fig. SI-1e,f; SI Eq. 4
- **Would settle it:** HLN fits with a free prefactor and stated uncertainties, and residuals.

## Group B summary

- Verdicts: 3 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03 (density convention, used in D-02, E-07), B-05 (mass criterion for Γ, used in D-03), B-08 (headline, used in G-05)
- Registry changes made in this phase: none
