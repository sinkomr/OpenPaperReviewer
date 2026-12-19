# Group E: Critical-current oscillations and the effective-medium model

Re-read: Sec. III (pp. 26–34), Eqs. 38–62; Figs. 16–18; the captions "Shown in Ref. [XX]" on pp. 30 and 32 (no figure is present; `pdfimages` lists no image on pp. 25–36). Ref. [23e] read at abstract level (C-001; `04_references/ref_23.md`).

### E-01: Ic(H) central maximum, long tail and oscillations of period ≈ 24 Oe

**Claim (verbatim).** "The critical current I c(H,T) shows a central maximum at low fields, followed by a long tail and small oscillations of period ΔH≈24 Oe" (Abstract)

**Internal evidence.** The Ic(H) diagram on which this rests is not in the paper. It is captioned "Shown in Ref. [XX]: Diagram showing the critical current normalized for I c ( 0 ) =156 mA. This diagram shows oscillations … with period H peri =24 Oe" (p. 32), and the text calls it "figure 26" (p. 31); the PDF has Figs. 1–18 and no image after p. 24. arXiv lists no ancillary files. What is visible: the I–V families (Figs. 16–18) show transition currents that fall with field from about 0.17–0.18 A, which is consistent with a central maximum. But the two 4 K sets disagree by a factor of 3–4 (C-07), and Fig. 17 (0–20 Oe) shows no field dependence at all. The field step of the Ic(H) data is not stated; M(T) runs used steps above 20 Oe (p. 29). Nothing in the visible data shows an oscillation, and a periodic component with ΔH ≈ 24 Oe cannot be judged without the Ic(H) points.

**Literature.** A critical-current peak at H = 0 in 3D Josephson-coupled assemblies of about 10⁶ grains was reported and modelled by the group whose model the paper uses [C-001]; the central maximum itself is therefore expected.

**Alternatives.** If the figure were available, the ordinary explanations to exclude would be: noise and offsets in Ic extraction near the 0.1 µV criterion (C-07); field steps comparable to the period; flux trapping and sweep-direction history (P-29, P-33); aperiodic fluctuations from a few dominant junctions or percolation paths, which a single sweep cannot tell from periodic oscillations (T-QUANTUM-TRANSPORT 3).

**Standard practice.** P-9, P-10, P-28, P-33: raw Ic(H) with field step, repeat sweeps in both directions, and a Fourier transform showing a peak at 1/(24 Oe).

**Note on v1 (not the version reviewed).** In Phase 7 the superseded v1 (arXiv:2610.36482v1, 42 pages) was opened. It contains the diagram as Fig. 26 (p. 37): Ic/Ic0 at 4 K in steps of about 5 Oe, falling from 1 to about 0.3 at 50 Oe, dropping abruptly to about 0.03 at 55 Oe, then scattering between about 0.02 and 0.1 up to 200 Oe, with vertical dotted lines about 24 Oe apart drawn on the model curve. No error bars or repeat sweeps are shown, and the excursions in the tail are of the same size as the point-to-point scatter. This is recorded for whoever revises the paper; the verdict is on v2, where the figure is absent.

**Strongest reading.** Ic at 2–4 K decreases from about 0.17 A at zero field as the field rises to tens of Oe; whether there is a long tail with oscillations cannot be judged from the material supplied.

- **Verdict:** Cannot Evaluate
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 32 caption "Shown in Ref. [XX]" and p. 31 "figure 26" (figure absent); Figs. 16–18
- **Would settle it:** the Ic(H) data points themselves, with field step and sweep direction, from repeated up and down sweeps.

### E-02: ΔH ≈ 24 Oe as a measured period

**Claim (verbatim).** "From this curve (dashed line for the exponent 2), we can estimate a period of oscillation in H ≈ 24 Oe (56)" (Eq. 56, p. 33)

**Internal evidence.** The period is read from the model curve, not from the data: "this curve" is the dashed line of Eq. 55. In Eq. 54, Ic ∝ [1 − sin(ζH)/(ζH)], so the period of the curve is 2π/ζ, fixed by the chosen parameters. With γs ≈ 2.7 (R/λc)(H/H1), R/λc ≈ 1.5 and H1 = 15 Oe (p. 31), ζ = 2.7 × 1.5/15 Oe = 0.27 Oe⁻¹ and 2π/ζ ≈ 23 Oe. So the 24 Oe follows from R/λc and H1. Eq. 48 instead gives ζ ≈ 0.065, which would give a period of about 97 Oe, and R/λ ≈ 1.5 is said to be implied by ζ, while λj ≈ 0.06 cm is then derived from R/λ ≈ 1.5 (Eqs. 50–52); the chain cannot be reproduced and is partly circular (P-16, P-30). H1 = 15 Oe is "measured in the curve M × H (T = 4 K)", a curve not shown.

**Literature.** In the model of Ref. [23e], as the paper presents it, γs depends on the sample size R relative to the macroscopic penetration depth λc [C-001]; the period of the sin γs/γs term is therefore a property of the sample's macroscopic electrodynamics, not something the data were used to measure here.

**Alternatives.** none needed: the issue is the source of the number.

**Standard practice.** T-MODEL-FITTING 6: fixed and derived parameters stated with their sources; the period from the data (e.g. a Fourier transform).

**Strongest reading.** The model curve, with parameters chosen as stated, has a period of about 23–24 Oe.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 33 (Eq. 56 and preceding sentence); Eqs. 46–54 (pp. 31–33)
- **Would settle it:** the period obtained directly from the Ic(H) data, for example by Fourier analysis, with its uncertainty.

### E-03: oscillations vanish exactly at Hc2J = 199.25 Oe

**Claim (verbatim).** "the value of the fieldwhere the oscillations dampen completely is exactly in H c 2 J ( H c 2 J =199,25 Oe)." (p. 32)

**Internal evidence.** Rests on the absent Ic(H) figure. The Ic(H) data are apparently at 4 K (H1 from M×H at 4 K) while Hc2J = 199.25 Oe is the 2 K value; at 3 K the Cu10 sample has Hc2J = 43.9 Oe (Fig. 11), so a 2 K field is not obviously the relevant one.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 32; Fig. 11
- **Would settle it:** the Ic(H) data with the temperature stated, and Hc2J at the same temperature.

### E-04: oscillations due to quantum interference between coupled grains

**Claim (verbatim).** "small oscillations of period ΔH≈24 Oe, attributed to quantum interference between coupled grains." (Abstract)

**Internal evidence.** The interpretation rests on E-01 (data not supplied) and E-02 (period from the model). The paper uses two incompatible pictures: Eqs. 45–55 (Rosenblatt) obtain the oscillation from the surface pseudo-phase γs, which grows with R/λc, a macroscopic sample scale (λj ≈ 0.06 cm, Eq. 52); Eqs. 57–62 then treat the same period as one flux quantum through a single junction area ⟨a⟩ ≈ 8.6 × 10⁻⁹ cm². In a random 3D array, junction areas and orientations vary (the paper says so on p. 27), and interference from individual loops averages out; a single period then needs a reason, which is not given. No dependence of the period on temperature, sample, or field orientation is reported.

**Literature.** The model's source reports, at abstract level, that the main features of the data in 3D point-contact assemblies, "particularly the critical current peak at H=0", are reproduced [C-001]; the abstract does not mention periodic oscillations. Rosenblatt's earlier analysis notes that such systems "possess peculiar quantum interference properties" [C-004].

**Alternatives.** Noise and offset in Ic extraction (C-07); field steps near the period; trapped flux; aperiodic fluctuations of a few strong links; percolating Nb chains [C-006] whose Ic(H) has Fraunhofer-like structure from the narrowest constriction. None is tested.

**Standard practice.** P-7, P-11, P-28, P-32: period compared with the range of areas the microstructure allows, repeated sweeps, and the period's dependence on orientation and temperature.

**Strongest reading.** If the oscillations exist, interference is one possible origin; the paper has not shown the oscillations or excluded ordinary origins.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-01, E-02
- **Basis:** paper: pp. 31–34, Eqs. 45–62; C-001; C-004; C-006
- **Would settle it:** Ic(H) oscillations reproduced in repeated sweeps and samples, with a period that scales as predicted with a varied geometric parameter (e.g. grain spacing or field orientation).

### E-05: the model (Eq. 45/55) fits the data satisfactorily, with excellent agreement

**Claim (verbatim).** "The adjustment performed through equation 55 satisfactorily follows the behavior of our experimental measures." and "The line in Ref. [XX] represents this with excellent agreement between the results." (pp. 32–33)

**Internal evidence.** The fit is not shown (figure absent, E-01). The procedure is described, and it does not test the model: the exponent of Eq. 45 is changed from 1/2 to 2 because "we can see the oscillations of current with the magnetic field in greater amplitude, and this provides a clearer idea of the agreement" (p. 33). An exponent chosen to make the model's oscillations as large as the data's is a free shape parameter, not part of the model. H1 is fixed from an unshown 4 K curve, R/λ is fixed through a chain that cannot be reproduced (E-02), and Ic(0) is set by normalisation. No residuals, goodness of fit or parameter uncertainties are given (P-30). Eq. 45 is printed as "I c(H) = I c(0) = 0.82(…)", so even the form fitted is unclear.

**Literature.** Ref. [23e] states that its model reproduces the zero-field peak of its own data [C-001]; the abstract gives no support for an exponent of 2.

**Alternatives.** Any peaked function with an oscillating factor can be tuned to follow a central peak; agreement of shape with adjustable exponent is not discriminating.

**Standard practice.** T-MODEL-FITTING 4, 6; P-9, P-30.

**Strongest reading.** The authors overlaid Eq. 45 with exponents 1/2 and 2 on their Ic(H) data and judged the agreement visually.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 33 (exponent change), Eqs. 45–55; p. 32 caption "Ref. [XX]"; C-001
- **Would settle it:** the fit with the model's own exponent, all parameters stated with sources, and residuals over the full field range.

### E-06: R/λ ≈ 1.5 is typical for Nb-based granular superconductors

**Claim (verbatim).** "As can be verified, this result R/λc = R/λj ≈ 1.5 is within a value considered to be typical forgranular superconductors (mainly based on Nb grain)." (p. 32)

**Check.** No source or range is given for what is "typical". R is set to half the strip width (0.1 cm), so R/λ is a property of the specimen size; a "typical" value of a specimen-size ratio has no general meaning.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 48–52 (p. 32)
- **Would settle it:** a cited range of R/λc from comparable measurements.

### E-07: at higher fields flux gradients destroy coherence and suppress oscillations

**Claim (verbatim).** "At higher fields, magnetic flux gradients destroy phase coherence and randomize the phase θ of the order parameter ψ = |ψ|eiθ, suppressing the oscillations." (Abstract)

**Internal evidence.** No measurement of flux gradients (for example field profiles, Bean-model fits of M(H), or local probes) is presented, and the suppression itself is in the absent Ic(H) figure. The mechanism is asserted with reference to the model.

**Literature.** The model's source describes random orientation and phase coherence [C-001]; it does not establish this mechanism for these samples.

**Alternatives.** Oscillation amplitude falling with field is also expected from averaging over a distribution of junction areas (a Fraunhofer envelope), from noise floor as Ic decreases, or from field steps.

**Standard practice.** P-7, P-13.

**Strongest reading.** The authors propose that loss of phase coherence at higher field suppresses oscillations.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Abstract, Sec. IV, p. 32 (figure absent); C-001
- **Would settle it:** oscillation amplitude versus field compared with a model of averaging over the measured distribution of junction areas.

### E-08: junction diameter ⟨d⟩ ≈ 1.0475 µm agrees with SEM ⟨d_m⟩ ≈ 1.20 µm

**Claim (verbatim).** "The value for the mean diameter of the joints separating the grains from Nb in Cu matrix ⟨ d ⟩ ≈ 1.0475 μm obtained in equation 62, it's at excellent agreement with the results measured for this distance in the scanning electron microscopy experiments ⟨ d m ⟩ ≈ 1.20 μm." (p. 34)

**Internal evidence.** Arithmetic: Φ0/24 Oe = 8.6 × 10⁻⁹ cm² and d = 2√(a/π) = 1.047 µm, correct (Eq. 61 prints R ≈ 0.52368 × 10⁻⁵ m, i.e. 5.2 µm, a unit slip for 0.52 µm). But: (1) the period comes from the model curve (E-02); (2) a flux-quantum area for a Josephson junction is set by its width times its magnetic thickness (about 2λ plus the barrier), not by the area of a circular contact; (3) the comparison is with d_m, the "distance between grains", which is not a junction diameter, while the SEM grain diameter is ⟨D⟩ = 2.2 µm [C-005]; (4) neither number has an uncertainty, so "excellent agreement" for a 13 % difference has no test.

**Literature.** C-005, Fig. 7: d_m ≈ 1.2 µm "Grains Average Distance", ⟨D⟩ = 2.2 µm.

**Alternatives.** Any length of order 1 µm in the microstructure would "agree" at this level.

**Standard practice.** P-28: period compared with the range of areas allowed by the geometry, with uncertainty.

**Strongest reading.** If one flux quantum per 24 Oe threads a circular area, its diameter is about 1 µm, which is of the order of the microstructure's length scales.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-02
- **Basis:** paper: Eqs. 57–62 (pp. 33–34); A-03; C-005
- **Would settle it:** the period measured from data and compared with the distribution of junction areas estimated from the microstructure and λ.

### E-09: inductive and transport results related "without any change or mathematical adjustment"

**Claim (verbatim).** "here we observed that our results have great reliability because, we can relate the inductive and magnetotransport measurements to explain our results without any change or mathematical adjustment" (p. 30)

**Internal evidence.** The paper's own procedure changes the model's exponent from 1/2 to 2 (p. 33), fixes H1 from an unshown 4 K magnetization curve, and sets R/λ through Eqs. 48–52. These are mathematical adjustments.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 30 vs pp. 32–33 (Eqs. 48–55)
- **Would settle it:** a fit with the model's own form and all parameters fixed from independent measurements.

## Group E summary

- Verdicts: 0 Supported, 0 Partially Supported, 6 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: E-01 (F-01, F-05), E-04 (F-01), E-05 (F-01)
- Registry changes made in this phase: none
