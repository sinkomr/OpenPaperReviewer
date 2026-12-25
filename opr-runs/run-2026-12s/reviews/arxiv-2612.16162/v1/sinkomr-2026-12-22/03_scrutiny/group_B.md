# Group B: Analysis model

### B-01: LKT reproduces the LF spectra

**Claim (verbatim).** "the observed LF-µSR time spectra are well reproduced by the Lorentzian Kubo-Toyabe (LKT) function" (Sec. IV)

**Internal evidence.** Fig. 2 shows one sample at one temperature (PBL-P, 160 K), four longitudinal fields; the curves follow the points by eye. No χ², residuals or other samples are given. The fit also contains a constant and an exponential radical term (Eq. 12).

**Literature.** Benchmark for Kubo–Toyabe field-decoupling analysis: C-006 (abstract).

**Alternatives.** A stretched exponential or two exponentials might describe such curves as well; not compared.

**Standard practice.** χ² per temperature and sample (P-15, P-16).

**Strongest reading.** At 160 K for PBL-P the model describes the data by eye.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Would settle it:** reduced χ² and residuals for all samples and temperatures.
- **Summary:** Shown for one sample and temperature, without a goodness-of-fit figure.

### B-02: Effective-parameter model

**Claim (verbatim).** "A practical solution to this problem has been provided by using … as an approximation of … (with Λeff and νeff being the effective parameters) and deriving the analytical relationship between the parameters of the two spin relaxation functions [9]" (Sec. IV)

**Internal evidence.** Eqs. 5 and 6 are written down and then extended to a sum of processes. The exponent e^(−νm) needs a time unit, which is not stated; reading ν in μs⁻¹ reproduces the dashed curves of Fig. 3b from Table III (Topic 3 of `05_methods.md`).

**Literature.** Ref. [9] (C-002, full text of v3, a single-author preprint) develops the relations for ion diffusion with the Gaussian Kubo–Toyabe function, one fluctuating process plus muon hopping, checks them against Gaussian simulations and reanalysed literature data, and in its supplement also applies them to Lorentzian linewidth parameters of one published hydride dataset. No simulation test with a Lorentzian line shape or with several processes was found.

**Alternatives.** The effective parameters may not map onto microscopic rates when the line shape is Lorentzian and several processes are summed.

**Standard practice.** A simulation test for the line shape and number of modes used (P-18).

**Strongest reading.** A single-mode Gaussian version of the approximation has been tested by simulation; its multi-mode use here has not, and the Lorentzian use rests on one empirical application.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV, Eqs. 5, 6; C-002
- **Would settle it:** simulate spectra with a Lorentzian field distribution and two or three processes, fit them as here, and recover the inputs.
- **Summary:** The cited validation does not cover the form used here.

### B-03: Assignment of E and JG processes

**Claim (verbatim).** "we presumed that the process with the activation energy close to 0.118 eV (2.69 kcal/mol) corresponds to the E process known for cis-PB [3, 6], and that all modes exhibiting activation energies greater than this value originate from the JG process" (Sec. V)

**Internal evidence.** Stated as a presumption. In the νeff fit the "E" mode has E0 = 0.051–0.076 eV (Table III), far from 0.118 eV, and is called E anyway.

**Literature.** C-001 gives 2.84 and 2.55 kcal/mol (0.123 and 0.111 eV, mean 0.117 eV) for two radical components in high-cis PB, so 0.118 eV is supported as an E-process value. C-004 (abstract) supports that a slow β or JG process is seen in polybutadiene, but not that every mode above 0.118 eV is JG.

**Alternatives.** α relaxation, muon motion, or an artefact of the fit could also give higher-energy terms.

**Standard practice.** A test of the assignment against a second observable (P-6).

**Strongest reading.** 0.118 eV is a literature E-process energy; the rest is a labelling convention.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. V, Table III; C-001; C-004
- **Would settle it:** independent dielectric or neutron data on these four samples showing where the β relaxation lies.
- **Summary:** The division into E and JG is assumed, not shown.

### B-04: Necessity of the EA autocorrelation

**Claim (verbatim).** "it is essential to take EA-type autocorrelation functions into account when investigating local molecular dynamics using µSR" (Introduction)

**Internal evidence.** No analysis without it is shown for comparison.

**Literature.** C-002 shows for simulated ion diffusion that standard Kubo–Toyabe parameters mislead when only part of the field fluctuates; not for polymers.

**Alternatives.** A standard dynamical Kubo–Toyabe fit might lead to the same Mn trends.

**Standard practice.** Side-by-side analysis (P-5).

**Strongest reading.** It can matter when part of the local field is static.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Introduction; C-002
- **Would settle it:** the same data analysed both ways.
- **Summary:** No comparison shows it is essential here.

## Group B summary

- Verdicts: 0 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03
- Registry changes made in this phase: none
