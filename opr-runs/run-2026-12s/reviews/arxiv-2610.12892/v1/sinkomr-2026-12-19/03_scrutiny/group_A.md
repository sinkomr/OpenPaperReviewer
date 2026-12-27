# Group A: Symmetry and DFT

### A-01: The BFO cycloid is incompatible with T t symmetry

**Check.** Standard, long-established property of BiFeO3 (incommensurate cycloid below T_N, wavelength ≈ 62-64 nm); the cycloid wavelength follows from the q the paper gives (my conversion ≈ 63 nm in reciprocal-lattice units of the primitive rhombohedral cell with α = 60°, a_c = √2·5.632 Å; Phase 7 recomputed 62.6 nm; the result depends on that unit convention). The cited sources [25]-[27] were not confirmed on this statement (C-007 to C-009), and the wavelength benchmarks (C-015, C-016) were not opened; [28] (C-002, opened) independently states for bulk BFO "a spin cycloid with a period length of ∼ 62 nm", and the abstract of [27] (C-009) notes an expanded cycloid periodicity in clamped epitaxial films. Confidence is limited accordingly.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Established property of BFO; the q given in the paper gives a ≈ 63 nm wavelength, as expected; sources not opened.

### A-02: Odd-parity spin component from the spin-only symmetry

**Check.** The statement that the coplanar spiral has spin-only symmetry C2⊥T and that this forces σ⊥(k) = −σ⊥(−k) is the standard argument. Ref. [8] (opened, C-001) states the same for an incommensurate helix: "These symmetries enforce an odd-parity spin polarization, ⟨σ⊥(k)⟩ = −⟨σ⊥(−k)⟩, where k ∥ Q". Fig. 1c,d shows the odd pattern.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard symmetry consequence, confirmed in the NiI2 paper's treatment of an incommensurate helix and shown in Fig. 1c,d.

### A-03: DFT shows a collinear out-of-plane p-wave spin polarization

**Internal evidence.** Fig. 1c,d show ⟨S_z⟩ in the k_P-k_q plane, odd in k_q and sign-reversed between RC and LC. This is what the symmetry (A-02) requires, so the figure confirms that the calculation respects the symmetry and has non-zero amplitude (colour scale ±0.4, unit not stated).

**Standard practice.** The inputs that decide the numbers are not given: exchange-correlation functional, Hubbard U on Fe (needed for a BFO gap and Fe-3d band positions), the Fe moment and the parent magnetic order, the structure used, and the q used in the generalized Bloch calculation (P-29, P-2). The Methods give only FLAPW cut-offs and meshes. A qualitative pattern fixed by symmetry does not depend on them; any magnitude does.

**Strongest reading.** A DFT calculation within the generalized Bloch theorem gives an odd-in-k, out-of-plane spin polarization of the cycloid, as symmetry requires; its magnitude is not reproducible from the paper.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The odd pattern is required by symmetry and shown in Fig. 1c,d; calculation inputs are missing, which affects magnitudes (A-04) rather than this qualitative result.

### A-04: Nonrelativistic spin splitting of approximately 100 meV

**Claim (verbatim).** "we find a large nonrelativistic spin splitting of approximately 100 meV associated with the cycloidal order" (Abstract; p. 2)

**Internal evidence.** Fig. 1e,f is the only support. Phase 7 re-measured the 300-dpi crop as the energy difference between the paired bands at the same k (the definition Δ(k) = E1(k) − E2(k) used in [39], C-003), not between their maxima: the two highest valence bands (maxima ≈ −0.08 and −0.12 eV) differ by at most ≈ 45 ± 5 meV (SOC off; ≈ 55 meV with SOC), and the next pair (maxima ≈ −0.40 and −0.47 eV) by at most ≈ 104 ± 5 meV (≈ 105 meV with SOC), on the steep flank at about one fifth of the way from ±B to Γ; at Γ and at ±B both pairs nearly merge. So ≈ 100 meV is shown for the second pair of bands, which is what the abstract states, but not for the "two highest spin-split valence bands" that the main text names (a labelling slip, not a change to the abstract's number); the paper does not say which pair or which k it means, and the maximum over the 2D zone is not given. No uncertainty or convergence test is given (P-3). (An earlier draft of this block compared only the band maxima and wrongly concluded that no plotted value reaches 100 meV; corrected in Phase 7, see 07_verification.md.)

**Order-of-magnitude check (calculation).** With λ ≈ 63 nm, neighbouring Fe moments on the G-type lattice rotate relative to antiparallel by 2π·(r·q̂)/λ ≈ 2π·(0.28 nm)/63 nm ≈ 0.028 rad (≈ 1.6°), where 0.28 nm is the projection of a nearest-neighbour vector (0.396 nm) on q ∥ ⟨110⟩. Ref. [39] (C-003) gives a splitting ∝ |k sin φ| (its Eq. (3); zero for collinear), so a 45-105 meV splitting would require an effective scale of about 1.6-3.7 eV at maximum noncollinearity. That is not excluded for Fe 3d bands, but the paper shows no check of how the computed splitting scales with q, and nothing that the splitting vanishes or is of a different kind (altermagnetic parent splitting) in the q → 0 collinear limit (P-30, P-15).

**Alternatives.** Possible origins of a splitting other than the cycloid-driven p-wave term: the collinear parent order may itself split bands (the paper says the two Fe sublattices already break T t); not tested.

**Strongest reading.** Fig. 1e shows a computed nonrelativistic spin splitting of ≈ 105 meV between the second pair of valence bands and ≈ 45 meV between the two highest; the inputs behind the numbers are not given. The abstract's value is therefore shown as a calculated number; the missing inputs limit reproducibility (confidence Medium) but do not change the verdict.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e,f; C-003
- **Would settle it (optional):** state which bands and which k the ≈ 100 meV refers to, give the maximum splitting over the Brillouin zone with the functional, U and q stated, and show the splitting versus |q| down to the physical q.
- **Summary:** About 100 meV is shown in Fig. 1e for the second valence pair; the text's "two highest" bands split by ≈ 45 meV, a labelling slip; inputs are not given.

### A-05: The band structure is insulating

**Check.** Fig. 1e shows only valence bands up to E_F (E−E_F from −0.8 to 0 eV); no conduction band, gap or Hubbard U is shown, and the functional is not named. "Insulating" is plausible for BFO (experimental gap ≈ 2.7 eV, unverified recall) but is not shown by the figure.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e, Methods p. 11
- **Would settle it:** plot the bands across the gap and state the calculated gap, functional and U.
- **Summary:** Only valence bands are plotted; no gap value; the statement is plausible but not shown.

### A-06: SOC changes the splitting little

**Check.** Fig. 1f and 1e look nearly identical at plot resolution. SOC is added perturbatively by projection onto the spiral eigenstates (Methods). Bi 6p states lie well above the plotted bands, so a small effect on the top valence bands is plausible. Not quantified (no numbers). Note that the cycloid's existence, chirality and its locking to P rest on SOC (the DMI) even if the band splitting does not.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 1f vs 1e shows little change at plotted resolution; perturbative SOC and no numbers, so the statement is qualitative.

### A-07: Chirality reversal reverses the spin polarization

**Check.** Eq. (1) and the cited result [39] (C-003: polarization ∝ cross product of the moments) imply this; Fig. 1c vs 1d show the colour map reversed between RC and LC. The extension of [39]'s commensurate model to the incommensurate case is the paper's own, supported by its DFT.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Follows from the cross-product relation and is shown in Fig. 1c,d; the incommensurate extension rests on the paper's DFT.

### A-08: The BFO cycloid realizes p-wave magnetism coexisting with ferroelectricity

**Claim (verbatim).** "the cycloidal magnetic structure of the multiferroic BiFeO3 (BFO) intrinsically realizes p-wave magnetism coexisting with ferroelectric polarization at room temperature" (Abstract)

**Internal evidence.** A-02, A-03, A-07: symmetry plus calculation for a coplanar spiral with broken P and PT. Ferroelectricity of BFO is established. The cycloid persists to T_N ≈ 640 K (B-01).

**Literature.** The incommensurate-helix p-wave case is already treated in [8] (C-001) and the symmetry framework in [2], [24] (C-006, abstract only).

**Alternatives.** The real BFO cycloid is not strictly coplanar (weak-ferromagnetism canting from DMI, refs [31]-[32] cited by the paper; sources not opened), so C2⊥T and the "pristine" odd parity hold up to a small SOC-driven admixture; A-06 says SOC effects are small. This is a limit on "pristine", not on the existence of the effect.

**Strongest reading.** As a statement about the symmetry and electronic structure of the cycloid, supported by symmetry analysis and calculation. Whether the real material shows it in measurements is separate (Groups D-F).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: pp. 2-3, Fig. 1; C-001
- **Summary:** As a symmetry and calculation statement about the cycloid this holds; experimental confirmation is judged separately.

## Group A summary

- Verdicts: 7 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-08
- Registry changes made in this phase: none
