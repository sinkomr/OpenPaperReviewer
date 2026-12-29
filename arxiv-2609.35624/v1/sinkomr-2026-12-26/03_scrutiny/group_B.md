# Group B: Temperature dependence of the retrapping current

### B-01: Constant-kappa longitudinal limit rejected

**Claim (verbatim).** "Fitting Ir = C (Thsn − Tbn )1/2 with C and Ths both free parameters decisively rejects the n = 1 constant-kappa longitudinal-conduction limit" (p. 3; Fig. 3; Abstract)

**Internal evidence.** Refit of the 62 markers (vector coordinates from the PDF): n = 1 gives 6.2 % and 6.0 % rms with Ths pinned at the top of the search range; n = 4 gives 1.58 % and 1.32 %, with Ths = 1.304 and 1.314 K, matching the paper.

**Literature.** A constant-kappa, contact-cooled wire is not the expected description of a superconductor, whose electronic thermal conductivity falls steeply below Tc (Ref. 25, not opened).

**Alternatives.** Longitudinal conduction with a BCS-suppressed kappa(T) is a much closer competitor than n = 1: this review's refit with a BRT-form kappa(T), Ths free, gives 2.1 % and 2.0 % rms. So the temperature dependence alone does not exclude longitudinal conduction in general. The paper claims only the constant-kappa rejection here; the length series (D-04) is what excludes contact cooling at 50 um.

**Standard practice.** The competing model should be the physically expected one (P-26, P-8).

**Strongest reading.** As written: constant-kappa conduction does not describe the data.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Refit of the plotted data gives 6 % rms for n = 1 against 1.3-1.6 % for n = 4.

### B-02: n = 4 form follows the data

**Claim (verbatim).** "For two wires of length ℓ = 50 µm and widths W = 0.50 µm and 1.00 µm, over bath temperatures Tb = 0.15 K–1.19 K, Ir follows the interfacial form (Thsn − Tbn )1/2 with n = 4" (Abstract; p. 3; Fig. 3)

**Internal evidence.** Refit: rms 1.58 % and 1.32 % at n = 4; 1.29 % (n = 4.8) and 0.85 % (n = 4.96) with n free. The fitted exponents 4.81(24), 4.96(17) reproduce. n = 3 gives 2.5-2.6 %, n = 6 gives 1.2-1.7 %.

**Literature.** Ref. 18, read as preprint, fits NbN nanowires with n = 4 and reports from simulation that extracting n from such data may be unreliable [C-001].

**Alternatives.** An electron-phonon bottleneck predicts n = 5 for the same form; it is not excluded by the fit (C-06, C-07).

**Standard practice.** Reporting the free-exponent fit, as done, is good practice (P-24).

**Strongest reading.** The data follow a (Ths^n - Tb^n)^1/2 law with n about 4 to 5. The word 'interfacial' names the model, and is judged in C-06.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3; C-001
- **Summary:** The n = 4 form follows the data to 1.3-1.6 % rms; n near 5 does somewhat better, as the paper says.

### B-03: Free-exponent fits

**Check.** A refit of the plotted markers gives 4.80 and 4.96. The uncertainties' method is not stated. rms ranges quoted for n = 5 and n = 4 agree roughly with the refit (0.85-1.31 % and 1.32-1.58 %).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced: 4.80 and 4.96.

### B-04: Fluxes agree between n = 4 and n = 5

**Check.** The areal flux at 0.15 K is the Joule power per area, Ir^2 R_sq/W^2 (about 23 W/m^2), which both fits reproduce. The agreement is therefore built in. It says the measured power is robust, not that a coefficient or mechanism is.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** True, but it follows automatically because both fits pass through the same measured power.

### B-05: Effective cooling coefficient value

**Claim (verbatim).** "An effective cooling coefficient ΣK = 7.9(3) W/(m2 K4 ) describes the data" (Abstract; p. 3; Fig. 4)

**Internal evidence.** With R_sq = 492 ohm/sq, drawn W and Ths = 1.309 K: 0.109^2 uA^2 gives 7.97 and 0.219^2 gives 8.04 W/(m^2 K^4). The quoted (3) is the point-to-point standard deviation; it excludes R_sq, W, Ths and the choice of n, several of which the paper discusses as convention. The 50 um points of the length series (Fig. 5) are 5-7 % lower in Ir than Fig. 2, which would give about 7.1 (see D-06).

**Literature.** Method follows Ref. 18 [C-001].

**Alternatives.** The number is a description of the data under n = 4; its physical meaning is judged in C-06.

**Standard practice.** A combined uncertainty with R_sq and W terms would be expected (P-4).

**Strongest reading.** As written, as an effective coefficient under the stated conventions; treat its accuracy as about 10-20 %, not 4 %.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4; p. 3; C-001
- **Summary:** Recomputed 7.97 and 8.04 W/(m^2 K^4) at 0.15 K under the stated conventions.

### B-06: No resolved temperature or width dependence

**Claim (verbatim).** "with no resolved systematic dependence on temperature or width" (p. 3)

**Internal evidence.** Widths agree (7.90, 7.88). But the free fits give n = 4.81(24) and 4.96(17), 3.4 and 5.6 standard errors from 4, which is a temperature dependence of the n = 4 coefficient. Point-wise values span about -8 % to +6 % around the mean with runs of one sign, hidden by the logarithmic axis of Fig. 4.

**Literature.** Not needed.

**Alternatives.** Current-step quantization contributes to the runs.

**Standard practice.** Residuals on a linear scale (P-23).

**Strongest reading.** No width dependence, and temperature variation of only a few per cent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3; Figs. 3, 4
- **Would settle it:** Residuals of the n = 4 fit on a linear scale.
- **Summary:** Width independence holds; the paper's own free-exponent fits resolve a departure from n = 4.

### B-07: Prefactors as an independent check

**Claim (verbatim).** "The fitted prefactors independently give ΣK = 7.90 W/(m2 K4 ) and 7.88 W/(m2 K4 ) for the two devices" (p. 4)

**Internal evidence.** C^2 R_sq/W^2 is the same relation as the point-by-point formula, applied to the same 62 currents. It checks arithmetic consistency only. It does not test independence of Tb or W beyond what the width ratio already shows.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** An independent check would use other data or another method (P-13).

**Strongest reading.** The two ways of reducing the same data agree.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** An independent measurement, such as noise thermometry or a second die.
- **Summary:** The values are right but come from the same fit of the same data, so they are not independent.

## Group B summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-05
- Registry changes made in this phase: none
