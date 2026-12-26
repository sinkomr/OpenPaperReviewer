# Phase 3: Group D, Transverse response

### D-01: Electron-like Hall sign

**Check.** Fig. 5b,e and the Hall-bar Fig. S5a,c all slope negatively. The reading of sign as carrier type assumes the instrument's sign convention, which is not stated.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Negative slope on all four films.

### D-02: Nonlinear odd Hall response

**Check.** The 5 K traces are flat to about 2 to 3 T and then rise; the 7.5 K traces are S-shaped.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Plainly visible in Fig. 5.

### D-03: Current dependence confined to the even part

**Claim (verbatim).** "In contrast, ρM_xx, RM_xy, and Rodd_xy remain nearly unchanged with applied current. This indicates that the current-dependent response is mainly associated with the even transverse component" (Sec. III C, p. 7)

**Internal evidence.** In fractional terms the other channels change little. In absolute terms they change more than the even part: at 6 T, Si Rxx changes by about 17 to 29 Ω (5 K) and 55 Ω (7.5 K) between currents (Fig. 7a), and odd Rxy by about 0.015 Ω at 5 K (Fig. 5b), against an even signal of at most 0.003 Ω. A mixing factor of about 4e-5 to 1e-4 acting on the Si Rxx changes would be of the size of the Si change in the even part, though not of its field dependence at 7.5 K. On sapphire Rxx is the same at both currents while the even part changes, which supports the claim there; mixing with a fixed factor cannot explain that change.

**Literature.** Segal et al. show that inhomogeneity feeds derivatives of the longitudinal and Hall resistivities into the transverse voltage [C-001].

**Alternatives.** Run-to-run drift (temperature, field) between the 1 and 2 mA sweeps, coupled by mixing.

**Standard practice.** Interleaved currents with temperature log, and reciprocal contacts (P-3, P-8).

**Strongest reading.** The even part has the largest fractional change with current.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7a; paper: Fig. 5b,c; C-001
- **Would settle it:** Alternate 1 and 2 mA at each field step, with both contact configurations.
- **Summary:** Relative changes are largest in the even part, but absolute changes elsewhere are larger than it.

### D-04: Even signal larger at higher current on both films

**Claim (verbatim).** "For NbN on both substrates, Reven_xy becomes more pronounced at higher driving current and remains finite over the measured field range." (Sec. III C, p. 7; Fig. 5c,f)

**Internal evidence.** Marked not headline: this is the results-section generalisation; the abstract's statement is D-05. Sapphire (Fig. 5f): 2 mA is about 2.5 times 1 mA at both temperatures. Si 7.5 K (Fig. 5c): the 1 mA magnitude exceeds the 2 mA one at about 1 to 2 and 4 to 5.5 T (for example -0.0007 against +0.0004 Ω at 2 T, -0.0016 against -0.0006 Ω at 5 T), and the two agree at 6 T. Si 5 K: the 1 mA even values are zero at every |H| ≥ 1 T, to within about 2e-5 Ω, while all other traces scatter by 1e-4 Ω or more and the odd signal reaches 0.096 Ω. The paper does not explain this.

**Literature.** Inhomogeneity-induced transverse voltages have been reported to decrease with current [C-003, abstract].

**Alternatives.** Offsets, drift, or processing; an exact zero would follow if the negative-field values were the sign-reversed positive-field ones, which cannot be told from the figure.

**Standard practice.** Raw ±H data for every trace and repeat sweeps (P-4, P-7).

**Strongest reading.** On the sapphire film the even signal is larger at 2 mA. On the Si film the two currents differ, without a consistent ordering at 7.5 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5c,f
- **Would settle it:** Raw RM_xy(+H) and RM_xy(−H) for all eight traces, with repeats.
- **Summary:** On Si at 7.5 K the 1 mA signal is larger over much of the range.

### D-05: Strong current dependence of the even signal

**Claim (verbatim).** "We also observe an even-in-field transverse signal whose magnitude depends strongly on the driving current." (Abstract)

**Internal evidence.** An even-in-field part is present and differs between currents on both films. A consistent strong increase is seen on sapphire; Si behaves differently (D-04). There is one film per substrate, one pair of currents and no repeat sweep.

**Literature.** Even transverse voltages in superconductors are well known [C-001, C-004].

**Alternatives.** Geometric mixing, contact-configuration effects, drift between sweeps.

**Standard practice.** More than two currents and a repeat (P-7).

The Si 5 K pair also differs strongly, but its 1 mA trace is exactly zero (D-04), so it is not counted as support.

**Strongest reading.** An even-in-field transverse signal is measured; on the sapphire film it was about 2.5 times larger at 2 mA than at 1 mA.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5c,f
- **Would settle it:** Even signal at three or more currents, repeated, on several devices.
- **Summary:** Shown clearly on one film only, at two currents, without repeats.

### D-06: No even signal at zero field

**Check.** The zero-field points in Fig. 5c,f are within about 2e-4 (Si) and 1e-3 Ω (sapphire) of zero.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Zero-field points are near zero relative to the high-field values.

### D-07: Low-field signal not only vortex related

**Claim (verbatim).** "This indicates that the low-field even transverse response is not limited to the mixed-state region and cannot be attributed solely to fluxoid dynamics." (Sec. III C, p. 7)

**Internal evidence.** The argument needs no dissipation below Hc1. Fig. 3 shows field-induced dissipation from the first field step (B-07), so the region below 1.49 T at 5 K is dissipative.

**Literature.** Not applicable.

**Alternatives.** Vortex motion can occur below the quoted Hc1.

**Standard practice.** P-5.

**Strongest reading.** An even part is present at low field where Rxx is small but finite.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** B-07
- **Basis:** paper: Fig. 3a; paper: Sec. III C
- **Would settle it:** Vortex-sensitive or lower-noise data defining a true dissipation-free range.
- **Summary:** Rests on the Hc1 value, which the paper's own data do not support.

### D-08: Longitudinal mixing negligible

**Claim (verbatim).** "For the present Van der Pauw measurements, these terms were found to be much smaller than RM_xy and did not alter the observed field or current dependence of the transverse response." (Sec. III C, p. 5; Appendix p. 9)

**Internal evidence.** No number is given. Being small against RM_xy, which is mostly odd Hall signal, does not show smallness against the even part. To stay below the even signal, δ would have to be well under 2e-6 (Si, 7.5 K: 0.002 Ω / 870 Ω) to 6e-5 (sapphire, 5 K: 0.02 Ω / 325 Ω). The same paper finds δ = 3.7e-3 to 6.1e-3 on its Hall bars.

**Literature.** The mixing term is a recognised source of even transverse voltage [C-003, C-001].

**Alternatives.** Mixing, together with derivative terms from inhomogeneity. Some even traces do not follow Rxx(H) in shape or depend on current, so simple mixing does not explain all of them; on sapphire, where Rxx is the same at 1 and 2 mA, it cannot produce the current dependence. That does not bound its share of the signal at either current.

**Standard practice.** Reciprocal configurations, δ from normal-state data, or a plot of the estimated term (P-8, C-004).

**Strongest reading.** Some structure in the even signal is not proportional to Rxx; its size relative to mixing is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Appendix; paper: Fig. 5c,f; paper: Fig. 7a,c; C-004
- **Would settle it:** Publish δ for each Van der Pauw film with the reciprocal-configuration data.
- **Summary:** No δ is given, and a factor as small as 1e-5 would produce signals of the observed size.

### D-09: Even parity of the even part

**Check.** True by construction of Eq. (6); it is not evidence about the mechanism. The measured content is that the symmetrized part is nonzero.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the definition.

### D-10: Behaviour near the upper crossover

**Check.** Fig. 5c,f show no abrupt change near the crossover, and the sentence states that the cause is not determined.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A correctly limited statement.

### D-11: Even signal differs among samples

**Check.** The even traces differ between currents and between films by up to an order of magnitude and in sign. Hall bars were measured at 2 mA only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Directly visible in Figs. 5 and S5.

## Group D summary

- Verdicts: 6 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
