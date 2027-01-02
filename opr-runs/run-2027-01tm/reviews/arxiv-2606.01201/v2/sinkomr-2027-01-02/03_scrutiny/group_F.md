# Group F: Spin Hall angle

### F-01: Tabulated spin currents

**Claim (verbatim).** "Values of 4𝜋𝑀𝑠 , JS, VSP and SHA for the samples" (p.11, Table 1 (J_s column: 466288440 and 1848866190 erg/cm2))

**Internal evidence.** J_s = 4.66 × 10⁸ and 1.85 × 10⁹ erg/cm². No uncertainties, formula or h_rf. The claim judged is the J_s column.

**Literature.** Spin pumping (C-006) gives j_s = (ħ/4π) g↑↓ m × dm/dt, at most ħω g↑↓/4π.

**Alternatives.** From Δα: g↑↓ = 4πMs t Δα/(g μB) ≈ 1.9 × 10¹⁸ m⁻² (A12; g = 2.1). At 9 GHz ħω g↑↓/4π ≈ 9 × 10⁻⁷ J/m² = 9 × 10⁻⁴ erg/cm², even at unit precession angle. The table is 5 × 10¹¹ times larger. Read as charge-equivalent A/m², Eqs. 5, 6 give θ_SH ≈ 10⁻³, not 1.36 (assumed ρ_NiFe 30-100, ρ_Ti 100-200 µΩ·cm). Values 1000 times smaller (≈5 × 10⁵ A/m²) would give θ_SH ≈ 1.0-1.5 and 0.14-0.22 and cone angles below 1°.

**Standard practice.** P-19 departs.

**Strongest reading.** The ratio J_s(B)/J_s(A) = 3.97 agrees roughly with a recomputation from Δα, α and Ms (3.4-3.7), so a unit or scale slip is likely and relative values may be usable. The paper does not show which.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1, Fig. 3b; C-006
- **Would settle it:** The J_s formula, h_rf, g↑↓ and corrected values with units.
- **Summary:** As printed, J_s exceeds the spin-pumping maximum by over eleven orders of magnitude; a factor-1000 unit slip is possible but not shown.

### F-02: Spin Hall angles

**Claim (verbatim).** "Nevertheless, the 𝜃𝑆𝐻 of the A12 sample is 1.36  0.03, significantly exceeding that of the B12 sample, which is 0.14  0.06." (p.11-12, Table 1)

**Internal evidence.** θ_SH follows from V_SP, J_s, resistances and λ_sd. ρ(NiFe), ρ(Ti), h_rf and g↑↓ are not given.

**Literature.** Mosendz et al. (C-015) require these inputs. λ_sd = 6.2 nm matches Deorani (C-002), who found θ_SH = 0.0093.

**Alternatives.** For A12, Δα = (7.70 − 7.30) × 10⁻³ = 0.40 ± 0.15 × 10⁻³, so j_s, and hence θ_SH, could carry up to about 35% from this alone (error bars at 0 and 12 nm are hidden inside the markers, ≤0.1 × 10⁻³ each), against the quoted 2%. The J_s magnitude (F-01) and V_SP (E-04) are inconsistent with the figures. Rectification and self-induced voltages (E-02) are not excluded.

**Standard practice.** P-3, P-4, P-19 depart. For a value above 1, independent confirmation (e.g. ST-FMR) would be expected.

**Strongest reading.** If J_s carries a unit slip (F-01), plausible resistivities roughly reproduce both θ_SH through Eqs. 5, 6; that leaves V_SP, Δα and artefacts open, so the values are not established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-04, F-01
- **Basis:** paper: Table 1, Fig. 3b,d, Eq. 5
- **Would settle it:** Release resistivities, h_rf, g↑↓, j_s, V_SP fits and λ_sd, with propagated uncertainties, on replicate A12 and B12.
- **Summary:** Inputs are missing or inconsistent, and no uncertainty budget supports the quoted ±0.03.

### F-03: Tenfold enhancement

**Claim (verbatim).** "The spin Hall angle – a parameter that quantifies the spin-to-charge conversion efficiency – exhibits an approximately one-order-of-magnitude enhancement upon insertion of the Ti spacer" (Abstract; Conclusion)

**Internal evidence.** One pair, 12 nm: 1.36/0.14 = 9.7; with quoted errors 6.7-17.

**Literature.** Interface losses are not quantified; damping in TI/FM bilayers can include non-pumping terms (C-003).

**Alternatives.** With Eqs. 5 and 6, θ_A/θ_B = (V ratio 1.57) × (J_s ratio 3.97) × (G_A/G_B). For shared resistivities (ρ_Ti twice ρ_NiFe) G_A/G_B ≈ 1.1-1.2, giving about 7; 9.7 needs a more resistive NiFe in B12 or a very conductive Ti, neither reported. The large factor comes from J_s, that is from B's large damping. If part of B's damping is intermixing-related loss rather than spin current reaching Bi2Se3, θ_B is underestimated and the ratio overstated; the paper's own account of FeSex and magnetic impurities in B (p.12) makes this a live possibility.

**Standard practice.** P-9 departs: one thickness, one method.

**Strongest reading.** At 12 nm the Ti sample gives a 1.5-fold larger voltage and much smaller damping excess.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** F-02
- **Basis:** paper: Table 1, Fig. 3b,d
- **Would settle it:** θ_SH for both series at several thicknesses with all inputs, plus an independent torque measurement.
- **Summary:** The measured voltage differs by only 1.5; the rest rests on a small, uncertain Δα and unreported inputs.

### F-04: Two-interface loss

**Claim (verbatim).** "The spin pumping generated at the FM layer of the sample A12 must pass through two interfaces: one is NiFe/Ti, and the other is Ti/Bi2Se3, which causes a significant loss in the spin current" (p.11)

**Internal evidence.** Only J_s values.

**Literature.** Manoj et al. (C-011, abstract) report a Ti thickness trade-off in BiSb stacks.

**Alternatives.** The same difference arises if B's damping includes extra intermixing or two-magnon terms, with no loss in A.

**Standard practice.** P-17 departs.

**Strongest reading.** A12 has a smaller damping excess than B12.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.11, Fig. 3b; C-011
- **Would settle it:** Ti-thickness series and NiFe/Ti reference damping.
- **Summary:** The lower J_s with Ti follows from lower damping; loss at interfaces is not measured.

### F-05: Mellnik benchmark

**Claim (verbatim).** "Mellnik et al. reported a SHA of 2.0–3.5 for Bi2Se3 thin films grown by MBE on sapphire substrates" (p.11)

**Internal evidence.** Citation.

**Literature.** Mellnik et al. (C-001): 'a lower bound θ ≥ 3.5' (8 nm Py) and ≥ 2.0 (16 nm Py), on sapphire-grown MBE films, from torque.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Mellnik report spin-torque ratios of order 2 to 3.5 for MBE Bi2Se3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** Name the quantity and method.
- **Summary:** The source values are a lower-bound spin-torque ratio from ST-FMR, not a spin-pumping θ_SH.

### F-06: Sputtered benchmark

**Claim (verbatim).** "our SHA value is significantly higher than that for samples grown by magnetron sputtering on silicon substrates" (p.11)

**Internal evidence.** Citation.

**Literature.** Deorani et al. (C-002): MBE on Al2O3(0001), θ_SH = 0.0093. Jamali et al. (C-003): MBE on InP(111)A, θ_SH 0.009-0.2 at 6 GHz (arXiv versions).

**Alternatives.** A journal version could differ in detail, but not plausibly in growth method and substrate.

**Standard practice.** P-10 departs.

**Strongest reading.** The paper's value is higher than these MBE values. Neither abstract nor conclusion uses the comparison, so correcting it leaves them unchanged.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; C-003
- **Would settle it:** Cite actual sputtered-film values or remove the comparison.
- **Summary:** Both cited works used MBE films, on Al2O3 and InP.

## Group F summary

- Verdicts: 0 Supported, 1 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-03
- Registry changes made in this phase: none
