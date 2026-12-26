# Review of "Collapse and Inversion of the Josephson Potential in a Strongly Driven Superconducting Circuit"

| | |
|---|---|
| Paper | arXiv:2607.14344v3 |
| Notices on the paper | none found on the arXiv listing (2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a strong resonant drive on the readout resonator of a flux-tunable transmon renormalises the Josephson energy by J0 of the drive amplitude, so that it passes through zero and changes sign. The central experimental result stands. The qubit line falls, disappears and returns, and the state-dependent readout signal crosses zero and reverses at the predicted drive. The released raw data support this, and extend it beyond the plotted range. What needs narrowing is the statement that the circuit is free of any detrimental unwanted transitions: the paper's own population data show losses of tens of percent. The novelty statements hold as worded about the inverted state and the limitation it sets, but drive-induced collapse and revival of a Josephson gap was measured in 2007 and should be cited.

**In plain language.** A superconducting circuit behaves like a pendulum, and a strong microwave signal can change the effective gravity it feels. The experiment shows this effective gravity shrinking to nothing and then pointing the other way, so the pendulum rests upside down. The evidence for that is good. The statement about how clean the device is goes further than the evidence.

## 2. What the paper establishes

- The qubit frequency follows the drive-renormalised model: it falls, is lost near θac = 2.4 and revives (C-01, C-02, C-06). One scale factor is fitted after independently measured power corrections (C-03).
- The readout signal proportional to <cos φ> crosses zero and reverses at about 12.3 × 10³ photons, in agreement with simulation up to a free scale and sign (D-01, D-02, D-04, D-05, C-09).
- The averaged model, with a small cos 2φ correction at the collapse, matches Floquet numerics (B-01, B-02, B-04, B-05); the reviewer's own Floquet calculation agrees.
- Fidelity of 98.9% in 332 ns (E-01); most small dips before the collapse are plausibly extrinsic (D-06, E-05).
- Data, notebooks and measurement software are public, which made the checks below possible.

The released spectroscopy sweep continues past the right edge of Fig. 3. The reviewer's independent extraction shows the frequency reaching 1.21 GHz near the first minimum of J0 and falling again, as |J0| predicts with no further parameter. This is stronger evidence for the model than the figure shown, and the authors could include it.

![Refit of the released spectroscopy data with residuals](figures/refit.png)

*What to look at: data right of the red line, turning over at the first minimum of J0. Redrawn by the reviewer from the data of Deve et al., doi:10.5281/zenodo.24761968, CC-BY 4.0; own line extraction, own resonator fit with a 0.14 MHz offset, one fitted power scale; residual panel added.*

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The circuit is not shown free of detrimental unwanted transitions (A-01)

Fig. 19 (CD1), read by eye to about ±0.03: with |1> prepared, the retained population (about 0.94 at low power) is about 0.8 at n = 5.5e3, 0.7 at 9.5e3 and 0.4 to 0.6 near 12e3; with |0> prepared it falls to about 0.75 at 12e3. The paper attributes the labelled dips to extrinsic modes and the losses near the collapse to Landau-Zener processes, and App. G argues that the loss is too weak to spoil the observation. That shows that no transition prevented observing the collapse and inversion, not that there are none that matter. Either that narrower wording, or a stated criterion for "detrimental" with a table of retained population against n, would resolve it.

## 4. Minor and cosmetic points

- F-01, F-02 (both Supported): Wilson et al. (Phys. Rev. Lett. 98, 257003, 2007) measured the dressed gap of a strongly driven single Cooper-pair box following E_J J_m(α) through the first Bessel zero [C-006]; the paper does not cite it, and should. It sees the magnitude only, so it does not show the inverted state, and it does not present the collapse as a limit on drive power. The first-evidence statement would be clearer if it named the sign-sensitive readout of the inverted state.
- B-03: Eq. (C12) with the stated parameters gives E_J2/h = 8.1 MHz, not 17 MHz; a direct Floquet calculation gives 8.13 MHz. The conclusion E_J2 much less than E_C holds.
- A-03: the simulated circuit values of App. C (Table II, Eq. C9) give a coupling of 0.028 against the 0.0216 used; with 0.028 the collapse would sit near 7.4e3 photons. The value used follows from χz.
- A-04, C-04: χz sets the photon-number axis and is listed as measured, but no measurement or uncertainty is shown.
- C-05: loss of the line near the collapse could also come from drive-amplitude noise, since the frequency depends steeply on drive there.
- C-07: no anharmonicity values or uncertainties are given; a fall of |α| near the collapse is not shown.
- C-10: the line is lost before the frequency reaches zero; zero is inferred from the fit.
- D-07: higher-state populations are not quantitatively explained. The parity lifetime taken from ref. 32 (E-06, Supported) is for a circuit with very different parameters.
- E-02, E-03: the driven T1 is assumed, not measured; no leakage comparison between pulse shapes is shown.
- F-03, F-04, F-05: outlook statements (protected qubit, "uniquely", standard mitigation) are untested.
- The spectroscopy pulse sequence is not described; the released metadata show a separate readout after the drive, which is worth stating since it rules out loss of readout contrast as the cause of the vanishing line.

## 6. References

Six sources were read in full. Refs. 16, 28 and 30 support their use. Ref. 29 supports its use in part: it calls ideal cosine-cosine coupling the sparsest in resonances, not free of them, and warns about realistic devices. Ref. 32 supports the parity-lifetime statement, for a circuit with very different parameters. The uncited 2007 work is discussed in section 4. The other references were checked for existence and notices only; ref. 7 carries a correction notice and no claim rests on it.

## 7. Methods

Sound: the two complementary observables, the Floquet check of the averaged model, the published raw data and code. Gaps: the χz calibration and its consistency with the circuit model; no uncertainties on most parameters; no residuals or extracted frequencies; the free sign and scale in the readout comparison; transition classification without drive-frequency dependence.

## 8. What would settle the open questions

1. Retained state population against n with a stated criterion, or narrower wording (I-1).
2. Citation and discussion of the 2007 measurement (F-01, F-02).
3. The χz measurement with uncertainty, and reconciliation with Table II.
4. Extracted f01 and f12 with uncertainties, residuals, and the data beyond n = 25e3.
5. Corrected E_J2 value.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: free of detrimental unwanted transitions | established in part |
| C-09: potential goes to zero and inverts | established |
| D-04: sign reversal shows the inverted state | established |
| D-05: stabilisation at the unstable equilibrium | established |
| F-01: a new limitation | established |
| F-02: first evidence (of the inverted state) | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | free of detrimental unwanted transitions | 2 | Partially Supported | Major | Medium |
| A-02 | resonances scarce or suppressed | 2 | Supported | none | Medium |
| A-03 | θac from p and φzpf | 2 | Partially Supported | Minor | Medium |
| A-04 | χz = −122 kHz | 2 | Unsupported | Minor | High |
| A-05 | unique feature near 12.3e3 photons | 1 | Supported | none | High |
| B-01 | averaging renormalises E_J by J0 | 1 | Supported | none | High |
| B-02 | averaged model plus cos 2φ captures spectrum | 2 | Supported | none | High |
| B-03 | E_J2/h = 17 MHz | 1 | Contradicted | Minor | High |
| B-04 | collapse is general | 2 | Supported | none | Medium |
| B-05 | distinct from Kapitza regime | 1 | Supported | none | High |
| C-01 | line falls, vanishes, revives | 2 | Supported | none | High |
| C-02 | fit captures frequencies | 2 | Supported | none | Medium |
| C-03 | single fit parameter | 2 | Supported | none | Medium |
| C-04 | photon number from fit | 2 | Partially Supported | Minor | High |
| C-05 | loss of signal from charge sensitivity | 2 | Partially Supported | Minor | Medium |
| C-06 | flattening, collapse, inversion reading | 3 | Supported | none | High |
| C-07 | α near −E_C, falling near collapse | 1 | Unsupported | Minor | Medium |
| C-08 | robustness to resonances | 2 | Supported | none | Medium |
| C-09 | potential goes to zero and inverts | 3 | Supported | none | High |
| C-10 | frequency goes to zero and recovers | 2 | Partially Supported | Minor | High |
| D-01 | readout signal reverses | 2 | Supported | none | High |
| D-02 | simulation agrees with data | 2 | Supported | none | Medium |
| D-03 | integration in steady state | 1 | Supported | none | High |
| D-04 | reversal shows inverted pendulum state | 3 | Supported | none | Medium |
| D-05 | stabilised at unstable equilibrium | 3 | Supported | none | Medium |
| D-06 | transfers are extrinsic | 2 | Supported | none | Medium |
| D-07 | higher states explained by collapse | 2 | Unsupported | Minor | Medium |
| E-01 | 98.9% fidelity in 332 ns | 1 | Supported | none | Medium |
| E-02 | measurement-induced relaxation | 2 | Unsupported | Minor | High |
| E-03 | pulse minimises leakage | 2 | Unsupported | Minor | Medium |
| E-04 | phase rotation harmless | 1 | Supported | none | Medium |
| E-05 | most transitions extrinsic | 2 | Supported | none | Medium |
| E-06 | parity lifetime from ref. 32 | 1 | Supported | none | Medium |
| E-07 | small gaps crossed diabatically | 1 | Supported | none | High |
| F-01 | a new limitation | 2 | Supported | none | Medium |
| F-02 | first evidence | 2 | Supported | none | Medium |
| F-03 | new avenues, autonomous stabilisation | 2 | Unsupported | Minor | High |
| F-04 | unique cos 2φ | 2 | Unsupported | Minor | Medium |
| F-05 | standard techniques mitigate | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chowdhury et al., ref. 32, arXiv:2505.00773v2 | full text (preprint) | confirmed |
| C-002 | Hazra et al., ref. 29, arXiv:2606.16055v2 | full text | confirmed |
| C-003 | Dai et al., ref. 16, arXiv:2506.24070v3 | full text (preprint) | confirmed |
| C-004 | Kurilovich et al., ref. 28, arXiv:2501.09161v2 | full text | confirmed |
| C-006 | Wilson et al. 2007, arXiv:cond-mat/0703629v1 | full text (preprint) | confirmed |
| C-007 | Venkatraman et al., ref. 30, arXiv:2108.02861v2 | full text (preprint) | confirmed |
| C-008 | Wang and Safavi-Naeini, ref. 31, arXiv:2304.05601v1 | full text (preprint) | confirmed |
| C-009 | Koch et al., ref. 33, arXiv:cond-mat/0703002v2 | full text (preprint) | confirmed |
| C-010 | Schuster et al. 2005, arXiv:cond-mat/0408367v1 | full text (preprint) | confirmed |
| C-011 | Deve et al., dataset, ref. 54, doi:10.5281/zenodo.24761968 | full text (selected files) | confirmed |

## Appendix C: Limits of this review

- Published versions of the sources above were not opened; findings rest on the arXiv copies.
- Parts of the released archive were read (the Fig. 3, 4, 15, 17 and 18 material); the authors' code was read, not run. The reviewer's refit uses its own line extraction and resonator fit, with an offset chosen to match the paper's correction.
- Fig. 19 and other plot values were read by eye from a rendering.
- Claim C-07 was checked only by stacking spectra; the released anharmonicity analysis was not reproduced.
- References 68 to 70 and most background references were not opened.
- No exhaustive search was made for earlier statements of the limitation in F-01.
- The refit, Floquet calculation and coupling estimate are the reviewer's own and have not been checked by a person.
