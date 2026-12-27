# Group A: Device, design and background

### A-01: nominal junction stack

**Check.** The stack of Sec. 2 (120 nm Nb, 10 nm Al, 1-2 nm AlOx, 5 nm Al, 50 nm Nb, 200 nm Nb) is described consistently in the text, in the Sec. 3 model (120 nm Nb, 10 and 5 nm Al) and in Fig. 1's caption, and the paper says the thicknesses are "nominal deposition values based on previous calibrations" (p. 5). The claim is about the nominal stack and is stated as such. No measured thickness (TEM, reflectometry) is shown, which matters for B-01 because the gap depends on the Al thickness; that is handled there.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the nominal stack is stated clearly and consistently; actual thicknesses are not shown

### A-02: aluminium gap and pair-breaking frequency

**Check.** Recomputed: Δ = 1.764 k_B T_c = 1.764 × 8.617 × 10^-5 eV/K × 1.2 K = 182 µeV; 2Δ/h = 2 × 182 µeV / 4.136 × 10^-15 eV s = 88 GHz. Both agree with "∆ ∼ 180 µeV" and "∼ 90 GHz", with Fig. 2b (Δ_Al = 182 µeV) and with Ref. [25] (T_c = 1.21 K, Δ_g = 182 µeV, ν_g = 88 GHz) [C-008].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** the values follow from T_c = 1.2 K and BCS and match Ref. [25]

### A-03: dilution-refrigerator cooling power scales as T²

**Check.** The T² scaling of mixing-chamber cooling power at fixed 3He flow is a standard result; the paper states it as an approximation for a fixed circulation rate and says "in principle". Refs. [12] and [13] were not opened. The record of [13] does not match as cited: the DOI resolves to Wikus and Niinikoski, J. Low Temp. Phys. 158, 901-921 (2010), with the same title, where the paper gives "Waele, A.T.A.M.", vol. 164, pp. 179-204 (2011); that is a citation-form error that does not affect the statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** a standard scaling, hedged by the paper; the sources were not opened and one record is miscited

### A-04: prior work of Anferov et al. [22]

**Check.** The abstract of Ref. [22], opened in full in this run, reports "coherence times up to 62 µs" and "reduced quasiparticle sensitivity above 0.16 K" for optically defined Nb trilayer-junction transmons [C-004]. This is what the paper says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** matches the abstract of Ref. [22]

### A-05: prior work of Anferov et al. [5], [23]

**Check.** Ref. [5] reports transmons from 11 to 24 GHz with "coherent behavior above 200 mK" [C-001]. Ref. [23] reports a 72 GHz qubit "cooled to 0.87 K using only 4He" with Rabi oscillations [C-005]. Both statements match.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** matches the abstracts and text of Refs. [5] and [23]

## Group A summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
