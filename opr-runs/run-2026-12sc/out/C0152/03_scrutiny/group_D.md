# Phase 3: Group D: Critical current and pinning

### D-01: Jc = 0.48 MA/cm²

**Claim (verbatim).** "A high critical current density of Jc = 0.48 × 106 A/cm2 is observed" (Abstract; p.10; Fig. 6)

**Internal evidence.** Eq. 19 is the SI form of Bean's slab formula. With a = 1 mm, b = 2 mm (a(1 − a/3b) = 0.0833 cm) and molar volume 11.08 cm³/mol, Jc [A/cm²] = 20·(ΔM/11.08)/0.0833 = 21.7·ΔM[emu/mol]. From Fig. 6a (read at 600 dpi) ΔM = 3.23×10³, 2.82×10³, 2.14×10³, 1.54×10³ emu/mol at 0, 1, 1.5, 2 T, giving 7.0, 6.1, 4.6, 3.3 ×10⁴ A/cm². Fig. 6b shows 48, 23, 16.5, 12 ×10⁴. The ratio is 3.6–3.8 from 1 to 2 T and 6.9 at zero field. Reaching 4.8×10⁵ needs ΔM ≈ 2.2×10⁴ emu/mol, four times the largest excursion anywhere in the loop (≈5.4×10³ peak to trough). The loop also jumps violently below about 1 T (flux jumps), where Bean's critical state does not give a well-defined Jc, yet Fig. 6b is smooth there and the jumps are not mentioned.

**Literature.** The review the paper cites gives the same relation in practical units, Jc = 20ΔM/[a(1−a/3b)] with ΔM per volume [C-003].

**Alternatives.** A smaller true dimension a (about 0.28 mm) would reconcile 1–2 T, but the paper states 1 mm. A magnetization normalization error cannot rescue the value: the susceptibility is already 3.6× ideal (B-08), so the plotted emu/mol can hardly be too small by another factor of 3.6.

**Standard practice.** Show units in the formula, all three dimensions, field direction, and the treatment of flux jumps (P-11).

**Strongest reading.** From the paper's figure and stated dimensions, Jc at 2 K is several 10⁴ A/cm² (≲1.2×10⁵ even from the largest jump), not 4.8×10⁵.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 6a,b; Eq. 19; p.10 dimensions; p.4 lattice constant; C-003
- **Would settle it:** The raw moment in emu, sample volume and dimensions, or a transport Jc.
- **Summary:** The paper's own loop and formula give a Jc 4–7 times lower than reported.

### D-02: record among as-cast alloys

**Claim (verbatim).** "exhibits a critical current density of 0.48 × 106 A/cm2 , the highest reported among as-cast medium- and high-entropy superconducting alloys" (Conclusion; p.10)

**Internal evidence.** The comparison rests on D-01, which does not follow from Fig. 6a. The introduction itself says eutectic NbScTiZr exceeds 10⁶ A/cm²; p.10 excludes it with "pure-phase", a qualifier the conclusion drops.

**Literature.** Seki et al. report self-field Jc of as-cast NbScTiZr above 10⁶ A/cm² at 2 K [C-004]. Another work the paper cites [19] reported 0.13×10⁶ as above all earlier as-cast values [C-002].

**Alternatives.** Different criteria, fields and temperatures among the compared works.

**Standard practice.** Tabulate comparisons at equal T and H (P-6).

**Strongest reading.** No record is established; even single-phase ranking depends on a corrected Jc.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: p.2; Fig. 6; C-004
- **Would settle it:** A verified Jc compared at matched T and H.
- **Summary:** As-cast NbScTiZr exceeds the value, and the value itself is not supported.

### D-03: exceeds 10⁵ A/cm²

**Claim (verbatim).** "This value of Jc exceeds the benchmark of 105 A/cm2 , required for practical applications." (p.10)

**Internal evidence.** Recomputed from Fig. 6a, Jc(2 K) is ≈7×10⁴ at zero field and ≈3×10⁴ A/cm² at 2 T (see D-01).

**Literature.** The 10⁵ benchmark is the usual one [C-003].

**Alternatives.** Same as D-01.

**Standard practice.** As D-01.

**Strongest reading.** Jc of order 10⁴–10⁵ A/cm² at low field and 2 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: Fig. 6a; Eq. 19
- **Would settle it:** As D-01.
- **Summary:** The loop does not reach the benchmark with the stated dimensions.

### D-04: comparison values from [20]

**Claim (verbatim).** "the BCC Nb2/6 Ta1/6 Ti1/6 Zr1/6 Hf1/6 and (NbTa0.7 )(TiZrHf 0.5 ) alloys exhibit Jc of the order of 105 A/cm2 at 2 K [20]." (p.10)

**Internal evidence.** The sentence cites the review [20] for both alloys.

**Literature.** The review gives (besides processed forms of the first alloy, such as thin films and wires, that exceed 10⁵) 10,655 A/cm² for as-cast arc-melted Ta1/6Nb2/6Hf1/6Zr1/6Ti1/6 at 2 K, and for (TaNb)0.7(HfZrTi)0.5 6.81×10⁵ only after 500 °C annealing, an order of magnitude above the as-cast sample [C-003].

**Alternatives.** A preprint/journal version difference; unlikely to change an order of magnitude.

**Standard practice.** Quote state (as-cast/annealed) with each value.

**Strongest reading.** The sentence names no processing state, and some processed forms of both alloys reach 10⁵ A/cm² or more; the as-cast bulk forms, which the surrounding comparison is about, do not all do so (the first gives about 10⁴).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003
- **Summary:** Holds for processed forms; the cited review gives about 10⁴ for the first as-cast alloy.

### D-05: point pinning

**Claim (verbatim).** "The fitting results indicate that the flux pinning behavior in the present alloy is mainly governed by the point pinning contribution." (p.10; Fig. 6 inset)

**Internal evidence.** The only curve drawn in the Fig. 6 inset is fp = A h^0.5(1−h)^2, labelled Kramer relation, which is the surface (grain-boundary) form, and the data peak near h ≈ 0.2, where p = 0.5, q = 2 peaks. Point pinning, h(1−h)², peaks at 0.33.

**Literature.** The review cited for the method defines normal surface pinning as h^0.5(1−h)^2 and normal point pinning as h(1−h)^2 [C-003].

**Alternatives.** None: the text and figure name different mechanisms.

**Standard practice.** Show both curves (P-12).

**Strongest reading.** The peak position is surface-like.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6b inset; C-003
- **Would settle it:** Fit with p, q free.
- **Summary:** The plotted fit and peak indicate surface, not point, pinning.

### D-06: grain-boundary pinning

**Claim (verbatim).** "this is attributed to strong vortex pinning at grain boundaries." (Abstract)

**Internal evidence.** Support is the inset scaling: peak near h ≈ 0.2 with the surface-pinning form. The curve departs strongly above h ≈ 0.4 (data vanish near 0.68, curve still ≈0.2 at 0.75). h is normalized by Hc2(0) = 7.14 T rather than the irreversibility field at 2 K; only one temperature; low-field Fp comes from the flux-jump region. No grain structure or size is shown (Fig. 1c is featureless). The body text says point pinning (D-05), and elsewhere lattice distortion enhances pinning "at grain boundaries".

**Literature.** Scaling assignments follow Dew-Hughes [C-003].

**Alternatives.** Point or cluster pinning with a distribution; a wrong h scale moving the peak; flux-jump distortion.

**Standard practice.** Scaling at several temperatures with Hirr, plus microstructure (P-12).

**Strongest reading.** The pinning-force maximum lies where grain-boundary-type pinning would put it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6 inset; Fig. 1c; p.10
- **Would settle it:** Grain-size dependence of Jc, or multi-temperature Fp scaling with microscopy.
- **Summary:** A suggestive peak position, without microstructure or a consistent text.

### D-07: distortion underlies pinning

**Claim (verbatim).** "providing a microscopic basis for the experimentally observed enhanced vortex-pinning landscape." (Abstract; Conclusion)

**Internal evidence.** No measurement or calculation links Δd to pinning: one composition, one state. Atomic-scale displacements (~0.09 Å, correlated over a few Å) are far smaller than ξ ≈ 6.8 nm, so a pinning role needs an argument on fluctuations at the scale of ξ, which is not given. The text says the distortion "could" enhance grain-boundary pinning; the abstract states a basis.

**Literature.** No source cited.

**Alternatives.** Grain boundaries, dislocations, dendritic Ti/Hf segregation in as-cast material, oxide or carbide inclusions.

**Standard practice.** A series with different distortion at matched microstructure (P-5).

**Strongest reading.** The computed structure has static disorder; its effect on pinning is a hypothesis.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: abstract; p.10-11
- **Would settle it:** Jc of alloys with different Δd and comparable grain structure.
- **Summary:** Asserted link with no test; the text itself says only 'could'.

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-06
- Registry changes made in this phase: none
