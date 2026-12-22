# Group D: Transport modelling

### D-01: spin-disorder model form

**Claim (verbatim).** "In the simplest model32,33, polarization reduces the spin-disorder resistivity according to Δ𝜌sd (𝑇, 𝐵) = 𝑓𝜌0 𝑃²(𝑇, 𝐵)" (Results, p. 6, Eq. (2))

**Internal evidence.** Eq. (2) multiplies the whole measured zero-field resistivity rho0(T), which changes about 75-fold between 2 and 20 K (9.8 to 0.13 ohm cm), by one constant f = -0.745.

**Literature.** Yosida finds the magnetoresistance approximately proportional to M squared [C-001]. Wysocki et al. state the mean-field form rho_mag = rho0[1 - M^2/S(S+1)], with rho0 set by the exchange coupling, and that it is constant above Tc [C-002]. There rho0 is the magnetic part, independent of T in a paramagnet, not the total measured resistivity.

**Alternatives.** A multiplicative effect of polarization on activated or hopping transport (band splitting, mobility-edge shift, magnetic polarons) could scale with total resistivity, but it is a different mechanism from spin-disorder scattering and is not discussed.

**Standard practice.** The magnetic fraction of the resistivity should be established before f is interpreted (P-18).

**Strongest reading.** A P^2 term is a standard phenomenological form; its use as a fraction of the total resistivity is an assumption.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (2), Fig. 3a; C-001; C-002
- **Would settle it:** A decomposition of rho(T) into a constant magnetic term and the rest, with Eq. (2) applied only to the magnetic term.
- **Summary:** The cited theory supports a P^2 reduction of the spin-disorder term, not one scaled by the total resistivity.

### D-02: model captures peak

**Claim (verbatim).** "Despite its simplicity, the model captures the unusual peak behavior" (Results, p. 6, Fig. 3d; Abstract)

**Internal evidence.** With f = -0.745, g = 4.0 and 2.8, Eq. (3) has its minimum at 8.47 K with value -33.4% (recomputed). The amplitude is fitted; the peak temperature follows from g and B. But the same Eq. (2) predicts at 8 K, 10 T a change of -65% for B//c and -51% for B//ab, against measured -27.5% and +1.5%. The ratio agrees only because two large errors offset. At 2 K the model gives 0% at 10 T against -10.6%, and at 20 K -14% against -3.4% (the paper notes end-temperature deviations).

**Literature.** No external source is needed.

**Alternatives.** Any quantity formed from tanh^2 at two different g values has a maximum at intermediate T, so the peak alone does not identify the mechanism.

**Standard practice.** The primary curves must be compared with the model (P-14). The supplement does so for a different model (D-05).

**Strongest reading.** The difference of two squared Brillouin functions has a maximum near the temperature of the measured one.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b, 3d, Fig. S3-1
- **Would settle it:** A model that reproduces rho(B) for both orientations, not only their ratio.
- **Summary:** The ratio curve peaks correctly but the resistivities behind it are far from the data.

### D-03: predicted minimum temperature

**Check.** Eq. (3) with the quoted g values gives a minimum at 8.47 K. The experimental minimum is sampled only at 6, 8, 10 K. See D-02 and D-05 for what this agreement does and does not show.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (3), Fig. 3d
- **Summary:** Recomputed minimum is 8.47 K.

### D-04: T and field evolution reproduced

**Claim (verbatim).** "the observed evolution of the AMR with temperature and magnetic field is qualitatively reproduced by a model of anisotropic magnetic-field-induced polarization" (Introduction, p. 2)

**Internal evidence.** At 8 K Eq. (3) follows the field dependence well (-19.7% computed against about -19% measured at 5 T). At 2 K it gives -32% at 2 T falling to 0% at 10 T, while the data grow to about -13% near 6 T and are about -11% at 10 T. Fig. S3-1h shows the supplementary model peaking at 4 to 5 K against 8 K in the data.

**Literature.** No external source is needed.

**Alternatives.** As for D-02.

**Standard practice.** Model and data should be overlaid versus B.

**Strongest reading.** The sign, and the growth with field near and above 8 K.

**Defence pass.** The wording is 'qualitatively', and the paper states deviations at the lowest and highest temperatures (pp. 6-7) and in Note S3 (p. 15). That disclosure is about the temperature curve at 10 T and the S3 fit; it does not show that Eq. (3) has the opposite field trend at 2 K (falling to zero where the data stay near -10%). The claim covers field as well as temperature, so it has to be narrowed: Major stands.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S3-1a, S3-1h
- **Would settle it:** Measured and modelled r_AMR(B) at each temperature, plotted together.
- **Summary:** Field dependence is reproduced near 8 K but not at low temperature.

### D-05: supplementary fit captures features

**Claim (verbatim).** "The model qualitatively captures key features of the observed AMR, including its large negative magnitude and pronounced enhancement at intermediate temperatures." (Supplementary Note S3, p. 15)

**Internal evidence.** Recomputed from alpha = -0.180 and the listed beta: r_AMR at 10 T is -17, -17, -29, -26, -21, -17, -3% at 2, 3, 4, 6, 8, 10, 20 K, against -11, -12, -21, -31, -33, -30, -3%. The fitted maximum is at 4 K. At 8 K the B//c curve ends at 1.72 ohm cm against 1.48 measured, and B//ab curves at 2 to 4 K miss by up to about 1.1 ohm cm. beta_c sits at its bound of zero at 6, 8, 10 K. The paper states the systematic residuals.

**Literature.** No external source is needed.

**Alternatives.** Negative MR beyond the P^2 term along c.

**Standard practice.** Report residuals and whether bounds are active.

**Strongest reading.** A negative anisotropy of the right order that is largest at low to intermediate temperature.

**Defence pass.** The claim is qualitative, and it is literally borne out in sign and size (about -29% at 4 K, -21% at 8 K). Note S3 (p. 15) itself states that the free orbital terms and systematic residuals preclude a unique assignment and that individual curves deviate, so no conclusion rests on more than 'consistent with a contribution'. What the note does not say is that the fitted maximum sits at 4 K instead of 8 K; that calls for a caveat only. Severity lowered from Major to Minor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (S3.1), Fig. S3-1a-h
- **Would settle it:** A physically constrained fit with residuals and parameter uncertainties.
- **Summary:** The fit has the sign and size roughly but peaks near 4 K, not 8 K.

### D-06: extra transport contributions

**Check.** Fig. 3d shows gaps of about 10 points at 2 to 4 K and at 20 K. The claim understates the problem (see D-02) but is correct.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Summary:** The deviations are real; the model is incomplete.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
