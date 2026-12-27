# Group C: transport

### C-01: Tc

**Claim (verbatim).** "A superconducting transition temperature Tc is observed at 2.2 K" (Results, p. 7; Fig. 2a; abstract)

**Internal evidence.** Fig. 2a midpoint about 2.21 K. Criterion not stated. The Fig. 2c line extrapolates to about 2.37 K, a tension between the two setups or criteria worth stating.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** Sharp transition to zero resistance with midpoint 2.21 K.

### C-02: Bloch-Grüneisen

**Claim (verbatim).** "the temperature dependence of Rsq follows Bloch-Grüneisen behaviour" (Results, p. 7; Fig. 2a inset)

**Internal evidence.** The inset shows a good fit over a 3 Ω/sq rise, n = 4.8, θ_D ≈ 470 K, without uncertainties. Gao et al. report θ_D ≈ 455 K with n = 5 [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; C-003
- **Summary:** The inset fit describes the small metallic rise.

### C-03: RRR comparison

**Claim (verbatim).** "a residual resistivity ratio of 1.11, comparable to that of superconducting TiN thin films grown by other methods" (Results, p. 8)

**Internal evidence.** Inset: about 25.5/22.7 ≈ 1.12.

**Literature.** Gao et al. (ref. 40) report RRR ~1.13 and call it small against 2-7 for high-quality crystalline films [C-003]; Takiguchi et al. report 15.8 for MBE films [C-004].

**Strongest reading.** Similar to some sputtered films; low compared with good epitaxial TiN.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a; C-003
- **Would settle it:** State the range of literature values.
- **Summary:** Comparable to one low-RRR sputtered study, which itself calls it small.

### C-04: kinetic inductance value

**Claim (verbatim).** "Our TiN films obtain a LK = 15 pH/sq" (Results, p. 8; abstract)

**Internal evidence.** L_K = ħR/(πΔ0), Δ0 = 1.76 k_B×2.2 K = 5.35e-23 J, R = 22.7 Ω/sq: 1.0546e-34×22.7/(π×5.35e-23) = 1.43e-11 H/sq. Quoted 15 is 5% high (a note). It is an estimate from dc data, valid for T ≪ Tc with BCS gap ratio; no resonator measurement.

**Literature.** Ref. 28 uses the same estimator [C-001].

**Standard practice.** Resonator measurement would be good to have.

**Strongest reading.** As an estimate, about 14-15 pH/sq.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 8; C-001
- **Summary:** Standard Mattis-Bardeen estimate gives 14 pH/sq.

### C-05: L_K against ALD TiN

**Claim (verbatim).** "which is higher than that of standard ALD-grown TiN films of similar film thickness" (Results, p. 8)

**Internal evidence.** Ref. 28 Table I: 49.8 nm, Tc 4.05 K, 103 μΩ·cm, 7.1 pH/sq; 25.7 nm, 28 pH/sq; interpolation near 43 nm stays below 15 pH/sq (about 9-10) [C-001]. The higher value comes mainly from the lower Tc, not higher resistivity. Ref. 41 gives Tc 4.35 K near 40 nm; no L_K was found in it [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001, C-002
- **Summary:** Ref. 28 gives 7.1 pH/sq at 49.8 nm, about half.

### C-06: type II

**Claim (verbatim).** "A transition of superconducting–mixed–normal state is observed, indicating a type Ⅱ superconductor" (Results, p. 8; Fig. 2b)

**Internal evidence.** κ is large for a film with l ≈ 0.5 nm; Zhang et al. find TiN films type II [C-006]. Broadened R(B) alone is weak evidence but the conclusion is established.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; C-006
- **Summary:** Expected for disordered TiN and consistent with the broad field transitions.

### C-07: Hc2 linear near Tc

**Claim (verbatim).** "The temperature dependence of Hc2 is approximately linear (see Figure 2c), particularly close to Tc, consistent with Ginzburg-Landau (GL) theory." (Results, p. 8)

**Internal evidence.** Readings give slope 0.96 ± 0.05 T/K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Summary:** Points from 1.2 to 2.1 K lie on a line.

### C-08: printed GL formula

**Claim (verbatim).** "(𝜉0 )2 = Φ0 ⁄2𝜋𝑇𝑐 𝐻c2 (0)" (Results, p. 8)

**Internal evidence.** Φ0/(2πH) is already a length squared (H in tesla); dividing by Tc gives m²/K. Takiguchi et al. (ref. 42) write ξ = √(Φ0/2πHc2(0)) [C-004]. The quoted 14.6 nm matches the correct form (C-09).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8; C-004
- **Would settle it:** Correct the equation.
- **Summary:** The printed formula has a spurious Tc and wrong dimensions.

### C-09: coherence length value

**Claim (verbatim).** "a superconducting coherence length of 14.6 nm" (Abstract; p. 8)

**Internal evidence.** Hc2(0) = 0.69×2.2 K×0.96 T/K = 1.46 T, ξ = √(2.068e-15/(2π×1.46)) = 15.0 nm. 14.6 nm corresponds to 1.55 T (slope 1.02 T/K). The measured 1.50 T at 0.55 K exceeds 1.46 T, so Hc2(0) is at least 1.5 T and ξ ≤ 14.8 nm. A mid-transition criterion (Fig. 2b) would give a smaller slope (about 0.8 T/K) and ξ ≈ 17 nm.

**Literature.** Method as in ref. 42 [C-004].

**Alternatives.** Choice of R criterion changes ξ by about 15%.

**Standard practice.** State the criterion and uncertainty (P-16).

**Strongest reading.** ξ(0) ≈ 15 nm, criterion-dependent.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 2c; C-004
- **Summary:** Follows from the Hc2 data within about 15%; criterion unstated.

### C-10: diffusion constant

**Claim (verbatim).** "we obtained the electron diffusion constant D = 1.20 cm2s−1" (Results, p. 8)

**Internal evidence.** D = 1/(ρ e² N) with ρ = 9.65e-7 Ω·m, N = 3.37e47 J^-1m^-3: 1.20e-4 m²/s. Independent check 4k_B/(π e |dHc2/dT|) = 1.15 cm²/s. N(E_F) is mislabelled "carrier concentration" and unsourced.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 8, Fig. 2c
- **Summary:** Recomputes, and agrees with the Hc2 slope.

### C-11: dirty-limit self-consistency

**Claim (verbatim).** "which results in ξ = 15.4 nm. This shows a self-consistent result compared with the experimentally determined value." (Results, pp. 8-9)

**Internal evidence.** √(ħD/Δ0) = 15.4 nm reproduces. The GL dirty-limit ξ(0) = √(πħD/8k_BTc) = 12.8 nm, about 12% below 14.6 nm. D also agrees with the Hc2 slope (C-10).

**Strongest reading.** Agreement to within about 15%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8
- **Would settle it:** Use the GL prefactor.
- **Summary:** Agreement is looser with the standard dirty-limit prefactor.

### C-12: mean free path, Ioffe-Regel

**Claim (verbatim).** "we obtained the electron free mean path l = 0.5 nm, close to the size of unit cell (a = 0.4197 nm), suggesting that the film approaches the loffe-Regel limit" (Results, p. 9)

**Internal evidence.** l = 3D/v_F = 0.51 nm; k_F = m_e v_F/ħ = 6.0e9 m^-1, k_F l ≈ 3 (free-electron, v_F assumed without source).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 9
- **Summary:** Recomputes; k_F l is about 3.

### C-13: order and disorder decoupled

**Claim (verbatim).** "This indicates that structural order and electronic disorder are decoupled in our TiN" (Results, p. 9)

**Internal evidence.** The scatterers are not identified: point defects, N vacancies, O (seen after sputtering), C (unmeasured) or twins. One film cannot show independence of two quantities.

**Alternatives.** Point defects preserve diffraction spots while shortening l, so no special decoupling is needed.

**Standard practice.** A series with varying disorder.

**Strongest reading.** An oriented film can have l ≈ 0.5 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9
- **Would settle it:** Composition analysis and a growth series.
- **Summary:** Oriented diffraction coexisting with short l is shown; "decoupled" is not tested.

### C-14: ξ comparable to CCL

**Claim (verbatim).** "a superconducting coherence length of 14.6 nm, comparable to the measured crystal coherence length" (Abstract; p. 9; conclusion)

**Internal evidence.** ξ ≈ 15 nm (C-09) against an apparent CCL of 6-8 nm from Fig. 1a (B-09), which geometric broadening makes a lower bound. The text hedges the link to twin boundaries as possible.

**Alternatives.** ξ in a dirty film is set by √(ħD/Δ0), i.e. by l ≈ 0.5 nm, so a match to a structural length is expected to be coincidental.

**Standard practice.** Resolved widths; samples with varied domain size.

**Strongest reading.** Both lengths are of order 10 nm; no relation between them is shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a; pp. 6, 9
- **Would settle it:** Corrected CCL and a growth series varying domain size.
- **Summary:** Only order-of-magnitude comparability survives; Fig. 1a widths give a CCL less than half of ξ.

## Group C summary

- Verdicts: 9 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
