# Group C

### C-01: R0 sign change

**Check.** The inset of Fig. 3(b) crosses zero between the 100 K and 125 K points, which the wording 'through ∼125 K' covers approximately.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The sign change is visible in the inset.

### C-02: carrier density

**Check.** n = 1/(R0 e) = 1/(4.32×10^-10 m³/C × 1.602×10^-19 C) = 1.445×10^28 m^-3. Correct. The paper itself notes multiband behaviour, so this is an effective number only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The single-carrier value recomputes.

### C-03: low-field nonlinearity indicates AHE

**Check.** Fig. 3(b) shows a step saturating near 1 T and linear behaviour above. Two-band ordinary Hall effect (R0 changes sign) and a minor magnetic phase are not excluded by a measurement, but the wording is 'indicative'.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The saturating low-field step is the usual signature of an anomalous Hall term.

### C-04: ρAHE is nonmonotonic

**Claim (verbatim).** "Our results reveal a pronounced nonmonotonic temperature evolution of the ρAHE"

**Internal evidence.** Fig. 4(a): 0.033 (5 K), 0.111 (175 K), 0.037 µΩ cm (275 K); Fig. 3(b) intercepts agree in size.

**Literature.** None needed beyond the data.

**Alternatives.** An extraction artefact from multiband curvature above 1 T is possible in principle; the high-field data in Fig. 3(b) are linear to the eye.

**Standard practice.** The zero-field intercept method is standard; no uncertainty or fit window is given (P-2, P-4), and one film is shown.

**Strongest reading.** The extracted anomalous Hall term rises and falls by a factor of about three.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(b), Fig. 4(a)
- **Summary:** The rise and fall is far larger than any plausible extraction error.

### C-05: σAHE nonmonotonic, σxx monotonic

**Claim (verbatim).** "The anomalous Hall conductivity (AHC) exhibits a pronounced nonmonotonic temperature dependence, despite the monotonic evolution of longitudinal conductivity."

**Internal evidence.** σ = ρAHE/ρxx² recomputes: 0.111/101.5² gives 10.8 S/cm at 175 K; 0.0128/126.4² gives 0.80 S/cm at 300 K; 0.033/78² gives 5.4 S/cm at 5 K. σxx falls monotonically with T.

**Literature.** No outside source needed.

**Alternatives.** As C-04.

**Standard practice.** No error bars (P-2); the 100-175 K plateau (10.65-10.85) has no resolvable maximum.

**Strongest reading.** A broad dome in σAHE(T) with a monotonic σxx.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(c,d)
- **Summary:** Recomputed conductivities reproduce the dome.

### C-06: breakdown of conventional scaling

**Claim (verbatim).** "This behaviour is accompanied by a breakdown of conventional anomalous Hall effect scaling."

**Internal evidence.** ρAHE rises then falls as ρxx increases (Fig. 4b). A single αρ + βρ² curve through the origin with a maximum at 101 µΩ cm would be symmetric about it and vanish near 203 µΩ cm, unlike the data at 126 µΩ cm.

**Literature.** The conventional relation [C-008] was established where scattering alone changes with T and separates the residual resistivity. Here M and, by the paper's own account, the spin structure change with T.

**Alternatives.** The departure needs no new scattering physics: any T dependence of the intrinsic term produces it.

**Standard practice.** A multivariable analysis with ρxx0 (P-9) is absent.

**Strongest reading.** A single pair of constant coefficients in Eq. (6) cannot describe the data.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b); C-008
- **Summary:** Eq. (6) with constant coefficients visibly cannot follow a non-monotonic ρAHE(ρxx).

### C-07: two branches with sign reversal

**Claim (verbatim).** "The corresponding fitting parameters, summarized in Table II, are distinctly different, including a sign reversal of both α and β in the low and high temperature regimes."

**Internal evidence.** Table II reproduces the drawn curves (low branch 0.050 µΩ cm at 78, 0.114 at 101.5; high branch 0.069 at 116). The low-T curve sits about 50% above the 5 K point and misses the curvature below 85 µΩ cm.

**Literature.** [C-008] assigns physical meaning to coefficients only when the anomalous response is otherwise T-independent.

**Alternatives.** Opposite-sign coefficients are what a polynomial gives when forced through a branch whose slope is set by a changing magnetic state.

**Standard practice.** No residuals or fit-range test (P-9).

**Strongest reading.** The fits are empirical parametrizations; their coefficients are not skew or intrinsic contributions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(b), Table II; C-008
- **Would settle it:** State that α and β are not physical here, or fit a model with a T-dependent intrinsic term.
- **Summary:** The numbers reproduce the curves, but the low-temperature fit is poor and the coefficients carry no mechanism.

## Group C summary

- Verdicts: 6 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-05
- Registry changes made in this phase: none
