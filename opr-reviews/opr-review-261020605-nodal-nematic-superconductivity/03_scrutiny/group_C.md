# Group C: Temperature and perpendicular-field dependence

Re-read for this group: pp. 8–9 and Fig. 3 (rendered page 9); refs. 40 and 41 opened in this run (`04_references/ref_40.md`, `ref_41.md`).

### C-01: Anisotropy suppressed together with SC as T or B⊥ increase

**Check.** In Fig. 3b η falls from ~13% at 0.14 K to ~0.4% at 0.8 K while Rxx rises to ~6.5 kΩ. In Fig. 3d η falls from ~13% to ~3.4% at 0.4 T while Rxx rises to ~9 kΩ. Both are suppressed together with SC, as stated. In the B⊥ case suppression is incomplete (C-07).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: η drops while Rxx is still zero

**Check.** Fig. 3b: η falls from ~13% (0.14 K) to ~10.5% (0.2 K) and ~7.7% (0.3 K) while Rxx is ≈ 0 up to ~0.25 K and small at 0.3 K. Electron temperature is not stated (P-37), but the trend is clear.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-03: Anisotropy related to low-energy nodal quasiparticles

**Claim (verbatim).** "indicates that the anisotropy is related to the low-energy nodal quasiparticles observed in the tunneling spectrum." (p. 8)

**Internal evidence.** η falls fastest at T ≪ Tc, where only low-energy excitations change. This fits a zero-bias quantity governed by quasiparticles near gap minima. The "nodal" qualifier inherits A-06.

**Literature.** Ref. 36 links the low-energy gap to nodal pairing [C-001] (A-06).

**Alternatives.** Thermal smearing alone (3.5 kBT ≈ 0.06–0.1 meV at 0.2–0.3 K, comparable to the ~0.1 meV gap) reduces any zero-bias contrast, nodal or not. A rapid drop at T ≪ Tc therefore shows the anisotropy lives at the lowest energies but does not by itself identify nodes.

**Standard practice.** Compare η(T) with a thermally broadened model prediction (P-40).

**Strongest reading.** The anisotropy is carried by the lowest-energy excitations of the SC state, consistent with near-nodal quasiparticles.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** A-06
- **Basis:** paper: Fig. 3b; C-001
- **Would settle it:** The model η(T) including thermal broadening, compared with Fig. 3b for nodal and gapped cases.

### C-04: η ≈ 0 near Tonset = 0.84 K

**Check.** Fig. 3b shows η ≈ 1% at ~0.65 K and ≈ 0.4% at ~0.8 K, while Rxx approaches its high-T value (~6.5 kΩ) near 0.9 K. The 95% criterion is stated; the normal-state value it refers to is in Methods. The observation holds as described.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-05: Anisotropy intrinsic, not inherited from a normal-state nematic phase

**Claim (verbatim).** "The disappearance of η at Tonset demonstrates that the tunneling anisotropy vanishes only after superconductivity is fully suppressed, providing direct evidence that the observed anisotropy is intrinsic to the superconducting state and is not inherited from a normal-state nematic phase." (p. 8)

**Internal evidence.** The only evidence is η(T) → 0 at Tonset (Fig. 3b). The quantity measured is the in-plane-field-direction dependence of the zero-bias conductance. In the normal state the zero-bias DOS of a nematic metal is not expected to depend appreciably on the direction of a 0.7 T in-plane field. The probe therefore gives ~0 above Tonset whether or not the normal state is nematic. No normal-state anisotropy measurement (resistive anisotropy, transverse resistance, angle-resolved transport) is reported. On p. 11 the paper writes "Here, we observe nematic order only inside the superconducting state", which is a statement about this probe.

**Literature.** Ref. 40, in MATBG, found a strongly anisotropic normal-state phase by transverse resistance, and reported that inside that nematic normal state "we could not measure significant anisotropic response to the in-plane field" [C-002]. That is a direct example of a nematic normal state invisible to an in-plane-field-direction probe. Ref. 41 reports a principal axis of the metallic (normal) phase in MATTG correlated with the preferred SC transport direction [C-003]. A normal-state nematic axis in this system is therefore documented, and the paper cites both works (p. 3).

**Alternatives.** Single-component pairing inside a normal state made anisotropic by spontaneous nematicity or by strain gives an SC-only in-plane-field anisotropy that vanishes at Tonset, exactly as observed.

**Standard practice.** To show nematicity is intrinsic to SC, one needs an independent probe of normal-state anisotropy at the same densities showing none, or a nematic onset tied to Tc in zero field (P-8, P-12, P-26; CL-EXOTIC-GROUND-STATES 8).

**Strongest reading.** The in-plane-field anisotropy exists only in the SC state. Whether the rotational symmetry breaking originates in the pairing or in the normal state is not determined.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 8, Fig. 3b; C-002; C-003
- **Would settle it:** Normal-state transport anisotropy (e.g. transverse resistance or angle-resolved resistance) in the same device at VBG = −3.8 V and across the dome, above Tonset.

### C-06: η decreases with B⊥

**Check.** Fig. 3d shows η falling from ~13% at 0 T to ~3.4% at 0.4 T as Rxx rises, as stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-07: Anisotropy persists out of the zero-resistance state; puddles

**Claim (verbatim).** "It maintains a relatively large anisotropy while MATTG is tuned out of the zero-resistance state, possibly owing to the existence of localized superconducting puddles." (Fig. 3 caption)

**Internal evidence.** The observation is clear. At B⊥ = 0.3–0.4 T, η ≈ 3.4–3.5% while Rxx ≈ 8.6–8.8 kΩ, close to its apparent saturation near 9 kΩ (Fig. 3d). The puddle explanation is offered as a possibility and not tested. This sits uneasily with the general statement in C-05 that the anisotropy vanishes only once SC is fully suppressed: in the temperature sweep η → 0 at Rxx ≈ 95% of normal, but in the B⊥ sweep η stays at a few percent there.

**Literature.** None cited.

**Alternatives.** Puddles; a normal-state contribution enabled by B⊥; or a different SC suppression path in field. None is tested.

**Standard practice.** A spatially resolved or multi-terminal test for inhomogeneous SC (P-27); optional.

**Strongest reading.** η remains finite (~3%) at B⊥ where Rxx is close to its high-field value; the cause is undetermined.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Would settle it:** η and Rxx versus B⊥ extended until Rxx is clearly saturated, with the normal-state value marked.

### C-08: Fine features of η(B⊥) and Rxx(B⊥) match

**Claim (verbatim).** "Notably, the peak feature in η corresponds to the dip in Rxx at ∼ 50 mT. … This indicates that the fine features in the B⊥ dependences of η and Rxx match closely." (Fig. 3 caption)

**Internal evidence.** The η "peak" at ~50 mT is one point (~10.3%) next to ~9.9% at 40 mT and ~8.9% at 70 mT, and the "plateau" is two points (~8.8%) at ~70 and ~120 mT. η has only ~9 points between 0 and 0.4 T and no error bars. Scatter in the null trace of Fig. 2d is about ±1%, comparable to these differences. The Rxx features are dense and real; matching them with η features of this size is not shown to exceed noise.

**Literature.** None.

**Alternatives.** Noise in η; coincidence of sparse points with dense Rxx structure.

**Standard practice.** Uncertainties on η and denser sampling in B⊥ (P-3, P-21, P-23).

**Strongest reading.** η decreases overall with B⊥; fine-feature correspondence is not established.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; Fig. 2d (null trace)
- **Would settle it:** η(B⊥) with uncertainties from repeated sweeps and B⊥ steps of ≤10 mT around 30–150 mT.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
