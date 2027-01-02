# Scrutiny, group E: Universality and significance

### E-01: Collapse onto a master curve

**Claim (verbatim).** "After applying a universal scaling, both our data and previous measurements collapse onto a master curve" (Abstract; Fig. 3)

**Internal evidence.** Fig. 3 and p. 4 say the data "fall onto two branches". Each chloride salt is divided by a D fitted from its own data, so their vertical agreement is built in; only the shape is tested. Without that division the fitted constants differ by 1.6× (KCl/CaCl2). Below about 2.5 K points span roughly 0.4–1.0 /K. Literature NaCl [9] scatters by about a factor of two at fixed temperature. How literature points were normalised (which D, which Gi) is not stated, and the ordinate itself is inconsistent (E-03).

**Literature.** Light et al. measured migration rates from −2 to −32 °C (abstract) [C-007]; values not checked against Fig. 3. Hoekstra et al. (abstract) [C-006] do not give the numbers.

**Alternatives.** Collapse of same-shaped curves after a per-salt fitted factor would occur for any mechanism giving roughly 1/ΔT.

**Standard practice.** State the normalisation of every series and use independent D (P-10, P-21).

**Strongest reading.** NaCl, KCl and CaCl2 share a temperature dependence that several literature points resemble; not all data lie on one curve.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3; p. 4; C-007
- **Would settle it:** A figure using independently known D and stated gradients for literature data.
- **Summary:** Chlorides and some literature points share a band after fitting one D per salt; MgSO4 and NaCl of ref. [2] form a second branch, and near-front data scatter.

### E-02: Generality across solutes

**Claim (verbatim).** "The same diffusion-limited scaling captures the migration dynamics of many different solutes in ice, regardless of their phase diagrams and transport properties." (p. 5)

**Internal evidence.** Four salts were tested, not many, and MgSO4 does not follow (C-05; the paper notes the faster decay). "Regardless of their phase diagrams" is not tested: the model needs a liquid on the liquidus. MgSO4 equilibrium brine ends at 3.86 K below T0 and KCl at 10.74 K [C-001]; 73 of 121 MgSO4 and 72 of 251 KCl points lie beyond.

**Literature.** As above.

**Alternatives.** Precipitation or supercooling may control MgSO4.

**Standard practice.** Discuss phase diagrams (P-24).

**Strongest reading.** An approximate common temperature dependence for NaCl, KCl and CaCl2 inclusions.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6d; Fig. 3; C-001
- **Would settle it:** MgSO4 runs confined to T0−T < 3.9 K, and a check for precipitates.
- **Summary:** It holds approximately for three chloride salts; the fourth, MgSO4, departs, and data there extend far below its eutectic.

### E-03: Ordinate of Fig. 3

**Claim (verbatim).** "Mean normalised velocity vb /(Gi D) (1/K) as a function of T0 − T (K) for NaCl, KCl, CaCl2 and MgSO4 . D is the diffusivity fitted independently for each salt" (Fig. 3 caption)

**Internal evidence.** Markers of Figs. 3 and 6 were extracted from the PDF drawing commands and matched at equal T0−T. The divisor that turns Fig. 6 (v/Gi) into Fig. 3 is 619 (KCl), 461 (NaCl), 349 (CaCl2) and 156 (MgSO4) µm²/s, against Table I's 316, 241, 196 and 86: ratios 1.96, 1.91, 1.78, 1.81. Visual check for NaCl at 10 K: Fig. 6b reads about 59 µm²/(s·K); 59/241 = 0.24 /K; Fig. 3 shows about 0.13 /K. Equivalently, Eq. (1) with these D requires ordinate × (T0−T) = A_λ² = 2.47 (chlorides); the figure gives about 1.3.

**Literature.** Not needed.

**Alternatives.** A different set of D, or a different gradient, was used to draw Fig. 3. Because literature points are compared on this axis, their agreement depends on which normalisation they received, which is not stated.

**Standard practice.** One consistent set of constants (P-15).

**Strongest reading.** The shapes in Fig. 3 are those of the data; the ordinate is not v_b/(Gi D) with the tabulated D. The four factors agree within 10%, so the mutual agreement of the new data is hardly affected; what is exposed is the comparison with literature points, whose normalisation is not stated.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3; Fig. 6; Table I
- **Would settle it:** The script that draws Fig. 3, including the treatment of literature points.
- **Summary:** Point for point, Fig. 3 equals the Fig. 6 values divided by 1.8–2.0 times the Table I diffusivity, not by that diffusivity.

### E-04: Spherical inclusions and the second branch

**Claim (verbatim).** "we note that the secondary branch coincides with experiments in which migrating inclusions are spherical, a configuration which could break the uni-dimensionality of solute fluxes" (p. 4)

**Internal evidence.** Only KCl inclusions are shown (Fig. 1). The spherical formula is assigned to MgSO4 by assumption.

**Literature.** The shape reported in [2] could not be checked: only its abstract was read [C-006].

**Alternatives.** Precipitation below the eutectic (E-02); for [2], a different temperature or gradient calibration.

**Standard practice.** Aspect ratios per salt (P-7).

**Strongest reading.** A hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; Methods 7.1
- **Would settle it:** Aspect-ratio distributions for MgSO4 and the shapes reported in [2].
- **Summary:** No inclusion shapes are reported for MgSO4 or for the literature NaCl experiment; the statement is offered as a possibility.

### E-05: Applicability to real seawater

**Claim (verbatim).** "showing the applicability of our approach to inclusions formed during freezing of real seawater." (p. 5)

**Internal evidence.** Methods 1.1 lists single salts with sulforhodamine B. No mixture, seawater or natural-ice experiment of this work appears.

**Literature.** Ref. [9] reports migration rates from a laboratory experiment (abstract) [C-007]; whether its sample was ice frozen from seawater could not be checked. Fig. 3 labels its points NaCl, and they carry the problems of E-01 and E-03.

**Alternatives.** Multi-salt brine has coupled diffusion, sequential precipitation (hydrohalite near −23 °C) and organics.

**Standard practice.** Test a seawater or artificial-seawater sample (P-12).

**Strongest reading.** Single-salt model brines behave similarly for three chlorides.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 1–5; Methods 1.1
- **Would settle it:** The same measurement on artificial seawater.
- **Summary:** No seawater or mixed-salt sample was measured; only single-salt solutions with dye.

### E-06: Predictions for sea ice

**Claim (verbatim).** "allowing for predictions of brine migration in sea ice knowing the temperature gradients over the year." (p. 5)

**Internal evidence.** v_b ∝ Gi/(T0−T) is supported approximately for three chlorides. Natural gradients are far below the 15–35 K/mm imposed here, sea ice also needs the salinity-dependent freezing point in place of T0, and gravity drainage is not studied.

**Literature.** Not checked.

**Alternatives.** None.

**Standard practice.** State the range of validity (P-12).

**Strongest reading.** Rough estimates for isolated inclusions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** A comparison of predicted and measured migration in natural ice.
- **Summary:** The measured scaling allows order-of-magnitude estimates from gradient and temperature; prefactors, gravity, channels and mixed salts are untested.

### E-07: Scarcity of earlier measurements

**Check.** Few measurements exist; one uncited study (Harrison 1965) measured NaCl, KF and KI droplet migration in ice and belongs here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 1; C-004; C-006
- **Summary:** Few measurements exist; one uncited study (Harrison 1965) measured NaCl, KF and KI droplet migration in ice and belongs here.

### E-08: Three orders of magnitude in gradient

**Claim (verbatim).** "The remarkable collapse of data corresponding to the migration of brine inclusions of different salts, and under temperature gradients spanning three orders of magnitude [2, 9], is a direct experimental validation" (p. 4–5)

**Internal evidence.** The paper gives only its own gradients (1.5–3.5e4 K/m, imposed).

**Literature.** The abstracts of [2] and [9] give no gradient values [C-006, C-007].

**Alternatives.** Not applicable.

**Standard practice.** Tabulate literature conditions (P-10).

**Strongest reading.** Literature gradients are likely much smaller; the factor is not verifiable here.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 4–5
- **Would settle it:** The gradient values from refs [2] and [9].
- **Summary:** The gradients of refs [2] and [9] are not stated in the paper, and their full texts could not be opened.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02, E-03, E-04, E-05, E-06, E-07, E-08
- Registry changes made in this phase: none
