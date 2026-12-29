# Group C

### C-01: Filter does not suppress axion-like features

**Claim (verbatim).** "This guarantees that features similar to an axion halo lineshape do not get suppressed." (Sec. III, p.8)

**Internal evidence.** Fig. 6 and its caption report ≈9 % suppression of extracted g_d by Savitzky-Golay filtering, and the text corrects for it.

**Literature.** Ref. [38] likewise found 7 % attenuation and corrected it [C-008].

**Alternatives.** Not applicable.

**Standard practice.** Quantify attenuation by injection, as done (P-4).

**Strongest reading.** Suppression is small (≈9 %) and corrected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6; C-008
- **Would settle it:** None beyond rewording.
- **Summary:** The paper's own injection test shows 9 % suppression.

### C-02: Threshold choice

**Check.** Θ = SNR_target − Φ⁻¹(0.95) = 5 − 1.645 = 3.355, as in Ref. [61] [C-002] and Ref. [58] [C-001] (P-8).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III; C-001; C-002
- **Summary:** Matches the standard relation.

### C-03: Gaussian model of filtered data

**Check.** Fig. 5 follows the Gaussian over about two decades. Above the threshold there are more points (about 10–15 read from the plot) than the ≈4 expected for ≈1e4 points; candidates are handled by the vetoes (P-7).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Summary:** Core of the distribution is well described.

### C-04: Candidate rejection by field dependence

**Claim (verbatim).** "Using this check, we rejected 8226 of the initial candidates." (Sec. III, p.8)

**Internal evidence.** The paper says injections are meant to guarantee that a signal is not rejected (p.8), and Fig. 6's caption says the analysis steps were applied, but no veto result for injected signals is given. 8484 − 8226 = 258, and the rescan rejects 258, leaving none. The criterion (how much suppression off resonance is required, at what field separation) is not given. The 8484 candidates cannot be compared with expectation because the number of tested points is not stated. The veto's expectation of suppression depends on the lineshape, which is not established (A-11).

**Literature.** Ref. [58] used an analogous field-dependence veto [C-001].

**Alternatives.** A real signal between field points, or near threshold, could fail either veto; no injected signal is reported to have passed them.

**Standard practice.** Run injections through both vetoes and quote detection efficiency (P-3, P-9).

**Strongest reading.** Candidates were removed by two sensible criteria whose false-rejection probability is unknown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III; C-001
- **Would settle it:** Veto criteria and the fraction of threshold-level injected signals that survive them.
- **Summary:** Veto criteria and efficiency are not given, so the 95 % coverage is untested.

### C-05: Injection test

**Claim (verbatim).** "The extracted values of coupling for these synthetic axions agree with the simulation input" (Sec. III, p.8; Fig. 6)

**Internal evidence.** The Savitzky-Golay injections in Fig. 6 span g_d = 1.5e-3 to 5e-3 and the unfiltered ones 5e-3 to 1e-1; they overlap at one value (5e-3: about 5.2e-3 against 4.5e-3). The smallest injection is 3.8 times the claimed limit, 14 times in signal power.

**Literature.** Ref. [61] describes simulated-signal tests of the whole pipeline [C-002].

**Alternatives.** Linearity of the PSD pipeline makes extrapolation plausible for the filter attenuation, but not for threshold and veto efficiency.

**Standard practice.** Inject at the target SNR, many frequencies per coupling, through vetoes (P-9).

**Strongest reading.** For strong signals the extracted coupling tracks the input to within about 10 %, and the 9 % filter loss is stated and corrected (p.8-9, Fig. 6); a linear pipeline should carry this to weaker signals. Veto efficiency is judged under C-04.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Would settle it:** Injections at g_d ≈ 4e-4 with recovery fraction.
- **Summary:** Recovery is shown from 3.8 times the limit upward; the attenuation is stated and corrected, and the untested vetoes are judged under C-04.

### C-06: Conversion of threshold to coupling

**Claim (verbatim).** "we convert the 3.335σ value from the optimally filtered power spectral densities into coupling strengths, following the analysis approach in Refs. [56, 61]" (Sec. III, p.9)

**Internal evidence.** The text converts '3.335σ' (threshold is 3.355σ). The coupling excluded at 95 % is that whose expected SNR is 5, not the threshold value.

**Literature.** Ref. [61] sets Θ = RT − Φ⁻¹(c1) with RT the target SNR [C-002]; Ref. [56], also cited, gives the lineshape and no threshold or confidence prescription that was found [C-005]; Ref. [58] states the 95 % limit corresponds to the 5σ value [C-001].

**Alternatives.** The code may use 5σ and the sentence be wrong; the paper does not show this. Fig. 7 cannot decide it because the absolute conversion is not given.

**Standard practice.** Use the 5σ power (P-8).

**Strongest reading.** If 3.355σ was converted, a signal at the quoted coupling would be flagged only half the time and g_d should be larger by sqrt(5/3.355) = 1.22.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III; C-001; C-002; C-005
- **Would settle it:** The limit formula or code.
- **Summary:** The stated conversion is not the cited method; if done as written, the limit is 22 % too strong. It may be a wording error.

### C-07: Acquisition time per field

**Claim (verbatim).** "At each magnetic field point, calibration measurements were carried out first, followed by 5 min of scan and 5 min of rescan data acquisition … For each probed magnetic field value, 68 blocks of data were acquired." (Sec. III, p.7)

**Internal evidence.** 5 min scan + 5 min rescan = 600 s = 20 blocks of 30 s. 68 blocks = 2040 s = 34 min.

**Literature.** Not needed.

**Alternatives.** 68 might include calibration records or overlapping segments; neither is stated.

**Standard practice.** State integration time per spectrum (P-6).

**Strongest reading.** Each field had either 10 or 34 minutes of data.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III
- **Would settle it:** The integration time entering each spectrum.
- **Summary:** 68 blocks of 30 s is 3.4 times the stated 10 minutes.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-05, C-06
- Registry changes made in this phase: none
