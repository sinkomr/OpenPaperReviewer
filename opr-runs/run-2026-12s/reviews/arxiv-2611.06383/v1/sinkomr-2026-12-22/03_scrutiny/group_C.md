# Group C scrutiny

### C-01: twelve rank-one connections

**Check.** Eqs. 5 to 10 give two solutions per well, and the 12 matrices were rebuilt numerically with singular values α, 1, β. This is standard crystallographic theory.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard result, reproduced.

### C-02: mutual incompatibility

**Check.** Proposition 3.1 was checked: p ≠ q and r ≠ s under condition (14), and every pair has non-zero cofactor of the difference.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Proof holds and numbers agree.

### C-03: sum of the rank-one matrices

**Check.** Numerically the sum equals 4(αβ − 1) times the identity; the symmetry proof is sound.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced.

### C-04: four-dimensional nullspace

**Check.** With αβ = 1 the 9 × 12 matrix has rank 8, and the four listed vectors satisfy it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced by singular value decomposition.

### C-05: near-compatibility angles

**Check.** Minimum angles recomputed: 0.55° (k = 5, 9), 0.47° (k = 7, 11), 2.88° (k = 3, 4), 3.22° (k = 6, 8, 10, 12), 3.35° (k = 2); δ values agree. The ordering survives shifts of ±0.003 in α and β, with small angles of 0.3° to 0.7° against 2.6° to 3.7°.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Table 2 reproduces and the ordering is robust.

### C-06: origin of near compatibility

**Claim (verbatim).** "That variants 5,7,9,11 are very nearly compatible with variant 1 ... is a consequence of ... being nearly parallel ... for k = 5, 9 and n1 being nearly parallel to nk for k = 7, 11." (p. 26)

**Internal evidence.** Recomputed: the angle between a1 and a5 (or a9) lines is 18°, against 59° for a3; between n1 and n7 (or n11) it is 15°, against 61° for n3.

**Literature.** No outside source needed.

**Alternatives.** Not applicable.

**Standard practice.** P-11.

**Strongest reading.** The relevant vectors are much closer to parallel than for other pairs, not nearly parallel; the smaller sine lowers δ by a factor of about 3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 26; paper: eqs. 6-10
- **Would settle it:** Quote the angles.
- **Summary:** The mechanism is right; "nearly parallel" overstates 15° to 18°.

## Group C summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03, C-04, C-05
- Registry changes made in this phase: none
