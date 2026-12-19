# Group D: Measured network resistance

### D-01: 1.735 ± 0.001 h/e² at ν = 1

**Claim (verbatim).** "The measured normalized resistance is 1.735 ± 0.001 … for a fully occupied Landau level in the designed pattern." (Abstract; p. 7)

**Internal evidence.** The value is stated twice (abstract, p. 7) with the same uncertainty. It appears once in the figures, as the Fig. 4b square at 1/ν = 1, which reads 1.737 ± 0.004 h/e² (400 dpi crop), consistent with 1.735. No ν = 1 trace is shown; Fig. 4a is the ν = 2 plateau plotted as 2R. That plateau reads 2R = 1.740 ± 0.003 at all three temperatures, i.e. 0.005 above the ν = 1 value, which for an ideal network should coincide (all conductances scale with ν). A series contact resistance r, the paper's own explanation, would give 2R(ν = 2) − R(ν = 1) = r, so the 0.005 difference does not by itself contradict ±0.001; it shows that the value depends on contacts at the 10⁻³ level. No basis for ±0.001 is given (statistical scatter, calibration, repeat cooldowns?); the nearest thing is the three-temperature overlay of Fig. 4a, whose curves agree to about ±0.002 in 2R (±0.001 in R) at ν = 2, a reproducibility at one filling factor that includes no systematic contribution.

**Literature.** Ordinary quantum Hall measurements; the uncertainty claim is at the 6×10⁻⁴ level (P-3, P-4).

**Alternatives.** Not applicable to the reading of the number; the uncertainty could be statistical only and exclude systematic contributions the paper itself invokes (contact resistance).

**Standard practice.** An uncertainty budget with components, a raw trace at the quoted filling factor, and repeat measurements (P-3, P-10, P-20).

**Strongest reading.** The network resistance at ν = 1 is about 1.735 h/e² (Fig. 4b: 1.737 ± 0.004), and at ν = 2 about 1.740 ± 0.003 in the same units. The stated ±0.001 is not shown to be the uncertainty.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, Fig. 4b, p. 7
- **Would settle:** The ν = 1 trace, an uncertainty budget for the 1.735, and the same quantity from repeated cooldowns or devices.
- **Summary:** The value is plausible and consistent with Fig. 4b, but its ±0.001 is not substantiated and ν = 1 is not shown.

### D-02: Offset attributed to ohmic contact resistance

**Claim (verbatim).** "The measured value is slightly higher than the theoretical value, as expected because the finite ohmic contact resistance contributes positively to the measured value." (p. 7)

**Internal evidence.** Asserted. No contact resistance is measured or estimated, and the terminal configuration is not stated (a four-terminal measurement would not include it). The offsets read from Fig. 4b, converted to ohms with h/e² = 25 812.8 Ω, are ≈ +76 Ω (ν = 1, from the stated 1.735; the Fig. 4b marker gives 84 to 107 Ω, within the reading uncertainty), +108 Ω (ν = 2, from the Fig. 4a plateau; Fig. 4b gives 110 to 144 Ω), +275 Ω (ν = 3) and +418 Ω (ν = 4), each ± about 100 Ω for the figure readings. A fixed series resistance would give the same offset in ohms at every ν. The offsets at ν = 1, 2 are compatible with one series resistance of about 100 Ω; those at ν = 3, 4 are about three and five times larger than the ν = 1 offset (ν = 4 differs from ν = 1 by about 3 times the combined reading uncertainty, ν = 3 by about 2). Contact resistance in the quantum Hall regime can depend on field, so this is a mismatch with the simplest model (a fixed series resistance), not a refutation of any contact explanation. The control (same wafer) shows no comparable offset.

**Literature.** C-001: contact and wiring resistance can be rejected by multiple-series or multiple-parallel connections, which suggests contact effects are an established, controllable issue in such networks, not a reason a value is "expected" to be higher.

**Alternatives.** Incomplete edge equilibration or back-scattering in the narrow links; less developed plateaus at ν = 3, 4 and 300 mK; unequal contact quality across contacts; layout differing from the design; bulk conduction. The paper rules none out.

**Standard practice.** Measure the contact resistance (for example in a three-terminal configuration) or use a connection scheme that removes it (P-24, P-8).

**Strongest reading.** A positive offset of about 0.17 % at ν = 1 (0.2 to 3.7 % across ν = 1 to 4) is observed; contact resistance is a plausible contributor, but the data are equally consistent with other causes and the ν-dependence at ν = 3, 4 does not fit a fixed series resistance.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, p. 7
- **Would settle:** The contact resistances measured separately, or the same network measured four-terminal with contact rejection, at ν = 1 to 4.
- **Summary:** The offset is explained by contact resistance without any measurement of it, and its growth at ν = 3, 4 does not fit a fixed series resistance.

### D-03: The offset is not a finite-size effect

**Check.** Offset 1.735 − √3 = 0.0029 (1.7×10⁻³ relative); finite-size error 3.8×10⁻⁶ (B-05). Ratio ≈ 450. The statement holds for the design as given in Table S1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The offset is about 450 times larger than the finite-size error, so finite size is not responsible.

### D-04: "Consistent with the predicted limiting value with experimental accuracy"

**Claim (verbatim).** "The measured quantized resistance is consistent with the predicted limiting value with experimental accuracy." (p. 2)

**Internal evidence.** At ν = 1 the offset is +0.0029 h/e², 2.9 times the stated ±0.001. By the paper's own uncertainty the value is not consistent with √3; it is consistent only if a further systematic (contact resistance) is allowed, which is D-02. The conclusion (p. 9) repeats the claim and relies on contact resistance. At ν = 2 the plateau is 0.5 % above (Fig. 4a, reading), at ν = 3, 4 about 2 and 4 % above (Fig. 4b).

**Literature.** None needed.

**Alternatives.** Agreement within 0.2 % at ν = 1 is also what a rational number within ±0.002 of √3 (for example 26/15 = 1.7333, which lies 0.0017 from the measured value) would show; the data do not distinguish them.

**Standard practice.** State agreement as a difference with a combined uncertainty (P-21, P-3).

**Strongest reading.** The measured ν = 1 resistance is within about 0.2 % of √3 h/e² (0.6 % at ν = 2), a deviation larger than the quoted uncertainty and not explained by measurement.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 7, Fig. 4b
- **Would settle:** A measurement with an uncertainty below the offset and a demonstrated contact correction, so that the difference from √3 is either removed or quantified.
- **Summary:** Agreement is at the 0.2 % level, 2.9 times the paper's own uncertainty, not "within experimental accuracy".

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-04
- Registry changes made in this phase: none
