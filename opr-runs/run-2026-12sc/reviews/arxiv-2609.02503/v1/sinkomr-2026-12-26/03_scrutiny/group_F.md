# Group F: Cross-detector evaluation

### F-01: TES fidelities

**Claim (verbatim).** "Fk falls from F1 = 94.2 % to F16 = 76.1 %" (p. 20; Fig. 7)

**Internal evidence.** The paper gives no light source, photon numbers, shot count, pulse processing, fitted mu_n and sigma_n, maximum-likelihood procedure, matrices or uncertainties. The efficiency is used as 99 % although its source gives 99.0 ± 0.60 % [C-008]. The ±0.60 % alone moves the eta^16 ceiling from 0.773 to 0.938, wider than the 9-point resolution share derived from it; the open markers of Fig. 7 rest on the same eta. The curve also has F1 < F2 = F3, and Pexp(1|1) about 0.957 (B-02).

**Literature.** No outside source is needed to judge this; it is checked from the paper itself.

**Alternatives.** Point-to-point structure of several percent (Fig. 7) could be tomography scatter.

**Standard practice.** Uncertainty on every fidelity, propagated from calibration, fits and eta (P-3, P-4); data availability (P-1).

**Strongest reading.** The authors obtained these values from their analysis; the reader cannot check them.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 20, Fig. 7; C-008
- **Would settle it:** Release histograms and fit parameters and give F_k with propagated uncertainties.
- **Summary:** No calibration data, fit values, acquisition conditions or uncertainties are given.

### F-02: Dip at k = 15 is scatter

**Claim (verbatim).** "it dips to 74.5 % at k = 15 before recovering, a fluctuation we attribute to statistical scatter in the real calibration data rather than to any physical mechanism." (p. 20)

**Internal evidence.** No error bars or repeat analysis are shown. Fig. 7 also steps at k = 6-7, 10-11, by up to about 5 points.

**Literature.** No outside source is needed to judge this; it is checked from the paper itself.

**Alternatives.** Fit bias at weakly sampled photon numbers would give the same pattern.

**Standard practice.** Checklist items P-3 apply.

**Strongest reading.** The curve is not monotonic.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Would settle it:** Bootstrap uncertainties on F_k.
- **Summary:** No uncertainties are given to show the dip lies within scatter.

### F-03: Share of resolution at k = 16

**Claim (verbatim).** "the efficiency-only ceiling at the same η = 99 % is η 16 ≈ 85.1 %, so resolution alone accounts for roughly 9 percentage points of additional fidelity loss at k = 16" (p. 20)

**Internal evidence.** 85.1 - 76.1 = 9.0. A check from the quoted resolution error gives eta^16 x (1 - 0.1036) = 0.763, consistent at k = 16. The same subtraction at k = 1 gives 4.8 points where resolution accounts for 1.6, so the subtraction is not a general separation. With eta = 99.0 ± 0.6 % the ceiling spans 77 to 94 %.

**Literature.** No outside source is needed to judge this; it is checked from the paper itself.

**Alternatives.** No other reading changes the outcome.

**Standard practice.** Checklist items P-3, P-11 apply.

**Strongest reading.** At eta = 99 % exactly, the modelled resolution loss at k = 16 is about 9 points.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 20, p. 21; C-008
- **Would settle it:** Give the separation from the matrices, with uncertainty.
- **Summary:** The number matches the model estimate but has no uncertainty and rests on an eta known to ±0.6 %.

### F-04: MSPD efficiency and pixel number

**Claim (verbatim).** "Ding et al. report a multiplexed SNSPD with detection efficiency 98 % and M = 32 [31]." (p. 19)

**Internal evidence.** See reference file 31.

**Literature.** [31] reports 32 pixels; SDE 97.5 % at 1555 nm and 93.7 % at 1550 nm [C-003]. The paper compares at 1550 nm.

**Alternatives.** The 98 % may refer to the maximum of the wavelength scan.

**Standard practice.** Checklist items P-8 apply.

**Strongest reading.** M = 32 with SDE up to about 98 % near 1555 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003
- **Would settle it:** State the wavelength of the efficiency used.
- **Summary:** The source gives 98 % in its title but 93.7 % at 1550 nm (97.5 % at 1555 nm).

### F-05: MSPD tomography values

**Check.** Source Table 1: 0.975, 0.874, 0.734, 0.405 [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches Table 1 of the source.

### F-06: Ceiling explains MSPD failure

**Claim (verbatim).** "The inability of the multiplexed SNSPD to reach the high-photon-number regime traces to an unrecoverable theoretical ceiling set by detection efficiency alone" (Conclusion, p. 24)

**Internal evidence.** For M = 32 the paper's calculated F16 is 0.75 %, two orders of magnitude below the efficiency ceiling 0.98^16 = 72.4 % (both recomputed: ideal array product 0.0104 x 0.724 = 0.0075). The TES ceiling at 99 % is 85.1 % and its value 76.1 %. No threshold is stated that 72.4 % fails and 76.1 % passes. The device cannot reach the regime because of collisions on 32 pixels.

**Literature.** No outside source is needed to judge this; it is checked from the paper itself.

**Alternatives.** The paper discloses the 0.75 % (p. 22), and it is true that even unlimited pixels at 98 % (72.4 %) would stay below the TES value of 76.1 %. That does not make efficiency the cause of the failure of the 32-pixel device.

**Standard practice.** Checklist items P-11 apply.

**Strongest reading.** Even with unlimited pixels, a detector with eta = 98 % would be capped at 72 % at k = 16.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 19, 22, 24
- **Would settle it:** Attribute the failure to pixel number and state any required F16.
- **Summary:** The paper's own numbers put the limit on pixel count: 0.75 % against a 72.4 % ceiling.

### F-07: Criticism of the SNSPD POVM

**Claim (verbatim).** "this reconstruction uses only the count of events within each fixed threshold region, not the continuous shape of the underlying response distribution – the same simplification that, in a separate part of their analysis, Schapeler et al. find “significantly underestimates” misidentification" (pp. 19-20)

**Internal evidence.** The claim equates two different things.

**Literature.** In [33] the POVM is obtained from measured counts in arrival-time regions, which include the exponential tails. The underestimate is of overlap integrals computed from Gaussian fits instead of exponentially modified Gaussians [C-002].

**Alternatives.** Counting cannot attribute an event to a true number, but the tomography uses known coherent inputs to do so.

**Standard practice.** No specific control is required.

**Strongest reading.** The POVM does not use a fitted response shape.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** Remove the analogy or show the bias.
- **Summary:** The source's underestimate concerns Gaussian fits, not counting events in regions.

### F-08: SNSPD limit is recoverable

**Claim (verbatim).** "the rising-edge-timing SNSPD's inability to do so, while currently limited by peak overlap, is amenable to quantitative improvement through adjustment of the accept region, as we demonstrated using real data." (Conclusion, p. 24; p. 20)

**Internal evidence.** The plotted points stop at k = 3 and do not approach k = 16. In the source the detector resolves up to three photons by its own criterion, and at n = 3 the optimised regions miss 48.85 % of events [C-002]. Narrowing a region cannot create a resolved peak where peaks merge. The paper does not report that yield.

**Literature.** No outside source is needed to judge this; it is checked from the paper itself.

**Alternatives.** Page 20 says the improvement is partial and high photon numbers are not demonstrated; the Conclusion drops the first and reports no yield. Better jitter, not post-selection, could extend the range.

**Standard practice.** Checklist items P-9, P-14 apply.

**Strongest reading.** Rejection lowers overlap errors at k = 1 to 3 at a large cost in yield at k = 2 and 3.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7, p. 24; C-002
- **Would settle it:** Data or a model for higher k with yields.
- **Summary:** No data beyond k = 3; the source shows large yield loss there and lumps four or more photons.

### F-09: One-photon improvement in SNSPD

**Check.** Source: 0.14 % to 0.01 % with 5.87 % missed [C-002]. The source's quantity is the contamination of region n by other photon numbers; the paper says the definition differs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the source's Tables I and IV.

### F-10: Independent confirmation of the improvement

**Claim (verbatim).** "This improvement, from baseline to the level reached after sacrificing yield, independently confirmed for two architecturally distinct detectors – the TES and the rising-edge-timing SNSPD" (p. 21; also p. 22; Fig. 7)

**Internal evidence.** Open markers are eta^k times a conditional accuracy; solid ones are measured tomography (SNSPD) or composed with the measured Pexp (TES). SNSPD: 0.91^k x (1 - 0.0001, 0.006, 0.0278) = 0.910, 0.823, 0.733, matching the open triangles from the source's Table IV [C-002]. With the same loss model before rejection (Table I: 0.14 %, 3.14 %), the gain is 0.13 points at k = 1 and 2.1 at k = 2; the plot shows 3.9 and 7.5. The source's eta, 0.91 ± 0.03, is as uncertain as the k = 1 gap. TES: at k = 1 the gap is 4.7 points for 1.5 points of resolution error removed; at k = 5 it is about 0.5; at k = 16 it is 7.9, close to the calculated rejection gain (about 7.7), at 68.3 % yield loss. Both open sets are calculations (p. 22).

**Literature.** The source shows that narrower regions lower misidentification at a cost in yield [C-002].

**Alternatives.** The paper says the open values are calculated and near eta^k (p. 22), and that the source's definition differs (p. 21). Neither statement separates the change of baseline from rejection.

**Standard practice.** The same loss treatment before and after rejection (P-10).

**Strongest reading.** Model calculations for both detectors show rejection lowering assignment error at a cost in yield (p. 21). That narrower claim stands; the plotted gaps are not the size of that gain, except for the TES at high k.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7, pp. 21-22; C-002
- **Would settle it:** Recompute both open curves with the same measured matrix as the baseline, conditional on acceptance, and plot yields.
- **Summary:** Plotted gaps mix rejection with a change from measured matrices to an ideal eta^k; neither set of open points is a measured confirmation.

### F-11: TES accept-region numbers

**Claim (verbatim).** "at n = 1 the misidentification probability of 1.61 % at τ = 1 (no rejection) – i.e., the resolution-driven component of F1 = 94.2 % above – improves roughly 16-fold, to 0.10 %, at the cost of 14.9 % of the yield." (p. 21)

**Internal evidence.** Ratios recompute (1.61/0.10 = 16; 10.36/1.27 = 8.2). The inputs do not appear. The text calls the values calculated (p. 21). The 16-fold and 8-fold factors also show the relative improvement falls with n, although the text says improvement grows; only the absolute gain grows.

**Literature.** No outside source is needed to judge this; it is checked from the paper itself.

**Alternatives.** No other reading changes the outcome.

**Standard practice.** Checklist items P-1, P-13 apply.

**Strongest reading.** Model values as quoted.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 21
- **Would settle it:** Give mu_n, sigma_n and tau*.
- **Summary:** The fit parameters needed to reproduce the values are not given.

### F-12: Ranking at k = 1 and k = 16

**Claim (verbatim).** "at the single-photon point k = 1 the multiplexed SNSPD (measured value 97.5 %) slightly exceeds our TES (measured value 94.2 %), with the rising-edge-timing SNSPD (measured value 87.1 %) close behind." (Summary, p. 21)

**Internal evidence.** The numbers match the sources and Fig. 7. The MSPD and SNSPD values are tomography diagonals; the TES value is a composed model, not a direct measurement, despite "measured". After the paper's own rejection the TES (98.9 %) passes the MSPD (97.5 %). A 3.3-point difference cannot be judged without uncertainties.

**Literature.** Sources confirm 97.5 % and 87.1 % [C-003, C-002].

**Alternatives.** No other reading changes the outcome.

**Standard practice.** Checklist items P-3, P-5, P-10 apply.

**Strongest reading.** Point estimates rank MSPD, TES, SNSPD at k = 1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; C-002; C-003
- **Would settle it:** Same construction for all three, with uncertainties.
- **Summary:** Values match, but are built differently, at stated efficiencies that differ in meaning, with no uncertainties.

### F-13: Preference switches between DV and CV

**Claim (verbatim).** "which detector is preferable switches sharply between the low-photon-number regime demanded by DV architectures and the high-photon-number regime demanded by CV architectures." (Conclusion, p. 24; p. 22)

**Internal evidence.** Fig. 7, baseline: k = 2: TES 0.951, MSPD 0.874, SNSPD 0.748; k = 3: 0.951, 0.734, 0.654; k = 4: 0.946, 0.405, none. The DV range defined on p. 17 is n = 0-4. The MSPD leads only at k = 1, by 3.3 points without uncertainties.

**Literature.** No outside source is needed to judge this; it is checked from the paper itself.

**Alternatives.** Speed or cost could favour other detectors; the metric does not include them.

**Standard practice.** Checklist items P-7, P-10 apply.

**Strongest reading.** The MSPD leads at k = 1; the TES leads from k = 2 to 16 on these point estimates.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7, p. 17
- **Would settle it:** Restate the conclusion from Fig. 7.
- **Summary:** Fig. 7 shows the TES highest at every k from 2 to 16, including the DV range.

## Group F summary

- Verdicts: 2 Supported, 6 Partially Supported, 1 Unsupported, 2 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
