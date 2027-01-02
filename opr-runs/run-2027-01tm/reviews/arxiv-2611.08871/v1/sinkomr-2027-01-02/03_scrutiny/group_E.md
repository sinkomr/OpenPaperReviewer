# Phase 3: Group E, Hall effect

### E-01: Holes dominate

**Claim (verbatim).** "The Hall resistivity indicates that the dominant carriers are holes." (Abstract)

**Internal evidence.** ρxy is positive to 60 T at all temperatures and its high-field slope is non-negative.

**Literature.** Gao et al. find a positive ordinary coefficient and hole-type dominance in HoMn6Sn6 [C-003].

**Alternatives.** In a multiband metal the sign reflects mobility-weighted carriers; part of ρxy is anomalous.

**Standard practice.** A multiband fit would be optional.

**Strongest reading.** The net Hall response is hole-like.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; C-003
- **Summary:** Positive Hall response, as in earlier work.

### E-02: Net hole density

**Check.** The 240 K high-field slope (about 5 µΩcm over 60 T, read as 8.5e-10 Ω m/T) gives 1/(eR_H) = 7e27 m^-3. It is stated as an order of magnitude; at low temperature the high-field slope is much smaller, so the value depends strongly on temperature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Reproduces as an order of magnitude.

### E-03: Hall step between 10 and 80 K

**Claim (verbatim).** "between 10 K and 80 K, a clear step appears at the metamagnetic transition near 45 T" (p. 7)

**Internal evidence.** Steps are clear in Fig. 3d from about 20 to 50 K. No step is resolved at 10 to 15 K or at 70 to 80 K, and Fig. 5b gives low-temperature-type values only from 20 to 60 K. The text also says the high-field behaviour above 70 K is almost linear.

**Literature.** Not needed.

**Alternatives.** Noise could hide small steps.

**Standard practice.** State the detection limit.

**Strongest reading.** A step is visible from about 20 to 50-60 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3d, 5b
- **Would settle it:** Plot dρxy/dH.
- **Summary:** The visible range is narrower than stated.

### E-04: Little band-structure change at 45 T

**Claim (verbatim).** "the lack of any visible change in ρxy around 45 T, despite the large step in M (H) due to the metamagnetic transition, suggests that the latter does not result in a very significant change in the electronic bandstructure" (Fig. 4 caption)

**Internal evidence.** No step is visible in the 640 mK ρxy above noise of about ±0.3 µΩcm; the SdH frequency changes by only about 4 % (F-03).

**Literature.** Not needed.

**Alternatives.** Pockets not seen in SdH or Hall could change.

**Standard practice.** Band-structure calculations would be optional for this modest wording.

**Strongest reading.** No large reconstruction is seen in the probes used.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4a, 6
- **Summary:** Hall and SdH both show small changes.

### E-05: Anomalous Hall part peaks near 40 K

**Claim (verbatim).** "In the metamagnetic region, the anomalous Hall contribution is not proportional to magnetization, and peaks at about 40 K" (Abstract; Fig. 5b)

**Internal evidence.** ρ^A here is the step in ρxy: 0.44, 0.46, 0.59, 0.55, 0.41, 0.23 µΩcm at 20 to 60 K (Fig. 5b; largest at 30 to 40 K). The step is visible in Fig. 3d; my readings are 0.3 to 0.5 µΩcm from 20 to 50 K. Calling it anomalous assumes the ordinary term ρ0(H) is the same on both sides. ρxx also steps there, by 4 to 5 % (digitized, Fig. 3b), so transport changes at the transition. The implied Δσxy/σxy ≈ Δρxy/ρxy − 2Δρxx/ρxx is within about −3 to +6 % at 25 to 50 K, consistent with Fig. 8.

**Literature.** Gao et al. write the anomalous term as 4πRsM and find it scales nearly as ρxx² above 50 K [C-003]; they do not reach these fields.

**Alternatives.** A change of the ordinary term (carrier or mobility balance between pockets) is not excluded. A change of scattering rate alone would leave a single-band ordinary ρxy unchanged, so the step is not merely the ρxx step read through the tensor. The paper's reply is that ρxy has no step at 0.6 K although M jumps and the SdH pocket changes (Fig. 4a); that does not test the balance between pockets at 20 to 50 K.

**Standard practice.** Fit the ordinary and anomalous terms on both sides, or report Δσxy with uncertainties (P-12).

**Strongest reading.** The ρxy step at the transition is not proportional to the magnetization jump and is largest around 30 to 40 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3b, 3d, 4a, 5b; C-003
- **Would settle it:** Separate ordinary and anomalous terms on both sides of the transition, set against ΔM(T).
- **Summary:** The ρxy step behaves as stated; that it is wholly anomalous is assumed, not shown.

### E-06: Fluctuation origin of the Hall anomaly

**Claim (verbatim).** "suggesting the role of enhanced spin fluctuations near the critical point" (Abstract; p. 7)

**Internal evidence.** The argument is the non-monotonic ρ^A(T). Its maximum (30 to 40 K) is far below the stated critical point (about 90 K), and it has fallen to 0.23 µΩcm by 60 K. No model or measurement of fluctuations is given.

**Literature.** No source opened in this run ties a Hall step of this kind to critical fluctuations.

**Alternatives.** The step may be partly ordinary (E-05). An anomalous term that depends on ρxx, times a magnetization jump that falls on warming, can also be non-monotonic. Neither is excluded.

**Standard practice.** Scattering-mechanism scaling and an independent fluctuation probe.

**Strongest reading.** No support beyond the ρxy step itself.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 1f, 5b
- **Would settle it:** The separation of E-05 followed by a quantitative fluctuation model.
- **Summary:** No fluctuation evidence is offered, and the signal peaks far below the end point.

### E-07: Jump attributed to anomalous Hall effect, via σxy

**Claim (verbatim).** "This confirms that the jump seen in the Hall resistivity, ρxy (see Fig. 4), is a consequence of the anomalous Hall effect and not an indicator of changes in the Berry curvature across the transition." (Appendix)

**Internal evidence.** No step is visible in σxy (Fig. 8). The values implied by Figs. 3b, 3d and 5b agree: Δσxy/σxy is within about −3 to +6 % (E-05). That gives no sign of a change in Hall conductivity, including its Berry-curvature part, at that level. It does not show that the ρxy step is anomalous: an unchanged σxy with a changed ρxx can also arise from compensating changes in ordinary and anomalous terms. Fig. 8's scale (0 to 4600 S/cm, against about 1000 S/cm near 45 T) cannot show a change of a few percent.

**Literature.** Standard relation used by the paper (Eq. 9).

**Alternatives.** A change of the ordinary term, as in E-05.

**Standard practice.** Plot σxy from 35 to 55 T on a scale that shows the size of any step, with uncertainties.

**Strongest reading.** σxy shows no large feature at 45 T; the origin of the ρxy step is not settled by that.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3b, 8, Eq. 9
- **Would settle it:** Expanded σxy(H) from 35 to 55 T and a separation of the two Hall terms.
- **Summary:** No step in σxy is shown, but that cannot confirm an anomalous-Hall origin.

### E-08: Anomalous Hall effect at high temperature

**Claim (verbatim).** "At higher temperatures, the anomalous Hall effect reappears at low fields" (Abstract; Fig. 5)

**Internal evidence.** A steep low-field rise of ρxy is plain at 160 to 240 K, with the intercept reaching about 4.8 µΩcm at 240 K.

**Literature.** Gao et al. report the anomalous Hall effect of HoMn6Sn6 above 50 K [C-003].

**Alternatives.** The small intercepts (0.5 to 0.7 µΩcm) at 60 to 110 K could come from curvature of the ordinary Hall term.

**Standard practice.** Uncertainties on the intercepts.

**Strongest reading.** A large low-field anomalous term at high temperature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3d, 5b; C-003
- **Summary:** Clear in Fig. 3d and consistent with earlier work.

### E-09: Ho and Mn affect conductivity differently

**Claim (verbatim).** "showing that the magnetization (and its fluctuations) provided by the Ho and Mn sublattices independently affect the electrical conductivity in distinct ways" (Abstract; Discussion)

**Internal evidence.** The two branches come from two different extraction procedures (a step at the transition, an intercept at H = 0), overlap at 60 K with different values (0.23 and 0.63), and are assigned to sublattices by the model.

**Literature.** The high-temperature branch agrees with earlier work [C-003]; no source supports the Ho branch.

**Alternatives.** The Ho branch may be partly a change of the ordinary term (E-05). Nothing separates the sublattices experimentally.

**Standard practice.** An element-resolved or substitution test (P-4).

**Strongest reading.** A low-field anomalous term follows the reorientation of the magnetization at high temperature.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b; Figs. 3b, 3d
- **Would settle it:** The separation of E-05, and an analogue with a non-magnetic R.
- **Summary:** Depends on the Ho-branch reading, which is not established.

## Group E summary

- Verdicts: 4 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04
- Registry changes made in this phase: none
