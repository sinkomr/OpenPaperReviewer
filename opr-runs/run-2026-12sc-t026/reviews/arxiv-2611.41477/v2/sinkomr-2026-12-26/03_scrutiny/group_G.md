# Group G

### G-01: coupling and imprecision

**Check.** Calculation: µ = 7.6e-8 J/T gives µ0 µ/(2 r_s) = 1.6e-10 Wb/rad; L = µ0 r_s (ln 2400 - 1.75) = 2.3e-9 H; ħL/Φθ^2 = 9.4e-24 rad^2/Hz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed.

### G-02: back-action torque noise

**Claim (verbatim).** "a quantum backaction spectral density SτBA = 7 × 10−47 N2 m2 /Hz." (Sec. VI B)

**Internal evidence.** Calculation: at the quantum limit of Eq. (26), S_τ^BA ≥ ħ^2/(4 S_θ^imp) = (1.055e-34 J s)^2/(4 × 9.4e-24 rad^2/Hz) = 3.0e-46 N^2 m^2/Hz. The printed 7e-47 is 4.2 times smaller, so S_θ^imp S_τ^BA would violate the paper's own bound.

**Literature.** None needed beyond Eq. (26).

**Alternatives.** A different one-/two-sided convention would give a factor 2 or 4 but Eq. (26) is declared two-sided and S_θ^imp is used with it.

**Standard practice.** Check the product against the bound (P-7).

**Strongest reading.** S_τ^BA ≈ 3e-46. Then the thermal torque noise (3.5e-47 for Γ0 = 1e-6 s^-1) is about 12% of it (about 73% if Γ0/2π = 1e-6 Hz), so the outlook's qualitative conclusion holds.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (26), Sec. VI B
- **Would settle it:** recompute and carry the value into T_min and the vibration requirement.
- **Summary:** 7e-47 is about 4 times below the Heisenberg minimum for the stated imprecision.

### G-03: ground state possible in principle from 4.2 K

**Check.** The condition is S_th below the back-action. With the corrected 3e-46 it still holds (G-02), for the stated idealisations (quantum-limited SQUID, coupling 1.6e-10 Wb/rad, no vibration), which the paper names as challenges.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Conditional statement survives the back-action correction.

### G-04: T_min = 2 nK

**Claim (verbatim).** "the standard cold-damping model predicts a minimum achievable temperature of Tmin = 2 nK when the backaction noise is included as a constant contribution. This value corresponds to reaching the ground state of the system." (Sec. VI B)

**Internal evidence.** Calculation: with T_eff defined as total energy over k_B (Eq. 24), the ground state has k_B T = ħω0/2; at f0 = 130 Hz this is 3.1 nK (at 100 Hz, 2.4 nK). 2 nK is below the zero-point energy. The cold-damping minimum ω0 [(S_th + S_BA) S_imp]^(1/2)/k_B gives 1.8 nK with the printed S_BA and 3.3 nK with S_BA = 3.0e-46 (G-02).

**Literature.** Zero-point energy of a harmonic oscillator.

**Alternatives.** A much lower f0 than in this experiment would allow 2 nK; none is stated.

**Standard practice.** Compare with ħω0/2 and quote an occupation number (P-7).

**Strongest reading.** About 3 nK, an occupation of a few times 0.01 (or somewhat higher with Γ0/2π = 1e-6 Hz).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** G-02
- **Basis:** paper: Eqs. (24), (26), Sec. VI B
- **Would settle it:** corrected S_τ^BA and a stated f0.
- **Summary:** 2 nK lies below the zero-point value of about 3 nK at 130 Hz.

### G-05: achieved damping values

**Check.** Ref. 27 reports decay rates near 1e-4 to 1e-5 s^-1 including a librational mode [C-004]; ref. 68 reports γ = 4.75e-7 s^-1 for a spinning magnet [C-006]. The sources give s^-1; this paper otherwise writes Γ/2π in Hz. Ref. 28 was not read for this claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Sources give these rates, as inverse seconds.

## Group G summary

- Verdicts: 3 Supported, 0 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: G-02
- Registry changes made in this phase: none
