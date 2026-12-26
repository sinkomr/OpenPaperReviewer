# Scrutiny, group D: Comparison with Boltzmann theory in field

### D-01: Boltzmann cannot capture S(H)

**Claim (verbatim).** "the field-dependent response S(H) cannot." (Abstract)

**Internal evidence.** Fig. 4B: at the top temperature the simulated |S| rises from 5.73 to 5.81 µV/K (1.4 %) by 35 T, the measured from 6.30 to 7.41 µV/K (18 %). Eq. (9) computes S = αxx/σxx from σxx(ε) alone. In a field S_xx = (σ⁻¹α)_xx = ρxx αxx + ρxy αyx, and the second term is of order (ωcτ)², the same order as the change in the first. Eq. (10) gives no σxy.

**Literature.** Treatments of the Seebeck effect in a field keep the Hall-angle terms [C-011, abstract].

**Alternatives.** This review evaluated both terms for generic single-band tight-binding sets at p = 0.26 (05_methods.md, Topic 3). The omitted term ranged from a few per cent to about 1.8 times the retained one, and could reverse the sign of the total field coefficient. For an isotropic band with constant τ the omitted term is minus half of the retained field change. It does not by itself supply a factor near 12, so a discrepancy is likely to survive. The parameters of Ref. [45] were not used.

**Standard practice.** The full tensor inversion is standard (P-13).

**Strongest reading.** A Boltzmann estimate keeping only the σxx, αxx terms falls short of the measured field dependence by about an order of magnitude.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (9), Fig. 4B; C-011
- **Would settle it:** Recompute S(H) as the xx element of σ⁻¹α, with the parameters listed.
- **Summary:** The printed calculation omits the Hall-mixing term, of the same order in H; a large discrepancy probably remains but has not been demonstrated.

### D-02: Order-of-magnitude longer mean free path needed

**Check.** Δ|S|/|S| is 1.4 % simulated and 18 % measured, ratio about 12.6. Orbital corrections go as (ωcτ)², so ℓ must grow by about √12.6 ≈ 3.5. No calculation with longer ℓ is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4B
- **Would settle it:** Show the simulation with increased ℓ.
- **Summary:** At low field the effect scales as ℓ², so the 12-fold shortfall implies about 3.5-fold in ℓ unless a calculation shows otherwise.

### D-03: No T-dependent sign change possible

**Check.** Asserted only. In the review's generic tight-binding check the sign of the B² coefficient depended on band parameters and anisotropy, and the omitted term could reverse it, so it may also vary with T through τ(T).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.4, Eq. (9)
- **Would settle it:** Show the full-tensor simulation across T with enhanced ℓ.
- **Summary:** No calculation is shown, and the omitted Hall-mixing term can change the sign of the field coefficient.

## Group D summary

- Verdicts: 0 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
