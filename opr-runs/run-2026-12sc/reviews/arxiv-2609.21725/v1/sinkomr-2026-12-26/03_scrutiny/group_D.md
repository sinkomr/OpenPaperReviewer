# Group D: Replicas and mechanical motion

### D-01: Delamination

**Check.** Fig. S7 shows the island present before and absent after. Transfer to the tip is not shown, but removal is what matters here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** removal shown in Fig. S7

### D-02: Replicas

**Claim (verbatim).** "we observe additional high-energy inelastic excitations. These appear as replicas of the original multi-gap structure separated by an energy Ω (Fig. 3a)" (p. 8)

**Internal evidence.** The repeated structure is plainly observed. Digitised strong peaks of Fig. 3a: −72.5, −45.9, −19.4, 13.6, 39.9, 66.4, 93.4 mV, steps of 26.4–27.0 mV. The inner peaks at −16.0 and 9.9 mV put the elastic gap (the paper's E_C) of this island at about 25.9 mV.

**Literature.** A double junction shows peaks at successive single-electron charging thresholds, spaced by e/C (Coulomb staircase) [C-005, C-001].

**Alternatives.** Coulomb staircase: predicts equal spacing, on both polarities, equal to the gap between like thresholds. The weak inner pair (25.9 mV) meets this; the strong pair across zero (33.0 mV) is about 6.6 mV wider than the step, which needs an added offset on each side (tip and island gaps, a hypothesis, or the paper's 2ε). The same pattern appears in the 10 ML spectrum before contact in Fig. S5a (step ≈ 45.9 mV; central strong pair ≈ 52.8 mV; no inner pair visible), taken with no mechanical driving described.

**Standard practice.** Compare spacing with the island's gap before assigning a boson (P-11).

**Strongest reading.** The spectrum repeats every ~26.5 mV.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3a, S5a; C-005, C-001
- **Would settle it:** Ω against the charging gap island by island
- **Summary:** replicas are what a Coulomb staircase gives; no test separates the two

### D-03: Ω constant

**Check.** Fig. 3b-c shows Ω flat at 26.5–27 meV across steps and heights, within error bars.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** observation as plotted

### D-04: Vibrational origin

**Claim (verbatim).** "A spring-model analysis relating Ω to the island volume yields a strong correlation, with the excitation energy decreasing as the overlayer volume (and hence its mass) increases (Supplementary Note 2), confirming its vibrational origin." (p. 8)

**Internal evidence.** Ω falls with volume (Fig. 3d). That does not single out vibration: a charging step e/C also falls as an island grows. Ω (26.5 mV) equals this island's own charging gap (≈ 25.9 mV; D-02), which a vibration has no reason to do.

**Order of magnitude (reviewer's calculation).** A rigid 17 ML island on a substrate has ω ≈ √(k/(17 m_Pb)), with k the restoring stiffness per interface atom and m_Pb = 3.44×10⁻²⁵ kg. Even a covalent-scale k = 100 N/m gives ħω ≈ 2.7 meV; the NaCl interface is weaker. The island modes cannot reach 27 meV; Pb's own phonon spectrum peaks near 4 and 8 meV [C-007]. In the paper's terms, Ω = 27 meV for m ≈ 6×10⁻²¹ kg needs κ ≈ 10⁷ N/m.

**Alternatives.** Coulomb staircase (C ∝ area) [C-005]; nothing in the paper excludes it.

**Standard practice.** An independent frequency estimate, or a check that replica intensities follow a Franck–Condon pattern (P-4, P-11).

**Strongest reading.** The peak spacing decreases with island size.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: Figs. 3a, 3d, S5a, Supp. Note 2; C-005, C-007
- **Would settle it:** a gate-like change of residual charge (shifts staircase peaks, not Ω of a vibration) and Ω against gap width per island
- **Summary:** spacing equals the charging gap and is far above any rigid-island frequency

### D-05: Not from NaCl

**Check.** A spacing that depends on island size cannot be a local NaCl phonon. This exclusion holds whatever the spacing is.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** size dependence excludes a substrate-local mode

### D-06: ε_i falls with i

**Check.** Fig. 3e falls from 3.15 to 2.07 meV over i = 1–6. How i is numbered over the two polarities (Fig. 3a has three steps on each side) is not stated, and "vibrational harmonic" is an interpretation (D-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the decrease over replica index is as plotted

### D-07: Motion modifies the mode

**Claim (verbatim).** "mechanical motion of the overlayer, the overall voltage difference, and its quasiparticles strongly modify the energy of the collective excitation" (p. 8)

**Internal evidence.** The index i counts successive charge steps (D-02), each at larger bias and current. A dependence on i is a dependence on bias, current and charge state; nothing isolates motion.

**Alternatives.** Heating or quasiparticle injection at higher current reducing a superconducting gap (hypothesis; consistent with the fall with approach in Fig. 1e).

**Strongest reading.** The inner-to-outer splitting shrinks at higher replica index, that is, with bias.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-04
- **Basis:** paper: Figs. 3a, 3e, 1e
- **Would settle it:** ε measured with and without driven motion at equal bias, current and charge state
- **Summary:** bias dependence shown; mechanical motion not

## Group D summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
