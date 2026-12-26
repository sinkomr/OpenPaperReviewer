# Review of "States dressing analysis in a transmon-transmon-bus system"

| | |
|---|---|
| Paper | arXiv:2607.11514v1 (journal reference: JETP Letters 123, 2026; published text not read) |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper studies one device (qubit, transmon coupler, half-wave resonator), fits a circuit Hamiltonian to avoided-crossing spectroscopy and uses it to compute how much of the coupler state is mixed into the computational states (the "dressing" D). The spectroscopy and the fitted model agree well, and the headline range of D from about 1% to about 50% follows from the paper's own parameters. The comparison of the three estimation methods is overstated: the paper's own Fig. 4a shows the effective-mode method lying below the full model for all D under about 18% on the high-frequency side, so it is not a general upper estimate. The main reason is that the two reduced methods leave out the direct qubit-coupler coupling.

**In plain language.** Two quantum bits are linked through a third element, and some of that element's character leaks into the working states. The authors' measurements and model of this look consistent. Their advice on which shortcut calculation gives a safe (too high) estimate does not hold over much of the range. No error rates or lifetimes were measured.

## 2. What the paper establishes

- A fitted three-element model describes the measured mode frequencies and effective couplings well (B-01, B-02, B-03, B-06, B-07).
- Within that model, critical mixing, exchange of mode character and equal couplings occur together to within about 1 MHz (B-09, B-10, B-12).
- The dressing is tunable from about 1% to 50% (C-01, C-07), and the three values quoted at one bias point are consistent with Fig. 4a and, to within a few points, with an independent reimplementation (C-04, C-05, C-06).
- The unperturbed-mode method is within about 0.4 points of D of the full model below D = 2%, though low by about 20% in relative terms (D-05, Minor).
- Types 2 and 3 are about 20% below the full value at high frequency, as Sec. III says (D-01), and type 3 stays below 50% (D-03).
- The importance of hybridisation for gates, and of characterising at the operating point, is supported by the cited literature (E-01, E-06, E-07).

An independent check made for this review: a linear 3x3 model (frequencies of Q, C, bus; couplings 7.861, 14.675, 0.234 MHz) reproduces D(full) = 48.5% at C-bus resonance, 30.5% at fU = 4.2606 GHz and 1.04% at 4.40 GHz.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The effective-mode method is not the upper estimate the conclusions describe (D-04)

Read from the curves of Fig. 4a (D in %):

| fU (GHz) | full | effective | unperturbed |
|---|---|---|---|
| 4.241 | 3.0 | 3.7 | 3.0 |
| 4.245 | 17.9 | 27.4 | 16.1 |
| 4.2525 | 50.4 | not plotted | 37.1 |
| 4.261 | 31.5 | 48.2 | 27.0 |
| 4.2725 | 17.5 | 17.4 | 14.7 |
| 4.30 | 6.3 | 5.3 | 5.1 |
| 4.36 | 1.73 | 1.39 | 1.38 |

The effective-mode value exceeds the full one only between about 4.261 and 4.272 GHz and on the low-frequency branch; no value is plotted between 4.2464 and 4.2608 GHz; elsewhere it is about 20% low at small D. Sec. III says this for the high-frequency region and offers the upper estimate only near the critical point, but Sec. IV calls the method a good upper estimate without that restriction. Read as a wording slip this would be Minor, so the confidence is Medium. The unperturbed method is about 14-26% low across the high-frequency branch, at small D as well as near the critical point.

Derivation (large detuning Delta of C from the resonant pair): full D = (gC-bus^2 + gQ-C^2)/Delta^2 summed over both computational states; the reduced models give gC-bus^2/Delta^2. Ratio = 1/(1 + (7.861/14.675)^2) = 0.78, close to the plotted 0.77-0.81 [C-003 for the (g/Delta)^2 form]. The comparison is also between unlike quantities: the full value is summed over two computational states, the reduced value belongs to one mode. Stating the bound with its range, and including gQ-C in the reduced models (or calling them estimates of the bus-coupler share only), would resolve it.

#### I-2: No obstacle to using the full method with several couplers is shown (D-06)

The quantity the full method computes is, by the paper's Eq. (1), the weight of the computational eigenstates on coupler basis states. With N couplers it is the same sum over a larger eigenvector matrix, or equivalently over all non-computational eigenstates. The stated advantage of the reduced methods is therefore convenience, not reach. The paper's hedge 'straightforwardly' could refer to identifying N coupler eigenstates, which the sum over computational states avoids.

#### I-3: The statement about separately measured modes is not established (E-05)

No coherence time is measured. The evidence is that D(unperturbed) = 26% differs from D(full) = 31% at one bias, and that difference comes largely from what the reduced model leaves out (I-1). Marxer et al. [C-002] model hybridised-mode decoherence from uncoupled-mode rates weighted by participation ratios at each coupler frequency, with good agreement in their gate range. The statement is plausible but not shown here. The advice to characterise at the operating point (E-06) stands.

## 4. Minor and cosmetic points

- D-05: the unperturbed method is about 20% low in relative terms at low D too, not only near the critical point; its error in points is small there, and Sec. III already notes the underestimate.
- C-05, C-06: the 49% and 26% cannot be recomputed from the frequencies quoted in the text with gC-bus = 14.675 MHz (no real solution, and 30%, respectively). The coupling used in Eq. (6) should be stated, with more digits for the frequencies.
- B-04, B-05: the text says geff approaches gQ-bus = 0.234 MHz; the model curves give about 0.47 MHz at 4.40 GHz and about 1.0 MHz at 4.240 GHz. B-11 repeats the starting value.
- B-08: 4.252 GHz is fU at C-bus resonance, not the coupler frequency; the symbol fCc should be fUc.
- C-03: the identity used holds by unitarity and for the sum over |Q> and |bus>; at fU = 4.2606 GHz the two states carry about 24.5% and 6.0% (reviewer's model). Readers using D in T1,eff need per-state weights.
- C-08: D reaches 1% at about 4.240 GHz, not 4.238.
- D-02: no effective-mode value is plotted over part of the range (the two-mode inversion has no solution there); say so.
- A-01, A-02: the 15% and 30% figures are single-device ratios from [C-001] (the first has no citation).
- A-04: quoted frequency minima differ from those the quoted EJ values give (2.855 GHz for both), probably rounding.
- A-05, A-06: fit procedure, uncertainties and data used for the parameters are not given. A-05 cannot be evaluated.
- Wording: the circles described as "in Fig. 3(b)" are in Fig. 4(b); "Section 1/2" refers to Secs. II/III; "analytically" describes numerical calculations.

## 6. References

Full text of seven sources was read, mostly as arXiv versions. [28] (swap duration), [25] (participation-ratio coherence analysis), [17] and [29] support their use. [22] supports its numbers only as one-device ratios. [26] is about cable interconnects and only loosely supports the delocalisation statement. [24] concerns drive-dressed states and does not report degraded coherence; the degradation statement rests on [22] and [25]. The other references were checked for record only; [7] and [14] carry correction notices that do not bear on this paper's claims, and the DOI given for [21] did not resolve.

## 7. Methods

Spectroscopy with raw spectra and a model comparison over a wide tuning range is sound. The full diagonalisation is reproducible from the quoted parameters. Gaps: no fit description, no uncertainties, no data or code statement, the reduced-model coupling is not stated, and no coherence measurements support the coherence discussion.

## 8. What would settle the open questions

1. A signed error table of types 2 and 3 against type 1, with the range where type 2 returns no value (smallest set for I-1, together with item 2).
2. Reduced models with gQ-C included.
3. Per-state participation for |Q> and |bus>.
4. T1 and Tphi of the hybridised states against coupler bias, compared with participation-weighted predictions (I-3).
5. A multi-coupler example, or removal of the claim in I-2.
6. Fit procedure, parameter uncertainties, residuals and data.

No Critical finding was made.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: dressing can limit gate fidelity | established (by the literature) |
| C-01: dressing tunable over a broad range | established |
| B-01: model agrees with spectroscopy | established |
| C-07: D from 1% to 50% and back | established |
| B-09: critical dressing, inversion and equal couplings coincide | established |
| D-04: effective mode is a good upper estimate | established in part |
| E-07: importance of estimating and controlling dressing | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | PALEA and the 15% figure | 1 | Partially Supported | Minor | High |
| A-02 | Incoherent share up to 30% | 2 | Partially Supported | Minor | High |
| A-03 | Dressing as spatial delocalisation | 1 | Supported | none | High |
| A-04 | Flux-tunable ranges | 1 | Partially Supported | Minor | High |
| A-05 | Origin of the parameters | 1 | Cannot Evaluate | Minor | High |
| A-06 | Verification of the Hamiltonian | 2 | Partially Supported | Minor | High |
| B-01 | Agreement of model and spectroscopy | 1 | Supported | none | High |
| B-02 | Coupling order above fUc | 1 | Supported | none | High |
| B-03 | Q-U coupling at far detuning | 1 | Supported | none | High |
| B-04 | Q-L coupling at far detuning | 1 | Contradicted | Minor | High |
| B-05 | Couplings at the lower edge | 1 | Contradicted | Minor | High |
| B-06 | Equal couplings at the critical point | 1 | Supported | none | Medium |
| B-07 | Bus-mode shift from hybridisation | 1 | Supported | none | High |
| B-08 | Labelling of the critical frequency | 1 | Partially Supported | Minor | High |
| B-09 | Coincidence of critical dressing, inversion and equal couplings | 2 | Supported | none | Medium |
| B-10 | Q-C coupling versus detuning | 1 | Supported | none | High |
| B-11 | Q-bus coupling versus detuning | 1 | Partially Supported | Minor | High |
| B-12 | Dominance of the local coupling | 1 | Supported | none | Medium |
| C-01 | Tunable dressing investigated in a three-element system | 2 | Supported | none | Medium |
| C-02 | Three estimation methods | 1 | Supported | none | High |
| C-03 | What the full-method D counts | 2 | Partially Supported | Minor | High |
| C-04 | Full-method value 31% | 1 | Supported | none | High |
| C-05 | Effective-mode value 49% | 1 | Supported | none | Medium |
| C-06 | Unperturbed-mode value 26% | 1 | Supported | none | High |
| C-07 | Range of D from the full method | 2 | Supported | none | High |
| C-08 | Low-frequency end of the range | 1 | Partially Supported | Cosmetic | High |
| D-01 | Underestimate at high frequency | 2 | Supported | none | High |
| D-02 | Effective-mode method near the critical point | 2 | Partially Supported | Minor | High |
| D-03 | Unperturbed mode stays below 50% | 1 | Supported | none | High |
| D-04 | Effective-mode method as an upper estimate | 2 | Partially Supported | Major | Medium |
| D-05 | Range of validity of the unperturbed method | 2 | Partially Supported | Minor | Medium |
| D-06 | Full method said not to extend to several couplers | 2 | Unsupported | Major | High |
| E-01 | Dressing can limit fidelity | 1 | Supported | none | High |
| E-02 | Resolution up to the critical point | 1 | Supported | none | High |
| E-03 | Dressing and effective interactions | 1 | Supported | none | Medium |
| E-04 | Non-linear relaxation error | 2 | Supported | none | Medium |
| E-05 | Characterising coherence from separately measured modes | 2 | Unsupported | Major | Medium |
| E-06 | Characterise at the operating point | 1 | Supported | none | High |
| E-07 | Importance of estimating dressing for gates | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Marxer et al. 2025, arXiv:2508.16437 | full_text | confirmed |
| C-002 | Marxer et al. 2023, PRX Quantum 4, 010314 | full_text (arXiv v2) | confirmed |
| C-003 | Blais et al., arXiv:2005.12667 | full_text | confirmed |
| C-004 | Zhong et al. 2021 | full_text (arXiv) | confirmed |
| C-005 | Niu et al. 2023 | full_text (arXiv) | confirmed |
| C-006 | Wilson et al. 2007 | full_text (arXiv) | confirmed |
| C-007 | Moskalenko et al. 2022 | full_text (arXiv) | confirmed |
| C-008 | Yan et al. 2018 | full_text (arXiv) | confirmed |

## Appendix C: Limits of this review

- The published JETP Letters text was not read (publisher page HTTP 503); findings apply to arXiv v1.
- Sources were read in the parts relevant to their use, several as preprints.
- Background references were checked for record only; [23] not checked; [21] not found by DOI.
- No raw data or code are available. The reviewer's 3x3 model is a linear approximation, not the full transmon Hamiltonian (4).
- Values from Fig. 4a are read from the PDF's vector curves; calibrated on the axis ticks and checked against the red marker at 4.261 GHz; on the steep parts near the critical point, values are sensitive to 0.1 MHz in fU.
