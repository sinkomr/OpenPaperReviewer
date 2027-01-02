# Group D: Lattice penetration and scattering

### D-01: Penetrate at low f, scatter and slide at high f

**Claim (verbatim).** "At low frequencies, the particle penetrates the lattice, whereas at higher frequencies it is scattered and slides along the lattice edge." (Abstract)

**Internal evidence.** Fig. 4a shows both outcomes at normal incidence; Fig. 4b brackets the transition at four spacings; Figs. 6b–d and SM4, SM5 show sliding at 45°. No 45° state diagram is shown and no trial counts are given.

**Literature.** Frequency-dependent behaviour of rollers in lattices was reported earlier by the group [C-002].

**Alternatives.** Magnetic field strength changes at 20 Hz, but the thresholds lie at or below 20 Hz, where it is constant.

**Standard practice.** Number of trials and fraction penetrating at each (lp, f) (P-14).

**Strongest reading.** The frequency-controlled change from penetration to scattering is shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a,b
- **Summary:** Shown directly by trajectories and the state diagram.

### D-02: Barrier when rsc is large against the spacing

**Claim (verbatim).** "When this distance becomes sufficiently large relative to the spacing between neighboring obstacles, the lattice edge acts as a hydrodynamic barrier that prevents penetration." (Abstract; Sec. III.B)

**Internal evidence.** With rsc from Fig. 2d and the criterion rsc against lp/2: lp 6 (3 µm): 3.8 at 5 Hz, scatters; lp 8 (4): 3.8 at 5 Hz penetrates, 4.2 at 10 scatters; lp 11 (5.5): 4.2 at 10 penetrates, 5.9 at 15 scatters; lp 14 (7): 5.9 at 15 penetrates, 6.6 at 20 scatters (within its ±0.8 of 7). The single-obstacle measurement thus places each observed bracket correctly or within error.

**Literature.** No outside source needed.

**Alternatives.** The overlap picture ignores many-body flow between neighbours; the agreement is an empirical correspondence.

**Standard practice.** Trial statistics near threshold.

**Strongest reading.** rsc relative to lp/2 predicts the observed thresholds to within the frequency steps used.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2d, 4b
- **Summary:** The criterion matches all four brackets within errors.

### D-03: f* ∼ lp²

**Claim (verbatim).** "The transition shifts to higher frequencies as lp increases, in agreement with the predicted scaling f ∗ ∼ lp2 ." (Sec. III.B, p. 5)

**Internal evidence.** Midpoints of the brackets: 3, 7.5, 12.5, 17.5 Hz at lp = 6, 8, 11, 14 µm. A free power law gives 2.0 ± 0.3; f = c lp² leaves residuals summing to 4.4 Hz²; a straight line f = 1.8 lp − 7.3 leaves 0.5 Hz². The green "fit" line in Fig. 4b is straight on linear axes. The brackets are 4–5 Hz wide.

**Literature.** No outside source needed.

**Alternatives.** A linear law, or any law inside the brackets.

**Standard practice.** Finer frequency steps and more spacings (P-4, P-9).

**Strongest reading.** f* rises with lp; a square law is allowed but not distinguished from a linear one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Would settle it:** Thresholds in 1 Hz steps over a wider range of lp.
- **Summary:** Data allow lp² but equally or better a straight line, which is what is drawn.

### D-04: Same f^1/2 for all spacings

**Claim (verbatim).** "The steady-state distance d (Fig. 4c) increases with f for all lattice spacings, following the same scaling d ∼ f 1/2" (Sec. III.B, p. 5)

**Internal evidence.** d rises with f for every spacing. Exponents from the Fig. 4c values: lp 6: 0.46 ± 0.04; lp 8: 0.61 ± 0.03; lp 11: 0.71 ± 0.06; lp 14: 1.3 ± 0.4; wall: 0.52 ± 0.07. lp 11 and 14 have three frequencies each. Fig. S3 draws power-law lines with R² = 0.91 and 0.56 for them; the SI names the 20 Hz point as the cause of the latter.

**Literature.** No outside source needed.

**Alternatives.** Threshold behaviour near f* bends the curve.

**Standard practice.** Fitted exponents with uncertainties (P-4).

**Strongest reading.** d increases with f for all spacings; f^1/2 describes lp = 6 µm and the wall, roughly lp = 8 µm, and is not established for 11 and 14 µm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 4c, S3
- **Would settle it:** More frequencies above f* for lp = 11 and 14 µm.
- **Summary:** Exponent 1/2 is not established for the two widest lattices.

### D-05: Wall gives larger d

**Check.** Fig. 4c: wall 5.0, 6.4, 8.0, 8.8, 13.2 µm lies above the lattice points at the same f, except at 10 Hz where it is within 0.3 µm of lp = 6. The wall's own exponent is 0.52 ± 0.07.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 4c, S3e
- **Summary:** Visible in Fig. 4c.

### D-06: Simulation reproduces the contrast

**Check.** SM3 shows the 1 Hz particle entering the lattice and the 20 Hz particle moving away. It is a qualitative single run, at an unstated spacing and frequencies unlike the experimental ones.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Movie SM3
- **Summary:** Qualitative reproduction is visible in the movie.

### D-07: Separation by density

**Claim (verbatim).** "particles of the same size but different densities can therefore exhibit different values of rsc" (Sec. III.B, p. 6)

**Internal evidence.** Follows from Eq. 5 if it holds; no particles of different density or magnetisation are tried.

**Literature.** Ref. 23 preprint reports that denser particles roll where lighter ones slide in a lattice [C-002], a different regime.

**Alternatives.** Density also changes the substrate gap and free speed, which could offset or reverse the effect.

**Standard practice.** A two-density demonstration.

**Strongest reading.** A proposal that the mechanism would motivate.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.B; C-002
- **Would settle it:** Measure rsc for silica and polystyrene-based magnetic rollers of equal size.
- **Summary:** Untested prediction from an unvalidated scaling.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see registry
- Registry changes made in this phase: none
