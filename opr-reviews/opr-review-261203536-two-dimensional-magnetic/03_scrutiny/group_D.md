# Group D: Neutron diffraction and the layer-disordered model

Re-read before writing: pp. 6–7, Fig. 5 (rendered at 220 dpi), SM Notes 3–4, Table S3, Fig. S2, Eqs. 3–4 and S1–S12, Methods (neutron diffraction).

Reciprocal-space conversions used below (single-crystal cell a = 5.5147 Å, c = 19.2109 Å, Table S2): a* = 4π/(√3 a) = 1.3156 Å⁻¹; |(1,1,0)| = √3 a* = 2.279 Å⁻¹, so Q(1/3,1/3,0) = 0.760 Å⁻¹ and Q(2/3,2/3,0) = 1.519 Å⁻¹; c* = 2π/c = 0.327 Å⁻¹ per r.l.u. of L.

### D-01: Magnetic scattering at k = (1/3, 1/3, 0)

**Check.** The 1.5 K − 20 K difference along (H,H,0) shows a peak at H = 1/3 (Fig. 5a), absent at 20 K (inset); the powder data show the matching peak and its second-order partner at (2/3,2/3,0) (Fig. 5c). The temperature dependence (two temperatures) and the agreement with µSR ordering identify it as magnetic (P-37). A peak at (1/3,1/3) means a three-sublattice in-plane period.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-02: Sharp in-plane peak, FWHM 0.077(6) r.l.u.

**Claim (verbatim).** "the in-plane HH scan at L = 0 reveals a sharp magnetic Bragg peak centered at H = 1/3. The resulting peak is well described by a Gaussian profile, with a full width at half maximum (FWHM) of 0.077(6) r.l.u. ..., revealing well-defined three-sublattice magnetic correlations within the ab plane." (p. 6)

**Internal evidence.** The peak is clear (Fig. 5a). The paper does not state the instrumental resolution for this scan, nor the width of a nuclear reflection measured the same way (P-46, P-48). Converted, 0.077 r.l.u. along (H,H,0) is 0.077 × 2.279 = 0.175 Å⁻¹, 23% of Q. If this width were intrinsic, it would correspond to an in-plane coherence length of only about 2π/0.175 ≈ 36 Å (about 6.5 lattice constants), which is short-range order. In contrast, the powder fit (Fig. 5c) uses a magnetic width equal to the (0,0,3) nuclear width (about 0.011 Å⁻¹ by the bar in the inset) and fits well, which implies in-plane correlations far longer than 36 Å. Both can be true only if the single-crystal width is mainly instrumental or comes from the crystal (mosaic, the 20 K subtraction), which the paper does not show.

**Literature.** None cited for the width.

**Alternatives.** Resolution-limited long-range order (most likely given the powder fit), or genuinely finite in-plane correlations in the measured crystal. Nothing in the paper decides.

**Standard practice.** T-LARGE-FACILITIES 3 and T-MODEL-FITTING 8: compare a fitted width with the resolution before calling a peak sharp or deriving correlations from it.

**Strongest reading.** A clear magnetic peak at H = 1/3 shows in-plane three-sublattice correlations over at least a few nanometres; whether it is resolution-limited is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a), Fig. 5(c) inset, p. 6
- **Would settle it:** The width of a nuclear reflection (or a calculated resolution) for the same scan geometry at λ = 2.38 Å near Q = 0.76 Å⁻¹.

### D-03: Flat diffuse scattering along L

**Claim (verbatim).** "the scan along the L direction at fixed H = K = 1/3 exhibits only weak, broadly distributed diffuse magnetic scattering at 1.5 K ... no distinct magnetic peak can be resolved within the measured L range." (p. 6)

**Internal evidence.** Fig. 5(b): the 1.5 K − 20 K difference is flat at about 0.5–0.7 × 10³ counts over L = −0.3 to 0.3 with no peak; the raw data (inset) show a uniform offset between 1.5 K and 20 K. Coherent 3D order with k = (1/3,1/3,0) would give a sharp peak at L = 0 on this line, so its absence is significant. The level is comparable to the height of the (H,H,0) peak at L = 0 (Fig. 5a), as expected for a rod, though counting times are not given.

**Alternatives.** Background or instrumental artefact: the 20 K subtraction removes the instrument background, and the offset appears only at 1.5 K. The 20 K reference itself contains paramagnetic diffuse scattering (T ≈ 0.25 |ΘCW|), which slightly reduces the difference but cannot create a flat excess.

**Standard practice.** Observation as stated; range is discussed in D-04.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5(b) and inset

### D-04: Short interlayer correlation length

**Check.** The claim is hedged and matches the data: no peak within L = ±0.3 r.l.u. (±0.098 Å⁻¹) implies interlayer correlations short compared with about 2π/0.2 Å⁻¹ ≈ 30 Å, i.e. a few layers at most. The paper itself states that the value "cannot be determined from this measurement". Note for E-01: a nearest-layer correlation modulates the intensity with a period of 3 r.l.u. in L (layer spacing c/3), so a 0.6 r.l.u. window covers a fifth of a period and is weakly sensitive to nearest-neighbour stacking correlations; the measured range cannot distinguish zero from modest nearest-layer correlation (P-45, P-48).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-05: NPD magnetic peak at Q = 0.77 Å⁻¹ indexed by k

**Check.** Calculated Q(1/3,1/3,0) = 0.760 Å⁻¹ (0.759 Å⁻¹ with the 20 K NPD cell); the dashed marker in Fig. 5(c) inset is at 0.76 and the maximum of the asymmetric profile lies slightly above, as expected for an onset-plus-tail line shape. "Centered at 0.77" describes the maximum, not κ. Consistent.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-06: Symmetry-allowed 3D models fail

**Claim (verbatim).** "Rietveld refinements using the symmetry-allowed 3D magnetic structures, including the in-plane 120° configuration with coherent interlayer stacking, fail to satisfactorily reproduce the observed magnetic diffraction intensities around Q = 0.77 Å−1 (Fig. S2)." (p. 6)

**Internal evidence.** Table S3 lists Γ1 and Γ2 for k = (1/3,1/3,0); Γ1 gives no intensity at (1/3,1/3,0); Γ2 (collinear) and iΓ1 + Γ2 (120°) were refined (Fig. S2b,d). The insets show calculated peaks that are narrow and, for iΓ1 + Γ2, include a second peak near 0.83 Å⁻¹ absent from the data; neither reproduces the broad asymmetric profile. The visual failure is clear. No agreement factors for the magnetic region are given (P-44), and it is not said whether peak widths were fixed at resolution for these refinements.

**Literature.** Symmetry analysis uses BasIreps in FullProf, the paper's ref. [47]; no outside source is needed for the observation.

**Alternatives.** None needed for the observation.

**Standard practice.** T-NEUTRON-SCATTERING 2 (alternatives refined against the same data): done for k = (1/3,1/3,0).

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: SM Note 3, Table S3, Fig. S2(b,d)

### D-07: Conventional 3D long-range order cannot describe the data

**Claim (verbatim).** "This indicates that conventional 3D long-range magnetic order cannot adequately describe the experimental results." (p. 6)

**Internal evidence.** Only 3D models with k = (1/3,1/3,0) were refined. A 3D order with a non-zero out-of-plane component (e.g. k = (1/3,1/3,1/2) or (1/3,1/3,3/2) in hexagonal L units) would place single-crystal peaks outside the scanned L = ±0.3 window. Such models would, however, give discrete resolution-limited powder peaks (for example near 0.777 and 0.904 Å⁻¹ from √(0.760² + (L·0.327)²)), not the continuous tail from 0.76 to about 0.9 Å⁻¹ seen in Fig. 5(c); the data show no peak near 0.90 Å⁻¹. Together with the flat L scan (D-03), the evidence against any coherent 3D order is strong, even though the paper does not argue it beyond k = (1/3,1/3,0).

**Alternatives.** 3D order with a finite but short interlayer correlation length is not "long-range" and is outside this claim (see E-01).

**Standard practice.** Testing other propagation vectors would complete P-38; optional given the line-shape argument.

**Strongest reading.** As written, for long-range coherent order.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b,c), Fig. S2

### D-08: Uncorrelated stacking gives rods and the Eq. 4 line shape

**Check.** The derivation (SM Eqs. S1–S12) was followed. With in-plane moments M(x̂ + iσŷ)·3/2 per cell, |F|² − |F·Q̂|² ∝ 2 − Qab²/Q² = 1 + Qc²/Q², as in Eq. S9; averaging a rod at in-plane distance κ over a sphere of radius Q gives the 1/(Q√(Q² − κ²)) form, and with Qc² = Q² − κ² the factor becomes 2 − κ²/Q², as in Eq. 4. This is the magnetic analogue of Warren's random-layer line shape [C-005], which the paper does not cite. The absolute prefactor was not checked.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-09: The model reproduces the asymmetric peaks without shape tuning

**Check.** Fig. 5(c) and its insets: the calculated curve follows the sharp onset at 0.76 Å⁻¹ and the tail to about 0.9 Å⁻¹, and gives a weak feature at (2/3,2/3,0) consistent with the noisy data there. Peak shape was fixed (width of (0,0,3)); M was free; how the background (dashed line) was determined is not stated. No residual plot or agreement factor for the magnetic region is given (P-44), so "remarkably well" is a visual judgement, but a fair one.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-10: M = 2.2(3) µB, consistent with 2.0 µB

**Claim (verbatim).** "The refined ordered moment of M = 2.2(3) µB/Ni2+ is consistent with the spin-only value of 2.0 µB expected for an S = 1 system with g ≈ 2." (p. 7)

**Internal evidence.** 2.0 lies within one standard uncertainty of 2.2(3), so the statement is literally true. Two caveats: the paper's own µeff ≈ 3.45 µB implies g ≈ 3.45/√2 ≈ 2.44, so the full moment would be gS ≈ 2.4 µB; and quantum fluctuations in a triangular antiferromagnet reduce the ordered moment below gS (Kim et al. discuss reductions in triangular Heisenberg antiferromagnets [C-002]). With a 14% uncertainty the measurement cannot distinguish a full from a moderately reduced moment. How the scale was fixed (normalisation against nuclear intensities, form factor used, absorption) is described only as "combined with the calculated nuclear intensities" (P-39). The model assumes in-plane 120° moments; another spin arrangement would change M (D-11).

**Strongest reading.** As written; the comparison is a weak test.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(c), p. 7, p. 3–4 (µeff); C-002

### D-11: Well described by a layer-disordered 120° structure (abstract)

**Claim (verbatim).** "which are instead well described by a layer-disordered 120° magnetic structure with uncorrelated interlayer stacking." (Abstract)

**Internal evidence.** The fit is good (D-09) and follows from a correct derivation (D-08). Two parts of the description are assumed rather than tested. (1) The 120° in-plane arrangement: it is chosen because K2Ni(SeO3)2 spin waves indicate it [C-002] and because of easy-plane anisotropy (B-11). A layer-disordered collinear Γ2-type arrangement would give the same line shape with a different scale; it would need an amplitude about √2 larger (about 3.1 µB), above gS, which argues against it, but the paper does not make this argument. A 120° arrangement in a plane containing c (relevant if the anisotropy is easy-axis, as [C-003] reports) changes the polarisation factor from 2 − κ²/Q² to 2 − κ²/(2Q²) − (1 − κ²/Q²), which alters the tail; it was not tested. (2) "Uncorrelated" stacking: only the two limits (fully coherent, Fig. S2; fully uncorrelated, Fig. 5c) were compared. A model with partial nearest-layer correlation, which would add a modulated term to the rod, was not fitted, so the data are shown to be consistent with zero correlation but not to exclude short-range stacking correlations (P-45).

**Literature.** Warren's random-layer analysis [C-005] treats the uncorrelated limit; the paper uses it in effect but tests no intermediate case. [C-002] supports a 120° structure in K2Ni(SeO3)2, a different compound.

**Alternatives.** As listed: other in-plane arrangements, out-of-plane spin components, partial stacking correlation.

**Standard practice.** T-NEUTRON-SCATTERING 2 and T-MODEL-FITTING 5: competing models fitted to the same data with a stated criterion.

**Strongest reading.** The powder data are well described by uncorrelated stacking of layers with three-sublattice in-plane order and moments of about 2 µB; the 120° in-plane arrangement is the natural candidate but is assumed, and a short-range stacking correlation is not excluded.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(c), Fig. S2, SM Note 4; C-002; C-003; C-005
- **Would settle it:** Refinements of the same NPD data with (a) a nearest-layer correlation parameter and (b) alternative spin orientations, compared by an agreement factor; or polarised neutron diffraction.

### D-12: Single-crystal neutron reveals in-plane order with only diffuse scattering along c (abstract)

**Claim (verbatim).** "Single-crystal neutron diffraction reveals three-sublattice AFM order within the ab plane, characterized by a propagation vector k = (1/3, 1/3, 0), but only diffuse magnetic scattering along the c axis." (Abstract)

**Internal evidence.** The single-crystal data show a magnetic peak at (1/3,1/3,0) (D-01) and a flat signal along L (D-03), which is the rod signature. Whether the in-plane part amounts to long-range "order" from the single-crystal data alone depends on resolution, which is not given (D-02); long-range in-plane order is supported instead by the powder line shape (D-09) and by µSR (C-05). The single-crystal data comprise one magnetic reflection along two short scans; no temperature dependence or other reflections are shown.

**Alternatives.** As D-02.

**Standard practice.** P-46, P-48.

**Strongest reading.** Single-crystal neutron diffraction shows three-sublattice in-plane magnetic correlations with k = (1/3,1/3,0) and no interlayer peak within L = ±0.3; together with the powder and µSR data, long-range in-plane order is likely, but the single-crystal measurement alone does not establish it.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Fig. 5(a,b)
- **Would settle it:** The instrumental resolution at the (1/3,1/3,0) scan, and a temperature scan of the peak intensity and width through TN.

## Group D summary

- Verdicts: 9 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04, D-07, D-11 (E-01)
- Registry changes made in this phase: none
