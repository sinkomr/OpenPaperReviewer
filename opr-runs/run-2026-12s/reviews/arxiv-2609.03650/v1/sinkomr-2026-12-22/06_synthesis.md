# Review of "Low-Frequency Charge Noise in Bilayer Graphene Quantum Dots"

| | |
|---|---|
| Paper | arXiv:2609.03650v1 |
| Notices on the paper | none found (only v1 listed) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports transport noise spectroscopy of gate-defined bilayer-graphene (BLG) quantum dots, with a median amplitude of 1.16 µeV/√Hz at 1 Hz, and cross-checks on a double dot, a resonator device and a WSe2 device. The measured median stands: the 85 operating points plotted in Fig. 3 give 1.17 µeV/√Hz, and it is inside the range established for other platforms. Three further statements need narrowing. The sensor-power data in Fig. 3(n,p) show a trend that the text says is absent; the TMD comparison resolves only differences larger than about a factor of 2 in noise power; and the qubit estimates on page 6 do not hold up, mainly because T1 = 410 ps does not follow from the stated noise level and tunnel coupling (for 1/f noise the golden rule gives about 5 ns) and the comparison values from GaAs are a far-from-sweet-spot value and a lower bound.

**In plain language.** The authors measured how much the electrical environment of these tiny graphene devices jitters. The amount they found is ordinary compared with other materials, and that part is well shown. Some of the further conclusions, about what does not affect the jitter and how long a quantum bit would last, go further than the data or the calculations allow.

## 2. What the paper establishes

- A device-level median of about 1.16 µeV/√Hz at 1 Hz with a stated 10-90 spread of 0.41 to 2.24 (A-03), by an established flank method (A-01).
- That this lies within the reported range for GaAs, Si and Ge dots and is not an outlier (A-04, A-05).
- No resolved trend with carrier number or dot position (B-02, B-04), and a visible change between repeated sweeps (B-05).
- Values of the same order on a double dot and, with an independent resonator readout, on a second device (C-01, C-02). This is a useful cross-check of the method.
- Correct reporting of the recent high-frequency result (D-06), and an estimate Tφ = 140 ps that follows from the stated 1/f assumption (D-02). A-06 (the platform is little explored) is consistent with the other recent BLG study.

All operating points are plotted individually in Fig. 3, which made the checks below possible.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Charge-sensor operating point changes the noise (B-01, B-07)

The paper reports no systematic dependence on sensor power and "negligible sensor-induced activation". Read from the vector graphics of Fig. 3(p), σµ is 3.7 to 4.9 µeV in sensor blockade and 6.3 to 11.3 µeV at sensor onset, with no overlap; median S1 is 0.43, 0.53 and 1.8 µeV²/Hz for blockade, flank and onset. The cause could be dissipated power, the different sensor-gate voltage, noise from a conducting sensor, or drift; the data do not separate them. The abstract's statement that nothing "shows a reproducible trend" therefore holds for occupation, position and bias, within a scatter of a factor of several, but not for sensor conditions. The sweep was run once, so reproducibility is untested either way. A randomised repeat that varies sensor bias at fixed gate voltage would settle it.

#### I-2: "Intrinsic" origin is not shown (B-11)

Weak dependence on tuning does not say where the traps are. Page 3 itself allows a common source in amorphous oxide or metal-gate interfaces, and these devices have both. No spectra at peak top or blockade are shown to bound setup noise. Page 5 argues against artefacts of technique, which the resonator data support, but not for a semiconductor origin. What stands is a noise level of these devices that occupation, position and bias do not strongly set.

#### I-3: No TMD penalty is shown only to within about a factor of 2 (C-05)

The 16 TMD charge states have a median near 2.6 µeV²/Hz, and the plotted TMD median is 3.6, against 1.35 for pristine BLG. The text gives no TMD number. With one device of each kind and sweep-to-sweep differences of up to 9 times on the pristine device, such a ratio cannot be confirmed or excluded. The values do lie mostly within the pristine spread, and "no measurable" increase is correct in the sense that none is resolved; the finding is that the resolution is not stated.

#### I-4: The relaxation and coherence estimates and their comparisons (D-01, D-05, D-07)

Calculation: with Γ1 = Sδ(f)/(4ħ²) [C-001], f = 4 GHz and Sδ = 1.35 µeV²/Hz × (1 Hz/f), T1 = 5.1 ns (2.6 ns for γ = 0.97), not 410 ps. The quoted number equals ħ²/(πS), 4π shorter; the supplement with the authors' formula was not available. An exponent near 0.89 would also give 410 ps, but the paper's Tφ = 140 ps implies one near 0.99. The 1/f value at 4 GHz is also about 27 times below (in amplitude; about 20 for γ = 0.97) the white noise that Ref. [52] measured there [C-002]. T2* = 390 ps inherits T1 (5.1 ns would give 670 ps) and is compared with values Ref. [6] calls lower bounds [C-003]. The GaAs 250 ps is a linewidth value away from the sweet spot, where the same work reports about 7 ns [C-004]; 400 ps is a stated lower bound [C-005]. The agreements therefore do not show that charge noise limits coherence.

#### I-5: Implications for qubits go beyond the measurement (D-08, D-09)

The 1 Hz amplitude shows that BLG has no evident disadvantage on this figure of merit. It does not by itself validate coherent operation, and "no obstacles" for spin and valley qubits goes beyond page 6, which argues that they couple only indirectly to charge noise but says no quantitative prediction can be made.

## 4. Minor and cosmetic points

- The resonator S1 is 1.30 µeV²/Hz in the text but 1.48 in Figs. 2 and 4(b); no uncertainties support "within experimental uncertainty" (C-03).
- A DQD value of about half the single-dot median does not indicate weak correlation: uncorrelated dots would double the power (C-04).
- Trap location from absent screening, and traps outside the graphene, are not established (B-03, B-08).
- Bias independence is stated "within the statistical uncertainty", but none is given (B-06).
- σµ depends on unstated cut-offs; plotted values exceed what the median power law implies (A-02).
- Refs. [28, 36] are Si-MOS and Si/SiGe, the reverse of the order printed, and [28] finds an exponent near 0.7 (D-04).
- Tφ = 720 ps cannot be checked (D-03); temperature data are only in the supplement (B-09).
- The summary statement on decoupling from operating conditions should exclude the sensor (B-10); "does not inherently degrade" rests on one device and one layer (C-06).
- Fig. 2 labels the median line "mean"; Fig. 3(a) gives the plunger-gate energy axis in µeV, which appears to be a unit error; no data or code statement was found.

## 6. References

The records of all 55 references were looked up and agree; [10], [28], [35], [39] and [40] carry correction notices, which were not read. Refs. [52], [20], [23], [26], [36], [39] and [44] support their use. Refs. [6], [10], [22], [25], [28] and [53] support it in part: [6], [22] and [53] lose a qualification (bound or operating point), [25] reports only a very slight bias effect, [28] finds an exponent near 0.7, and the range quoted from [10] does not name Ge/SiGe. Other references were not opened.

## 7. Methods

The flank method is standard and the breadth of the parameter study is a strength; all points are shown. Gaps: no noise-floor spectra or subtraction in the main text; record length, sampling rate and fit range unstated; no uncertainties; sweep order unstated; comparisons across devices rest on one spectrum or one device; qubit formulas are only in the unavailable supplement.

## 8. What would settle the open questions

Most decisive first. No Critical findings exist.

1. The S6 formulas and spectral convention, with T1 and Tφ over a range of γ.
2. A randomised sensor sweep with sensor bias varied at fixed gate voltage.
3. PSDs at peak top and blockade, raw traces and analysis code.
4. A stated TMD median with uncertainty, from more than one device of each kind.
5. Measured T1 and T2* at zero detuning on a device whose noise is measured.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: median 1.16 µeV/√Hz | established |
| A-04: within the range of other platforms | established |
| B-01: no reproducible trend with tuning | established in part |
| B-11: intrinsic semiconductor noise | established in part |
| C-01: consistent in double dots | established |
| C-02: confirmed by resonator readout | established |
| C-05: no measurable increase with TMD | established in part |
| D-08: BLG validated as viable platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | flank method | 1 | Supported | none | High |
| A-02 | integrated noise as a metric | 1 | Partially Supported | Minor | Medium |
| A-03 | median amplitude | 2 | Supported | none | High |
| A-04 | within the reported range | 2 | Supported | none | High |
| A-05 | not elevated despite fabrication | 2 | Supported | none | Medium |
| A-06 | platform largely unexplored | 1 | Supported | none | Medium |
| B-01 | no trend with tuning | 2 | Partially Supported | Major | High |
| B-02 | carrier number | 2 | Supported | none | Medium |
| B-03 | trap location from absent screening | 2 | Unsupported | Minor | Medium |
| B-04 | dot position | 2 | Supported | none | Medium |
| B-05 | repeats differ | 2 | Supported | none | Medium |
| B-06 | source-drain bias | 2 | Partially Supported | Minor | Medium |
| B-07 | charge-sensor power | 2 | Contradicted | Major | High |
| B-08 | traps outside the graphene | 2 | Unsupported | Minor | Medium |
| B-09 | temperature | 2 | Cannot Evaluate | Minor | Low |
| B-10 | stochastic and decoupled | 2 | Partially Supported | Minor | Medium |
| B-11 | intrinsic noise | 2 | Partially Supported | Major | Medium |
| C-01 | double dot | 2 | Supported | none | Medium |
| C-02 | resonator confirmation | 2 | Supported | none | Medium |
| C-03 | agreement within uncertainty | 2 | Partially Supported | Minor | High |
| C-04 | weak correlation | 2 | Unsupported | Minor | Medium |
| C-05 | TMD, no measurable increase | 2 | Partially Supported | Major | Medium |
| C-06 | TMD does not inherently degrade | 2 | Partially Supported | Minor | Medium |
| D-01 | relaxation time | 2 | Contradicted | Major | Medium |
| D-02 | far-detuned dephasing | 2 | Supported | none | Medium |
| D-03 | sweet-spot dephasing | 2 | Cannot Evaluate | Minor | Low |
| D-04 | validity of 1/f in Si | 1 | Partially Supported | Minor | High |
| D-05 | coherence limited by charge noise | 2 | Unsupported | Major | Medium |
| D-06 | high-frequency study | 1 | Supported | none | High |
| D-07 | GaAs comparison | 2 | Unsupported | Major | High |
| D-08 | viable platform | 2 | Partially Supported | Major | Medium |
| D-09 | no obstacles | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Schoelkopf et al., Qubits as spectrometers of quantum noise | full text (relevant sections) | confirmed |
| C-002 | Ref. [52] | full text (relevant sections) | confirmed |
| C-003 | Ref. [6] | full text (relevant sections) | confirmed |
| C-004 | Ref. [22] | full text | confirmed |
| C-005 | Ref. [53] | full text | confirmed |
| C-006 | Ref. [10] | full text (relevant passage) | confirmed |
| C-007 | Ref. [36] | full text (relevant passages) | confirmed |
| C-008 | Ref. [28] | full text (relevant passages) | confirmed |
| C-009 | Ref. [39] | full text (relevant passages) | confirmed |
| C-010 | Ref. [26] | full text (relevant passages) | confirmed |
| C-011 | Ref. [25] | full text (relevant passages) | confirmed |
| C-012 | Ref. [20] | full text (relevant passages) | corrected |
| C-013 | Ref. [23] | full text (relevant passages) | confirmed |
| C-014 | Ref. [44] | full text (opening sections) | confirmed |

Checklist card sources are part of the method and were not re-verified in this run.

## Appendix C: Limits of this review

- Supplementary sections S1 to S6 were not available; no data or code.
- Values from figures were read from the PDF's vector marker positions; colour assignments of repeated sweeps were sampled from a rendering.
- The T1 finding rests on a reconstruction of the paper's formula.
- Several sources were read in their preprint versions and only in the relevant passages; correction notices were not read.
- Citation verification covers the sources this review relies on (Appendix B), all opened. The paper's other references were checked as records only; Refs. [7], [8], the spin and valley lifetime references and others were not opened, and no finding rests on them.
