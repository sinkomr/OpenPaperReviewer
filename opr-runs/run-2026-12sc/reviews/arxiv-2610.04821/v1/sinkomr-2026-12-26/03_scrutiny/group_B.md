# Group B: Spectroscopy and device parameters

### B-01: Qubit–resonator coupling seen

**Check.** Fig. 2a shows the flux-periodic anticrossings; the model reproduces them.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** Flux-periodic anticrossings are plain in Fig. 2a.

### B-02: Origin of inner anticrossings

**Claim (verbatim).** "the anti-crossing near the flux-insensitive point seen in Fig. 2 is caused by coupling between the second excited level of the qubit (𝑓𝑓02 ) and the resonator" (Sec. 3, p.6)

**Internal evidence.** Fig. 2c and 3b show the fit. This review finds f02 = 8.079 GHz at Φ/Φ0 = 0.479 with the Table 1 values, and f01 = 3.96 GHz there.

**Literature.** Not dependent on citations.

**Alternatives.** A spurious mode or TLS would not track the flux symmetry and the f02 line of Fig. 3.

**Standard practice.** Adequate (P-18).

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c, Fig. 3b
- **Summary:** The fitted Hamiltonian puts f02 on the resonator near Φ/Φ0 = 0.479.

### B-03: Qubit frequency

**Check.** Visible in Fig. 3a and reproduced by the model to 5 MHz. No uncertainty is given; five digits are not justified in the figure alone.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Line visible near 3.2 GHz; model gives 3.231 GHz.

### B-04: Fitted parameters against design

**Check.** EJ differs by 4 % and α by 8 % from design. The model with these values reproduces the spectra. Without uncertainties, the 8 % in α is not negligible: f01 is very sensitive to it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 1
- **Summary:** EJ within 4 %, α within 9 %; no fit uncertainties.

### B-05: Anharmonicity

**Claim (verbatim).** "The anharmonicity, 𝒜𝒜 , a crucial parameter for the SSFQ, reached a large value of 797 MHz" (Sec. 3, p.7; Abstract; Table 2)

**Internal evidence.** 797 MHz comes from the fit (listed under "Measured"). This review gets 796 MHz from the Table 1 values. Faint lines in Fig. 3a near 3.2 and 7.25 GHz give f02 − 2 f01 of about 0.8 ± 0.1 GHz directly.

**Literature.** Not dependent on citations.

**Alternatives.** A misassigned line: excluded by the agreement of f02 with the inner anticrossings (B-02).

**Standard practice.** No uncertainty and no direct f12 measurement (P-3, P-4). A 2 % change in α moves A by about 50 MHz, but the f02 and f01 lines pin the combination.

**Strongest reading.** As written; read it as a spectroscopic fit value.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3, Table 2
- **Summary:** Reproduced from the fitted Hamiltonian (796 MHz) and visible as f02 − 2 f01 in Fig. 3a.

### B-06: Against design and transmons

**Check.** 797/760 = 1.05; against 200–400 MHz the ratio is 2.0–4.0.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 2, Sec. 1
- **Summary:** 797 against 760 MHz design and 200–400 MHz transmons.

### B-07: Resonator loss tangent

**Claim (verbatim).** "the loss tangent of the TiN resonator on the Si substrate is tan 𝛿𝛿 = 1/𝑄𝑄𝑖𝑖 = 5.764 × 10-5, which is larger than typical values of NbN and TiN resonators" (Sec. 3, p.5-6)

**Internal evidence.** 1/QL = 1/Qi + 1/Qe gives QL = 4310 against 4319 stated (0.2 %). Qi is given at one flux point, power unstated.

**Literature.** [10] 3.7e-6 at single-photon power [C-001]; [24] about 1e-7 for spiral TiN resonators, a different geometry [C-009].

**Alternatives.** Power-dependent TLS loss, radiation or box modes, or leakage to the drive line would all enter 1/Qi.

**Standard practice.** Power dependence and fit plot (P-3).

**Strongest reading.** The resonator has internal loss 5.8e-5 under the unstated conditions, higher than in the cited work.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3; C-001; C-009
- **Would settle it:** Qi against drive power, with the fit shown.
- **Summary:** 1/Qi at an unstated power is total resonator loss, not a substrate loss tangent; it is high against [10], [24].

## Group B summary

- Verdicts: 6 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05
- Registry changes made in this phase: none
