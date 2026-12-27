# Group E: Microwave response

### E-01: Choice of 75 G

**Claim (verbatim).** "We therefore performed Shapiro-step measurements at 𝐵𝐵x = 75 G, near the first Fraunhofer node, where the JDE remains pronounced while the MR induced voltage feature is strongly suppressed." (p. 12)

**Internal evidence.** Fig. 2d crosses zero near +73 G and reaches +8 % near +76 G; at 75 G it reads about +5 %, changing by several per cent per gauss. Supp. Note 5 says the two sweep directions agree there.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** Field reproducibility at the gauss level matters given Fig. 3a and is not stated.

**Strongest reading.** At 75 G the resonance feature is weak and some asymmetry remains.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c-d, Fig. 3b
- **Would settle it:** Report Ic+ and Ic- measured in the Shapiro cooldown at zero rf power.
- **Summary:** MR is suppressed there, but η at 75 G is about +5 % on a steep slope next to a zero crossing.

### E-02: Asymmetric half-integer steps

**Claim (verbatim).** "Microwave response further shows half-integer Shapiro steps with asymmetric evolution" (Abstract; p. 12, Fig. 4a-c)

**Internal evidence.** Fig. 4a shows weak steps between integers. In Fig. 4c the first ±1/2 maxima sit at Irf about 0.04 and 0.06 and the first minimum differs likewise, a shift larger than the bin-to-bin noise (about 0.1 µA). Above Irf ≈ 0.15 the two coincide within noise. Integer steps ±1 to ±3 are symmetric (Supp. Fig. 7c). One data set at 5.776 GHz carries the quantitative statement.

**Literature.** None needed.

**Alternatives.** A sweep-direction effect is addressed by Supp. Fig. 6a-d at 4.348 GHz.

**Standard practice.** No repeat of the asymmetry with reversed field (-75 G), which would be a strong check.

**Strongest reading.** As written, at low rf power.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a-c
- **Summary:** Steps are visible in dV/dI and the ±1/2 line cuts are displaced well beyond their scatter at low power.

### E-03: Asymmetry in higher half steps

**Claim (verbatim).** "the asymmetric half-integer Shapiro response emphasized in the main text are not limited to a single step, but appear consistently in other half-integer steps as well" (Supp. Note 5, Supp. Fig. 7d)

**Internal evidence.** In Supp. Fig. 7d the ±3/2 curves are displaced at low power. The ±5/2 and ±7/2 curves overlap within point-to-point scatter of about 0.1 µA.

**Literature.** None needed.

**Alternatives.** Noise.

**Standard practice.** No error bands.

**Strongest reading.** The asymmetry is seen for ±1/2 and ±3/2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supp. Fig. 7d
- **Would settle it:** Repeated scans giving an error band on the line cuts.
- **Summary:** ±3/2 shows an offset; ±5/2 and ±7/2 differ by no more than their scatter.

### E-04: Phenomenological RCSJ simulation

**Claim (verbatim).** "Numerical simulations based on the RCSJ model with phase-only CPR reproduce the main features of the experiment, including integer steps, half-integer steps, and the asymmetric evolution of the 𝑛𝑛 = +1/2 and −1/2 steps (Fig. 4d-f)." (p. 12)

**Internal evidence.** Fig. 4d-f against a-c: step pattern and the ±1/2 offset agree qualitatively. i2 = 0.7 and φ0 = -0.29 are fitted.

**Literature.** None needed.

**Alternatives.** Other parameter sets may fit as well; judged in E-05.

**Standard practice.** Not applicable to a reproduction statement.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d-f, Supp. Note 6
- **Summary:** With i2 = 0.7 and φ0 = -0.29 the simulated maps and line cuts resemble the data.

### E-05: CPR contributions and magnetic origin of the phase shift

**Claim (verbatim).** "demonstrating contributions from both a second harmonic and a magnetization-induced phase shift in CPR." (Abstract; pp. 12-13)

**Internal evidence.** Supp. Fig. 8 shows that, inside overdamped RCSJ with a uniform two-harmonic CPR, i2 = 0 gives no half steps and i2 alone gives no ± asymmetry. That excludes only those two cases. The working point is near a minimum of a pattern that is far from ideal (Ic about 3 µA, not zero). There the first harmonic of the whole junction is largely cancelled, and a spatially nonuniform current with field gives an effective second harmonic, phase shift and nonreciprocity without any magnetism. A finite field also breaks time reversal by itself. Nothing in the Shapiro data varies the magnetization independently. The abstract treats this as one statement; the second harmonic and the asymmetry are shown as effective CPR ingredients, their magnetic origin is not, so the narrower form stands.

**Literature.** Half-integer steps and asymmetric diffraction from a two-harmonic CPR, self-field and nonuniform junctions are documented without magnetism [C-005]; field and self-field nonreciprocity in non-magnetic junctions [C-001].

**Alternatives.** Nonuniform Jc near the node; self-field; residual capacitance (βJ not measured, though absence of hysteresis limits it).

**Standard practice.** P-11 not met.

**Strongest reading.** The junction response at 75 G is described by an effective CPR with a sizeable second harmonic and a phase shift.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Supp. Fig. 8, Fig. 2c, Supp. Fig. 3a; C-001; C-005
- **Would settle it:** Shapiro data at -75 G and at other fields, and a fit with a nonuniform Jc(y) and no magnetization, compared quantitatively.
- **Summary:** A non-sinusoidal, asymmetric response is shown; that the shift is magnetization-induced is not, and near a node nonuniform current gives both.

### E-06: Benchmark of 0.4

**Claim (verbatim).** "This value exceeds the second harmonic typically expected from highly transparent Josephson junctions (𝐼𝐼2 ⁄𝐼𝐼1 < 0.4)38, 39." (p. 12)

**Internal evidence.** 0.7 exceeds 0.4.

**Literature.** Hart et al. [C-006] give a maximum skew -A2/A1 of 0.4 at T = 0 and unit transparency; Zhang et al. [C-005] give |I2/I1| = 0.4 for an ideal ballistic junction. Both have negative sign, whereas the fit uses +0.7.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** As written, for magnitude.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005; C-006
- **Summary:** Both sources give about 0.4 as the short ballistic single-channel magnitude.

### E-07: No 0-π transition, hence an extra contribution

**Claim (verbatim).** "no signature of such a 0 − π transition is observed in the present junction. This suggests that the observed half-integer steps involve an additional contribution beyond the intrinsic 𝐼𝐼2 component." (p. 12)

**Internal evidence.** The only temperature data are η(B) to 5 K (Supp. Fig. 1b); Ic(T) is not shown. The effective i2 is a fit at a near-node field, where the ratio of residual harmonics is not the intrinsic I2/I1.

**Literature.** Large second harmonics near a 0-π transition are established [C-007]. Qiu et al. [C-002] report mixed 0 and π regions in FTS junctions, which would also enhance the effective second harmonic without a global transition.

**Alternatives.** Mixed 0-π or nonuniform current.

**Standard practice.** P-11 not met.

**Strongest reading.** The fitted i2 is larger than a uniform short ballistic junction allows; that leaves the cause open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Supp. Fig. 1b; C-002; C-007
- **Would settle it:** Ic(T) from 20 mK to Tc at several fields, and the half-step width against field.
- **Summary:** No Ic(T) is shown, and the excess over 0.4 assumes a uniform junction.

### E-08: Feedback enhancement of the second harmonic

**Claim (verbatim).** "In coupled RCSJ + LLG simulations, this feedback generates a significantly enhanced effective second-harmonic response even for a modest intrinsic value, 𝐼𝐼2 ⁄𝐼𝐼1 = 0.1." (pp. 12-13, Fig. 4g-i)

**Internal evidence.** No control at Γ = 0 with i2 = 0.1 and no number for the effective harmonic. This review's estimate: with ωM/ωRF ≈ 14 the moment follows adiabatically, m+ = η(h + αΓ sin θ), so θ = φ - c sin θ with c = η(αx²Γx + αy²Γy) = 0.98 from (S4), (S10). Fourier analysis of sin θ gives A1 = 0.88, A2 = -0.35; with +0.1 added, effective I2/I1 ≈ -0.28. So an enhancement in magnitude is possible, but opposite in sign to and well below the phenomenological +0.7. The estimate ignores anisotropy nonlinearity and dynamics. In magnitude it is about three times the intrinsic 0.1, so the paper's own equations bear out an enhancement.

**Literature.** None needed.

**Authors' best reply.** Fig. 4g-h shows half-integer steps with an intrinsic value of only 0.1, and Eq. (S10) gives a coupling strong enough to enlarge the harmonic. This carries the qualitative statement, not its size or a link to the fitted 0.7.

**Alternatives.** The visible half steps in Fig. 4h could come mostly from the intrinsic term.

**Standard practice.** P-12.

**Strongest reading.** With the stated parameters, coupling can raise the magnitude of the effective second harmonic above the intrinsic 0.1, to about 0.3 in a static estimate; the simulations do not show the size, and the estimate does not reach or match the sign of the fitted +0.7.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4g-i, Eq. (S10)
- **Would settle it:** Report the effective I2/I1 from the coupled model and show the same run with Γ = 0.
- **Summary:** No simulation without coupling is shown, and no effective value is given; a static estimate gives an enhancement to about 0.3 with negative sign, not 0.7.

### E-09: Coupled simulation of the asymmetry

**Claim (verbatim).** "The same framework also shows that a finite magnetization-induced phase shift 𝜶𝜶 ⋅ 𝐦𝐦+ accounts for the asymmetric evolution of the ±1/2 steps" (p. 13, Fig. 4i)

**Internal evidence.** Fig. 4i has a ±1/2 offset in the observed sense, smaller in amplitude than in c. (S10) uses α = (40, 20), mostly x, while Supp. Note 1 assumes α primarily y from inversion breaking along x; (S5) and (S7) use mostly-y vectors (-15, 75), (-6, 30). i2 is -0.2, -0.1 and +0.1 in the three runs, and Γ becomes anisotropic. The text cites interference rescaling and an unpublished derivation; the rescaling is not shown.

**Literature.** None needed.

**Alternatives.** The offset follows from the field-induced moment along x, i.e. it is put in through αx.

**Standard practice.** P-12 not met.

**Strongest reading.** With suitably chosen parameters the coupled model can give an asymmetry of this sense.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4i, Supp. Note 1, Eqs. (S5), (S7), (S10)
- **Would settle it:** One parameter set, fixed from the dc data, used to predict the Shapiro line cuts.
- **Summary:** Fig. 4i shows a smaller offset, using α mainly along x although the model assumes it mainly along y.

## Group E summary

- Verdicts: 3 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05, E-08, E-09
- Registry changes made in this phase: none
