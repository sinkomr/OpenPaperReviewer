# Phase 3: Group A, Samples, model and inference

### A-01: S(q) neglected at 1 vol%

**Claim (verbatim).** "At this volume fraction, interactions among the silica nanoparticles were expected to be negligible, and the contribution of the structure factor to 𝐼 (𝑞) was therefore considered to be small15, 16." (Results, p. 3)

**Internal evidence.** No measurement of concentration dependence or of S(q) is shown. The paper's own SAXS data at the same 1 vol% turn down at low q (NP1 about 100 cm^-1 at q = 0.005 1/Å against a form-factor fit of about 180; mixture about 130 against 210; Fig. 3a, c), the signature of S(q) < 1. The salt condition of those SAXS samples is not stated.

**Literature.** Ref. 16 studied concentrated dispersions and reports a low-q structure-factor peak for them [C-006]; its abstract gives no support for S = 1 in a salt-free 1 vol% charged system. Ref. 15 was not opened [C-007]. Gapinski et al. show that in charge-stabilised silica the low-salt osmotic compressibility is low and that S(q) depends strongly on salt [C-005].

**Alternatives.** Calculation (hard-sphere Carnahan-Starling with an effective volume fraction, this review): S(0) = (1-η)^4/(1+4η+4η²-4η³+η^4) gives 0.89 at η = 0.015, 0.67 at 0.05 and 0.53 at 0.08. Assumption: residual counter-ions of a few mM give a Debye length of roughly 5 nm, so that an 11 nm particle behaves like one of radius 18-22 nm (η = 0.05-0.08); at 100 mM the Debye length is about 1 nm (η ≈ 0.015). The estimated ratio S(0, 100 mM)/S(0, 0 mM) is then 1.3-1.7, against about 1.5 observed. It is sensitive to the unmeasured residual ionic strength.

**Standard practice.** A dilution series, or a Hayter-Penfold structure factor fitted to the 0 mM data (P-10).

**Strongest reading.** S(q) = 1 is plausible at 100 mM NaCl (S near 0.9); it is not shown for the salt-free samples.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, c; C-005
- **Would settle it:** SANS of the 0 mM sample at 0.25, 0.5 and 1 vol%: I(q)/φ must coincide if S(q) = 1.
- **Summary:** No evidence that S(q) is 1 for salt-free charged silica; the paper's own low-q downturns suggest it is not.

### A-02: 0 mM mean radius

**Check.** Fig. 1b shows R = 106.5 Å, 3% below 110 Å. The fit departs from the data near q = 0.03-0.05 1/Å, so the ±0.5 Å posterior width understates the uncertainty, but a few-percent agreement with a nominal size survives that.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a, b
- **Summary:** The fitted radius agrees with the nominal value to about 3%.

### A-03: Sampler adequacy

**Check.** E(θ) is flat well before the 10000-step burn-in ends and exchange rates are about 0.7-0.95 (Fig. 1d, e), consistent with 'exceeded 60%'. This shows mixing of one run; it says nothing about model adequacy (see G-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, e
- **Summary:** Trace and exchange rates are consistent with a well-mixed sampler.

### A-04: Framework for comparing models

**Check.** Eqs. (14)-(28) set out a standard evidence-based comparison. Hayashi et al. (2024) demonstrate selection of the number of sphere components on synthetic data and state its limits [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002
- **Summary:** An established method, correctly described in general terms.

### A-05: Conventional fitting and local minima

**Check.** A statement imported by citation. The preprint of ref. 10 says these fitting processes are heuristic and lead to local solutions [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** Ref. 10 says what it is cited for.

### A-06: Program will be released

**Claim (verbatim).** "the Bayesian inference program used in this study will be made publicly available on GitHub." (Introduction, p. 3)

**Internal evidence.** A promise. Ref. 14 reads 'It'll be provided via GitHub', with no address; data are on request only.

**Standard practice.** Priors for the two-component models and the fit q range are not given, so the analysis cannot be rewritten from the text (P-1, P-5).

**Strongest reading.** No code is available for this version.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: ref. 14; Data availability
- **Would settle it:** A repository with code, data and priors.
- **Summary:** No repository exists to check in this version.

## Group A summary

- Verdicts: 4 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
