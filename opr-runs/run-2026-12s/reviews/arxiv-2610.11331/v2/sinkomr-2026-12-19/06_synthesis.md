# Review of "Residual diagnostics for detecting the breakdown of the single power-law approximation in photoelectron yield spectroscopy: application to doped silicon"

| | |
|---|---|
| Paper | arXiv:2610.11331, version v2 (16 Oct 2026) |
| Notices on the paper | none found (arXiv abstract page opened 2026-12-19; no correction, withdrawal or retraction; no ancillary files) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 (commit 1fbbf50), unmodified |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (Phases 0–6, as reported by the session record). Phase 7 sub-agent: claude-sonnet-5-5; effort: reasoning_effort 10 (no named level), the only setting visible to that agent |
| Tool | Claude Code 2.1.353 |
| Citation verification | none |
| Human check | none |

Citation verification is `none`: web access reached Crossref and arXiv, so every record was checked, but the publisher pages (APS, Elsevier, Sage, Taylor & Francis) and the authors' GitHub page refused the request, so no outside source was opened beyond its record or abstract. Statements that rest on an outside source (Kane's exponents, the Gobeli–Allen analysis, the tabulated Durbin–Watson bound, the ΔAIC > 10 rule, C 1s referencing) are marked unverified and rest on recall. None of the Critical or Major findings below depends on an outside source: they rest on the paper's own figures, tables and text and on calculations shown in the claim blocks (recomputed in Phase 7).

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper adds residual diagnostics to an existing automated analysis of photoelectron yield spectra: a continuous exponent scan with Akaike weights (P × Δn), two data-quality metrics (NMAE, RMR), a Durbin–Watson (DW) statistic for model adequacy, criteria taken from an Au reference, and a two-component fit as a check. What holds: DW is far below its bound in all 60 spectra of the heavily doped p-type sample (PL) while the means of the data-quality metrics pass; a two-component fit with fixed exponents fits much better (ΔAIC 56, DW 0.86 → 1.99); the window probabilities for the DW rule follow from the paper's single-spectrum rates; and the paper's own limits on the DW test are stated. What does not hold as written: P × Δn is a sharpness measure that is not validated as an uncertainty (on the Au series it is about 1.5 times narrower than the repeat scatter of n); the claim that the diagnostics "identify the spectra that require a multi-component analysis" is not shown, because no known-answer test exists, the diagnostic is silent on a sample whose own two-component ΔAIC exceeds 10 in 27 of 60 spectra, and surface change during an 8-minute scan is not excluded. The most important reason is the absence of any test of the diagnostics on spectra of known origin.

**In plain language.** The authors propose a set of checks that tell a bad measurement from a model that is too simple for the spectrum. In one heavily doped silicon sample the checks clearly show the simple model is inadequate, and a more flexible model fits better. The checks are not tested on spectra where the right answer is known, their pass marks were set from only ten gold spectra (a few of which fail their own marks), and the uncertainty number they report is narrower than the real scatter seen on gold. The central finding for that one silicon sample stands; the claim that the checks reliably pick out spectra that need a multi-component analysis does not yet.

## 2. What the paper establishes

- **PL series (C-03, C-04):** in all 60 spectra of the heavily doped p-type wafer DW is 0.3–1.1, below the 1.46 bound (trend 0.79 → 0.51, mean 0.65), while the means of NMAE (4.5 %) and RMR (1.34) pass; the single stationary power law is inadequate for these spectra (cause not claimed).
- **Two-component fit (D-01, D-02, D-04, D-05, D-06):** for spectrum 30 of PL, ΔAIC = 56 (reproduces from Eq. 3 with the stated residual scales), DW 1.99, and a same-size constrained fit that forces the Gobeli–Allen threshold order gives ΔAIC < 1; the gain is structural. The paper words the cause cautiously.
- **Statistical properties (A-03, A-04, A-05, B-02, B-03, B-05, B-06):** the AIC constant shift, P × Δn ≈ 4.13σ (checked against Fig. 2b), the RMR and DW behaviours, and the simulated false-flag rates: the binomial window probabilities (8.8 × 10⁻⁴, 4.0 × 10⁻⁷) recompute from the paper's single-spectrum rates, and a shot-noise re-run gives a mean DW near 2 as stated; the 14 % single-spectrum rate and RMR 1.55 rest on Table S5, since a first-pass re-run that matched them (0.140, 1.55) could not be reproduced in Phase 7 with the noise model, which S6 leaves underspecified.
- **Au control (C-01, C-02):** DW 2.15 on average over 10 spectra, so no instrument response over 3.8–6.2 eV produces serial structure; n = 1.65–2.02, mean 1.84.
- **CPD and thresholds (E-01, E-03, E-05):** the CPD work functions of PH, NH and NL agree within about 0.1 eV, and in those samples the PYS threshold falls with the work function to within about 0.1 eV.
- **Reporting (C-06, C-08):** counts and means agree between the main text, Table 2 and the SM for the PH, NH, PL and NL series; limits on the DW test (not a formal test, dL derived for linear least squares) are stated.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: P × Δn is not shown to quantify the uncertainty of n (A-06)

P × Δn equals √(2πe)σ ≈ 4.13σ of the Akaike weights (derived; Fig. 2b: σ² = 0.002 gives 0.185, stated 0.194). It is a statistical width under independent Laplace errors. The paper does not compare it with any repeat scatter or with simulated truth. On the Au series (Fig. S3, read at 300 dpi) n has a sample standard deviation of 0.10 over 10 spectra (about 0.07–0.18 as a 95 % range), against σ = 0.27/4.13 = 0.066 from the mean P × Δn: about 1.5 times larger (range 1.1–2.8; the s.d. about the linear trend is also 0.10). For PL the same comparison gives about 0.12 against 0.08 (read from Fig. 3 by eye). The likelihood behind the weights is violated by exactly the flagged spectra (serially correlated and heteroscedastic residuals), and no systematic effective-exponent bias enters. **Resolve:** simulate spectra of known n with the measured noise and report the coverage of n̂ − n against P × Δn, or report the s.d. of n over the Au spectra beside the mean P × Δn; otherwise word it as a measure of the sharpness of the AIC minimum.

#### I-2: Operating characteristics of the diagnostics are not established (B-01)

The abstract says the diagnostics "separate the two causes". What the paper shows is that DW responds to smooth misfit in one real series and that the null behaviour of DW and RMR under single-component shot noise is as described. It does not show detection power or false-alarm rate on spectra with known overlap, spikes or noise, and it does not exclude that the serial structure in PL arises from the surface changing during an 8-minute scan (Table S3: PL's Φ falls by about 0.36 eV after one PYS measurement; the Au control has no such change). By design DW is "not interpreted" for spectra that fail the data-quality check (Sec. 2.4, Table 1), which is 13–14 of 60 PL, 9 of 60 PH and 13 of 60 NH spectra; that rule is stated in the paper and is not what the rating rests on. **Resolve:** a synthetic test set with known two-component overlap, spikes and noise, and a PYS series acquired with the energy sweep reversed.

#### I-3: "Requires a multi-component analysis" is not established (F-01)

The two-component fit shows that a five-parameter model fits better than a three-parameter one (D-04); it does not show that a multi-component description is needed, because no alternative of equal flexibility with a single origin is tried, the exponents are fixed at 1 and 2.5, and surface change during one 8-minute scan is not excluded (a smooth serial misfit is also expected from a drifting threshold). The DW moving-median rule is silent on NL, where the paper's own two-component ΔAIC exceeds 10 in 27 of 60 spectra (the criterion it cites) and 20 of 60 individual DW values are below dL (33 % against 14 % expected, a 4.3σ excess); S4.3 says "The overlap of the two transitions is thus present in NL but small relative to the noise", and Sec. 5 concedes that a weak overlap may not lower the moving median, so the abstract's identification claim goes beyond what the rule detects. The mechanism-free claim is also weakened: the P × Δn criterion is derived from Kane's exponent spacing and the confirmation fit uses Gobeli–Allen exponents. **Resolve:** a known-answer test of the rule, the per-spectrum two-component results for NL and PL shown, free-exponent and broadened-onset single-origin models of equal k, and a PYS series acquired with the energy sweep reversed.

## 4. Minor and cosmetic points

- A-07: a narrow P × Δn does not assign "a single process" (S7 says so); 3 of 10 Au spectra exceed 0.3.
- B-08 (with B-07): the criteria sit 5–20 % above the Au means, so the reference itself fails them (Fig. S3 at 300 dpi: NMAE above 5 % in measurements 1 and 4, RMR above 1.7 in 3 and 7, ΔR² above 0.05 in 1 and 4, P × Δn above 0.3 in 1, 8 and 10): 4 of 10 fail the data-quality check and 6 of 10 at least one criterion. The paper states the NMAE and RMR exceedances (Sec. 4.1, S3) and the dependence on conditions (Sec. 5) but omits the ΔR² and P × Δn ones; the thresholds are typical levels, not calibrated to a false-alarm rate. The Si conclusions use series means and the moving median, so they stand.
- C-05: "consistent with a single component" for NL holds as "not flagged by the DW rule"; the SM itself states that a weak overlap is present (S4.3, S6), which the abstract and conclusions leave out.
- C-07: PH and NH are said to be consistent with overlapping indirect and direct transitions, but no two-component fit is shown for them.
- C-09, F-03, F-04: per-spectrum two-component results, the background simulation and the instrument background level are stated but not shown or not checkable.
- D-03: the thresholds 4.70 and 5.28 eV are for one spectrum with fixed exponents and have no uncertainty.
- D-07: for origin (i) the depletion estimate gives 0.13–0.37 eV of band bending within the escape depth against the 0.6 eV to be explained; for origin (ii) the paper's own density argument makes gap-state emission weak, yet the n = 1 component carries more than half the PL yield.
- E-02: the common surface Fermi level is inferred from C 1s-referenced Si 2p energies without uncertainty; the referencing concern is a hypothesis, unverified.
- E-04: Ith − Φ for PL runs from −0.20 to +0.38 eV depending on when Φ is taken, and Ith does not follow Φ as it does for the other samples.
- The abstract mentions only PL, NL; PH and NH are flagged in most spectra (means 1.15, 1.17).
- Ref. [5] is listed as "In press"; its record is dated 2026-11-30.
- One wafer and one series per sample type; HF concentration and the PH and NH resistivities are not stated.

## 5. Concerns raised at intake

Not applicable: standard review; no concerns were given.

## 6. References

None of the outside sources could be read beyond a record or an abstract. All 16 records checked (15 numbered references and S1) match their DOIs, except that the lookup flags the year of [5] because the paper's line reads "In press" without a year (the record is dated 2026-11-30); the added source (C-008) also matches. Kane [1] (C-001), Gobeli and Allen [2] (C-002), Miyazaki et al. [3] (C-003), Yagyu et al. [5] (C-004), Savin and White [8] (C-005) and Burnham and Anderson [10] (C-006, abstract only; it does not state the ΔAIC > 10 rule) are marked "could not access"; Durbin and Watson [7], Fowler [9] and the instrument paper [15] are metadata only. The statements about them rest on recall and carry Low confidence where they are a claim's only support (A-01, A-02, B-04).

## 7. Methods

Sound: the Au control over the same energy range (DW 2.15) argues against a smooth instrument response; the AIC constant and the step-independence of P × Δn recompute, and the null behaviour of DW (mean near 2, window probabilities) is as stated, with the single-spectrum rates resting on Table S5; the DW limitations are stated; the constrained two-component fit with equal k is a well-built comparison; the CPD agreement for three samples and threshold-following of Φ are shown with tabulated values. Gaps: acquisition-order and drift controls; thresholds from ten spectra of one plate; uncertainties on n, thresholds and Φ; replication of the Si series; the XPS referencing assumption; the repository could not be opened in this review.

## 8. What would settle the open questions

1. A known-answer test set: synthetic single- and two-component spectra at the measured noise (with spikes and with drifting threshold) run through the whole diagnostic, giving detection power and false-alarm rate (settles I-2 and I-3; the smallest set that would settle the open questions).
2. Coverage of P × Δn against simulated truth and against repeat Au scatter (I-1).
3. A PYS series with reversed energy order, and CPD immediately after each scan, on PL (I-3, E-04).
4. A larger reference set, and more than one single-component material, for thresholds at a stated percentile (B-08).
5. Per-spectrum two-component ΔAIC and thresholds for NL, PL, PH and NH; equal-k single-origin alternatives; other exponent pairs (I-3, D-03).
6. Fermi-edge-referenced XPS (E-02).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: P × Δn quantifies the uncertainty of the estimate | established in part |
| B-01: the diagnostics separate the data cause from the model cause | established in part |
| B-07: criteria set from an Au reference | established (as a description; the thresholds are typical levels, see B-08) |
| C-03: PL has DW below its criterion with NMAE and RMR means passing | established |
| C-04: that is a breakdown of the single power-law approximation | established |
| D-04: the two-component fit confirmed the breakdown | established |
| F-01: the diagnostics identify the spectra that require a multi-component analysis | established in part |


## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Kane's exponents | 1 | Supported | none | Low |
| A-02 | Gobeli and Allen two-component analysis | 1 | Supported | none | Low |
| A-03 | 1/n-Scan avoids the log transform | 1 | Supported | none | High |
| A-04 | Error scale and the AIC constant | 1 | Supported | none | High |
| A-05 | P × Δn independent of step width | 1 | Supported | none | High |
| A-06 | P × Δn quantifies the uncertainty of the estimate | 2 | Partially Supported | Major | Medium |
| A-07 | Criterion P × Δn ≤ 0.3 | 2 | Partially Supported | Minor | Medium |
| B-01 | The diagnostics separate the two causes | 2 | Partially Supported | Major | Medium |
| B-02 | RMR responds to isolated spikes | 1 | Supported | none | Medium |
| B-03 | DW responds to smooth misfit | 1 | Supported | none | Medium |
| B-04 | dL ≈ 1.46 (N ≈ 50) | 1 | Supported | none | Low |
| B-05 | 14 % false flags per spectrum and below 10⁻³ per window | 1 | Supported | none | Medium |
| B-06 | Mean DW stays near 2 under heteroscedastic independent noise | 1 | Supported | none | High |
| B-07 | Criteria set from the Au reference | 2 | Supported | none | High |
| B-08 | Which Au spectra exceed the criteria | 1 | Partially Supported | Minor | High |
| C-01 | Au residuals are close to white noise | 1 | Supported | none | Medium |
| C-02 | Au exponent 1.65–2.02, mean 1.84 | 1 | Supported | none | High |
| C-03 | DW below its criterion for PL while NMAE and RMR pass on average | 2 | Supported | none | High |
| C-04 | "A breakdown of the single power-law approximation" | 2 | Supported | none | Medium |
| C-05 | NL change consistent with a single component | 2 | Partially Supported | Minor | Medium |
| C-06 | PH and NH are flagged from the start | 1 | Supported | none | Medium |
| C-07 | PH and NH spectra are consistent with overlapping indirect and direct transitions | 2 | Partially Supported | Minor | Medium |
| C-08 | PL metrics against Au and NL | 1 | Supported | none | High |
| C-09 | Two-component fit improves NL by a median ΔAIC of 9 and PL by 53 | 1 | Cannot Evaluate | Minor | Low |
| D-01 | AIC from 434.0 to 378.4 | 1 | Supported | none | High |
| D-02 | DW from 0.86 to 1.99 | 1 | Supported | none | High |
| D-03 | Thresholds 4.70 and 5.28 eV | 2 | Partially Supported | Minor | Medium |
| D-04 | The two-component fit confirmed the breakdown | 2 | Supported | none | Medium |
| D-05 | The gain comes from the order of the thresholds | 2 | Supported | none | Medium |
| D-06 | The direct transition near the surface is not supported as the origin | 2 | Supported | none | Medium |
| D-07 | Two possible origins, not distinguished | 2 | Partially Supported | Minor | Medium |
| E-01 | CPD work functions | 1 | Supported | none | High |
| E-02 | Common surface Fermi-level position from XPS | 2 | Partially Supported | Minor | Low |
| E-03 | Ith − Φ of 0.9–1.0 eV for PH, NH and NL | 1 | Supported | none | Medium |
| E-04 | For PL, Ith ≈ Φ | 2 | Partially Supported | Minor | Medium |
| E-05 | Ith follows the vacuum level for PH, NH, NL | 1 | Supported | none | Medium |
| F-01 | The diagnostics identify the spectra that require a multi-component analysis, without assuming a mechanism | 2 | Partially Supported | Major | Medium |
| F-02 | A single goodness-of-fit value would not have distinguished the cases | 1 | Supported | none | Medium |
| F-03 | Background simulation | 1 | Cannot Evaluate | Minor | Low |
| F-04 | AC-series background of a few counts per second | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kane, Phys. Rev. 127, 131 (1962) | metadata | unverified |
| C-002 | Gobeli and Allen, Phys. Rev. 127, 141 (1962) | metadata | unverified |
| C-003 | Miyazaki et al., Microelectron. Eng. 48, 63 (1999) | metadata | unverified |
| C-004 | Yagyu et al., Sci. Technol. Adv. Mater. Methods (2026), doi:10.1080/27660400.2026.2744551 | metadata | unverified |
| C-005 | Savin and White, Econometrica 45, 1989 (1977) | metadata | unverified |
| C-006 | Burnham and Anderson, Sociol. Methods Res. 33, 261 (2004) | abstract | unverified |
| C-007 | Durbin and Watson, Biometrika 38, 159 (1951) | metadata | unverified |
| C-008 | Greczynski and Hultman, Prog. Mater. Sci. 107, 100591 (2020) | metadata | unverified |
| C-009 | Fowler, Phys. Rev. 38, 45 (1931) | metadata | unverified |
| C-010 | Yagyu, J. Surf. Anal. 29, 97 (2022) | metadata | unverified |

## Appendix C: Limits of this review

- No outside source could be opened beyond its record or abstract (publisher hosts refused the session's requests); statements resting on them are marked unverified.
- The authors' GitHub repository and the raw spectra could not be opened; nothing was recomputed from raw spectra. Values were read from the figures (Fig. S3 and Fig. 4 at 300 dpi; Fig. 3 at 200 dpi, by eye for n scatter) with the stated reading uncertainties.
- Version v1 of the preprint was not read.
- Fig. S5 and Figs. S8, S9 were not recounted spectrum by spectrum; the counts for PH and NH are taken from the text, where the main text and SM agree.
- The per-spectrum two-component results for NL and PL (S4.3) are stated and not shown; C-09 is Cannot Evaluate.
- The shot-noise re-run of the first pass (P(DW < 1.46) 0.140, RMR 1.55) was not reproduced in Phase 7; the noise model in S6 is underspecified (see B-05).
- Phase 7 was run in a separate agent; see `07_verification.md` for what it reports about its own model and effort.
- Effort record: the session record (`get_session`) reports effort level `high` for the main run; the harness context also shows a numeric `reasoning_effort` value of 10 whose mapping to a named level is not given. The Phase 7 sub-agent could see only the numeric value. Neither value was inferred from the model's own impression.
