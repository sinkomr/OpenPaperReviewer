# Group D: Transmission extraction

### D-01: Skewness gives effective transmissions

**Claim (verbatim).** "Within the adopted model, the CPR skewness provides a means of extracting effective channel transmissions." (p. 5)

**Internal evidence.** The model is the zero-temperature short-junction sum of Eq. (1) with one gate-independent scale factor, whose value is not given. Because that factor is common to all gates, amplitude as well as skewness constrains τ. L = 500 nm; no ξ is estimated. For a kinetic energy of 0.5 to 2 meV and m* = 0.09 m0 (assumed here), ħv/Δ with Δ = 76 µeV is about 0.4 to 0.8 µm, so L/ξ is of order 1.

**Literature.** Eq. (1) and the step eΔ/ħ require a constriction short against ξ [C-001]. A study of 350 nm Ge junctions, below its estimated ξ of about 900 nm, still found finite-length effects [C-009].

**Alternatives.** Finite length and circuit phase fluctuations change the CPR shape; the paper names thermal occupation and 'mechanisms beyond' transmission but not length.

**Standard practice.** State L/ξ, or fit with a finite-length model and compare. (P-12, P-13, P-2)

**Strongest reading.** The fit gives a phenomenological skewness-and-amplitude parameter that rises as the channel opens.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3, Eq. (1); C-001; C-009
- **Would settle it:** An estimate of L/ξ and a finite-length fit; the fitted scale factor.
- **Summary:** Short-junction model is used without showing it applies; the scale factor is not reported.

### D-02: Unconstrained fits reproduce mode occupation

**Claim (verbatim).** "The unconstrained three-mode fits reproduce the mode occupation inferred independently from normal-state conductance quantization (Fig. 3(d))." (p. 5, Fig. 3d)

**Internal evidence.** The fit caps the number of modes at three (zeros are allowed, so the number of non-zero τ is free up to that cap), sorting by magnitude only labels the values, and a common fitted scale factor links amplitude to the number of open modes. In the vector data of Fig. 3d, τ1 and τ2 coincide to within 0.6 % in 73 of the 89 gate points where both exceed 40 %, and two or all three small values are often equal (for example near -0.48 and -0.475 V). The occupation count does follow the conductance.

**Literature.** Extraction of mode number and transmission from CPR harmonics needs assumptions such as equal transmissions [C-010].

**Alternatives.** With one amplitude scale fitted to all data, the number of non-zero τ can follow the amplitude steps already seen in Fig. 3c, so the agreement is not a separate test.

**Standard practice.** Show fit uncertainties, correlations, and results for two and four modes (P-13). (P-13, P-11)

**Strongest reading.** A fit with at most three modes places one, two and three appreciably non-zero τ on the three plateaus.

**Authors' reply.** The paper says number, ordering and gate dependence were not constrained and notes larger uncertainty for nearly closed modes (p. 5). That answers ordering, not independence: the amplitude data that set the count are those already shown to step with the conductance.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3, p. 5, Fig. 3d
- **Would settle it:** Fit covariance, the same fit with four modes, and the scale factor fixed independently.
- **Summary:** Agreement is not a separate test (capped mode number, common scale), and fitted values are often degenerate.

### D-03: Continuous tuning of individual transmissions

**Claim (verbatim).** "Quantitative analysis of the CPR reveals continuous tuning of individual channel effective transmissions." (Conclusions, p. 6)

**Internal evidence.** Fig. 3d shows the fitted values rising continuously as each mode opens, without uncertainties. The individual values are not shown to be identifiable (D-02) and the model's validity is open (D-01).

**Literature.** Continuous gate tuning of transmission in a few-mode junction is known [C-010].

**Alternatives.** A two-parameter description (number of open modes and one common transmission) may fit as well; not tested.

**Standard practice.** Uncertainties and identifiability (P-13). (P-2, P-10, P-13)

**Strongest reading.** An effective transmission describing the CPR rises continuously with negative gate voltage as modes open.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Would settle it:** Fit uncertainties showing that the three τ are separately constrained.
- **Summary:** Effective tuning is shown; individual channel values are not resolved.

### D-04: Gate tunability near first plateau

**Claim (verbatim).** "In addition, we demonstrate strong gate tunability of the effective transmission near the onset of the first conductance plateau." (Abstract)

**Internal evidence.** τ1 rises from about 50 % to 75 % between about -0.481 and -0.49 V and then stays near 75-80 %. Below about 50 % the amplitude is a few nA and the three sorted values split it among themselves (about 20 % each near -0.477 V), so the start of the rise is not determined. No uncertainty is shown.

**Literature.** Gate-tuned transmission near onset has been reported in an InAs nanowire junction [C-010].

**Alternatives.** Because of the common scale factor the rise can be driven by the amplitude alone, which includes any gate dependence of switching efficiency.

**Standard practice.** Uncertainties near onset, or an independent transmission measurement such as a MAR fit. (P-2, P-12, P-13)

**Strongest reading.** The fitted effective transmission of the first mode rises steeply just past onset, from a value the fit does not resolve to about 0.75.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Would settle it:** τ with uncertainties near onset from a one-mode fit, compared with MAR.
- **Summary:** A rise is shown for a model parameter; its size near onset is not resolved.

### D-05: Transmissions are lower bounds

**Claim (verbatim).** "since the CPR shape can be affected by mechanisms beyond the intrinsic channel transmission, including thermal occupation of excited ABSs, the extracted values should be regarded as lower bounds on the actual channel transmissions." (p. 5)

**Internal evidence.** Mechanisms that only round the CPR would make the fitted τ low. The paper does not show that finite length, degeneracy between modes and the fitted scale factor can only bias τ downward; at base temperature thermal occupation is negligible (C-05).

**Literature.** None cited.

**Alternatives.** Model mismatch can bias in either direction.

**Standard practice.** A bias estimate from simulated data. (P-13, P-14)

**Strongest reading.** Rounding by noise or temperature biases the skewness-derived τ low.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 5
- **Would settle it:** Fits to simulated CPRs including finite length and phase noise.
- **Summary:** A one-sided bias is asserted, not shown.

### D-06: Transmissions above 75 % in all devices

**Claim (verbatim).** "Quantitative analysis of the skewness of the CPR yields transmission probabilities above 75% for each mode consistent with the behavior observed in Fig. 3." (SI S3, p. 13)

**Internal evidence.** Fig. S7d (device B): τ2 is zero over the whole range and τ1 stays below about 70 % except near the most negative gate voltages, where it reaches about 75 %. Fig. S8d (device C): τ2 reaches at most about 70 %. Figs. S6d and 3d have maxima above 75 %.

**Literature.** None.

**Alternatives.** None: these are the paper's own plotted values.

**Standard practice.** Give the maximum per mode and device. (P-7, P-9)

**Strongest reading.** Device A reaches above 75 % in two cooldowns, and device C's first mode does.

**Authors' reply and rating.** SI S3 says only two modes are considered for devices B and C because of the gate range, and the values that fall short are still rising where the range ends (Figs. S7d, S8d). The sentence is wrong as written, but the transmission results of the main text rest on device A (Fig. 3d, repeated in Fig. S6d), so correcting it leaves them standing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S7d; Fig. S8d
- **Would settle it:** A table of fitted maxima per mode, device and cooldown.
- **Summary:** Figs. S7d and S8d show modes that do not exceed 75 %.

### D-07: Stepwise evolution in all data sets

**Claim (verbatim).** "The extracted SQPC switching current exhibits a clear stepwise evolution with gate voltage, closely mirroring the conductance quantization observed in the normal state." (SI S3, p. 13)

**Internal evidence.** Fig. S8c (device C) shows one clear plateau near 5 nA and a second rise. Fig. S6c (device A, second cooldown) is noisy with weak shoulders. Fig. S7c (device B) rises to about 6 nA with no identifiable plateau, although Fig. S3b shows a conductance plateau for that device and cooldown.

**Literature.** None.

**Alternatives.** Noise or a smaller signal in device B could hide a step.

**Standard practice.** Mark the claimed plateaus per data set. (P-7, P-9)

**Strongest reading.** Device C shows a supercurrent plateau, and device A's second cooldown a weaker staircase; device B shows none.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S6c, S7c, S8c, S3b
- **Would settle it:** Higher signal-to-noise data for device B, or the statement limited to devices A and C.
- **Summary:** Device B shows no plateau.

## Group D summary

- Verdicts: 0 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
