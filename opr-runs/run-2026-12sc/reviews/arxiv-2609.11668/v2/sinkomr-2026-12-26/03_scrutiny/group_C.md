# Phase 3: Group C, Mechanism

### C-01: Parametric threshold, Eq. (3)

**Check.** Re-derived: 4|µ+µ−| > Γ+Γ− with µ = −ε cosθ sinθ and tan 2θ = 4gω0/(ωx²−ωy²) gives Eq. (3). No measured threshold is compared with it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (3), (S.49)
- **Summary:** Eq. (3) follows from the envelope equations.

### C-02: Comb from parametric excitation of two translational modes

**Claim (verbatim).** "Parametric excitation of the two hybridized in-plane translational modes generates a primary frequency comb with tunable spacing through cascaded nonlinear mixing" (p. 5, conclusion; abstract)

**Internal evidence.** Sum lock (B-02), sidebands spaced by |Ω+−Ω−| and drive-tunable spacing are what parametric down-conversion plus mixing predicts. The parametric depth ε and the threshold are not measured, and tooth amplitudes are not predicted.

**Literature.** Intrinsic three-wave combs are known [C-002].

**Alternatives.** Parametric pumping by field modulation ε or by intrinsic three-wave coupling to the driven response: both are parametric excitation of the pair. Photodetector nonlinearity can add teeth.

**Standard practice.** P-3, P-5: a power-threshold measurement would sharpen it.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,b; paper: SI 4a-c
- **Summary:** Sum locking and sidebands at jΩ+ + kΩ− support the mechanism.

### C-03: Sidebands merge at odd integer ratios

**Check.** Ω− + nωc = ωd − mωc with Ω− = (ωd − ωc)/2 gives [2(n+m) − 1]ωc = ωd; 15 corresponds to n+m = 8.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (S.53), (S.54)
- **Summary:** Algebra is correct.

### C-04: γ libration is parametrically excited and phase locked

**Claim (verbatim).** "At large amplitudes, nonlinear coupling to a low-frequency librational mode of the magnet leads to parametric excitation and phase locking of that mode" (Abstract; p. 4–5)

**Internal evidence.** The evidence is (1) 5ωcomb ≈ 2ωγ near 30.09 kHz (5 × 2.006 = 10.03 kHz against 2 × 5.16 = 10.32 kHz, needing a 145 Hz downward shift that is not measured) and (2) a simulation with phenomenological parameters. It uses ωγ = 4.86 kHz, hardening λγ > 0, Q = 10⁴ (measured 3×10⁵), ω± ≈ 14.09/16.03 kHz (measured 14.53/16.44) and g ≈ 255 Hz (measured 511 Hz). Fig. 3a marks an Ωγ position near 5 kHz with a dashed arrow, but no extracted Ωγ(ωd), amplitude, linewidth or phase is given. Fig. 2b's low-frequency lines are clipped and its axis is unreliable (B-08), so it does not show a separate γ carrier. The body says 'plausible'; the abstract and conclusion state it as fact.

**Literature.** Combs from coupled modes are documented [C-002]; single-mode combs also exist [C-001].

**Alternatives.** Period doubling within the translational pair; coupling to z, α or β modes (not discussed); readout intermodulation. None is excluded.

**Standard practice.** P-10, P-3, P-5.

**Strongest reading.** A γ-coupled model with chosen parameters can reproduce the 1 kHz fine structure and plateau; it is a plausible explanation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5, "plausible common mechanism"; paper: SI 4e, Table I; paper: Fig. 2b
- **Would settle it:** Resolve Ωγ(ωd) and its amplitude through onset, or move ωγ with Bext and show the onset follows 2ωγ = 5ωcomb.
- **Summary:** Shown only as a plausible mechanism by a phenomenological simulation; γ excitation is not measured.

### C-05: Simulation reproduces the progression

**Claim (verbatim).** "Numerical simulations of the extended version of Eqs. (1) and (4) during a downward sweep qualitatively reproduce the progression from the primary comb and sideband merging to γ-mode excitation and the fine structure of the full comb" (p. 5; Fig. 3a; Fig. S7)

**Internal evidence.** Fig. S7 shows onset of extra lines and a plateau near 15. Parameters differ from measured values (see C-04), which the SI states as phenomenological; the simulated drive range is 30.13–30.27 kHz.

**Literature.** —

**Alternatives.** Other models could give the same spectra.

**Standard practice.** P-5.

**Strongest reading.** Qualitative only, as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; paper: Fig. S7; paper: Table I
- **Summary:** A qualitative reproduction is shown, with parameters stated to be phenomenological.

### C-06: 0.5 kHz structure from thermal sidebands

**Claim (verbatim).** "We attribute the weaker substructure near ωd /2π ≈ 30.06 kHz to thermal-noise-induced sidebands of the predominantly x-like mode" (p. 5; SI 3c; Fig. S6)

**Internal evidence.** Fig. S6a sidebands, for a directly driven mode, lie within about ±150 Hz up to 2 dBm; scaling as P^(1/3) to 8 dBm gives of order 200–250 Hz (an extrapolation, assuming the same response), not 500 Hz. The comb regime drives the mode parametrically, not at resonance.

**Literature.** Ref. [76] identifies thermal satellite peaks of a resonantly driven mode [C-003]; it does not show secondary comb families.

**Alternatives.** Further period doubling.

**Standard practice.** P-11.

**Strongest reading.** The origin of the weak substructure is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S6a; C-003
- **Would settle it:** Show sideband offsets in the comb state against power or temperature, or inject noise.
- **Summary:** No calculation or test links 0.5 kHz features to thermal sidebands measured at tens to hundreds of Hz.

### C-07: Comb end from loss of the Adler fixed point

**Check.** Eq. (S.47) gives a locking range and Fig. 3b shows the exit; the range is not predicted numerically.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; paper: Eq. (S.47)
- **Summary:** Consistent with the jump to unlocked frequencies.

## Group C summary

- Verdicts: 5 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
