# Phase 3: Group E, Interpretation and significance

### E-01: Exponents accounted for by Dirac electrons

**Claim (verbatim).** "Model calculations show that such exponent can be accounted for if the Dirac electrons are responsible for the generation of spin current." (Abstract; Fig. 5; summary)

**Internal evidence.** Table II recomputed (exponents nc, µ, ρ) against measured −1.19 ± 0.12, 2.04 ± 0.20, 1.55 ± 0.51:

| α | β, δ | nc | µ | ρ |
|---|---|---|---|---|
| −0.20 | intrinsic, DP | −0.93 | 1.75 | 2.00 |
| −0.20 | intrinsic EY or skew DP | −1.13 | 2.12 | 2.43 |
| −1/3 | intrinsic, DP | −0.67 | 1.00 | 2.00 |
| −1/3 | intrinsic EY or skew DP | −1.00 | 1.50 | 3.00 |
| −1/3 | skew, EY | −1.33 | 2.00 | 4.00 |

At α = −0.2 all three agree within about 2 standard errors. At −1/3 no row does, and neither does any at −0.32, the other end of the paper's range (nearest: skew EY, −1.33, 2.04, 3.85).

**Literature.** α = −1/3 is conditional (A-07).

**Alternatives.** A parabolic-band version does comparably well (E-02), so this is sufficiency, not identification.

**Standard practice.** α is fitted to the same films.

**Strongest reading.** The exponents are compatible with an empirically parametrised Dirac model.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table II, Fig. 5a,b
- **Would settle it:** Fix α independently (scattering mechanism) and state which β, δ fit all three exponents.
- **Summary:** A Dirac scaling model can reproduce the exponents with α near the fitted −0.2 and chosen β, δ, but not at the Dirac value −1/3.

### E-02: Data contrast Dirac with free electrons

**Claim (verbatim).** "This is in contrast to the ρ2 and µc−2 scaling of the MOKE signal induced by the free electrons in parabolic band." (Abstract; p. 5; Fig. 4d, Fig. 5; summary)

**Internal.** The free row sets α = 0, so τ does not depend on nc and µ = eτ/m implies ρ ∝ 1/µ at fixed density. Measured nc varies about 17-fold and ρ rises with µ (Fig. 2f). The stated 'contrast' in ρ is also not one: Dirac intrinsic DP gives exactly ρ^2 (Fig. 5a), as does free intrinsic DP. The summary's sentence that the ρ exponent differs between transition metals and Dirac semimetals has no measured metal exponent behind it.

**My calculation.** I used the paper's factor signal ∝ σs ls ρxx^2 for each device with parabolic bands and the measured n, µ, ρxx: intrinsic σs constant, skew σs ∝ µ; ls ∝ n^(1/3) (DP) or n^(1/3) µ (EY); optical factor held fixed. Fitted like the data:

| case | nc | µ | ρ |
|---|---|---|---|
| measured | −1.19 ± 0.12 | 2.04 ± 0.20 | 1.55 ± 0.51 |
| intrinsic, ls const | −1.12 | 1.33 | 2.00 |
| intrinsic EY or skew DP | −1.31 | 1.82 | 2.11 |
| skew, ls const | −1.64 | 2.33 | 2.60 |
| intrinsic DP (the paper's µ^-2 case) | −0.78 | 0.82 | 1.51 |
| skew EY | −1.83 | 2.82 | 2.71 |

The second row is within about 1.1 standard errors on all three (1.5 with the Phase 7 re-reading of the figures; 2.2 in µ if ρ̄ replaces ρxx). The paper's own case, intrinsic DP, turns positive in µ (0.82) but stays about 6 standard errors low.

**A check that needs no parabolic assumption.** Give the Dirac model the same per-film inputs. Eq. (3) gives µ ∝ τ n^(-1/3), so τ ∝ µ n^(1/3). For intrinsic EY, ls ∝ τ; for skew DP, σs ∝ τ and ls is constant. Both give signal ∝ µ n^(1/3) ρ^2, exactly the parabolic factor of the second row. For these two cases the Dirac and parabolic models cannot be told apart by this analysis.

**Defence pass (Phase 7).** The authors can say that p. 4 defines the free-electron comparator as α = 0, and that under it (Fig. 5c,d) no variant gives a positive µ exponent. That narrower statement is true, but Table I shows the same model already fails the transport data alone (ρ ∝ µ^-1 against +0.54), and it tests how τ depends on n, not the band dispersion. The claim and the conclusion drawn from it concern parabolic bands, so nothing in the paper answers the objection and Critical stands.

**Literature.** Ref. 35 contrasts Dirac and parabolic density exponents at fixed scattering source [C-003], not along an alloy series.

**Alternatives.** The positive µ exponent follows from signal ∝ ρ^2 and the measured rise of ρ with µ.

**Standard practice.** A discriminating test must give both models the same inputs (P-9). Assumptions of my estimate: effective mass fixed across x, E_F ∝ n^(2/3), fixed optics; changing them moves the exponents by tenths.

**Strongest reading.** A free-electron model with fixed carrier density does not describe this series.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 2b, Fig. 4d, Table II, Fig. 5a
- **Would settle it:** Evaluate both band models on the measured n, µ and optical constants of each film, or vary one transport parameter at fixed composition.
- **Summary:** The µ^-2 prediction comes from holding carrier density fixed; with the measured n and µ, parabolic-band scalings also give positive µ exponents that fit about as well.

### E-03: MOKE characterizes the spin current

**Claim (verbatim).** "These results demonstrate that current induced MOKE serves as an effective means to characterize the nature of spin current in materials with diverse electronic structures." (Abstract; title; summary)

**Internal.** The paper itself says the SHE origin and relaxation mechanism cannot be determined (p. 5; D-08). The remaining claim to characterize 'the nature' of the spin current is the Dirac-versus-free distinction, which fails (E-02). The title's 'probe of Dirac carriers' rests on the same step.

**Literature.** Electro-optic and orbital contributions to current-induced Kerr signals are under active study [C-008].

**Alternatives.** Orbital accumulation, electro-optic response, or ρ^2 scaling with any band structure (B-06, E-02).

**Standard practice.** One technique, one material family, no independent spin-current measurement on these films (P-11).

**Strongest reading.** Current-induced MOKE in Bi-rich Bi1-xSbx is large and varies strongly with composition, which makes it a promising quantity to model; it does not yet identify the carriers or mechanism.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-02
- **Basis:** paper: p. 5, Fig. 5; C-008
- **Would settle it:** A case where two candidate spin-current mechanisms predict different Kerr signals on the same sample set, with the measurement deciding.
- **Summary:** The analysis cannot separate Dirac from parabolic carriers, intrinsic from extrinsic, or DP from EY, and spin accumulation itself is assumed.

## Group E summary

- Verdicts: 0 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
