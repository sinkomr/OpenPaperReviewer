# Group E: Mechanism

### E-01: overlap with reflectance

**Claim (verbatim).** "This fast decay of ∆I is in excellent overlap with the fast component of the ∆R" (p. 6)

**Internal evidence.** Supp. Fig. 5 has three or four ΔI points in the fast window (0.4 to about 0.9 ps), on an axis scaled independently of ΔR, at different fluence (0.16 against 0.42 mJ/cm2). ΔR reaches its minimum near 1.3 ps, after ΔI has flattened. Plot colours are the reverse of the caption.

**Literature.** Not needed.

**Alternatives.** Any two signals falling over about 1 ps can be overlaid with free scales.

**Standard practice.** Fit both with stated time constants and uncertainties (P-5).

**Strongest reading.** Both signals change on a sub-ps to ps scale.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supp. Fig. 5
- **Would settle it:** Fitted time constants of both at matched fluence.
- **Summary:** Overlay with free scales and few points.

### E-02: origin in hot carriers

**Claim (verbatim).** "This comparison suggests that the ∆I in the TCI sample mostly originates from hot carrier relaxation and diffusion." (p. 6)

**Internal evidence.** The argument is the overlay (E-01) and the absence of a slow ΔI component.

**Literature.** Refs 44 to 46 [C-003, C-004, C-005] concern electron dynamics measured by photoemission in other materials; they do not connect a tunnelling correlation current to carrier diffusion.

**Alternatives.** Thermionic or multiphoton photoemission across the junction, transient surface photovoltage, hot-electron-temperature effects on tunnelling, or pulse overlap would all decay fast. An order-of-magnitude check: 5 pA averaged over the 2 µs pair period is 1.0e-17 C, about 60 electrons per pulse pair; if delivered within about 1 ps (the Fig. 2b picture) the current in that window is about 10 µA, against a static 200 pA at 75 mV. A nonlinear emission process or a much longer-lived current would be needed; the paper does not say which.

**Standard practice.** Bias-off, tip-retraction or height dependence, and comparison with multiphoton photoemission (P-4, P-11).

**Strongest reading.** ΔI reflects some process that is fast on the scale of 1 ps.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Supp. Fig. 5; Fig. 2; C-003
- **Would settle it:** ΔI against tip height and bias through zero, and against delay through zero.
- **Summary:** A shared sub-ps decay does not identify diffusion.

### E-03: 0.6 ps in sister material

**Claim (verbatim).** "the relaxation of the energetic carrier from high to intermediate energy (process of Fig. 5b) is known to be ≈0.6 ps in a sister material Bi2Se3" (p. 6)

**Internal evidence.** Imported value.

**Literature.** Sobota et al. [C-003, C-004] report about 0.7 ps for electrons to fill the conduction band and surface state of p-type Bi2Se3, by phonon-mediated scattering. The 0.6 ps electron-electron stage is from Hedayat et al. on Bi2Te3 [C-005]. None reports holes.

**Alternatives.** Not applicable.

**Standard practice.** Cite the quantity measured in the material named.

**Strongest reading.** Electrons redistribute to surface states in about 0.6 to 0.7 ps in Bi2Te3 and Bi2Se3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003; C-004; C-005
- **Would settle it:** A hole-dynamics measurement in (Pb,Sn)Se.
- **Summary:** Sources are electron dynamics, partly in Bi2Te3.

### E-04: bottleneck at valence-band top

**Claim (verbatim).** "These process tends to last long (~10 ps) due to bottle-necked density of states (DOS) at the bulk VBM" (p. 6)

**Internal evidence.** Imported.

**Literature.** The long-lived population in Sobota et al. [C-003, C-004] is electrons bottlenecked at the conduction-band edge by the bulk gap; Hedayat et al. [C-005] discuss electron-hole recombination of surface and bulk states. None reports a hole bottleneck at the valence-band maximum.

**Alternatives.** Not applicable.

**Standard practice.** As E-03.

**Strongest reading.** Slow (several ps) electron populations exist in Bi2Se3-type insulators.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003; C-004
- **Would settle it:** A source measuring holes at the valence-band top.
- **Summary:** Cited sources show a conduction-band electron bottleneck.

### E-05: proposed diffusion mechanism

**Claim (verbatim).** "Based on the band structure, we propose bulk-to-boundary photo-excited carrier diffusion as a possible mechanism of enhancement." (Abstract)

**Internal evidence.** No calculation, rate estimate or measurement of carrier transport is given. The model gives no sign or size for ΔI (B-02), does not address the suppression at +40 mV (D-05) or the even-step contrast (D-04), and asserts that electrons cause no cancelling diffusion. The time comparison uses 0.6 ps for electrons elsewhere against a decay here of about 0.2 ps (C-05).

**Literature.** Refs 44 to 46 [C-003, C-004, C-005] do not report hole transfer (E-03, E-04).

**Alternatives.** Static edge LDOS changing the local nonlinearity; surface photovoltage or photoemission current locally modified at steps.

**Standard practice.** A model that predicts bias, delay and fluence dependence and can fail (P-4, P-6).

**Strongest reading.** Ultrafast carrier redistribution near the surface is one candidate; the specific hole-diffusion account is an untested hypothesis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; pp. 6-7; C-003
- **Would settle it:** A rate or transport model reproducing sign, bias dependence and even/odd results.
- **Summary:** Offered as possible, but untested and not matching several observations.

### E-06: polarization points to edge DOS

**Claim (verbatim).** "suggesting that the enhancement originates from a factor independent to the polarization, such as extra DOS on the edge." (p. 7)

**Internal evidence.** Polarization independence of the ratio is shown (B-04, B-06).

**Literature.** Not needed.

**Alternatives.** Anything that multiplies ΔI locally and does not depend on polarization, including tip height, tip shape or any step-localized LDOS.

**Standard practice.** As D-04.

**Strongest reading.** The enhancement factor does not depend on polarization; this does not identify it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supp. Figs. 6, 7
- **Would settle it:** A measurement that varies edge DOS alone.
- **Summary:** Independence does not single out edge DOS.

## Group E summary

- Verdicts: 0 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Registry changes made in this phase: none
