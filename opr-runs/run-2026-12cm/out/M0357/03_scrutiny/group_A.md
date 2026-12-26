# Group A: thermometry and platform

### A-01: the platform

**Check.** Figs. 1-3 and S6-18 show Si microheaters, a suspended flake and Raman maps of both cantilevers. That the arrangement can deliver multi-point temperature readings is plain. Accuracy and heat-flux calibration are judged separately (A-03, B-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The hardware and multi-point Raman mapping are shown.

### A-02: WSe2 tracks hBN temperature

**Claim (verbatim).** "The alignment of the WSe2 and hBN Raman shifts along the calibration curve confirms that WSe2 Raman modes reliably track the hBN temperature even under high-gradient, nonequilibrium regimes." (p.4)

**Internal evidence.** Fig. 1e and S5-15 (HS3) show shifts that decompose into strain and temperature, but the same two shifts define the temperature, so alignment with those axes is not an independent test. S4-12 (HS1, 6 V) gives hBN and WSe2 temperatures within about 6 K at three points; at 0 V point 2 differs by 11 K (-82.3 vs -93.6 °C), the flakes read 16-27 K above the Si at points 1 and 3, and point 2 reads about 38 K above the Si values of the other points (no Si reading there).

**Literature.** None needed for the logic.

**Alternatives.** A common strain or substrate shift would make both layers agree while both readings are wrong; the S6-16 zero-bias data (A-03) show this is not excluded.

**Standard practice.** An independent thermometer or a zero-power flatness test (P-3, P-4) is needed.

**Strongest reading.** At the tested HS1 points at 6 V, hBN and WSe2 shifts give temperatures that agree within several kelvin. Agreement between layers does not show that either is accurate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: S4-12, S6-16
- **Would settle it:** zero-power maps and a uniform-temperature stage calibration of the suspended heterostructure itself, position by position, for HS1 and HS2.
- **Summary:** Layer-to-layer agreement is shown at a few points; accuracy under suspended and supported conditions is not.

### A-03: stated temperature noise

**Claim (verbatim).** "The temperature standard deviation is δTSi = 3K for silicon, 𝛿𝑇𝑊𝑆𝑒2 = 5K − 8K for WSe2, depending on the method, and δ𝑇Gr = 3.5K for graphene." (p.4)

**Internal evidence.** As point-to-point scatter the figures are roughly borne out: within the suspended span of S6-16a the WSe2 points spread by about ±8 K, and the Si is steady to a few kelvin away from the gap edge. As the uncertainty of a temperature reading they are not. At zero bias and one bath temperature (155 K), WSe2 reads about 133-150 K on most supported points and 155-180 K on the suspended part, and Si rises to about 170 K at one edge. S6-16b, graphite: about 103-141 K with a bath of 146 K. Fig. 4b shows a similar step in HS2, and S4-12 gives 0 V flake readings 16-38 K above Si. The paper uses δT as the fit tolerance (p.5) and calls 5 °C an "uncertainty" (p.26).

**Literature.** Raman peak shifts mix temperature and stress, and separating them needs a second observable [C-006].

**Alternatives.** Residual or substrate-induced strain, calibration offsets or laser-position effects would each give position-dependent offsets; the paper does not separate them.

**Standard practice.** An uncertainty that includes the systematic part, tested on a zero-power map (P-2, P-4, P-12).

**Strongest reading.** The quoted values describe local repeatability: scatter of about 5-8 K for WSe2 within one region.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: S6-16a,b (p.26); Fig. 4b; S4-12
- **Would settle it:** residuals of zero-power maps against the bath temperature, per region, for every device.
- **Summary:** Holds as local scatter, not as accuracy: zero-power maps show offsets of tens of kelvin.

### A-04: strain negligible

**Claim (verbatim).** "The strain variation along our device is quantitively below 0.1% and the Raman peak shift of WSe2 due to strain is negligible." (p.4)

**Internal evidence.** S5-15c gives strains of about -0.01 to -0.11 % for HS3 across the transverse direction. No strain extraction is shown for HS1 or HS2, which carry the k values; Fig. 4 is converted "without consideration of mechanical deformation" (p.6). The argument that aligned Si and WSe2 readings at the contact exclude strain (p.6) does not address the suspended part, and S6-16 shows a supported-suspended step.

**Literature.** Stress and temperature both move Raman peaks [C-006].

**Alternatives.** Substrate clamping and thermal-expansion mismatch can shift WSe2 differently on and off the cantilevers.

**Standard practice.** Strain separation on the devices used for the quantitative results (P-14).

**Strongest reading.** In HS3, the two-peak decomposition indicates strain near 0.1 % or below.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: S5-15; Fig. 4a; S6-16
- **Would settle it:** the same two-peak decomposition for HS1 and HS2 at every bias, including zero.
- **Summary:** Shown for HS3 only, not for the devices that give k.

### A-05: no laser heating

**Check.** S4-11 shows no hBN shift up to a few mW, while the WSe2 and Si peaks move visibly at 16-32 mW. The thermometer is WSe2, not hBN, and the laser power used for the maps is not stated, so the reader cannot confirm the maps were below the threshold (P-3).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S4-11; Methods
- **Would settle it:** the laser power used for the maps and a WSe2 power series at that position.
- **Summary:** hBN shows no heating; the map power is not stated.

### A-06: zero-bias test excludes parallel conduction

**Check.** With no heating there is no temperature difference to drive any channel, so a flat zero-bias profile cannot test parallel conduction. The relevant test is S6-18 (heating without a flake): the cold Si rises 191 to 196 K while the hot Si reaches 277 K, so parasitic transfer is small but not zero.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: S6, Figs. S6-16 and S6-18
- **Would settle it:** cite S6-18 and include its 5 K cold-side rise in the heat balance.
- **Summary:** The cited test has no driving gradient; S6-18 is the real one.

## Group A summary

- Verdicts: 1 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03, A-04
- Registry changes made in this phase: none
