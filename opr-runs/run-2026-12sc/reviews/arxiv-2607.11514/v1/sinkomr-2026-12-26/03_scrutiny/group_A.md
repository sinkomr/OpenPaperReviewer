# Group A: Context, device and model

### A-01: PALEA and the 15% figure

**Check.** The paper gives no citation for this sentence. In Marxer et al. 2025 [C-001], which introduces PALEA, the CZ budget of one device has leakage 1e-4 against incoherent error 6.2e-4: 1e-4/7.2e-4 = 14% of the source's summed budget (15% of its measured CZ error, 6.5e-4). That is leakage to second excited states of the qubits in one optimised device; the sentence does not say which mechanism, device or budget, and 'down to' reads as a general floor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; paper: Sec. I
- **Would settle it:** Cite the source and state that it is one device budget.
- **Summary:** The number matches one device in the source, which is not cited for it and is not a general limit.

### A-02: Incoherent share up to 30%

**Check.** In [C-001] the incoherent CZ error is 6.2e-4 against an identity-gate floor of 4.1e-4, a difference of 2.1e-4, or 29% of the 7.2e-4 sum (32% of the measured CZ error, 6.5e-4). The source attributes it to the coupler's shorter lifetime through hybridisation in a well-optimised device. It does not report insufficient control of state composition, or 30% as an upper bound.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** Restate as the single-device figure.
- **Summary:** The source shows about 29-32% extra incoherent error from coupler hybridisation in one optimised device, not an 'up to' bound from poor control.

### A-03: Dressing as spatial delocalisation

**Check.** The statement follows from the paper's Eq. (1): a dressed state has weight on the bare states of several elements. Reference [26] (Niu et al.) [C-005] is about low-loss cable interconnects; it uses eigenmodes shared between qubits and a cable mode but does not discuss this notion (see 04_references/ref_26.md).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from Eq. (1); the cited work is only loosely related.

### A-04: Flux-tunable ranges

**Check.** Charge-basis diagonalisation of one transmon with EC = 0.285 GHz and the quoted EJ, Ej gives fQ = 2.855 to 5.307 GHz and fC = 2.855 to 5.184 GHz. The maxima agree. The minima do not (quoted 2.821 and 2.834 GHz), and both must be equal because |Ej - EJ| = 4.4 GHz for both. Rounding EJ to 0.1 GHz moves the minimum by up to about 35 MHz, which would explain this.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II, p.2
- **Would settle it:** Quote the Josephson energies to more digits.
- **Summary:** Maxima reproduce; minima differ by 20-35 MHz from the quoted parameters, probably through rounding.

### A-05: Origin of the parameters

**Check.** No spectra used for the extraction, fitting procedure, number of free parameters or uncertainties are given, although couplings are quoted to 1 kHz (gQ-bus = 0.234 MHz) (P-3, P-7).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II, p.2
- **Would settle it:** The fit procedure, the data entering it and the parameter covariance.
- **Summary:** The extraction procedure and its data are not shown.

### A-06: Verification of the Hamiltonian

**Check.** Figs. 2 and 3a show the model following the data. Because the parameters were themselves extracted from spectroscopy of this sample (A-05), and it is not said which data were used, the comparison shows that the model can describe the data, not that it predicts independent data (P-18). No residuals or goodness of fit are given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II, p.2; Figs. 2, 3a
- **Would settle it:** State which data fixed each parameter and show residuals on the others.
- **Summary:** Shows a consistent fit; independence of the test is not established.

## Group A summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
