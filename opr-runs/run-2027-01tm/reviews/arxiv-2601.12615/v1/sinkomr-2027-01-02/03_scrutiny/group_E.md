# Phase 3: Group E, Folded bands and reconstruction

### E-01: extra bands resemble bands ΓZ away

**Claim (verbatim).** "these extra features show strong similarity with bands that are half a BZ away in kz for most cuts where they are observed." (Sec. 4, p. 6; Figs. 3, S4)

**Internal evidence.** Figs. 3 and S4 show intensity away from the nominal-kz bands that resembles bands calculated ΓZ away, most clearly the crossing features at 90 and 82 eV. The comparison is visual; panel (h) is its own partner.

**Literature.** Intensity from other kz is a known effect [C-001].

**Alternatives.** Chance resemblance among many branches; the observation itself does not depend on its cause (E-02).

**Standard practice.** Extracted peak positions (P-4).

**Strongest reading.** Extra intensity in several cuts resembles bulk bands ΓZ away in kz.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4, S4
- **Summary:** The extra features resemble the offset bands in the cuts shown.

### E-02: folding from reconstruction

**Claim (verbatim).** "This suggests a band folding feature from some incipient order." (Sec. 4, p. 6; abstract)

**Internal evidence.** The evidence is that extra features resemble bands ΓZ away (E-01). No diffraction (LEED, X-ray), STM or temperature dependence shows a new periodicity, and no gap or hybridization at a new zone boundary is shown.

**Literature.** Final-state damping broadens k⊥ by δk⊥ ≈ 1/λ, and with λ near its minimum ARPES tends to weight the extrema of the kz dispersion (Γ and Z here), adding shoulder-like structures [C-001]. Li et al.'s kz maps showed the bulk periodicity and reported no folding [C-003].

**Alternatives.** k⊥ broadening. Estimate (reviewer's): a Lorentzian of full width 1/λ [C-001], period G = 4π/c = 1.28 Å⁻¹, c = 9.835 Å [C-002]. With r = exp(−c/4λ), the weight density half a period from the nominal kz is ((1−r)/(1+r))² of that at it: 0.15, 0.09, 0.06 for λ = 3, 4, 5 Å. Integrated, the half period centred on the other plane holds 24%, 18%, 15% of all weight, before any pile-up at the kz extrema. So some intensity from ΓZ away is expected with no new order. The extra features at 90 and 82 eV (Fig. 3) look comparably strong, more than this simple estimate alone gives; matrix elements and extrema could raise it, and the paper makes no intensity comparison either way. The paper invokes broadening and extremal oversampling only when discussing q (pp. 6–7). The opposite CD sign it cites is set by matrix elements [C-012].

**Standard practice.** Excluding broadening needs a model of the broadened spectrum, or data where λ is longer (low photon energy or soft X-ray), and an independent probe of the periodicity (P-8, P-3).

**Strongest reading.** Replica-like intensity is present; it does not require a reconstruction.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Sec. 4, Δk⊥ estimate; C-001; C-002; C-012
- **Would settle it:** A superlattice reflection in LEED or X-ray diffraction at 30 K, or extra bands persisting where λ is several times longer.
- **Summary:** k⊥ broadening, an ordinary source of such features, is neither modelled nor excluded, and no independent evidence of a new period is given.

### E-03: periodicity in Fig. 4(b), Results

**Claim (verbatim).** "the Fermi surface in the Γ − X − Z plane appears to have a periodicity twice that of the BZ in kz." (Sec. 3, p. 4, Fig. 4(b))

**Internal evidence.** Reviewer's check on the embedded image of Fig. 4(b): correlating normalized k∥ profiles (|k| < 0.55 Å⁻¹) between kz rows gives a maximum near Δkz = 1.25 Å⁻¹ (about 0.7, the bulk period) and a weaker one near 0.6 Å⁻¹ (about 0.6, ΓZ), with minima near 0.4 (0.52) and 0.9 Å⁻¹ (0.44). Values vary by about 0.05 with the processing. 'Twice that of the BZ' can be read as a halved period, which the weaker maximum would fit.

**Literature.** Li et al. report the bulk periodicity in their kz map [C-003].

**Alternatives.** The ΓZ component can arise from k⊥ broadening (E-02).

**Standard practice.** A Fourier analysis of intensity against kz, with photon-energy normalization stated (P-6).

**Strongest reading.** Fig. 4(b) contains a ΓZ component in addition to, and not replacing, the bulk periodicity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b)
- **Would settle it:** kz Fourier analysis of the map at fixed k∥.
- **Summary:** A ΓZ component is visible but the bulk period still dominates; the paper words this as an appearance.

### E-04: q of the dashed bands

**Claim (verbatim).** "The choice of folded bands (dashed) assumes an ordering vector of q = (0, 0, 1/2)" (Sec. 4, p. 6)

**Internal evidence.** The dashed bands are those of the plane half a BZ, i.e. ΓZ, away (Figs. 3, 5; p. 6). With c = 9.835 Å [C-002], 2π/c = 0.639 Å⁻¹, equal to the ΓZ read from Fig. 4(a). So the dashed shift is (0,0,1) in units of 2π/c. A vector (0,0,1/2) in those units, which is how the cited magnetic wavevectors are defined [C-002], shifts by 0.32 Å⁻¹ = ΓZ/2, taking Γ to the N–P height, not to Z. Reading q in units of 4π/c would match the dashed lines but then cannot be compared with those wavevectors.

**Literature.** Smidman et al. infer k = (0,0,1/2) because the (0,0,1) position is forbidden for the body-centred cell [C-002].

**Alternatives.** A second harmonic 2q = (0,0,1) of a q = (0,0,1/2) order could give the Γ–Z replicas, but the paper does not say so, and it would also predict ΓZ/2 replicas.

**Standard practice.** State the reciprocal-lattice convention (P-6).

**Strongest reading.** The dashed overlays test a Γ↔Z folding, (0,0,1) in conventional units, which breaks body centring and so still doubles the primitive cell. It is not the cited magnetic wavevector.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3 overlays, p. 6; C-002
- **Would settle it:** State q in conventional reciprocal-lattice units and overlay the bands it predicts.
- **Summary:** The dashed shift is ΓZ, which is not q = (0,0,1/2) in the cited convention.

### E-05: q = (0,0,1/2) favoured; ΓZ/2 periodicity

**Claim (verbatim).** "our data slightly favor q = (0, 0, 1/2) because of strong mixing of Γ-plane and Z-plane spectra, the ΓZ/2 periodicity of FS maps in Fig.4(b)" (Sec. 4, pp. 6–7)

**Internal evidence.** Three reasons are given. (i) Γ–Z mixing: that is a ΓZ shift, not the ΓZ/2 shift of magnetic q = (0,0,1/2) (E-04). (ii) 'ΓZ/2 periodicity' in Fig. 4(b): the reviewer's correlation shows no maximum at 0.32 Å⁻¹ (E-03). (iii) N–P discrepancies: also expected from averaging over kz. The link to ground-state order assumes the same wavevector at 30 K, above TN1 = 21 K. The paper says its data only 'slightly favor' this q and does not rule out another (pp. 6–7).

**Literature.** The ordering wavevectors are (0,0,2/3), (0,0,5/8) and (0,0,1/2) in the three magnetic phases [C-002].

**Alternatives.** k⊥ broadening (E-02); no order.

**Standard practice.** Predicted replica positions for each candidate q compared with data (P-3).

**Strongest reading.** None of the candidate wavevectors is selected by these data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: pp. 4, 6–7, Fig. 4(b); C-002
- **Would settle it:** Overlay calculations folded by each candidate q and compare.
- **Summary:** The reasons given do not select q = (0,0,1/2).

### E-06: surface-stabilized cell doubling

**Claim (verbatim).** "a unit cell doubling stabilized by the surface" (Sec. 5, p. 7)

**Internal evidence.** The argument is that the extra bands, if surface-specific, would escape bulk probes. No measurement separates surface from bulk periodicity. The information depth the paper gives, 2–3 × 4 Å = 8–12 Å, is about one conventional cell (c = 9.8 Å) [C-002], so a sharp new periodicity along c confined to that depth is hard to define.

**Literature.** By their titles, the cited surface-magnetism examples [34], [35] [C-014, C-015] concern other compounds; they were not opened.

**Alternatives.** k⊥ broadening, which also grows as λ shortens, so surface sensitivity does not point to a surface origin.

**Standard practice.** Depth-dependent measurements or STM/LEED (P-3, P-5).

**Strongest reading.** A surface origin is a hypothesis; the paper words it as tentative (p. 7, 'may be primarily near the surface'; Sec. 5, 'tentatively attributed').

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Secs. 4, 5
- **Would settle it:** Surface diffraction (LEED) at 30 K compared with bulk diffraction.
- **Summary:** No evidence places a new periodicity at the surface.

### E-07: k⊥ uncertainty estimate

**Claim (verbatim).** "momentum uncertainty is estimated to be ∆k⊥ = 1/IMFP ≈ 0.2 Å−1 , or ≈ 17% of the BZ height." (Sec. 4, p. 7)

**Internal evidence.** 1/λ for λ = 4 Å is 0.25 Å⁻¹, not 0.2; 0.25/1.28 = 20% of the period. The quoted 17% corresponds to 0.217 Å⁻¹ (λ = 4.6 Å). Across the model envelope of 3–5 Å the range is 0.2–0.33 Å⁻¹, or 16–26%.

**Literature.** δk⊥ = 1/λ is the standard estimate [C-001].

**Alternatives.** Not applicable.

**Standard practice.** State λ used and the range (P-2, P-8).

**Strongest reading.** Δk⊥ is about 0.2–0.33 Å⁻¹.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7, Fig. 2(e)
- **Would settle it:** State the λ used.
- **Summary:** The quoted value is at the low end of what the paper's own λ implies.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
