# Phase 3, Group B: Dirac-like surface state and topology

### B-01: calculated bulk topology

**Claim (verbatim).** "The SOC-induced global gap and the strong topological indices (ν1, ν2, ν3; ν0) = (0, 0, 0; 1) identify the strong topological character of the calculated bulk bands" (p. 3)

**Internal evidence.** Fig. 2(a) shows the bulk bands along Γ–X with SOC; the index values are stated, the parity or Wannier-charge-centre calculation is in [37] (not supplied). Fig. 2(a) shows bands crossing E_F along Γ–X, so the calculation is semimetallic on this line and the "global gap" is a gap between band sets at each k, not a gap at E_F; a Z₂ index is defined for such a curved gap, so this is consistent with the usual use. The calculation treats Ce 4f as core, so it describes the bulk without the 4f–conduction hybridization that the paper's headline later invokes.

**Literature.** The paper cites [23] for the same classification; [23] was not opened (C-004, metadata only). Hasan and Kane give the standard definition of the strong index and its surface consequence [C-001].

**Alternatives.** The index could change when 4f electrons are included (the theory of topological Kondo insulators, refs. [9, 22], has the topology set by f–d hybridization; C-009 and C-010 were opened in Phase 7 and support this in part, for model Kondo insulators, not for CeCuAs2). That bears on B-03, not on this claim, which is limited to "the calculated bulk bands".

**Standard practice.** Parity products at the TRIM or Wilson loops, with the Hamiltonian stated; details deferred to [37].

**Strongest reading.** In the localized-4f calculation, the bulk bands carry a strong Z₂ index (0,0,0;1), as the paper says [23] found.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a), p. 3; C-004; C-009; C-010
- **Summary:** a standard calculation in agreement with the cited classification, restricted to the core-4f bulk bands.

### B-02: Dirac-like branch, E_D ≈ 0.1 eV below E_F

**Claim (verbatim).** "a Dirac-like branch is resolved together with additional surface states labeled SS1 and SS2. The Dirac point is located approximately 0.1 eV below EF" (p. 3)

**Internal evidence.** Fig. 2(c) shows a hole-like band whose top is near E_F at Γ′ with two bright branches descending outward; the inset magnifies a cusp at Γ′. Fig. 2(d), a second-derivative image (smoothing parameters unstated), shows a large arch with its vertex at E_F, and inner V-shaped branches that meet near −0.1 eV (pink arrow), plus a feature near −0.05 eV. The arrow position is read as E_D ≈ 0.1 eV; the paper gives no uncertainty, no linear fit, no velocity, and no raw EDC or MDC through the crossing. The Dirac point is said to be at about 0.1 eV below E_F, where the upper cone branch would be expected between E_D and E_F; whether the upper branch is a separate band from the hole-like arch is not discussed. The calculation (Fig. 2f) has many overlapping features near the arrow.

**Literature.** Identification of a Dirac crossing normally uses EDC/MDC fits through the crossing (Damascelli et al. discuss MDC/EDC analysis and the finite-resolution effects [C-002]); spin texture is the usual topological signature [C-001].

**Alternatives.** A band maximum plus a nearby second band (an apparent crossing from overlap), resolution-broadened features in a second-derivative image (which amplifies noise and can create V-shaped features).

**Standard practice.** Raw EDC/MDC panels, fitted dispersions and an uncertainty on E_D (P-3, P-9, P-10, P-11).

**Strongest reading.** A dispersive hole-like band with an inner V-shaped feature whose apparent crossing is near −0.1 eV exists on this surface class; its Dirac character and the value of E_D (with no uncertainty) are not independently shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c,d), p. 3; C-002
- **Would settle it:** EDC/MDC fits through the crossing in the raw data, with E_D and velocity and their uncertainties.
- **Summary:** a band with an apparent crossing is shown, but E_D is read from a second-derivative image with no uncertainty or fit.

### B-03: a Dirac surface state tied to the nontrivial bulk topology

**Claim (verbatim).** "On CeAs2, a Dirac surface state associated with the calculated nontrivial bulk topology" (Abstract)

**Internal evidence.** The chain is: strong index in the core-4f bulk calculation (Fig. 2a) → a surface calculation for the CeAs2 termination with a rigid offset (Fig. 2f) → an observed Dirac-like branch (Fig. 2c,d) at the arrow position. What is missing: (1) no spin-resolved data; (2) no count of surface-band E_F crossings between Γ̄ and M̄, which is the standard indicator (an odd number for a strong TI [C-001]); (3) no demonstration that the band lies in a gap or outside the projected bulk continuum, and Fig. 2(e,f) show a dense projected continuum at all energies in this semimetallic calculation (Fig. 2a), so a band near Γ′ may be a surface resonance or a bulk-projected feature; (4) k_z independence is only claimed through Figs. S2–S3 (not supplied) and weak k_z dispersion does not by itself distinguish a surface state from a quasi-two-dimensional bulk band in a layered square-net compound; (5) the match of the measured branch to the calculation depends on the unstated rigid offset (A-04); (6) the bulk topology was computed with 4f in the core, while the paper's conclusion is that 4f hybridizes with this same branch below about 90 K; a hybridizing 4f can change which bulk topology applies (C-009, C-010: in model Kondo insulators the nontrivial topology arises from the f–d hybridization), and the paper does not compute it. The paper itself says that "individual bands need not all be purely surface localized" (p. 2). The text states the association at the level "connect this nontrivial bulk topology to the Dirac surface state" (p. 3).

**Literature.** Hasan and Kane [C-001] list spin-resolved photoemission and the E_F crossing count as the identifiers. The CeCuAs2 classification rests on [23] (C-004, unverified); [24] is described by the paper as a photoemission (HAXPES) study of CeCuAs2 (A-06; C-005, record only, not opened).

**Alternatives.** (1) A bulk-derived or surface-resonance band with Dirac-like dispersion unrelated to Z₂ topology (square-net compounds host symmetry-enforced Dirac features from the nonsymmorphic P4/nmm structure); (2) a trivial surface state of the CeAs2 termination. The paper excludes neither by measurement; it relies on agreement with a calculation whose offset is free.

**Standard practice.** Spin texture, an E_F crossing count, and photon-energy dependence shown for the same band, with the calculation done including the 4f treatment appropriate to the temperature (P-25, P-8, P-13).

**Strongest reading.** On the CeAs2-class surface a Dirac-like dispersive branch is observed that resembles a branch calculated for the CeAs2 termination of a core-4f model whose bulk carries a strong Z₂ index; a topological origin is consistent with, not demonstrated by, the data.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c–f), p. 3; p. 5 conclusion ("a topological Dirac surface state coexists and couples"); no spin or crossing-count data; C-001; C-009; C-010
- **Would settle it:** spin-resolved ARPES of the branch, and a surface calculation that includes the 4f states (DFT+DMFT or open-4f variants) that still reproduces the branch.
- **Summary:** the branch resembles a calculated surface band, but its topological origin is not shown and the topology was computed without the 4f states.

### B-04: weakly dispersive feature near E_F

**Claim (verbatim).** "A weakly dispersive feature, highlighted by the green dashed line, is also visible around" Γ′ "at a binding energy of several tens of meV" (p. 3)

**Check.** Fig. 2(d) (second-derivative) shows a small feature near −0.05 eV, |k∥| ≲ 0.07 Å⁻¹ below the vertex of the arch (±0.02 eV, ±0.02 Å⁻¹, from the 300 dpi page). Independent unprocessed evidence of a near-E_F peak near −0.03 eV is in the EDCs of Fig. 3(e) and Fig. 4(c) (these are k-integrated over ±0.08 Å⁻¹ and do not show dispersion). The statement is limited to a feature visible at that energy, which both processed and unprocessed spectra show; its dispersion is only weakly shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** a near-E_F feature at about −0.03 to −0.05 eV is visible in the processed image and in the EDCs.

### B-05: fixed in-plane momenta over photon energy

**Check.** The evidence is only in Figs. S2 and S3 (not supplied). Weak k_z dispersion is a necessary, not sufficient, indication of surface character (see B-03).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Figs. S2, S3 (not available)
- **Would settle it:** the photon-energy-dependent MDCs of Fig. S3 and the k_z maps.
- **Summary:** the dimensionality evidence is entirely in supplementary material that was not supplied.

### B-06: no Dirac-like crossing on As1

**Check.** Fig. 2(b) (intensity ×2 near the bottom right) shows a single hole-like band reaching E_F without an inner crossing. The statement is a non-detection restricted to "measured". 

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2(b) shows no crossing near E_F on the As1-class surface, as stated.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-03 (C-07, D-03, D-04), B-02, B-04
- Registry changes made in this phase: none
