# Phase 3: Group C

### C-01: spin-mixing elements

**Check.** From Fig. 3(d): magnitudes 0.27, 0, 0, 9.0, 10.5, 4.9, 1.9 meV; maximum 10.5, rms over the seven bonds 5.6 meV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed from the table.

### C-02: comparable to earlier SOC estimate

**Check.** Winter et al. give |λ| about 5–10 meV for Se-based BETS salts [C-008].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited source gives the same scale.

### C-03: interlayer transfer integral

**Check.** No figure or table lists the interlayer integrals; they are said to be in the repository, which could not be reached. The value is consistent in scale with 4|tc| ≈ 10 meV and with vF,z = 5.4×10³ m/s (bound 2|tc|c/ħ ≈ 1.2×10⁴ m/s).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; Fig. 3(d)
- **Would settle it:** A table of the interlayer integrals, or access to the repository.
- **Summary:** The number is not shown anywhere that could be opened.

### C-04: SOC gap

**Check.** Fig. 4 shows a gap of about 3–5 meV between the two bands at every plotted kc.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Read from Fig. 4.

### C-05: Fermi pockets

**Check.** Fig. 4: the valence maximum reaches about +2.5 meV and the conduction minimum about −2.5 meV at different kc, so pockets exist in this model. The meV overlap is small against the usual uncertainty of a PBE band structure for molecular crystals (a judgement of this review, no source checked), and it uses the 150 K structure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The model as computed has small 3D pockets.

### C-06: calculated massive Dirac semimetal

**Claim (verbatim).** "First-principles calculations including spin-orbit coupling identify the electronic state as a quasi-three-dimensional massive Dirac semimetal with residual Fermi pockets." (abstract)

**Internal evidence.** Linear crossings without SOC (Fig. S1a), gap with SOC and overlap along kc (Fig. 4).

**Literature.** An independent band calculation for the AuCl2 salt finds it close to a zero-gap semiconductor [C-001]. SOC scale agrees with [C-008].

**Alternatives.** Correlation can open a gap or order the state; the paper states on p. 4 that many-body effects are neglected and remain non-negligible.

**Standard practice.** 150 K structure applied to low-temperature transport; no low-temperature structure (P-26). This is a caveat, stated here, that bears on D-02.

**Strongest reading.** The single-particle calculation on the 150 K structure gives a massive Dirac semimetal with pockets.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** As a statement about the calculation, Figs. 3, 4 and S1 support it.

### C-07: crossings without SOC

**Check.** Fig. S1(a) shows bands touching near E_F at each kc.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. S1(a).

### C-08: I3 salt more 2D

**Check.** SM: vF,z = 5.9×10² m/s against 5.4×10³ m/s, and weak kc dependence in Fig. S1(b). The I3 structure is at 30 K, which would if anything raise its interlayer overlap. Earlier work treats the I3 salt as quasi-2D [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Supported by the computed velocities.

### C-09: correlation non-negligible

**Check.** Table S2: U ≈ 1.4 eV and V ≈ 0.54–0.61 eV, close to the I3 values, against a four-band width of order 0.8 eV in Fig. 3(a).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Interaction parameters are as large as in the I3 salt.

## Group C summary

- Verdicts: 8 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-04, C-05, C-06
- Registry changes made in this phase: none
