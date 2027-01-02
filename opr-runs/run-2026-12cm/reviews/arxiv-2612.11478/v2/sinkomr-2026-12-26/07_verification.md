# Verification log

Done in a fresh context: yes
Web access: yes (sources read from the arXiv copies opened in this run; records looked up on arXiv)

## 1. Sources

No source was found in error and none could not be opened.

Valid: C-001 to C-010 (10 sources). Each recorded quotation was matched mechanically against the source text. The record lookup reported a year difference for C-007, C-008 and C-010: the arXiv record carries the preprint year (2020, 2023, 2017), the reference the publication year; first author and title agree.

## 2. Numbers

Values from figures were re-read from the vector paths of Figs. 3, 5 and 6 and compared with 300 dpi or finer renderings of the pages.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-05, I-2 | echo data/FDA below 1 tauF 0.61, 0.55, 0.85 | 0.87, 0.84, 0.88 | The Fig. 6 legend markers had been read as data points at 0.4 tauF | No: corrected |
| E-05 | chi-square per point 17, 35, 66 | 10, 16, 7 | same cause | No: corrected |
| E-05, I-2 | -1.08: 0.93, 0.89, 0.75; -0.62: 0.88, 0.80, 0.72 (3-10, 10-30, 30-100 tauF) | same | median of point/curve | Yes |
| I-2 | "10-28% below beyond 3 tauF" | 7-28% | 1 - 0.93, 1 - 0.72 | No: corrected |
| B-04, I-2 | 0.62, 0.64 of theory; 7 and 9 points below band | same | re-run on the paths | Yes |
| B-05 | -0.20 deviates as much as +0.39 | unweighted -0.108 / +0.102; weighted -0.103 / +0.114; fractions 0.28-0.29 / 0.33-0.37 | slopes over 5-21 tauF | No: verdict changed |
| C-01, I-1 | peaks (-0.27, 1.44)/(-0.29, 1.43) ... (+0.23, 1.38)/(+0.33, 0.78); factor 1.8; convolved 1.27 | same | 1.38/0.78 = 1.77 | Yes |
| C-03 | 0.18 EF | 0.182 | 2 x 1.895 / 20.8 | Yes |
| D-03 | curve 0.63, 0.49; data/S0 at 3.27 tauF 0.50, 0.45, 0.27, 0.29 | same | exp(-0.707 x 0.1706 t^1.5); 0.465/0.93 and so on | Yes |
| E-02, I-3 | Gamma ratios and 4.5 error bars at +0.39 | 0.72, -4.5; -0.62: 1.14, +3.4 | (0.0642 - 0.0890)/0.0055 | Yes; summary text corrected to mention -0.62 |
| E-02 | window fits 0.149-0.056 and 0.055-0.111 | same | weighted log fits | Yes |
| E-01 | 12.4 tauF | 12.4 | 9 x 132.9 / (16 x 6.015) | Yes |
| A-08 | 0.076 | 0.076 | sqrt(0.04^2 + 0.065^2) | Yes |
| A-04 | kF a about -0.013 | -0.0135 | -41/3040 | Yes |

## 3. Quotations

All 35 claim texts were matched against the paper's text by build_claims.py (35 exact).

## 4. Consistency

claims.json was built from the registry and the blocks. The synthesis table was updated for B-04 (confidence), B-05 (verdict, severity) and E-05 (confidence).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | The claim is "overall good", with experimental constraints taken into account, and small deviations are acknowledged (Sec. I A) | partly | none on verdict or severity: a late-time amplitude of 0.62-0.64 of theory is more than "small"; confidence lowered to Medium as a judgement experts may weigh differently | - |
| C-01 | The interactions match only approximately in the rightmost column (Sec. I B, Fig. 3 caption) | yes | none: the abstract and Summary drop the caveat | - |
| C-02 | The matched column and two others agree within the injection scatter | yes | none | - |
| E-02 | Near-resonance uncertainties are stated to be large, and Gamma is the same for echo and Ramsey at long times [32] (Sec. II) | no for the second point | answered with evidence: the "different sequence" objection was dropped; Major kept because +0.39 (4.5 error bars) is not covered by either reply | Sec. II answers only the sequence and near-resonance points |
| E-05 | The echo sequence may start with a lower contrast than the 0.93 in the curves | partly | block now quantifies this; verdict and Major kept, since the paper states no echo value and late-time points stay about 20% low even then; confidence lowered to Medium | - |
| E-08 | Attractive-side echo rates agree with theory, leaving little room for added time-dependent noise (Fig. 5) | no | answered in the block: echo does not test static spreads and Ramsey amplitudes are low | - |
| E-09 | The recoil time exceeds the thermal time (Sec. II) | yes, E-01 | none: the ordering does not set how closely the data follow static theory | - |

Severity re-rated on the rubric's tests: no change.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Legend markers of Fig. 6 counted as data | Early-time ratios and chi-square recomputed; "40-45% below at the earliest times" removed | group_E, synthesis | E-05, E-08 | No (confidence lowered) |
| 2 | Echo normalisation reply understated | Quantified and stated in the synthesis and methods | group_E, synthesis, methods | E-05, E-08 | No |
| 3 | E-02 faulted theory rates taken from Ramsey curves; [32] shows the long-time rate is the same; [32] had no citation entry | Objection dropped; C-010 and ref_32 added | group_E, synthesis, methods, citations | E-02 | No |
| 4 | B-05 downgraded on an unweighted absolute comparison | Weighted and fractional fits do not contradict the claim | group_B, synthesis | B-05 | Yes: Partially Supported (Minor) to Supported |
| 5 | B-02 said there is no second phase step at +0.21 | A noisy step of about 0.5 pi at 11-12 tauF | group_B | B-02 | No |
| 6 | C-06 called the Raman-spectroscopy linewidth of paper I an injection linewidth and concluded noise does not limit the spectra | Reworded: not shown that noise sets the plotted resolution | group_C, synthesis | C-06 | No |
| 7 | "One of six rates disagrees" omitted -0.62 | Reworded | synthesis | E-02 | No |
| 8 | Recorded quotation for C-007 did not bear on the unitary curve | Replaced from the same source | ref_37, citations | D-03 | No |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions were not opened; arXiv versions were read, mostly by targeted search.
