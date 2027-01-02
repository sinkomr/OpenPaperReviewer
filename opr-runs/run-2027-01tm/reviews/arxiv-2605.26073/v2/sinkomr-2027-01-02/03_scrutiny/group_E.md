# Group E: antiferromagnetic crystal

### E-01: similar positions

**Check.** Fig. 4a shows peaks at the same positions as Fig. 1a within reading accuracy.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Positions coincide.

### E-02: AFM data follow the anharmonic model

**Claim (verbatim).** "The results follow the anharmonicity model (solid line fits) as in the case of the FM sample." (p. 8)

**Internal evidence.** Fig. 4b: most points follow the curves; III at 200 K is about 0.1 meV above the width curve and about 0.03 meV off the shift curve, beyond its error bars. Widths are about twice the FM ones, which is not discussed. No fit parameters are given.

**Literature.** Not applicable.

**Alternatives.** Different disorder from Sn-flux growth can explain the broader lines.

**Standard practice.** Give fit parameters and residuals (P-2).

**Strongest reading.** Trends follow the model approximately.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Would settle it:** parameters and residuals.
- **Summary:** One mode departs from the curves.

### E-03: no spin-phonon coupling seen in AFM

**Check.** Figs. 4b and S9 show no resolved anomaly in intensity, position or width through TN = 9 K down to 4.2 K. The lowest temperature is only 0.47 TN, whereas the FM rise appears only below about 0.3 Tc (II) to 0.6 Tc (III); the claim is worded as an observation and stands.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The null result is shown within the scatter of S9.

### E-04: negligible AFM DCP

**Check.** Fig. 4d: |DCP| is at most about 0.03 from 100 to 500 mT, against 0.55 for FM peak II. Peak II reads -0.068 ± 0.017 at 0 mT, where it should vanish, which shows a systematic floor of several percent; its drift to +0.03 is as large as the FM III effect. "Negligible" holds relative to FM peak II.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The AFM response is far below that of FM peak II.

### E-05: the cause is almost zero net magnetization

**Claim (verbatim).** "find negligible DCP values due to almost zero net magnetization." (abstract)

**Internal evidence.** p. 8 argues that 500 mT is far below the field that aligns all spins, so the AFM crystal gets little net magnetization, and p. 9 uses Bc = 1.6 T for it. The same is true of the FM crystal along c (p. 7). No magnetization data for the AFM crystal are shown. Being below saturation does not make M zero: along c, canting grows linearly with field.

**Literature.** Rahn et al.: AFM EuCd2As2 saturates along c at 1.55 T, with no spin-flop [C-002]. Jo et al.: all samples, including Sn-flux AFM crystals like the ones here, saturate by about 2 T for H along c [C-003]. Ref. [13]: FM crystals saturate along c near 1.4 T, with a metamagnetic step near 0.1 T [C-001]. Values at 0.5 T and 2 K, read from the published M(H) curves (±0.2 muB):

| Crystal | M at 0.5 T (muB) | M/Ms |
|---|---|---|
| FM, salt flux [C-003, Fig. 1a] | 2.9 | 0.47 |
| AFM, salt flux [C-003, Fig. 1b] | 2.3 | 0.34 |
| AFM, Sn flux [C-003, Fig. 1c] | 1.8 | 0.27 |
| AFM [C-002, Fig. 2g] | 2.45 | 0.36 |

So the AFM moment is 60 to 85% of the FM one. With DCP = 2x/(1+x^2), x proportional to M and x = 0.30 for the FM crystal (D-01), the AFM crystal would show about 0.36 to 0.48. Even if the FM crystal here were fully saturated at 0.5 T, M/Ms = 0.27 would give about 0.16. It shows 0.01 ± 0.02.

**Alternatives.** A different electronic structure or carrier density changing the resonance condition and so the size of the antisymmetric term; surface or growth differences. Speculation, untested. The AFM crystal here could also differ from published ones, but no M(H) is given.

**Standard practice.** M(H) of both crystals (P-13).

**Authors' reply considered.** Page 8 says the AFM net magnetization is "much smaller" than the FM one because 500 mT is far below the alignment field. It is smaller, but far too little so to account for the difference in DCP.

**Strongest reading.** The AFM crystal shows little DCP; the reason is unknown.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: pp. 7-9, Fig. 4d; C-001, C-002, C-003
- **Would settle it:** M(H) along c of the measured AFM and FM crystals.
- **Summary:** Published magnetometry gives the AFM phase a quarter to a third of saturation at 0.5 T, 60% or more of the FM value.

## Group E summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
