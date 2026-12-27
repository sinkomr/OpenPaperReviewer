# Phase 3: Group A, Model and static polarization

### A-01: Two rotational degrees of freedom

**Check.** Fig. 1B and supplement S1 define one upper and one lower rotor per cell, coupled by two bars; the classical chain has one rotor per cell [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1; supplement S1
- **Summary:** Geometry and unit cell give two coordinates per cell.

### A-02: Hinge springs do not add to the winding

**Check.** Eq. 41 follows from Eq. 40, and Eq. 42 vanishes at qa = 0 with real part never positive for A'+B' of positive sign, so the loop touches the origin without enclosing it. Eq. 9 as printed swaps a phase factor relative to Eq. 7 (see D-06).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eqs. 40-42
- **Summary:** The determinant of the hinge block vanishes at q = 0 and does not encircle the origin.

### A-03: Sign of θ selects n at θ = ±π/3

**Check.** Fig. 1C shows the θ = π/3 loop enclosing the origin, the θ = −π/3 loop not, and θ = 0 passing through it, matching the known rotor-chain/SSH mapping [C-003]. Eq. 39 labels the values 0 and −1 where the main text uses 1 and 0, a sign convention that should be stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1C; C-003
- **Summary:** The loops in Fig. 1C show the stated enclosure.

### A-04: Polarization independent of δθ

**Claim (verbatim).** "𝑛 depends only on the sign of 𝜃 and is completely insensitive to 𝛿𝜃" (§2.2, p. 8)

**Internal evidence.** Fig. 2E,F support the statement at θ = ±π/3. The paper's own Fig. S15A, for θu = (1+δθ)θ, shows |A/B| crossing 1 near θ = ±0.45π as well as at θ = 0. Using the paper's Eqs. 2-6 with r_h/r = 1.75 (methods Topic 1), the determinant terms swap dominance at |θ| = 0.49π, 0.447π, 0.407π and 0.378π for δθ = 0.05, 0.3, 0.6 and 0.9.

**Literature.** The single-rotor chain has one transition at θ = 0 [C-003]; the two-rotor chain need not.

**Alternatives.** A convention that restricts θ to |θ| < 0.37π would make the statement true over the values of δθ the paper shows; no such restriction is stated, and Figs. 3 and S15 plot the whole range to ±π/2.

**Severity.** Minor: the paper's worked cases (Fig. 2E,F at θ = ±π/3; the experiment) and its supplement Fig. S15A, which itself shows the extra crossing, let the statement be repaired by giving its range in θ; no headline conclusion changes.

**Standard practice.** Not marked headline: the abstract states the broader independence claim, judged in F-03. A statement of independence needs the phase diagram over the whole parameter range (P-13); the paper shows it (S15) and does not reconcile it with the text.

**Strongest reading.** For |θ| below about 0.37π, including the experimental θ = π/3, the sign of θ fixes n for δθ up to 0.9.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S15A; Eqs. 37-39
- **Would settle it:** A (θ, δθ) phase diagram of n beside Fig. 3A, with the text restricted to the region where n follows sign θ.
- **Summary:** n changes again near |θ| ≈ 0.45π at δθ = 0.3, and that angle moves with δθ.

### A-05: Supercell model used for finite chains

**Claim (verbatim).** "domain-boundary and zero-frequency states were obtained by diagonalizing the stiffness matrix of a finite supercell" (Materials and Methods, p. 18)

**Internal evidence.** From Eq. 12, K33 = k2b(δ2^(2))^2 + k1r(α^(3))^2 + k2r(α^(3)+α^(4))^2. Eq. 14g prints (k1r + k2r)(α^(2))^2 for the hinge part. Whether the numerical code used the printed expression cannot be told.

**Literature.** Not a literature question.

**Alternatives.** A transcription error in the supplement only; no code is provided to decide.

**Standard practice.** Code or a correct element list (P-2).

**Strongest reading.** Finite chains were diagonalized; with zero hinge stiffness (Figs. 2, 4) the printed error has no effect.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. 7, 12, 14g
- **Would settle it:** Release the supercell code or correct Eq. 14g and confirm Figs. 5, S12 and S13.
- **Summary:** The printed element 14g does not follow from the printed compatibility matrix 12.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-04
- Registry changes made in this phase: none
