# Scrutiny: group C, Hydrodynamic theory

### C-01: All hydrodynamic coefficients determined

**Claim (verbatim).** "Our coarse-graining calculation (Section S3) determines all hydrodynamic coefficients in the equations above in terms of microscopic parameters" (Sec. V, p. 5)

**Internal evidence.** S3 D states that the saturation term −b|p²|p "was phenomenologically introduced" and that "we do not have an expression for the parameter b". b is not in Table I and no value is given anywhere, yet p0² = a/(b + γ²/8Dr) enters Eq. (8).

**Literature.** b corresponds to the Toner–Tu β, a free coefficient [C-003].

**Strongest reading.** Linear-order interaction coefficients come from g(r,φ,θ); b does not. The paper says so openly in S3 D, so the finding against this sentence is a correction of wording; what the missing value does to the results is rated under C-04 and C-07.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (4), S3 D p. 25; C-003
- **Would settle it:** State b and how it was chosen.
- **Summary:** The paper itself says b is not derived, and no value is given.

### C-02: Flocking boundary

**Check.** The magenta line (zero of a) follows the onset of polarity in Fig. 3a to within roughly a grid cell at low density. a uses g measured in the same simulations, so it is a consistency check rather than an independent prediction.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The a = 0 line tracks the simulated onset of polar order.

### C-03: No MIPS in the isotropic state

**Check.** S4 A derives Deff and Fig. S2 (described, map of positive values) reports it positive; with P′ > 0 and viso > 0, Eq. (S.64) gives Deff > 0.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The derivation and reported values give positive effective diffusivity.

### C-04: Saturation term does not affect stability

**Claim (verbatim).** "this non-linear term does not affect the linear stability of the steady states that we are interested in" (S3 D, p. 25)

**Internal evidence.** The statement is wrong for the flocking state. S.67 gives p0² = a/(b + γ²/8Dr). Every condensation term in Eq. (8) is proportional to p0², directly or through a′p0²/(…), so B, its sign and the predicted boundary depend on b. Only the isotropic-state stability (p0 = 0) is independent of b.

**Possible reply.** b appears in the linearised equations only through p0, so if p0 had been measured in the simulations no value of b would be needed. The paper does not say that it did this; it defines p0 by Eq. (6), which contains b, and a measured p0 would still carry the effect of the saturation term.

**Literature.** In Toner–Tu theory the saturation coefficient sets the ordered speed and enters the linearised dynamics [C-003].

**Strongest reading.** b does not matter for the disordered state.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: S.67, S.71c; C-003
- **Would settle it:** State b, and show Fig. 4d,e for a range of b.
- **Summary:** B depends on b through p0, so b does affect the stability of the flock.

### C-05: Effective inverse compressibility, Eq. (8)

**Claim (verbatim).** "B = P′ − γp0^2 (w′ + ν)/8Dr + a′ p0^2 (2λ3 − γw/4Dr) / (2a − γ^2 p0^2 /4Dr)" (Eq. (8), p. 6; Eqs. S.69a, S.71c)

**Internal evidence.** Derivation from the paper's Eqs. (4) and (5). Homogeneous perturbations: ∂t p = (a − b p²)p − γQxx p, ∂t Qxx = −4Dr Qxx + γp²/2. Slaving Q gives Qxx = γp²/8Dr and ∂t p = a p − (b + γ²/8Dr)p³. Linearising about p0² = a/(b + γ²/8Dr) gives ∂t δp = a′p0 δρ − 2a δp, so δpx = a′p0 δρ/(2a) exactly. The paper has a′p0 δρ/(2a − γ²p0²/4Dr) (S.69a). S.68b prints the coefficient 2a − γ²p0²/8Dr where linearisation gives 2a − γ²p0²/4Dr, and even from S.68b and S.69b the printed S.69a does not follow. A numerical check of the steady state (finite difference, arbitrary parameters) agrees with p0/2a.

**Where it comes from.** The paper's denominator is the decay rate of δpx before δQxx is eliminated (2bp0² = 2a − γ²p0²/4Dr). Eliminating δQxx = γp0δpx/4Dr adds γ²p0²/4Dr, which appears to have been left out.

**Could density dependence explain it?** The derivation above, like the paper's S.68b and S.68d, holds γ fixed and differentiates a. By S.55 and S.59b, γ = 2(a + Dr)/ρ, and a in Fig. 4a is not proportional to ρ minus a constant, so γ does depend on ρ through g. Keeping γ′ = dγ/dρ changes the numerator to a′p0 − γγ′p0³/4Dr and, through δQyy in the δpy equation, adds a term −wγ′p0²/8Dr to B; the denominator stays 2a. So density dependence does not produce the printed denominator, and it points to further terms absent from Eq. (8), whose size cannot be evaluated from the paper.

**Literature.** The γ = 0 limit matches the structure of [57] [C-001]; the discrepancy vanishes there.

**Effect.** Both a′ terms are inflated by 2a/(2a − γ²p0²/4Dr) = 1 + γ²/(8Dr b). The factor is unbounded as b → 0 and cannot be evaluated because b is not given.

**Strongest reading.** Eq. (8) with the denominator replaced by 2a.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (4), (5), S.67–S.69
- **Would settle it:** Correct S.68b–S.71c and recompute Fig. 4d,e and the boundary in Fig. 3g.
- **Summary:** Linearising the paper's own equations gives denominator 2a, not 2a − γ²p0²/4Dr.

### C-06: Base inverse compressibility positive

**Check.** P′ (S.65) contains no p0, a′ or b, so it is unaffected by C-04 and C-05; Fig. 4d shows it rising from 0 to about 7 µm/s. It uses g from the simulations.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** P′ is positive in Fig. 4d and does not depend on the disputed quantities.

### C-07: Nematic condensation makes B negative

**Claim (verbatim).** "active nematic condensation is sufficiently strong to overcome pressure and turn B negative, causing the formation of streams" (Sec. VII, p. 7; Fig. 4d,e)

**Internal evidence.** Fig. 4d shows the nematic contribution reaching about −10 µm/s and Fig. 4e extrapolated zeros at v0 ≈ 12 to 16 µm/s. Three problems: the value of b that fixes p0² is not given (C-04); the a′ part of the terms uses a denominator that does not follow from the equations (C-05), which makes them more negative than they should be; and the g(r,φ,θ) entering the coefficients of the homogeneous flock is measured in simulations that, over part of the plotted range (φ0 = 0.12, v0 ≈ 10–12), Fig. 3g already classes as streams. B is also shown as extrapolated to zero rather than computed negative.

**Literature.** Instability of a flock when the effective inverse compressibility turns negative is established [C-001, C-002].

**Possible reply.** The caption of Fig. 4 says the boundary is extrapolated from values of B in the flocking phase, and the nematic term −γ(w′+ν)p0²/8Dr does not depend on the denominator. The first does not say how the flocking phase was delimited, and the plotted points fall steeply where Fig. 3g shows streams setting in; the second is kept in the narrower statement below.

**Alternatives.** The drop in B may reflect the change of g once streams form, so that the input already contains the outcome (P-16).

**Standard practice.** Coefficients from a homogeneous state, all parameters listed, sensitivity shown (P-15).

**Strongest reading.** The term −γ(w′+ν)p0²/8Dr, unaffected by C-05, can lower B and, for small enough b, can make it negative; that it does so at the plotted values is not verifiable.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d,e; S.67–S.71; C-001
- **Would settle it:** Recompute with the corrected linearisation, stated b, and g from constrained homogeneous flocks.
- **Summary:** A nematic route to negative B exists in form; its plotted size rests on unstated b and a faulty denominator.

### C-08: Polar condensation too weak alone

**Claim (verbatim).** "Active polar condensation occurs too, but it is too weak to lead to streams on its own (Fig. 4d)." (Sec. VII, p. 7)

**Internal evidence.** Fig. 4d: polar term at most about −1.6 µm/s against P′ of 4 to 7. The polar term is purely an a′ term, so correcting C-05 at fixed b only makes it smaller; its size still scales with p0² and hence with the unstated b.

**Strongest reading.** For the b used, the polar term alone does not overcome P′.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d; S.71c
- **Would settle it:** Show the polar term against b.
- **Summary:** Holds for the undisclosed b; correcting the denominator does not reverse it.

### C-09: Streaming boundary from theory

**Claim (verbatim).** "this yields the green phase boundary in Fig. 3g, which captures the behavior seen in simulations" (Sec. VII, p. 7)

**Internal evidence.** The green line has the right region and order of speed, but sits above the simulated onset: at φ0 = 0.12 about 12.5 µm/s against visible streams from about 9; at φ0 = 0.10 at or above 18 against about 10. It ends at φ0 ≈ 0.175 while streams extend to about 0.2. It is obtained by extrapolation with an unstated fit, from coefficients affected by C-04, C-05 and state-dependent g.

**Strongest reading.** A qualitative overlap with part of the simulated stream region.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3g, 4e
- **Would settle it:** A directly computed B = 0 line with stated b and fit.
- **Summary:** Agreement is qualitative and rests on an unstated extrapolation and parameter.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-07
- Registry changes made in this phase: none
