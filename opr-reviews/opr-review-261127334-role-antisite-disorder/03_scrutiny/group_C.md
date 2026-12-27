# Group C: Single-crystal neutron diffraction

Passages re-read: Sec. II (SCND methods), Sec. III.B (p. 4–6), Tables I–II, Fig. 2 (viewed at 220 dpi).

### C-01: 300 K reflections indexed in I41/amd

**Check.** Fig. 2a (300 K) shows the (hk0) layer with spots on a lattice consistent with the body-centred tetragonal cell; only this layer is shown. The claim is routine and consistent with A-01. The Al support pin and tape could give powder rings; none are evident in the map (P-25).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-02: Magnetic intensity on nuclear positions below TC

**Check.** Fig. 2b shows the integrated (0 −2 0) intensity rising monotonically below ≈ 11 K from a flat background above, with error bars; this is the expected order-parameter behaviour (P-22). The y axis is in arbitrary units with no zero shown, so the size of the magnetic fraction cannot be read off. Note the intensity is still rising steeply at 5 K, so the 5 K moment (C-06) may be below its low-temperature value.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-03: No superlattice reflections, k = 0

**Claim (verbatim).** "no additional magnetic superlattice reflections were detected within the measured reciprocal-space volume. ... This observation establishes that the magnetic order is commensurate with the underlying crystallographic lattice and can be described by the propagation vector k = (0, 0, 0)." (Sec. III.B, p. 4)

**Internal evidence.** Fig. 2a (5 K vs 300 K, hk0 layer) shows no extra spots; in NdAlSi the INC and commensurate vectors (2/3+δ, 2/3+δ, 0) lie in this very plane, so the most relevant comparison is covered. Bulk FM with ≈ 2.9 µB saturation at low field (Fig. 1a) and a net moment in zero field independently indicate a k = 0 FM component. The text hedges "within the sensitivity of the present experiment", but the sensitivity is not quantified.

**Literature.** [20] detected NdAlSi satellites with intensities two orders of magnitude apart on SXD-like data [C-002]; comparable sensitivity is plausible but not shown.

**Alternatives.** A weak long-period modulation or small k ≠ 0 component below detection would not be excluded; the paper's wording allows for this.

**Standard practice.** An upper limit on satellite intensity relative to the magnetic Bragg intensity (P-22, P-40). Optional for this claim.

**Strongest reading.** The dominant order is k = 0, commensurate, within an unquantified detection limit.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; Fig. 1a

### C-04: Long-range order

**Check.** A resolution-limited magnetic Bragg contribution appearing at the same temperature as the λ-type Cp peak (Fig. 4a) and the χ anomaly shows bulk long-range order (P-18). Peak widths are not analysed, but the combination is standard evidence.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-05: I41/am′d′ gives the best agreement

**Claim (verbatim).** "Among these models, the I41/am′d′ magnetic space group provides the best agreement between the observed and calculated magnetic intensities." (Sec. III.B, p. 5)

**Internal evidence.** Table II gives agreement factors only for I41/am′d′ (GoF 6.27, Rall 8.93, wRall 22.51, Rmag 13.42). No R values for the alternatives in Table I are given. Fig. 2c is Fcalc vs Fobs for all reflections (mostly nuclear) in arbitrary units. Table I shows I41/am′d′ is the only k = 0 model with a net moment along c, so together with the bulk FM (Fig. 1a) it is the natural choice even without a refinement comparison.

**Literature.** None cited.

**Alternatives.** Models allowing a net c moment plus in-plane AFM components (e.g. Fdd′d′, C2′/c′ with lower symmetry) are not reported as tested.

**Standard practice.** Refine all symmetry-allowed models against the same data and report their agreement factors (P-23).

**Strongest reading.** I41/am′d′ is the only tetragonal k = 0 model with a net FM moment along c and fits the data with the stated indices; superiority over the other models is asserted, not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Tables I–II
- **Would settle it:** a table of agreement factors for each Table I model refined against the 5 K data.

### C-06: Ordered moment 3.031 µB at 5 K

**Claim (verbatim).** "together with an ordered moment of mc = 3.031 µB per Nd ion along the c axis." (Sec. III.B, p. 5)

**Internal evidence.** Table II gives 3.031 µB with no uncertainty, quoted to four significant figures. GoF 6.27 and wRall 22.5% are high. The normalisation (form factor, extinction model shared with nuclear refinement) is only partly described (P-24). The value exceeds both the M(B) saturation (2.9 µB) and the moment of the fitted CEF ground state (2.46 µB, Sec. IV.B); see E-04.

**Literature.** For NdAlSi, [20] quotes ordered moments with uncertainties, e.g. 1.1(2) and 3.8(4) µB [C-002].

**Alternatives.** Extinction errors and scale-factor correlation commonly bias moments by tens of percent when the magnetic signal sits on strong nuclear peaks.

**Standard practice.** An uncertainty from the refinement, ideally including the scale/extinction correlation (P-3, P-39).

**Strongest reading.** An ordered moment of roughly 3 µB along c at 5 K, with unknown uncertainty.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table II
- **Would settle it:** the refined moment with its standard uncertainty and its sensitivity to the extinction model.

### C-07: No in-plane canting

**Claim (verbatim).** "The refinement yields vanishing in-plane moment components, ma = mb = 0 ... Thus, no measurable canting of the Nd moments away from the tetragonal axis is required to reproduce the experimental diffraction intensities." (Sec. III.B, p. 5)

**Internal evidence.** In I41/am′d′ the Nd moment is restricted by symmetry to (0, 0, M) (Table I). ma = mb = 0 are therefore imposed by the chosen model, not refined. Canting would require a lower-symmetry model (e.g. Fdd′d′ or C2′/c′), which is not reported as refined (C-05). Bulk M(B ∥ a) passing through zero (Fig. 1a) excludes a net in-plane FM component, but not compensated in-plane canting.

**Alternatives.** Small AFM in-plane canting, as reported (0.14(5) µB) for NdAlSi in [20] [C-002], would not be detected by this procedure.

**Standard practice.** Refine a model that allows in-plane components and report the upper limit (P-23).

**Strongest reading.** A collinear c-axis model reproduces the intensities with the stated indices; no net in-plane moment is present. Absence of in-plane canting is not tested.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: Table I (I41/am′d′ row), Table II
- **Would settle it:** refinement in a lower-symmetry model allowing in-plane components, giving an upper limit.

### C-08: SCND moment agrees with Msat

**Check.** 3.031 µB vs 2.9 µB differ by ≈ 4%, within typical systematic uncertainties of both measurements. The comparison holds; note that both exceed the CEF ground-state moment (E-04).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-09: Commensurate collinear uniaxial FM with k = 0

**Claim (verbatim).** "establish that NdGaSi hosts a commensurate, collinear, and strongly uniaxial FM GS characterized by k = (0, 0, 0) and Nd moments aligned along the tetragonal c-axis." (Sec. III.B, p. 6)

**Internal evidence.** k = 0 (C-03), bulk FM saturation along c at low field (B-02), magnetic intensity at (0 −2 0) consistent with moments ⟂ b (C-02), net FM along c allowed only by I41/am′d′ (Table I), λ-anomaly in Cp (Fig. 4a). These are independent lines (P-8).

**Literature.** Consistent with earlier bulk reports of FM order in NdGaSi [C-004].

**Alternatives.** A ferrimagnetic k = 0 structure with net c moment would require inequivalent Nd sites, not present in I41/am′d′; small in-plane canting is not excluded (C-07) but does not change the description.

**Standard practice.** Met for a magnetic-structure claim, apart from the model comparison (C-05).

**Strongest reading.** The claim as written, with "collinear" meaning no detectable net in-plane component.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1a, Fig. 2, Tables I–II

## Group C summary

- Verdicts: 6 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-06, C-09
- Registry changes made in this phase: none
