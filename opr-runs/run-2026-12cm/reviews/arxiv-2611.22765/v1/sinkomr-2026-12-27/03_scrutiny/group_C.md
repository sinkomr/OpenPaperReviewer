# Scrutiny, group C: Model and mechanism

### C-01: Thermal to solute diffusivity ratio

**Claim (verbatim).** "First, thermal diffusivity of liquid water DT is much larger than the diffusion coefficient D of NaCl, DT /D ∼ 104 [17, 18]." (p. 2)

**Internal evidence.** D_T = 0.6/(1000 × 4200) = 1.4e-7 m²/s (λl from the paper; ρ and c textbook values). With D = 1.5e-9 m²/s the ratio is 95; with the paper's 2.41e-10 it is 590.

**Literature.** Refs [17], [18] were not opened.

**Alternatives.** None.

**Standard practice.** Recompute (P-15).

**Strongest reading.** D_T ≫ D. Thermal relaxation across 70 µm takes about (7e-5)²/1.4e-7 = 0.035 s, far below migration times of seconds.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods 2.1 (λl); Table I
- **Would settle it:** The values used for D_T and D.
- **Summary:** D_T of water is λ/(ρc) ≈ 1.4e-7 m²/s, so D_T/D is about 100–600, not 1e4; the fast-temperature assumption still holds.

### C-02: Local equilibrium at the interface

**Check.** With the quoted kinetic coefficient range the relaxation time is 1e-5 to 1e-2 s against migration times of at least about 1 s.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Methods 4, Eqs. (5)–(7)
- **Summary:** With the quoted kinetic coefficient range the relaxation time is 1e-5 to 1e-2 s against migration times of at least about 1 s.

### C-03: Transverse diffusion

**Claim (verbatim).** "Third, the diffusion time across the inclusion cross section is small compared to the migration time scale (Methods 5)." (p. 2; Methods 5)

**Internal evidence.** v L/D = 7.4e-6 × 7e-5 / 2.41e-10 = 2.1 at the extreme. Pe⊥ ≪ 1 then needs (ℓ/L)² ≪ 1, which holds for elongated inclusions but not for round ones, including the spherical geometry assumed for MgSO4.

**Literature.** Not needed.

**Alternatives.** Far from the front, v and L are small and Pe⊥ is well below 1.

**Standard practice.** Report inclusion aspect ratios (P-15).

**Strongest reading.** Transverse diffusion is fast for most of the data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods 5, Eq. (8)
- **Would settle it:** Inclusion size and aspect-ratio distributions against temperature.
- **Summary:** Pe is v_b L_b/D times (ℓ/L)²; the first factor reaches about 2 and ℓ/L < 1 does not make the product much smaller than 1.

### C-04: Eq. (1) prefactor

**Claim (verbatim).** "a balance between the concentration flux … inside the inclusion and the flux of salt due to the migration leads to" (pp. 2–3, Eq. (1); Methods 6)

**Internal evidence.** Methods 6 obtains v_b = (G_b²/Gi) D/(T0−T) by setting the liquid velocity to v_x = v_b(G_b−Gi)/G_b, which it derives by requiring the exactly linear profile c*(T) to satisfy the bulk transport equation. For the cylinder that is a flow of 0.36 v_b inside a closed inclusion. Liquid motion there is set by the ice–water density difference: about +0.08 v_b (towards the warm side) for dilute brine.

**Derivation** (reviewer). No salt enters ice, so at a boundary moving at v_b the flux relative to it vanishes: c (u − v_b) − D ∂x c = 0. With u ≈ 0 and ∂x c = (dc*/dT) G_b = −α G_b, c = α(T0−T): v_b = D G_b/(T0−T) = A_λ Gi D/(T0−T). Units: µm²/s × K/µm / K = µm/s. With the density difference v_b = (ρ_l/ρ_i) D G_b/(T0−T), so an inferred D would be about 8% (dilute) to 20% (concentrated brine) lower. A likely reply is that the thermal field moves with the inclusion, so c changes in time at a fixed point; a uniform liquid velocity cannot supply that change. It is taken up by a slight curvature of c (order v_b L_b/D) and slow adjustment of the inclusion, which leave the leading-order interface balance unchanged while G_b L_b is small against T0−T.

**Literature.** The double-emulsion analysis writes the same balance, c v = −D dc/dx [C-008]. Tiller's abstract ranks slab, cylinder and sphere rates in the order of their single conductivity factors [C-005]; its full text was not read.

**Alternatives.** None restores A_λ².

**Standard practice.** Check against the standard zone-melting law (P-23).

**Strongest reading.** v_b ∝ Gi D/(T0−T) holds as a scaling; the prefactor is A_λ, so D inferred from it is 1.57× (cylinder) or 1.32× (sphere) higher than tabulated, at the paper's own Gi and before the density correction.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Methods 6 and Eq. (3); C-008; C-005
- **Would settle it:** A corrected derivation with the interface salt and volume balances.
- **Summary:** Salt exclusion at the moving boundary gives v_b = D G_b/(T0−T), so v_b/Gi carries A_λ once; the extra factor comes from an unphysical internal flow.

### C-05: Diffusion-limited migration

**Claim (verbatim).** "We find that, except close to the ice front, inclusion migration is consistent with a regime limited by solute diffusion." (Abstract)

**Internal evidence.** Extracted Fig. 6 points above 1.5 K give exponents KCl −0.87, NaCl −0.95, CaCl2 −0.92, MgSO4 −1.43. MgSO4 runs from −0.7 to −2 and Fig. 3 shows values near zero. For chlorides the local exponent is near −0.5 at 1.5–3 K and −1.0 to −1.2 above 6 K; raising the lower cut to 3 K gives chloride exponents of −0.96 to −1.02. v_b rising with Gi and only weakly with c0 fits diffusion control.

**Literature.** Hoekstra et al. found relative KCl and NaCl rates consistent with diffusion theory, with observed velocities always below calculation (abstract) [C-006].

**Alternatives.** Interface attachment kinetics would depend on undercooling and size differently; no size-resolved velocity tests this. KCl points (72 of 251) lie beyond the 10.7 K eutectic depression [C-001], where equilibrium brine does not exist unless supercooled.

**Standard practice.** Velocity against size, and free-exponent fits (P-7, P-9).

**Strongest reading.** For NaCl, KCl and CaCl2 the velocities are consistent with solute-diffusion control to within about 20% above a few kelvin.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6a–d
- **Would settle it:** Velocities resolved by inclusion size and fits with a free exponent for each salt.
- **Summary:** Chloride data follow 1/(T0−T) approximately above about 3 K; MgSO4 does not (overall exponent −1.4, drifting from −0.7 to −2), and the abstract does not restrict the salts.

### C-06: Cause of the near-front deviation

**Claim (verbatim).** "Although we anticipate the origin of this deviation to emanate from a salt accumulation at the rear of the inclusion when diffusive transport cannot keep up with the migration speed" (p. 4)

**Internal evidence.** None; the paper says precise understanding is left for future work.

**Literature.** None cited.

**Alternatives.** An offset δ ≈ 1.2 K in T0−T (B-05) reproduces the flattening. A concentrated boundary layer left by freezing at 30–50 µm/s, a front temperature below T0 or a front-position error would each produce it.

**Standard practice.** Test one alternative (P-7).

**Strongest reading.** A possible explanation, stated tentatively.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Would settle it:** Waiting longer after pulling and measuring front temperature; see whether the plateau moves.
- **Summary:** Offered as an expectation left for later work; no estimate or measurement is given, and a temperature offset at the front is not considered.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-03, C-04, C-05, C-06
- Registry changes made in this phase: none
