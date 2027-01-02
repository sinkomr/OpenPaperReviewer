# Group C: Magnitude and interpretation

### C-01: Value of γ/ρ0

**Check.** γ/ρ0 = 2ρ2ω/(ρ1ω j0) = 2 × 1.90 nΩ cm / (117 µΩ cm × 1.0e7 A/m²) = 3.25e-12 m²/A (10 K, Fig. 3D value); with 2.05 (Fig. 3A) it is 3.5e-12. Agreement with "∼3.1e-12" is within reading and rounding. The temperature, j0, uncertainty and peak-or-RMS convention are not stated (a lock-in reads RMS while Eqs. 2-3 use amplitudes; the ratio of the two harmonics is unaffected, and j0 is said to be the amplitude).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (4), Figs. 2C, 3A, 3D
- **Summary:** Recomputes to 3.25e-12 to 3.5e-12 m²/A from the plotted values.

### C-02: Benchmark values for two chiral magnets

**Claim (verbatim).** "in previously reported chiral-lattice compounds, M -driven non-reciprocity in the saturated ferromagnetic state is γ/ρ0 ∼ 1.5 × 10−15 m2 /A for Co8 Zn9 Mn3 [33] and γ/ρ0 ∼ 1.8 × 10−13 m2 /A for Cr1/3 NbS2 [34]" (Results and discussion, p.9)

**Literature.** Nakamura et al. [C-006] (preprint read) quote a coefficient g per tesla (maximum 1.6e-13 m²/TA at 3 mT near 302 K), not γ/ρ0 = 1.5e-15 m²/A; the value could follow from their Fig. 2 curves, which I did not digitize to the needed accuracy. The same source gives about 1e-12 m²/TA for CrNb3S6 (the compound written here as Cr1/3NbS2) and 3e-12 m²/TA for MnSi (maximum values per tesla, not saturated-state γ/ρ0). Aoki et al. [C-007] could be read only as an abstract, which gives no number; the publisher refused the page and no open copy was found.

**Strongest reading.** The values may be correct estimates; they cannot be checked from the material available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; C-007
- **Would settle it:** State how each value was derived (temperature, field, current, figure read) from [33] and [34].
- **Summary:** Neither number is printed in what could be opened, and the derivation is not given.

### C-03: Larger than typical ferromagnets

**Claim (verbatim).** "It demonstrates that non-coplanar antiferromagnets can host non-reciprocity even larger than typical ferromagnets, despite its vanishingly small net magnetization." (Results and discussion, p.9; also Abstract and Conclusions)

**Internal evidence.** The comparison is 3.1e-12 m²/A against 1.5e-15 and 1.8e-13 (C-02). Two chiral helimagnets in forced-ferromagnetic states are not a sample of "typical ferromagnets".

**Literature.** From the values of the paper's own ref. [25] [C-004]: ΔR/R = 0.41 % at j = 5e3 A/cm² gives, with ΔR = 2R(2)j, γ/ρ0 = ΔR/(2 R j) ≈ 4e-11 m²/A (my conversion, with the 2 nm conducting thickness assumed there; a thicker channel gives a larger value), about 13 times larger, in an engineered topological-insulator heterostructure at 0.7 T and 2 K. Nakamura et al. [C-006] quote 1e-12 to 3e-12 m²/TA for CrNb3S6 and MnSi, which at 1 T (assumption) would be comparable to the present value; these are maxima taken partly near or above the ordering temperature, so this is indicative only. The zero-field antiferromagnet of ref. [37] [C-003] has γ ≈ 3e-19 Ω m³/A at ρ ≈ 7.5 µΩ cm near 1.6 K (read from its Fig. 1), so γ/ρ0 ≈ 4e-12 m²/A (my estimate, ±30 %), also comparable; its σ(2) = γ/ρ³ is far larger than the ≈ 2 Ω⁻² A⁻¹ here.

**Alternatives.** The ranking depends on the normalization chosen: γ/ρ0, γ, or σ(2) = γ/ρ³ order materials differently, as [C-003] stresses.

**Standard practice.** State the basis of comparison and survey the benchmarks (P-4, P-11).

**Strongest reading.** The value here exceeds the two quoted chiral-magnet values, if those are right, and is large for a bulk magnet at zero field.

Heterostructures and one antiferromagnet are not bulk ferromagnets, so this narrows rather than refutes the claim.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.9; C-003; C-004; C-006
- **Would settle it:** A like-for-like table of γ/ρ0 (and σ(2)) for a representative set of ferromagnets and zero-field antiferromagnets, with temperature, field and current.
- **Summary:** Shown only against two chiral magnets; other cited work reaches comparable or larger values.

### C-04: Order parameter, not magnetization

**Claim (verbatim).** "whose amplitude is governed by antiferromagnetic order parameter rather than magnetization" (Abstract; Introduction, p.4)

**Internal evidence.** Between 0 and 7 T at 10 K, M grows from about 0.005 to 0.095 µB/f.u. (Fig. 2B) while |ρ2ω| stays at 2.0 ± 0.1 nΩ cm (Fig. 2D). An M-proportional term would change the signal about twentyfold. Within one domain the field also reverses M without reversing ρ2ω (up to the switching field).

**Literature.** Consistent with the Hall response of the same state [C-001].

**Alternatives.** A term tied to the small spontaneous ΔM alone, independent of induced M, cannot be separated from the order parameter because the two switch together; the paper's wording (order parameter rather than magnetization) is still the natural reading. The 8 K decrease at high field (B-06) is opposite to M-proportionality.

**Strongest reading.** As claimed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2B, 2D, 3B
- **Summary:** The signal stays flat while the magnetization changes by about twentyfold and reverses only with the domain.

### C-05: Symmetry allows σzzz in 32' and forbids it in Phase III

**Check.** My check: σzzz is unchanged by the threefold axis along z; a twofold axis perpendicular to z flips z (odd rank-3 gives -1) and the prime gives another -1 for a time-odd tensor, so it is allowed. With Tt symmetry (collinear phase) the time-odd part vanishes, and the time-even (Berry-dipole) part has no σzzz. The sentence on "selection rules" that follows covers temperature and phase only; no orthogonal current geometry was measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001; C-009
- **Summary:** Checked independently: time-odd σzzz is invariant under the threefold and primed twofold operations.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
