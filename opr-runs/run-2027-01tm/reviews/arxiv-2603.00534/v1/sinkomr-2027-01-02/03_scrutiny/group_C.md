# Group C: Magnetotransport and carriers

### C-01: Non-monotonic MR

**Check.** MR(9 T) goes 20, 7.5, 6.2, 9.6, 10.7, 3.3, then about 2 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** The figures show it.

### C-02: Multiband Hall response

**Check.** At 0.8 GPa ρyx/B falls from 0.076 to 0.054 mΩ cm/T between 1 and 8 T, and MR is 20 %; one isotropic band gives neither.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Summary:** Curved ρyx(B) with large MR needs more than one carrier population.

### C-03: Two-band fits

**Claim (verbatim).** "All ρyx(B) data collected below 7 GPa were successfully fitted using a two-band model, where the carrier concentrations (nₑ, nₕ) and mobilities (μₑ, μₕ) were treated as free parameters." (p. 9)

**Internal evidence.** No fit or mobility is shown. The review fitted digitised 0.8 GPa ρyx(0.5–8 T) with Eq. (1), densities fixed at Fig. 5a (ne ≈ 1.15e27, nh ≈ 8.9e24 m⁻³). Fitted to ρyx alone, the curve is followed roughly (4 % rms), but only with a zero-field ρ thousands of times below the measured value and an MR(9 T) above 10⁴ % against 20 % (Fig. 2a). Requiring MR(9 T) = 20 % leaves a 12 % rms Hall error, a straight line. Free densities fit ρyx (3.5 % rms), ρ and MR with ne ≈ 7e24, nh ≈ 1e24 m⁻³.

**Literature.** Eq. (1) is the paper's own.

**Alternatives.** The authors fitted ρyx only, as p. 9 says, and that alone can be roughly matched. The test assumes the paper's isotropic two-band model; anisotropy or a third carrier could change the values.

**Standard practice.** Two-band results need the fit and the zero-field conductivity constraint (P-9).

**Strongest reading.** The Hall data show more than one carrier population; a two-band curve can follow them, but the densities reported are not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (1), Figs. 2, 5a
- **Would settle it:** The fitted curves over the data, all four parameters with uncertainties, and zero-field ρ of the same run.
- **Summary:** No fit is shown, and the Fig. 5a densities cannot match the 0.8 GPa Hall curve and magnetoresistance together.

### C-04: Carrier peak and Tc

**Claim (verbatim).** "With pressure increasing, both the electron and hole carrier concentrations increase and the peak at Pc of 2.9 GPa coincides with the maximum Tc." (p. 9)

**Internal evidence.** In Fig. 5a both densities have a local maximum at 2.9 GPa within the two-band range (holes about 2.3e25, 3.2e25, 2.7e25 m⁻³ at 1.5, 2.9, 5.3 GPa); holes rise again above 7 GPa, to about 2.3e26 at 26.9 GPa. Onset Tc is about 7 K from 1.3 to 4 GPa, so a coincidence with 2.9 GPa is loose. The densities come from the fit of C-03.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** Needs validated densities (P-9).

**Strongest reading.** The plotted densities have a local maximum at 2.9 GPa, inside the first Tc maximum.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: Figs. 5a, 5d
- **Would settle it:** Reliable densities from a validated fit.
- **Summary:** Fig. 5a shows the peak, but the densities behind it are not established and the Tc maximum is broad.

### C-05: Electron majority

**Claim (verbatim).** "Within this pressure range, charge transport involves contributions from both electrons and holes, with electrons initially serving as the majority carriers." (p. 14)

**Internal evidence.** ρyx > 0 at every pressure; at 0.8 GPa and 8 T, ρyx/B corresponds to 1.2e25 m⁻³ holes in a one-band reading, close to the plotted hole density (8.9e24 m⁻³). A hundredfold electron excess is compatible with this only if electrons barely conduct.

**Literature.** None needed.

**Alternatives.** Mobile holes with more numerous, slow electrons is possible in principle; the free fit of C-03 has an electron excess of about 7, so the ratio is not fixed by these data.

**Standard practice.** P-9.

**Strongest reading.** Both carrier signs may contribute; the response is hole-like.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: Figs. 2b, 5a
- **Would settle it:** A constrained two-band fit shown against data.
- **Summary:** ρyx is positive at all fields and pressures, and the fit behind the densities fails.

### C-06: Carrier increase raises Tc

**Claim (verbatim).** "The increase of carrier concentration may thus contribute to the initial increase of Tc." (p. 14)

**Internal evidence.** Between 0.8 and 2.9 GPa the crystal changes structure (Fig. 3a), which changes bands, phonons and Tc together. The sentence is hedged.

**Literature.** None needed.

**Alternatives.** The structural transition alone can account for the rise.

**Standard practice.** P-5.

**Strongest reading.** Carrier density and Tc both change between 0.8 and 3 GPa.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: pp. 13–14
- **Would settle it:** Densities from a validated fit set against Tc within one phase.
- **Summary:** The densities are unreliable and the Tc rise coincides with a change of crystal structure.

### C-07: Switch to hole-type conduction

**Claim (verbatim).** "At pressures exceeding 7 GPa, the Hall resistivity data signify an electronic transition, marked by a shift from multi-band charge transport to purely hole-type conduction." (p. 9)

**Internal evidence.** ρyx is positive below and above 7 GPa; 5.3 and 7.2 GPa curves are mildly curved, 10.3 GPa nearly linear. The electron points in Fig. 5a stop because a one-band description is then used, not because electrons are shown to vanish.

**Literature.** None needed.

**Alternatives.** Curvature of a two-carrier response fades as one conductivity dominates, which happens continuously.

**Standard practice.** A transition needs a change that a smooth evolution cannot give (P-5, P-9).

**Strongest reading.** Above about 7–10 GPa, ρyx is nearly linear and hole-like.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** Temperature-dependent Hall data or quantum oscillations across 5–12 GPa.
- **Summary:** ρyx keeps the same sign and only loses a slight curvature.

### C-08: Resistivity and MR trends

**Check.** Room-temperature ρ falls 3.5 to 1.2 mΩ cm by 2.6 GPa and MR 20 to 6 % by 2.9 GPa.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 5b, 5d
- **Summary:** Both fall sharply up to about 2–3 GPa.

## Group C summary

- Verdicts: 3 Supported, 0 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-07
- Registry changes made in this phase: none
