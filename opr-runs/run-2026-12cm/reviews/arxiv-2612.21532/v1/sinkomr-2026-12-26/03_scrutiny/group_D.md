# Phase 3: Group D: Interpretation

### D-01: Kondo-lattice origin

**Claim (verbatim).** "a co-tunneling lineshape due to the Kondo lattice formation" (Abstract)

**Internal evidence.** Support is the Fano-like fit at 5 K, the 80 K dip and the existence of 4f and dispersive bands in ARPES. No 80 K fit is shown, the conditions of the 80 K curve cannot be checked (B-04), and the 5 K widths (about 5-9 mV, my estimate) are not compared with any Kondo scale. No temperature dependence on one surface is measured.

**Literature.** Co-tunneling theory gives Fano or double-peak forms in Kondo lattices [C-007, C-008]. Planar tunneling on YbB12 attributes negative-bias humps to hybridized band edges [C-010].

**Alternatives.** Surface-state or tip density-of-states structure; a surface different from the bulk after Yb loss (the topmost layer may hold no 4f moments [C-001]).

**Standard practice.** A temperature series through the coherence scale, or a surface where the lineshape should be absent (P-3).

**Strongest reading.** The lineshape is compatible with co-tunneling into a Kondo lattice, the expected explanation for a Kondo insulator.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4(a), 6; C-007; C-008
- **Would settle it:** Temperature-dependent spectra on one surface with fitted Γ(T).
- **Summary:** A Kondo-lattice origin is consistent with the data but not tested: no fitted width or temperature series is reported.

### D-02: Width matches T_K

**Claim (verbatim).** "The width of the broad curve is consistent with the Kondo temperature around 200 K of bulk YbB12" (Sec. III.2)

**Internal evidence.** No Γ is quoted for 80 K. k_B × 200 K = 17 meV. Thermal smearing at 80 K has a FWHM of 24 meV (half width 12 meV), and with 20 mV modulation about 38 meV (half width 19 meV). The measured width would be largely instrumental. The curve is still rising at ±40 mV, so no half width can be read from it.

**Literature.** Wölfle et al. give a Fano linewidth of order T_K [C-007] (17 meV for 200 K); their worked example, T_K = 130 K, gives about 20 meV.

**Alternatives.** Thermal and modulation broadening alone.

**Standard practice.** Deconvolved fit with stated Γ.

**Strongest reading.** No quantitative statement about the Kondo scale follows from this curve.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(a), Sec. III.2
- **Would settle it:** A fit of the 80 K spectrum including the broadening kernel.
- **Summary:** No width or fit is given, and 80 K broadening alone is as large as the scale compared.

### D-03: Peak is a surface state

**Claim (verbatim).** "This peak can be attributed to surface states in the bulk 4f -5d hybridization gap" (Sec. III.2; Sec. IV)

**Internal evidence.** No measurement distinguishes a surface state from other near-EF features: QPI gave no signal (E-02), no defect or field response is measured, and the paper says further study is needed to confirm origins.

**Literature.** ARPES on flash-annealed YbB12(001) reports a surface state at EF [C-001]; planar tunneling infers surface Dirac fermions [C-010]. SmB6 STS sees in-gap states [C-011, C-012].

**Alternatives.** Kondo-lattice double-peak structure itself; crystal-field split 4f levels; inelastic features; tip states. None is excluded.

**Standard practice.** A test sensitive to surface character.

**Strongest reading.** The central feature is compatible with an in-gap surface state.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; C-001; C-010
- **Would settle it:** Response to adsorbates or defects, or dispersion by QPI at lower temperature.
- **Summary:** A surface state is a plausible candidate, given independent work, but nothing here tests it.

### D-04: f-d hybridized nature

**Claim (verbatim).** "suggesting the f-d hybridized nature of the surface electronic states" (Abstract)

**Internal evidence.** The inference would need the central feature's change to be caused by a changing ratio of tunneling into 4f and 5d parts of a surface state. The only quantity tied to that ratio, q, belongs to the co-tunneling term, not to the central peak. The central peak's change is described by weight moving between two Gaussians that are not identified with f or d states. The text itself says the amplitude depends on unknown surface details, that the parameters 'have not been quantitatively discussed' and that this 'makes it difficult to analyze in detail the origin' of the dependence. The abstract words the inference as a suggestion, and the Summary (Sec. IV) does not repeat it.

**Literature.** Ref. [34] observes by ARPES c-f hybridization between a surface-state band and 4f states on flash-annealed YbB12(001) [C-001], so f-d hybridized surface states on this face are reported independently; that surface is not the 1200 °C one. Theory allows tip proximity to change hybridization and broadening as well as the tunneling ratio [C-007].

**Alternatives.** Tip-induced potential shift; tip-modified hybridization; fit degeneracy. None is excluded.

**Standard practice.** A distance series on a feature known not to be f-d hybridized, or theory for this surface (P-3).

**Strongest reading.** The near-EF spectrum of Surface#1 changes with distance in a way compatible with f-d hybridized surface states, which ARPES [C-001] and band theory [C-003] give reason to expect; the distance dependence does not by itself show their orbital character.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III.2, Sec. IV, Figs. 6, 8(b); C-001; C-003; C-007
- **Would settle it:** Distance-dependent spectra compared with a quantitative model, with a control surface or state.
- **Summary:** Compatible with f-d hybridized surface states, known from ARPES on a flash-annealed surface, but the distance dependence does not show it.

### D-05: Energy depends on structure

**Claim (verbatim).** "we have shown the energy position of the surface state depends on the local atomic structure on the atomically-disordered surface" (Sec. III.2 (end))

**Internal evidence.** Fig. 4(a) shows different raw lineshapes on α, β, γ. No fit, no energies and no table are given, and the assignment to a surface state is itself not established (D-03).

**Literature.** None.

**Alternatives.** The apparent peak position shifts with background asymmetry, and with setpoint current (Fig. 8(b)); sites of different height at a fixed setpoint have different tip heights relative to the lattice.

**Standard practice.** Extracted energies for several equivalent sites of each type.

**Strongest reading.** Near-EF spectral features depend on the local site on Surface#2.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(a)
- **Would settle it:** Fitted energies with spreads for many α, β, γ cells.
- **Summary:** Raw spectra differ between sites, but no surface-state energy was extracted for any Surface#2 site.

### D-06: Surface Kondo state

**Claim (verbatim).** "the surface Kondo state can be one of the possible origins of the observed central peak as well as the topological surface state; the expected surface Kondo temperature is the same order" (Sec. III.2)

**Internal evidence.** Offered only as a possibility.

**Literature.** Alexandrov et al. estimate a surface Kondo temperature about T_K/10 for SmB6 [C-004]; Peters et al. find enhanced surface correlation [C-005]. Scaled to 200 K this is about 20 K against 5 K measured. Ref. [34] sees surface-state c-f hybridization at 70 K on YbB12 [C-001].

**Alternatives.** As D-03.

**Standard practice.** Temperature dependence across the proposed scale.

**Strongest reading.** A surface Kondo scale is a possible, untested explanation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; C-005; C-001
- **Would settle it:** Spectra from 1.5 to 30 K.
- **Summary:** The tenfold-lower surface scale is a model estimate for SmB6 and ARPES on YbB12 sees surface hybridization surviving to 70 K.

### D-07: -0.5 V surface state

**Claim (verbatim).** "there was no clear change in the density of states at 0.5 eV below EF . Thus, this could be due to a surface state." (Sec. III.2)

**Internal evidence.** Offered tentatively. The only exclusion is that bulk photoemission shows no change there.

**Literature.** The abstract of Ref. [40] does not address this energy [C-009]. Fig. 2 of Ref. [35] marks a Yb2+ surface component at about 0.4 eV after a 1400 K anneal [C-002].

**Alternatives.** Residual surface Yb on Surface#1 (hypothesis: it would also bear on A-02); boron dangling-bond states.

**Standard practice.** A composition check.

**Strongest reading.** A -0.5 V feature exists; it is not bulk-derived with certainty, and its origin is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-009
- **Would settle it:** Photoemission on the 1200 °C surface; comparison with a Yb-free surface.
- **Summary:** Surface Yb2+ 4f weight, marked near 0.4 eV in Ref. [35], is an untested alternative.

## Group D summary

- Verdicts: 0 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
