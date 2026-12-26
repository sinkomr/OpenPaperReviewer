# Review of "Suppressing microwave crosstalk in superconducting quantum processors by designing parasitic drive capacitances"

| | |
|---|---|
| Paper | arXiv:2610.36365v2 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper studies microwave drive crosstalk between two floating transmons joined by a tunable coupler, models parasitic capacitances from each drive line to the coupler and the other qubit, and reports dips in the measured cross-Rabi rate as the coupler is tuned. The dips are clearly measured, and they are not explained by the zero of the effective qubit-qubit coupling alone. The model, fitted to the data, reproduces one drive line closely and the other except near its dip. What is not established is the next step: the data fix only two ratios of effective drive amplitudes from five fitted capacitances per line, so the extracted values, the conclusion that all path types are required, and the design curves built on them are not determined by the measurement.

**In plain language.** Signals sent to one quantum bit leak onto its neighbour. The authors show that at certain settings the leak becomes much weaker and give a circuit explanation. The explanation fits, but many different circuit values fit equally well, so the paper cannot yet say which part of the circuit is responsible or that a chip could be designed to order.

## 2. What the paper establishes

- The dips require interference beyond the coupling-mediated route, though the data do not say through which capacitances (B-03).
- Cross-drive minima in both directions on one device (B-01): about 8 dB for XY1 and 25 dB for XY2, with smooth self-Rabi rates as a control.
- The minima lie 0.24 to 0.36 GHz above the computed zero of the effective coupling (A-05, B-02).
- The circuit model and its interference mechanism are sound and reproducible (A-01, A-02, A-03); the reviewer's separate implementation gives the same null positions.
- A target-only drive cannot produce the dips (C-03).
- A coupler-independent extra contribution is a reasonable explanation for the XY1 residual (B-07).
- The design possibilities are correctly worded as model results or possibilities in D-04, D-06 and E-01.
- Methods done well: couplings fixed from separate spectroscopy and ZZ measurements, a numerical Floquet check of the analytic expansion, the same source settings for self and cross measurements, and a public deposit with data and code.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The data do not determine which capacitances do what (C-01, C-04, D-02)

Drive capacitances enter the model only through three effective amplitudes per line (Eqs. 8, B25). Calibration removes the overall scale, leaving two ratios and k to be found from data, while five capacitances are fitted. For both lines, sets with the direct coupler capacitance at 0, 10 or 35 aF and other target and victim values, all positive, reproduce the Table I curves themselves exactly (checks/ section 8; this uses no data read from figures). So Table I is one member of a family (C-01). In particular a model with no direct coupler capacitance does as well as the full one, which contradicts the statement that all three path types are required; only target-only and target-plus-coupler models were compared (C-04). The induced coupler drive of Eq. B25 remains in that model. The sensitivity of the null to the coupler capacitance, plotted in Fig. 5(a), also differs strongly between equivalent sets: adding 10 aF moves the XY2 null from 4.07 to anywhere between 3.29 and 3.93 GHz (D-02). Independent electromagnetic extraction, or profile likelihoods with identifiable combinations only, would resolve this.

#### I-2: A fitted model is presented as predictive and as a design route (C-05, D-01)

The curves of Figs. 3 and 4 are fits to the data they are compared with. With the designed capacitances of Table I the XY1 null falls at 2.85 GHz instead of about 3.9 GHz and XY2 has no null (checks/ section 2). The design guidance comes from the model; no structure was built to test a choice made in advance, although the title speaks of designing. A prediction from simulated capacitances, or devices with deliberately different drive capacitances, would settle it.

#### I-3: The XY1 minimum is much shallower than the model (B-06, D-05)

The measured XY1 crosstalk bottoms near −22 dB where the model has a null. The paper says so, but then states that the frequency dependence, including the suppression, is quantitatively captured, and that off-resonant population is suppressed by several orders of magnitude in both cases. From the measured rates and the 94 MHz detuning, the population falls by a factor of about 7 for XY1 and about 150 for XY2. The statements should be limited to the model, or given measured floors, and to XY2 where quantitative.

## 4. Minor and cosmetic points

- A-04: numerical XY1 rates exceed the analytic ones by about 10–13 % from 0.6 to 3.5 GHz.
- A-06: Table II coupling signs are opposite to Eq. 7; Eq. 11 has a sign that differs from Eqs. 12 and D3.
- B-04: plotted Q2 curves carry an unreported factor 0.96 in the deposited notebook; XY1 model is offset.
- B-05: k is attributed to attenuation without a measurement; the two values multiply to 0.80.
- B-08: measured and simulated XY1 rates differ by about 19 % at one point.
- B-09: the Fig. 4 caption swaps the two crosstalk labels.
- C-02: deviations from design are discussed although the fitted values are not unique.
- D-03: floating versus grounded rests on one parameter set each.
- D-07: no gate-level evidence that the approach can replace compensation.
- E-02: earlier work on floating-qubit crosstalk (arXiv:2206.03710) is not cited.
- E-03: saved fit outputs in the deposit differ from Table I.
- Other: victim index labels in App. G and Fig. 11 are inconsistent with the main-text definitions; Fig. 8 labels both qubits Q2.

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

Ref. [22] supports Eq. 22, ref. [10] the PCB statement and ref. [12] the package (box-mode) statement; ref. [20] supports coupling-mediated cross-driving, not specifically the Jeff = 0 test. The uncited Zhao et al. (arXiv:2206.03710) reported drive crosstalk without stray drive-to-qubit capacitance in floating qubits. Refs. [13], [14] and [21] were not opened and no verdict rests on them.

## 7. Methods

- Sound: separate determination of couplings; numerical check of the expansion; fixed-source protocol; open deposit.
- Gaps: no identifiability analysis or uncertainties; k without the source amplitudes; fit weights, data slices and a scale factor not described; no model with victim but no coupler capacitance; one device with no test of a prediction; deposit outputs not matching Table I.

## 8. What would settle the open questions

1. Electromagnetic extraction of all drive capacitances and a no-refit prediction of both nulls. With item 2 this resolves I-1 and I-2.
2. Profile likelihoods, or a fit in identifiable combinations with uncertainties.
3. A second device or layout with one drive capacitance changed, predicted beforehand.
4. Source amplitudes and line transmission, to fix k.
5. Direct off-resonant population measurement at the dips.
6. An XY1 model or experiment isolating the extra contribution.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: experimental suppression of crosstalk | established |
| B-02: not from effective-coupling cancellation alone | established |
| B-03: interference between other coupling paths | established |
| C-05: model accurately predicts experiment | established in part |
| D-01: right parasitic capacitances suppress crosstalk | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | paths included in the model | 1 | Supported | none | High |
| A-02 | coherent sum and interference | 1 | Supported | none | High |
| A-03 | induced drive without direct stray capacitance | 2 | Supported | none | High |
| A-04 | analytic against numerical cross-Rabi | 1 | Partially Supported | Minor | Medium |
| A-05 | frequency of zero effective coupling | 2 | Supported | none | High |
| A-06 | sign convention of the couplings | 1 | Partially Supported | Cosmetic | High |
| B-01 | experimental suppression of crosstalk | 1 | Supported | none | High |
| B-02 | not from effective-coupling cancellation alone | 2 | Supported | none | High |
| B-03 | interference between other coupling paths | 2 | Supported | none | Medium |
| B-04 | agreement with the measured Rabi frequencies | 2 | Partially Supported | Minor | Medium |
| B-05 | the factor k and cryostat attenuation | 2 | Unsupported | Minor | Medium |
| B-06 | frequency dependence quantitatively captured | 2 | Partially Supported | Major | High |
| B-07 | origin of the XY1 discrepancy | 2 | Supported | none | Medium |
| B-08 | measured against simulated Rabi oscillations | 1 | Partially Supported | Minor | Medium |
| B-09 | Fig. 4 labels | 1 | Contradicted | Cosmetic | High |
| C-01 | capacitances extracted from the fit | 2 | Unsupported | Major | High |
| C-02 | deviations from design | 2 | Unsupported | Minor | Medium |
| C-03 | excluding extra pathways fails | 2 | Supported | none | High |
| C-04 | all three path types required | 2 | Contradicted | Major | High |
| C-05 | model accurately predicts experiment | 2 | Partially Supported | Major | High |
| D-01 | suppression by choice of parasitic capacitances | 2 | Partially Supported | Major | High |
| D-02 | making both nulls coincide | 2 | Partially Supported | Major | Medium |
| D-03 | floating against grounded | 2 | Partially Supported | Minor | Medium |
| D-04 | weaker dependence at negative ΔCvictim | 2 | Supported | none | Medium |
| D-05 | off-resonant population suppressed by orders of magnitude | 2 | Partially Supported | Major | High |
| D-06 | nulls at a low-ZZ point | 2 | Supported | none | Medium |
| D-07 | complement or replace compensation | 2 | Unsupported | Minor | High |
| E-01 | other crosstalk mechanisms | 1 | Supported | none | Medium |
| E-02 | parasitic capacitances neglected but exploitable | 2 | Partially Supported | Minor | Medium |
| E-03 | data availability | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhao et al., arXiv:2206.03710 | full_text | confirmed |
| C-002 | Kosen et al., PRX Quantum 5, 030350 (read as arXiv:2403.00285v2) | full_text | confirmed |
| C-003 | Song et al., arXiv:2606.02440 | full_text | confirmed |
| C-004 | Yan et al., Phys. Rev. Applied 10, 054062 (read as arXiv:1803.09813v1) | full_text | confirmed |
| C-005 | Raue et al., Bioinformatics 25, 1923 (2009) | abstract | confirmed |
| C-006 | Zhao et al., PRX Quantum 3, 020301 (read as arXiv:2110.12570v4) | full_text | confirmed |
| C-007 | Aggarwal, dataset, doi:10.5281/zenodo.23668686 (notebook and configuration files read) | full_text | confirmed |

## Appendix C: Limits of this review

- The exact equivalence of checks/ section 8 needs only Table I and the model; the other numerical checks use points read from Fig. 3 (about 3 % in rate, 0.03 GHz) and the reviewer's own implementation, not the authors' data pipeline; fits are sensitive to starting values where the data are not reproduced (XY1).
- The XY1 reduced-model result depends on the weighting chosen (checks/ section 7); the degeneracy of section 8 rests on neither.
- C-005 was read as an abstract only. The record of C-007 is not in the DOI registry queried; it was confirmed on Zenodo.
- Published versions of C-002, C-004 and C-006 were not opened. Of the deposit, only the notebook and configuration files and its file list were read; the raw data were not reprocessed.
- Refs. [13], [14], [21] and background references were not read.
- No electromagnetic simulation of the chip was possible.
- No person has checked this review.
