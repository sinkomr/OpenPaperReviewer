# Group F: Upper critical field and dimensionality

Re-read before writing: p. 5-6, Fig. 4b-d, SM p. 11 and p. 14-16, Fig. SM9, Table 1.

Quantities recomputed for this group:

- γ from initial slopes: S∥/S⊥ = 5.3/2.2 = 2.41.
- ξab(0) = [Φ0/(2π Tc S⊥)]^1/2 with Φ0 = 2.068×10^-15 T m2, Tc = 17.19 K, S⊥ = 2.2 T/K: 2.95 nm. ξc(0) = 2.95/2.41 = 1.22 nm.
- WHH orbital Hc2∥(0) = 0.693 × Tc × S∥ = 0.693 × 16.78 × 5.3 = 61.6 T (62.5 T quoted). Pauli limit 1.86 × 17 = 31.6 T.
- Block repeat along c (Table 1): c/2 = 16.38 Å = 1.64 nm; the gap between outer NiO2 planes of adjacent blocks: (0.3495 − 0.1505) × 32.752 Å = 6.5 Å = 0.65 nm (matches the paper); intra-block NiO2 spacing 0.100 × 32.752 = 3.28 Å (matches 0.33 nm).

### F-01: Stronger suppression for H⊥, small anisotropy

**Check.** Fig. 4c and SM9a,b: 14 T shifts the 90 % onset by ≈ 6-7 K for H⊥ and ≈ 2-3 K for H∥. As stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-02: γ ≈ 2.4, finite as T → Tc

**Claim (verbatim).** "The upper critical field shows a small anisotropy, γ ≈ 2.4, which remains finite as T → Tc" (Abstract)

**Internal evidence.** The 90 %-criterion slope ratio is 2.41 (recomputed). SM9c shows the interpolated γ(T) for the 90 % criterion at ≈ 1.9-2.4 down to ≈ 16.5 K, i.e. within ~0.3-0.7 K of Tc, without divergence; the 50 % and 10 % criteria give 2.7-3.6 (SM p. 14). The two orientations were measured in separate cooldowns whose zero-field Tc differ by 0.4 K (17.19 vs 16.78 K), which the SM states mainly affects γ near Tc. Field misalignment would lower γ (SM states γ is a lower bound). Data are resistive, from one crystal (S2), on a broad transition in a sample that is ~half superconducting, so the resistive criteria follow the percolating higher-Tc path.

**Literature.** For comparison, a compressively strained La2PrNi2O7 film [C-008] shows γ ≈ 2.48 as a zero-temperature extrapolation, with a 2D square-root Hc2∥ near Tc; the paper notes such film values (γ ≈ 1.3-2.5) are extrapolations (SM p. 14).

**Alternatives.** Misalignment and the Tc offset between runs bias γ near Tc; both are disclosed. Neither would turn a diverging γ into a finite one over the range shown.

**Standard practice.** P-21, P-35. An angular Hc2(θ) measurement (which the SM proposes) is the stronger test; optional.

**Strongest reading.** In one crystal, the resistive Hc2 anisotropy is small (≈ 1.9-2.4 at 90 % Rn, up to 3.6 at lower criteria) and does not diverge down to within about 0.5 K of Tc.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d; Fig. SM9c; SM p. 14; C-008

### F-03: Hc2∥ ∝ (1 − T/Tc)^n with n = 0.85-0.95

**Check.** SM9d shows power-law fits for H∥ with n = 0.85, 0.95, 0.89 for the three criteria over 1 − T/Tc ≈ 0.006-0.2, clearly steeper than 1/2. The fits are as stated. What this exponent can show is discussed under F-05.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-04: Coherence lengths exceed the plane spacing and interblock gap

**Check.** Recomputed ξab(0) = 2.95 nm and ξc(0) = 1.22 nm (90 %); the comparison distances 0.33 nm and 0.65 nm match Table 1. The statement as written holds. The relevant period for interlayer coupling of a layered superconductor is, however, the block repeat c/2 = 1.64 nm, which ξc(0) ≈ 1.2 nm does not exceed (F-05).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-05: Anisotropic three-dimensional superconductor with coupled blocks

**Claim (verbatim).** "La5Ni4O10 is thus an anisotropic, three-dimensional superconductor in which the four-layer blocks are appreciably coupled along c." (p. 5; abstract: "indicating three-dimensional superconductivity with substantial coupling between the four-layer blocks")

**Internal evidence.** Three arguments are offered. (1) Small γ ≈ 2-3.6 (F-02): this is the strongest evidence; a weakly coupled layered superconductor would show a much larger mass anisotropy. (2) Linear Hc2∥ near Tc (F-03): this distinguishes the bulk crystal from a film thinner than ξc, but near Tc any bulk layered superconductor shows the 3D (linear) form because ξc(T) diverges; it does not by itself measure the coupling strength. (3) ξc(0) larger than 0.33 nm and 0.65 nm (F-04): the period of the layered structure is c/2 = 1.64 nm, and ξc(0) ≈ 1.2 nm is about equal to 1.64/√2 = 1.16 nm, the Lawrence-Doniach crossover value, so the data do not exclude a dimensional crossover at lower temperature. The H∥ data reach only down to ≈ 14 K (≈ 0.8 Tc) at 14 T. The resistive Hc2 is from one crystal with a broad transition.

**Literature.** In layered superconductors there is a temperature T* < Tc below which Hc2∥ ceases to be orbitally limited, so 3D behaviour near Tc is generic [C-007, abstract]. The thin-film contrast [C-008] supports the paper's point (2) as a bulk-vs-film distinction.

**Alternatives.** A layered superconductor with moderate coupling that becomes quasi-2D below T* (not reached here); misalignment lowering apparent γ.

**Standard practice.** P-35, P-21.

**Strongest reading.** Near Tc (T ≳ 0.8 Tc), La5Ni4O10 is an anisotropic bulk superconductor with small Hc2 anisotropy (γ ≈ 2-3.6), indicating substantial coupling between the four-layer blocks; whether it stays three-dimensional at low temperature is not tested. The headline sentence as written ("indicating three-dimensional superconductivity with substantial coupling") is about this near-Tc regime and is supported by the small γ.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d; Fig. SM9c,d; Table 1; C-007; C-008

### F-06: Orbital Hc2∥(0) ≈ 63 T above the Pauli limit

**Check.** Recomputed WHH orbital value 61.6-62.5 T from S∥ = 5.3 T/K; GL gives 80.9 T and the 10 % criterion 31.1 T (SM p. 14), so the extrapolated value spans 31-81 T. The paper presents 63 T explicitly as an orbital-limited extrapolation from data below 14 T and concludes only that the material is "a good candidate" for testing Pauli limiting (P-4 is addressed). As written, it holds.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-07: Thin films show (1 − T/Tc)^1/2 and diverging γ

**Check.** Ref. 40 [C-008] (opened, full text) fits Hc2∥ of a La2PrNi2O7 film with the 2D form ∝ (1 − T/Tc)^1/2 and the 2D Tinkham angular model, with γ = 2.48 quoted as a zero-temperature ratio. This supports the statement for nickelate (bilayer RP) films; Refs. 39 and 41 were not opened.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group F summary

- Verdicts: 7 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
