# Group F: Kinetic inductance and implications

Re-read before writing: Sec. III.F, Eq. (3), Table I, Fig. 1, Sec. IV, Abs-7; deep-dive ref_15.md. Recomputed: Δ = 1.76 kB Tc = 0.955 meV (6.3 K), 0.986 meV (6.5 K). LK = ħR□/(πΔ): 200 Ω/□ with 0.99 meV → 42.3 pH/□; 360 Ω/□ with 0.95 meV → 79.4 pH/□. With Fig. 1's values for x ≈ 0.27–0.32 (≈312–475 Ω/□): ≈66–105 pH/□.

### F-01: LK/□ = ħR□/(πΔ)

**Check.** Annunziata et al. derive LK = (l/w)·Rsq·h/(2π²Δ)·1/tanh(Δ/2kBT), which at T ≪ Tc reduces to ħRsq/(πΔ) per square, with "Rsq the sheet resistance in the non-superconducting state" [C-003]. Eq. (3) is correct in the stated limit. The reference list gives the wrong venue for Ref. 15 (Applied Physics Letters 96, 122501 instead of Nanotechnology 21, 445202): Cosmetic.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-003

### F-02: R□ ≈ 200–360 Ω/□ for x = 0.27–0.32, d ≈ 5–6 nm

**Claim (verbatim).** "For the films with x = 0.27–0.32 and d ≈ 5–6 nm, the measured sheet resistance is approximately 200–360 Ω/□." (Sec. III.F)

**Internal evidence.** Fig. 1, the only figure with R□ vs x at d ≈ 5 nm, has four points in x ≈ 0.27–0.32: ≈312, ≈325, ≈357 and ≈475 Ω/□. The ≈207 Ω/□ point lies at x ≈ 0.23, outside the stated composition range, and the ≈475 Ω/□ point at x ≈ 0.315 is inside it but excluded from the stated range. No other R□ data for these compositions are shown.

**Literature.** Not applicable.

**Alternatives.** The 5–6 nm subset could exclude some Fig. 1 points by thickness, but thicknesses of individual Fig. 1 films are not given.

**Standard practice.** C-CONSISTENCY-1 (P-12).

**Strongest reading.** Fig. 1 gives ≈310–475 Ω/□ for nominal x ≈ 0.27–0.32 at d ≈ 5 nm.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1
- **Would settle it:** The R□, x and d of each film used in the estimate.

### F-03: LK ≈ 42–79 pH/□

**Claim (verbatim).** "Using Tc ≈ 6.3–6.5 K measured for thick films with x ≈ 0.25–0.30 (Table I) and the BCS relation ∆ = 1.76 kB Tc ≈ 0.95– 0.99 meV, Eq. (3) yields LK ≈ 42–79 pH/□." (Sec. III.F)

**Internal evidence.** The arithmetic is correct: the stated inputs reproduce 42–79 pH/□ (recomputed above). The R□ input is not the range Fig. 1 shows (F-02); with Fig. 1's ≈312–475 Ω/□ the same formula gives ≈66–105 pH/□. Room-temperature R□ is used where Eq. (3) calls for the normal-state value just above Tc (P-37); for amorphous MoSi with RRR < 1 [C-001] that raises LK further. The Tc used is that of 42 nm films; the 5–6 nm films' Tc is lower (D-07), raising LK again. No uncertainty is propagated.

**Literature.** C-003 for the formula.

**Alternatives.** Not applicable.

**Standard practice.** Ad hoc items P-37, P-38: use the low-temperature normal-state R□ and the film's own Tc; a measured LK (resonator or pulse-decay) would be direct.

**Strongest reading.** With the paper's inputs LK ≥ ≈42 pH/□; with Fig. 1's R□ values ≈66–105 pH/□ (still lower bounds).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** F-02
- **Basis:** paper: Sec. III.F, Fig. 1, Table I; C-003
- **Would settle it:** LK computed from R□(T just above Tc) and the Tc of the same 5–6 nm films, or measured directly.

### F-04: The estimate is a lower bound

**Check.** Lower Tc in the thin films (D-07, [C-001]) means smaller Δ and larger LK, so the direction is right; two further approximations (room-temperature R□ with RRR < 1, and the 1/tanh factor at finite T [C-003]) push the same way. The bound is correct in direction.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003; C-001

### F-05: LK lies in a range relevant for SNSPDs

**Check.** "Relevant" is not defined: no LK target, reset-time or latching criterion, and no comparison with LK of working MoSi or NbN detectors is given, so the statement cannot be tested as written. It would become testable by stating the LK (or the L/R time for a given wire geometry and load) that a target detector design requires and comparing it with the estimate, or with measured LK of SNSPD films.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, Sec. III.F

### F-06: Results characterise the parameter space and provide a basis for stoichiometry selection

**Claim (verbatim).** "These results characterize the accessible parameter space of our deposition process and provide a basis for the selection of film stoichiometry for detector fabrication." (Abs-7)

**Internal evidence.** The paper does map R□ against nominal x (Fig. 1) and nominal d (Fig. 4, Table II) and gives Tc for four thick films, which is a qualitative map of the process. As a quantitative basis for selection it is weakened by: composition not measured (A-01); thickness not verified for ultrathin films (A-03); the headline R□ and ρ ranges not matching the data (C-01, C-02); one film per condition and no uncertainties; Tc only for 42 nm films, not for the 5–6 nm films that would be used in detectors (D-07); no low-temperature transport (R just above Tc, Tc, δTc) for ultrathin films, which are what stoichiometry selection for SNSPDs normally rests on.

**Literature.** Comparable characterisation studies (Banerjee et al., C-001) report Tc vs thickness at measured composition for detector-thickness films.

**Alternatives.** Not applicable.

**Standard practice.** P-9: conclusions matched to results.

**Strongest reading.** The results give a qualitative map of room-temperature R□ against nominal composition and thickness for this deposition system, plus thick-film Tc at four compositions.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1, 4; Tables I, II; Sec. II.A–II.B
- **Would settle it:** Tc and R□(T) of 4–6 nm films at several measured compositions.

## Group F summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
