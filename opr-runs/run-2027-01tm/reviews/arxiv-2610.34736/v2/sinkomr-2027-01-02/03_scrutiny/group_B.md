# Phase 3: Group B, Diffraction: RHEED, XRD, phi-scan

### B-01: As-grown RHEED in-plane lattice constant

**Claim (verbatim).** "Assuming a 2 × 1 superlattice formation on the surface, one can determine the lattice parameters a and b as (3.78±0.01) Å" (Sec. III A; Fig. 1d)

**Internal evidence.** The text gives a measured spacing of 2.67 Å and then d[-110] = a√2. With a = 3.78 Å that would be 5.35 Å. The number used is a = √2 × 2.67 = 3.78 Å, i.e. d = a/√2 = d(110), which needs no superlattice; the role of the 2×1 assumption is not explained. No camera-length calibration is described (P-13).

**Literature.** Bulk and film D022 a is near 3.8 Å.

**Alternatives.** A different azimuth or reconstruction would change the factor.

**Standard practice.** State azimuth, reflection indices and calibration standard.

**Strongest reading.** The RHEED spacing is consistent with a D022 in-plane constant near 3.8 Å.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III A, Fig. 1
- **Would settle it:** The indexed pattern with calibration against the sapphire or Ru streaks.
- **Summary:** The value follows from a = √2 × 2.67 Å, but the printed relation d = a√2 is inverted and the ±0.01 Å has no calibration.

### B-02: Annealed RHEED in-plane lattice constant

**Claim (verbatim).** "For the (0001) textured hexagonal D019 phase, the RHEED lattice spacing of (5.36±0.01) Å, corresponds to in-plane lattice parameters a and b." (Sec. III A; Fig. 1e)

**Internal evidence.** For a hexagonal (0001) surface of constant a the bulk-terminated row spacings are a√3/2 or a/2, not a. A spacing equal to a implies half-order rods (a reconstruction) along one azimuth, which the paper does not discuss. The azimuth is not stated.

**Literature.** Hong et al. use the bulk value a = 5.352 Å [C-004].

**Alternatives.** The index assignment rests on expectation of a ≈ 5.35 Å.

**Standard practice.** Azimuth, indexing and calibration (P-13).

**Strongest reading.** The pattern is compatible with relaxed D019 with a near 5.35 Å.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e; C-004
- **Would settle it:** Indexed RHEED at two azimuths, or an asymmetric XRD reflection giving a.
- **Summary:** a = 5.36 Å agrees with bulk, but no azimuth, indexing or calibration supports a ±0.01 Å determination.

### B-03: XRD shift as sign of the transition

**Claim (verbatim).** "Figure 1f shows XRD characterisation of un-annealed and annealed samples, where a shift in XRD peak is observed from (42.00 ± 0.01)◦ to (41.90 ± 0.01)◦ post annealing." (Sec. III A; Fig. 1f)

**Internal evidence.** Calculation, Cu K-alpha1 1.5406 Å: 42.00 deg gives d = 2.150 Å; 41.90 deg gives d = 2.154 Å; 41.87 deg (Fig. S2 fit) gives 2.156 Å. The (224) and (0004) reflections likewise coincide near 91 deg (Fig. S1). The 0.1 deg shift equals the difference between 41.90 (text) and about 42.0 (Ru, 42.04 in Fig. S2), so overlap with Ru matters. Figure 1f calls this a change of out-of-plane lattice parameter from 7.57 to 4.30 Å, which compares different axes of two cells; the interplanar spacing changes by about 0.2%.

**Literature.** None needed.

**Alternatives.** Strain relaxation on annealing would give the same shift.

**Standard practice.** An off-axis reflection distinguishes the two phases; done only for the annealed film (phi-scan).

**Strongest reading.** The out-of-plane spacing changes slightly on annealing; the phase change is shown by other probes (A-04).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 1f, S1, S2; d-spacings recomputed
- **Would settle it:** Off-axis reflections for the as-grown film.
- **Summary:** The shift is plotted, but D022(112) and D019(0002) nearly coincide, so XRD alone does not discriminate the phases.

### B-04: No other phases in XRD

**Check.** Fig. S1 shows only two reflections per sample. The dynamic range for the as-grown film is about one decade, phases with spacings near 2.15 Å would hide under the film or Ru peaks, and Fig. S10 shows extra reflections that 4D-STEM picks up in the annealed film. Would settle it: off-axis scans or reciprocal-space maps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. S1, S10
- **Summary:** Theta-2theta scans show no other prominent reflections, but coincident, differently oriented or weak phases are not excluded.

### B-05: D022 c lattice parameter

**Claim (verbatim).** "which would yield c lattice parameter of (7.22±0.01) Å" (Sec. III A)

**Internal evidence.** Calculation: 1/d² = 2/a² + 4/c², a = 3.78 Å, d = 2.1495 Å: 1/d² = 0.21643, 2/a² = 0.13995, c = 7.23 Å. dc/da: δ(4/c²) = 4 δa/a³ = 7.4e-4 Å^-2 for δa = 0.01 Å, over 4/c² = 0.0765, gives δc/c = 0.48%, δc = 0.035 Å.

**Literature.** Near the bulk D022 value.

**Alternatives.** None.

**Standard practice.** Propagate the uncertainty on a (P-13).

**Strongest reading.** c = 7.23 ± 0.04 Å.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III A; recomputed
- **Would settle it:** A corrected uncertainty or a direct off-axis measurement of c.
- **Summary:** c ≈ 7.23 Å follows from the inputs, but the propagated uncertainty is about ±0.035 Å, not ±0.01 Å.

### B-06: Figure caption's D022 out-of-plane parameter

**Claim (verbatim).** "suggesting a change in out-of-plane lattice parameter, from (7.57 ± 0.01) Å for D022 Mn3Ge(112) peak" (Fig. 1 caption)

**Internal evidence.** Sec. III A gives c = 7.22 Å from 2θ = 42.00 deg and a = 3.78 Å; recomputation gives 7.23 Å. With a = 3.78 Å, c = 7.57 Å would give d112 = 2.183 Å, i.e. 2θ = 41.33 deg, not the measured 42.00 deg.

**Literature.** None needed.

**Alternatives.** A leftover from an earlier analysis.

**Standard practice.** One value per quantity (P-2).

**Strongest reading.** c ≈ 7.23 Å.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1 caption vs Sec. III A
- **Would settle it:** Correct the caption.
- **Summary:** The text derives 7.22 Å from the same peak; 7.57 Å does not follow from 42.00 deg.

### B-07: D019 c lattice parameter

**Check.** Calculation: c = 2d(0002); 2θ = 41.90 deg gives 4.309 Å and the fitted 41.87 deg (Fig. S2) gives 4.312 Å. Hong et al. report 41.910 deg and 4.308 Å [C-004]. The text uses two peak positions (41.90 and 41.87 deg) for the same reflection. Would settle it: one fitted position used throughout.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 1f, S2; recomputed
- **Summary:** The paper's peak positions give 4.31 Å (4.309 to 4.312), at or beyond the edge of the quoted ±0.01 Å.

### B-08: Coherence length over the whole thickness

**Claim (verbatim).** "an out-of-plane grain size of (40.4±0.2) nm is estimated which is showing that the crystal is coherent over the entire thickness of the thin film" (Sec. III A; Fig. S2)

**Internal evidence.** Calculation: the narrow fitted peak of Fig. S2 has FWHM 0.26 ± 0.02 deg (measured on a 300 dpi crop). D = Kλ/(β cos θ) with K = 0.9, λ = 0.15406 nm, β = 4.5e-3 rad, θ = 20.94 deg: D = 33 nm (36 nm with K = 1). 40.4 nm would need β = 0.21 deg, possible after an instrumental correction of about 0.05 deg, which is not mentioned. ±0.2 nm leaves out K and the correction. Film thickness is given as 31.5 nm (XRR), about 43 nm (Fig. S4, scale bar) and 40 nm (captions).

**Literature.** Hong et al. get about 32 nm from a 0.252 deg FWHM [C-004].

**Alternatives.** Instrumental broadening subtraction.

**Standard practice.** State K, instrument width and uncertainty (P-15).

**Strongest reading.** Vertical coherence is at least about 30 nm, comparable with most of the film.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2, Fig. S11, Fig. S4; C-004
- **Would settle it:** The instrument width, K, and the thickness of the measured film.
- **Summary:** The plotted fit width gives about 33 nm with K = 0.9; 40.4 nm needs a correction or constant that is not stated.

### B-09: Hexagonal epitaxy from phi-scans

**Check.** Fig. S3 shows Mn3Ge(20-21-type) and Ru(10-12) peaks at the same azimuths with a flat background, rotated from the three sapphire peaks. This is the epitaxy expected for Ru on c-sapphire and matches Hong et al. [C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S3
- **Summary:** Six film and seed peaks at common azimuths, rotated 30 deg from sapphire, show in-plane registry.

### B-10: Domain phase relationship enables long-range order

**Check.** A single hexagonal orientation gives six peaks by symmetry, so the scan shows shared crystallographic orientation, not antiphase-boundary structure or magnetic domain size. No neutron, domain-imaging or transport measurement addresses long-range magnetic order. Would settle it: magnetic domain imaging or anomalous Hall reversal.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S3; no magnetic coherence measurement
- **Summary:** Six-fold peaks show a common in-plane orientation; they do not measure magnetic coherence.

## Group B summary

- Verdicts: 1 Supported, 7 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-05
- Registry changes made in this phase: none
