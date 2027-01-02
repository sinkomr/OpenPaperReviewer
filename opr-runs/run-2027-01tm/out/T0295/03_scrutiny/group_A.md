# Group A: Resistivity and superconductivity

### A-01: Resistivity peak against pressure

**Claim (verbatim).** "With increasing pressure, the characteristic peak (Tp ) in its electrical resistivity ρ(T ) first shifts to higher temperature and then moves quickly towards the lower temperature before disappearing eventually at 6 GPa." (Abstract)

**Internal evidence.** Fig. 2 shows peaks at about 127 K (0 GPa), 155, 134, 99, 64 and 38 K (1–5 GPa) and none at 6 GPa.

**Literature.** Zhou et al. report the same sequence for CVT ZrTe5 (128 K, up to 150 K, then down, gone near 6 GPa) [C-001].

**Alternatives.** None needed: the feature is read directly from the curves.

**Standard practice.** One set of runs; the pressure uncertainty is not given (P-15).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2; C-001
- **Summary:** Read directly from Fig. 2 and matches an independent study.

### A-02: Size of ρ(Tp) changes

**Claim (verbatim).** "Along with the downward shift of Tp , ρ(Tp ) changes moderately up to 4 GPa and then decreases by about an order of magnitude at 5 GPa." (§III.A, p.3)

**Internal evidence.** Read from Fig. 2: ρ(Tp) is 4.3, 7.2, 7.8, 7.2 (1–4 GPa) and 1.08 (5 GPa) in units of 10^-3 of the plotted unit. The 4 to 5 GPa ratio is 7.2/1.08 = 6.7.

**Strongest reading.** ρ(Tp) falls by a factor of about 7 from 4 to 5 GPa.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Would settle it:** State the factor with its uncertainty.
- **Summary:** The fall is a factor of about 7, not an order of magnitude.

### A-03: ρ(Tp) attributed to gap opening and closure

**Claim (verbatim).** "The initial increase in ρ(Tp ) with pressure can be attributed to the enlarged band gap, while its subsequent decrease beyond 4 GPa signals band gap closure" (§III.A, p.3)

**Internal evidence.** The paper's DFT shows a gap at 1 GPa and bands crossing EF already at 4 GPa, where ρ(Tp) is still near its maximum. No gap is measured.

**Alternatives.** Changes in carrier density and mobility with pressure, which the paper's own fits show (Figs. 5, 6), would also change ρ(Tp); nothing separates them from a gap effect.

**Strongest reading.** The trend is compatible with a gap that first widens and later closes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 8
- **Would settle it:** An activation-gap or optical measurement against pressure.
- **Summary:** A gap interpretation is compatible with the data but not isolated from carrier-density and mobility changes.

### A-04: Residual resistivity at 6 GPa

**Claim (verbatim).** "resulting in a residual resistivity ρ(1.5 K) approximately 10 times lower than that at ambient pressure." (§III.A, p.3)

**Check.** Fig. 2 gives ρ(1.5 K) of about 2.1×10^-4 at ambient pressure and 2.3×10^-5 at 6 GPa, a ratio of about 9. The ratio does not depend on the axis unit.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** Ratio of about 9 read from Fig. 2.

### A-05: Metallic above 6 GPa

**Claim (verbatim).** "Beyond 6 GPa, the system exhibits metallic behavior across the entire temperature range" (Abstract)

**Check.** The 7 and 8 GPa curves rise with temperature up to 300 K. The 7 GPa curve has a very small upturn below about 5 K, which does not change the description.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** Both curves above 6 GPa have positive dρ/dT over essentially the whole range.

### A-06: 7 GPa against 6 GPa

**Claim (verbatim).** "At 7 GPa, the resistivity behavior is similar to that at 6 GPa, with only a slight reduction in overall magnitude." (§III.A, p.3)

**Check.** At 1.5 K, ρ falls from about 2.3×10^-5 (6 GPa) to 9×10^-6 (7 GPa), a factor of 2.5; near 300 K the reduction is about 20%. The shapes are similar, but the reduction is slight only at high temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Would settle it:** Quote the ratio at a stated temperature.
- **Summary:** Reduction is slight at 300 K but a factor of 2.5 at 1.5 K.

### A-07: Superconductivity at 8 GPa

**Claim (verbatim).** "superconductivity emerges below Tc = 1.8 K at 8 GPa." (Abstract; also title, §III.A, §V)

**Internal evidence.** The inset of Fig. 2 shows ρ falling from 8.7×10^-8 Ω m, starting near 1.95 K, to below 0.5×10^-8 Ω m near 1.5 K; the lowest point in the main panel is about 3% of the normal value. Zero resistance is not reached, no field or current dependence of the transition is shown, and there is no magnetic measurement. Fig. 3h is a problem: at 8 GPa the MR at 1.5 K is zero within about ±1% up to 8 T, the same as at 5 K. If R(1.5 K, 0 T) were a few percent of the normal resistance because of superconductivity, fields of several tesla would restore the normal resistance and give an MR of order +1000% or more, since the upper critical field of superconducting ZrTe5 is reported as about 1.5 T at 14.6 GPa [C-001]. Either the 1.5 K field sweep was not in the state seen in Fig. 2 (another temperature, current, loading or contact pair), or the drop in Fig. 2 is not a field-suppressible superconducting transition. The paper does not say which. It uses the similarity of the 1.5 K and 5 K data to discuss signal quality and does not address this.

**Literature.** Pressure-induced superconductivity in ZrTe5 is established: Zhou et al. see zero resistance at 1.8 K at 6.7 GPa and diamagnetism at 7.6 and 9.0 GPa [C-001]. This makes superconductivity in the present crystals plausible.

**Alternatives.** Filamentary or minority-phase superconductivity (for example Te or a Zr–Te phase), or a contact artefact in a very small signal. None is tested.

**Standard practice.** Zero resistance or a stated criterion, suppression of Tc with field, and ideally diamagnetism (P-16).

**Strongest reading.** A sharp resistance drop beginning just below 2 K at 8 GPa, consistent with the onset of the superconductivity others report in this compound.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 inset, Fig. 3h; C-001
- **Would settle it:** R(T) at 8 GPa in several fields, with the same contacts and current as the MR runs, down to zero resistance.
- **Summary:** A drop is shown; superconductivity is not demonstrated here, and the 8 GPa field data show no trace of it.

### A-08: Transition in flux-grown crystals

**Claim (verbatim).** "These measurements reveal a superconducting transition near 7 GPa with a critical temperature Tc ≈ 3.4 K (Appendix A)" (§IV, p.9)

**Internal evidence.** Fig. 10 shows a sharp step at 7 GPa from about 0.020 to 0.0042 mΩ cm, so about 20% of the normal resistance remains. The figure labels Tc as 3.6 K, the text says 3.4 K. No field or magnetic data.

**Literature.** Zhou et al. report Tc of 1.8 K at 6.7 GPa, a maximum of 4.0 K for the bulk phase at 14.6 GPa, and a partial transition near 6 K above 21 GPa [C-001]. 3.4 K is therefore within the range seen in ZrTe5, though above their value near 7 GPa.

**Strongest reading.** A sharp partial drop near 3.5 K in one flux-grown crystal at 7 GPa.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 10
- **Would settle it:** Field dependence of the step and a consistent Tc with a stated criterion.
- **Summary:** Partial drop only, and Tc differs between text (3.4 K) and figure (3.6 K).

### A-09: Role of sample quality

**Claim (verbatim).** "highlighting the crucial role of sample quality in stabilizing superconductivity." (§IV, p.9)

**Internal evidence.** One flux crystal at 1 and 7 GPa against CVT runs at 8 GPa. Growth method, stoichiometry, loading and pressure all differ or are unreported; sample quality is not measured here.

**Literature.** Shahi et al. find CVT crystals Te-deficient (about ZrTe4.86) and flux crystals near ZrTe5 [C-002], so the two differ in composition, which is not the same as quality.

**Strongest reading.** The two kinds of crystal behave differently under pressure.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 10; C-002
- **Would settle it:** Several characterised crystals of each growth method through the same pressures.
- **Summary:** One comparison with several uncontrolled differences cannot establish a role for sample quality.

## Group A summary

- Verdicts: 3 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-07
- Registry changes made in this phase: none
