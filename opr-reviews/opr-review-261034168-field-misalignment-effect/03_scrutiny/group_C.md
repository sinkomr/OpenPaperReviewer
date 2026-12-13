# Group C: Geometric model

Passages re-read: pp. 6–7, Eq. (1); SM pp. 16–18 (Eqs. (1)–(7), Fig. S1, page images viewed); Fig. 3.

### C-01: Eq. (1) for θ(φ)

**Claim (verbatim).** "the effective out-of-plane angle θ(φ) can be obtained from the projection of the rotating field vector onto the sample-plane normal (see SM [30] for details):" (p. 7, Eq. (1))

**Internal evidence.** The derivation (SM Eqs. (1)–(7)) was checked step by step. With Ωtotal = Ωz(φ0) Ωx(θsample), the sample normal is the third column, n = (sin θsample sin φ0, −sin θsample cos φ0, cos θsample), as printed in SM Eq. (4). With B = B(cos θfield cos φ, cos θfield sin φ, sin θfield), B·n/B = sin θfield cos θsample + cos θfield sin θsample (cos φ sin φ0 − sin φ cos φ0) = sin θfield cos θsample − cos θfield sin θsample sin(φ − φ0), which is SM Eq. (7) and main-text Eq. (1). A numerical check (θfield = 0.34°, θsample = 0.52°, φ0 = 37°, at φ = 0, 1 and 2 rad) gave the same angle from the explicit vectors as from Eq. (1) to 10^−15. The equation describes a field that keeps a fixed tilt to the rotation plane while rotating about the rotator axis, and a sample plane tilted from the rotation plane; this is the general case of two small tilts.

**Literature.** Reference [14] gives a closely related expression for a canted sample on a rotator, θ(φ, θ0) = arctan[tan γ · cos(φ + Φ2)] − (θ0 + Φ1) [C-002], which corresponds to the sample-tilt part of Eq. (1) with an added polar offset; Eq. (1) adds a field tilt relative to the rotation plane. The two agree where they overlap.

**Alternatives.** Not applicable (a derivation).

**Standard practice.** The derivation is given in full (P-4).

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: SM Eqs. (1)–(7); C-002

### C-02: θsample = 0 gives a constant R(φ)

**Check.** With θsample = 0, Eq. (1) reduces to θ = arcsin|sin θfield| = θfield for all φ, so R(φ) is constant if R depends only on θ. Correct.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-03: θsample < θfield gives a single dip

**Claim (verbatim).** "The magnetic field vector remains on the same side of the sample plane during rotation, giving rise to a cosinusoidal-like dependence in θ(φ) [Fig. 3(e)] and further results in a single-dip feature in the R(φ) curve [Fig. 3(f)]." (p. 7)

**Internal evidence.** The argument of the arcsin, a − b sin(φ − φ0) with a = sin θfield cos θsample and b = cos θfield sin θsample, never reaches zero when a > b, i.e. when tan θfield > tan θsample, so θ(φ) has a single minimum, θfield − θsample, at φ − φ0 = 90°, and a single maximum θfield + θsample at 270°. Computed for θfield = 0.52°, θsample = 0.34°: minimum 0.18° at 90°, maximum 0.86°. For any R increasing with |θ| this is one dip per 360°, as Fig. 3(f) shows.

**Literature.** Reference [15] describes the same geometric expectation for a tilted sample, a |sin|-like form [C-003].

**Alternatives.** Not applicable.

**Standard practice.** Not applicable beyond the derivation.

**Strongest reading.** As written, for any R(θ) increasing monotonically with |θ|.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (1); Fig. 3(d)–(f)

### C-04: θsample > θfield gives a symmetric double dip

**Claim (verbatim).** "For the case θsample > θfield [Fig. 3(g)], the magnetic field vector crosses the sample plane [θ(φ) = 0°] twice when φ rotates from 0° to 360°. Consequently, the θ(φ) curve shows two minima [Fig. 3(h)], leading to a symmetrical double-dip feature in R(φ) [Fig. 3(i)]." (p. 7)

**Internal evidence.** When b > a the argument crosses zero at sin(φ − φ0) = a/b, two solutions symmetric about φ − φ0 = 90°. For θfield = 0.34°, θsample = 0.52° they fall at φ − φ0 ≈ 40.8° and 139.2°, with a local maximum θsample − θfield = 0.18° between them and the global maximum 0.86° at 270°. Because θ = 0 at both crossings, R is the same at both dips if R depends only on |θ|: the dips are symmetric.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** As written, under the stated assumption that R depends only on |θ|.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (1); Fig. 3(g)–(i)

### C-05: Quadratic R(θ) assumed for Fig. 3

**Claim (verbatim).** "To build the connection between the anisotropic in-plane resistance R(φ) and θ(φ), we assume that the magnetoresistance follows a quadratic dependence on θ [the inset of Fig. 3(c)]." (p. 7)

**Internal evidence.** The measured polar dependence for sample 4 (Fig. S4(a)) is not quadratic: it has a sharp cusp at θ = 0 and is close to linear in |θ| over ±2.5° at 10–22 K, rounding only at 25 K. Fig. 3 uses the quadratic form only to illustrate the shapes; Fig. 4 uses the measured R(θ) instead (p. 9). For the number of dips and their symmetry (C-03, C-04), only monotonicity in |θ| matters, so the qualitative conclusions of Fig. 3 survive; the detailed lineshape (flat-bottomed double dip in Fig. 3(i) against the sharper dips in Fig. 2(b) at 24–27 K) depends on the form, and a cusp would give sharper dips, closer to the data.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Stating the assumption is adequate for an illustration (P-16, P-35); using the measured form, as in Fig. 4, is better practice.

**Strongest reading.** The quadratic form is adequate for the qualitative argument of Fig. 3; it is not a description of R(θ) in FeSe/STO, which is cusp-like.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S4(a); Fig. 3 insets
- **Would settle it:** Fig. 3 recomputed with the measured cusp-like R(θ).

### C-06: 90° phase shift attributed to φ0

**Check.** φ0 enters Eq. (1) only through φ − φ0, so a different mounting shifts the whole pattern rigidly; any phase offset between Fig. 3(i) (φ0 = 0 by construction) and Figs. 2(b), 2(e) is absorbed by φ0. The statement is correct but carries no test: any phase would be explained this way.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group C summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-04
- Registry changes made in this phase: none
