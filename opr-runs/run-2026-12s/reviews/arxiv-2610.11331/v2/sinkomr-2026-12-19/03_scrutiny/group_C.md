# Group C: Measurements on Au and on the Si series

### C-01: Au residuals are close to white noise

**Check.** Mean DW is 2.15 (median 2.06) over ten spectra; nine of the ten values lie between 1.78 and 2.52, and one (measurement 7) is 3.19 (Fig. S3, 300 dpi), which the paper reports. The fits show no visible undulation in Fig. S4. Ten spectra of one plate is a small sample for "white noise", but the statement is modest.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** mean DW 2.15 on ten Au spectra; one outlier at 3.19 is reported.

### C-02: Au exponent 1.65–2.02, mean 1.84

**Check.** From the 300 dpi crop of Fig. S3: 1.90, 1.88, 1.76, 1.88, 2.02, 1.78, 1.86, 1.77, 1.65, 1.88, range 1.65–2.02, mean 1.84 (± 0.02 reading). Agrees with the text. The standard error of the mean is 0.03, so 1.84 is about five standard errors below Fowler's 2 (C-009, metadata only); the paper calls n an effective exponent, which is how it treats the difference.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** values read from Fig. S3 reproduce range and mean; the offset from 2 is stated.

### C-03: DW below its criterion for PL while NMAE and RMR pass on average

**Claim (verbatim).** "For heavily doped p-type Si, DW fell below its criterion, whereas the means of NMAE and RMR remained within their criteria." (Abstract; Sec. 4.2; Fig. 3 right; Table 2)

**Internal evidence.** Fig. 3 right: all 60 DW values are below about 1.4, and most are 0.3–1.1, so below 1.46 with a wide margin; the linear trend runs 0.79 → 0.51, mean 0.65 (Table 2). Mean NMAE 4.5 % (criterion 5), mean RMR 1.34 (1.7). The main text and SM are consistent with each other: 13 PL spectra have NMAE above 5 %, one has RMR above 1.7, and the remaining 46 passed the data-quality check and all have DW below dL.

**Literature.** none needed.

**Alternatives.** The criteria's own looseness (B-07) affects the NMAE pass; here the mean NMAE equals the Au mean (4.5 %), and PL's NMAE exceeds 5 % in 13 of 60 spectra, so the pass is on the mean only. For DW the margin is large enough that the N-dependence of dL does not matter.

**Standard practice.** An observation from one series of one wafer; no repeat series is shown (P-20), which limits what is claimed about heavily doped p-type Si in general but not the observation as stated.

**Strongest reading.** The claim as written, for this wafer and this series.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3; Table 2; Sec. 4.2
- **Summary:** DW is far below the bound in all 60 PL spectra; the NMAE and RMR means pass.

### C-04: "A breakdown of the single power-law approximation"

**Claim (verbatim).** "These spectra therefore fall into the second row of Table 1: a breakdown of the single power-law approximation." (Sec. 4.2, p. 6)

**Internal evidence.** The statement concerns the adequacy of the single power law, not its cause (Table 1 gives "e.g., overlap of components"). Fig. 4 (left) shows structured residuals, with a systematic undulation of about ± 45 on a yield of about 1200, and the better-fitting model is shown beside it. DW 0.3–1.1 is far below any plausible dL for N between 20 and 49 (dL falls with N; recalled DW tables give about 1.1–1.2 at N = 20–25, not verified). Under the paper's rule, 46 of 60 spectra passed the data-quality check and all of them are below dL, so the second row of Table 1 applies.

**Literature.** C-005, C-007 (metadata only).

**Alternatives.** Serial residual structure could come from the surface changing during the 8 min of one scan (PL's Φ falls by about 0.36 eV after one scan, Table S3), but that is also a failure of the single stationary power-law model, so the "breakdown" in the sense stated stands under that explanation too; the cause is then not component overlap. The paper does not claim the cause.

**Standard practice.** A model-adequacy statement is supported by structured residuals and a better-fitting alternative, as shown (P-8, P-25).

**Strongest reading.** The claim as written: a single stationary power law is inadequate for these spectra. It is not a statement about the origin.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; Fig. 4; Table 1
- **Summary:** structured residuals and low DW in all passing PL spectra show the single law is inadequate; cause not claimed.

### C-05: NL change consistent with a single component

**Claim (verbatim).** "The change of NL during air exposure was therefore consistent with a single component." (Sec. 4.2, p. 6; also Abstract and Conclusions)

**Internal evidence.** In the main text the support is: NMAE passes in all 60 spectra; the DW trend runs 1.74 → 1.52 (mean 1.63, 0.17 above dL = 1.46); 20 of 60 individual values lie below dL but the moving median stays above it. The SM adds three findings the abstract and conclusions do not mention. (i) S4.3: a two-component fit improves NL's AIC by a median of 9, "more than 10 in 27 of the 60 spectra"; by the paper's own rule in Sec. 4.3 (ΔAIC > 10, cited to [10]) the weaker model "has essentially no empirical support", so in 27 of 60 spectra the single component is, by that rule, not supported. (ii) S6: 20 of 60 individual NL values below dL is 33 %, against 14 % expected for a single power law under shot noise, a 4.3σ excess (expected 8.4 ± 2.7 of 60). (iii) S4.3 itself says "The overlap of the two transitions is thus present in NL but small relative to the noise". The paper also states (Sec. 5) that "a weak overlap of components may not lower the moving median". The claim as made in the abstract is a statement about what the DW rule did not flag; the evidence in the paper's own SM is that an overlap is present in NL.

**Literature.** [10] for the ΔAIC rule (C-006: abstract only, which does not state the rule; unverified); I recall the rule as standard.

**Alternatives.** A single component with serial noise structure of its own (e.g. shot noise plus detector effects) cannot be excluded for the DW values; the AIC evidence (i) is an independent line.

**Standard practice.** The check that the diagnostic is silent when it should be silent needs known single-component spectra with NL-like noise (P-6); the Au series is the only one and its DW is 2.15.

**Strongest reading.** The moving-median DW rule does not flag NL. A two-component model nevertheless improves the fit by ΔAIC > 10 in about half of the NL spectra, and the paper says the overlap is present but small; so "consistent with a single component" holds only as "not flagged by the DW rule" and not as an absence of overlap.

**Phase 7 re-rating.** The authors' reply is in their own supplement: S4.3, p. 22, "The overlap of the two transitions is thus present in NL but small relative to the noise, and at the noise level of these spectra the change is consistent with a single component"; S6, p. 24, the 33 % of individual DW values below dL "is consistent with a weak overlap of the two transitions that does not lower the moving median below dL"; Sec. 5, p. 8, "a weak overlap of components may not lower the moving median". The claim concerns the change of NL during air exposure (n, Ith), and "consistent with" is hedged; the paper states the qualification itself, and the abstract and conclusions omit only its wording, not any result. After a clarification every conclusion stands as written, so the severity is Minor. The sensitivity gap of the DW rule is carried by F-01 (Major).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: S4.3; S6; Table 2 note a; Fig. 3
- **Would settle it:** spectra of known single-component origin with NL-like noise through the DW rule, and the per-spectrum two-component ΔAIC for NL shown in a figure.
- **Summary:** the DW rule is silent on NL, yet the paper's own two-component ΔAIC exceeds 10 in 27 of 60 spectra; the SM states the overlap is small.

### C-06: PH and NH are flagged from the start

**Check.** The counts agree between the main text (51 and 48 of 60 for PH and NH; means 1.15, 1.17; moving median below dL throughout) and S4.1 (NH 48, PH 51; means 1.17, 1.15), and the data-quality counts agree (RMR above 1.7 in 9 PH and 13 NH spectra; DW below dL in 42 of 51 and 37 of 47 of those that passed). Fig. S5 was not recounted spectrum by spectrum.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** main text and SM counts agree for PH and NH.

### C-07: PH and NH spectra are consistent with overlapping indirect and direct transitions

**Claim (verbatim).** "spectra are consistent with the overlap of the indirect and direct transitions of the Si valence band [2, 3]" (Sec. 4.2, pp. 6–7)

**Internal evidence.** The support is the DW flag and the literature, with S4.2 reasoning that n ≈ 1.5 is the effective exponent of two overlapping transitions. No two-component fit is shown for PH or NH, although the same fit is available and was run for NL and PL (S4.3). S4.2 also says "the present spectra do not distinguish this mechanism from" the n = 3/2 specular process of Kane's theory for a perfect surface.

**Literature.** [2] (C-002, recall) and [3] (C-003, metadata only): the Gobeli–Allen two-component description of clean Si; both are for a cleaved or H-terminated surface, not air-exposed HF-treated wafers.

**Alternatives.** n = 3/2 from specular transitions (stated in S4.2), scattering by the adsorbate layer, drift during the scan.

**Standard practice.** An overlap interpretation would normally be backed by the two-component fit on the flagged series (P-8).

**Strongest reading.** The DW flag shows misfit; the literature makes the overlap of the two Si transitions a natural reading; this is not tested on these samples, and the paper words it as "consistent with".

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: S4.2; S4.3; C-002; C-003
- **Would settle it:** the two-component fit and its order of thresholds on the PH and NH series.
- **Summary:** hedged reading; no two-component fit is shown for PH or NH.

### C-08: PL metrics against Au and NL

**Check.** Table 2: NMAE 4.5 (Au 4.5, NL 3.0), RMR 1.34 (1.62, 1.46), ΔR² 0.044 (0.042, 0.028), DW 0.65 (2.15, 1.63). The ΔR² of PL equals Au's within 5 %; "comparable" holds for NMAE and ΔR², and RMR of PL is lower than both.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Table 2 values support the comparison.

### C-09: Two-component fit improves NL by a median ΔAIC of 9 and PL by 53

**Claim (verbatim).** "A two-component fit with the exponents of Section S5 improved the AIC of NL by a median of 9 (more than 10 in 27 of the 60 spectra), compared with 53 for PL" (S4.3, p. 22)

**Internal evidence.** The numbers are stated in one sentence. No figure or table gives the per-spectrum ΔAIC, the fitted thresholds, or whether the optimiser converged to the same branch in each spectrum. Consistency: the PL median 53 is close to the value for spectrum 30 (56). The paper's own conclusions on NL and PL (C-05, D-04) lean on these numbers.

**Literature.** none.

**Alternatives.** none to judge without the data.

**Standard practice.** A series result that carries a conclusion is shown, not stated (P-10, P-16).

**Strongest reading.** Cannot be checked: the per-spectrum values are not supplied (the code and Si spectra 1–60 are said to be on GitHub, which could not be opened in this run).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Blocked by:** none
- **Basis:** paper: S4.3
- **Would settle it:** a table or figure of ΔAIC and thresholds for each of the 60 spectra of NL and PL.
- **Summary:** per-spectrum two-component results are stated, not shown.

## Group C summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-03 (C-04), C-04 (D-04, F-01), C-05 (F-01)
- Registry changes made in this phase: none
