# Review of "Effects of residual exchange coupling on simultaneously driven spin qubits"

| | |
|---|---|
| Paper | arXiv:2609.15751, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper drives two exchange-coupled Si spin qubits at once and reads out one of them (Q2). The main observations hold: a beat appears in Q2's Rabi oscillations and moves with J, the chevron splits into two patterns at J/h = 1.2 MHz, the beat node disappears when the two Rabi frequencies differ enough, and the model reproduces these features. The quantitative link between model and data is weaker. No drive-frequency calibration is shown, and at exact resonance the paper's Hamiltonian does not follow its own traces in detail. The proposed use of unequal Rabi frequencies to protect parallel gates is not tested, and a calculation with the paper's model finds no useful protection for single π or π/2 pulses.

**In plain language.** Two tiny quantum bits that are weakly linked disturb each other when both are operated together, and the experiment shows this clearly for one of them. The explanation matches the general shape of the data but not all the numbers. One suggested fix was only seen during long continuous driving, not during the short operations a computer would use.

## 2. What the paper establishes

- A beat appears under simultaneous drive and not under single drive (B-02), on the scale h/J (B-03), and its node moves earlier as J rises (C-01, C-02).
- At one strong-coupling setting two split chevron patterns appear (D-03), consistent with conditional resonances (D-05). The weak-coupling chevron keeps its shape (D-01).
- Unequal Rabi frequencies remove the node in long continuous drives (E-01, E-02).
- The rotating-frame Hamiltonian is correct, gives a maximally entangled state at the node, classifies the regimes and reproduces the main features (F-01 to F-04).
- Errors from exchange vanish for gates much faster than h/J, in the model (G-01).
- Single-drive controls and a continuous sweep of the Rabi difference are good features of the measurement. A-01, B-01 also stand.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The drive condition is not documented, and the model at that condition does not follow the traces (A-04)

The text says both qubits are driven on resonance but shows no calibration. At exact resonance with equal Rabi frequencies, Eq. (2) predicts two beat components of nearly equal weight (ratio 0.82 to 0.93). Fits to the plotted data give 0.24 to 0.68, with 0.26 in Fig. 1b, so the beat is shallower than the model's. Detunings of 0.1 to 0.3 MHz, or for most traces unequal Rabi frequencies, would improve the agreement (hypotheses from this review's fits, not measurements). Qualitative conclusions do not depend on this; a quantitative account of the node positions does. Resolution: Ramsey or spectroscopy of each qubit with the other drive on, and Eq. (2) overlaid on Figs. 1 to 3.

#### I-2: The rule of unequal Rabi frequencies goes beyond the measurements (G-02)

No gate is measured. With Eq. (2) at J/h = 0.16 MHz and ΩQ2 = 1.1 MHz, making |Ω−| = 0.3 MHz > J/h gives π-pulse infidelities of 5.1e-3 to 9.5e-3, against 5.2e-3 for equal Rabi frequencies (calculation; square pulses). The same model does show suppression in long continuous drives. Removing a beat there needs times of order 1/|Ω−|, longer than a gate. Resolution: simultaneous randomized benchmarking against |Ω−|, or an error calculation.

## 4. Minor and cosmetic points

- A-02: [18] says heating was ruled out for its crosstalk; only [19] supports heating.
- A-03: residual-exchange theory under drive is not cited.
- B-04: heating as the cause of faster decay is untested.
- B-05: an unchanged Rabi frequency cannot exclude shifts of about 0.1 to 0.2 MHz, comparable with J.
- C-03: 1/τnode is about 0.9 J/h even at the weakest exchange-pulsed coupling.
- C-04: Eq. (1) imposes a full node that the 187 kHz trace does not show; node positions change by at most 5% with a freer fit.
- C-05: the text places the departure at J/h ≳ Ω = 1.1 MHz; no point exceeds 0.79 MHz, and the departure grows as J approaches Ω.
- C-06: "more complex dynamics" is a suggestion. Resonant, equal-Rabi Eq. (2) predicts a node at h/J, but drive offsets within that model could also move it.
- D-02: J/(hΩ) = 1.6 is described as ≫.
- D-04: quoted centres differ by 1.0 MHz and the panel suggests about 1.5 MHz, against J/h = 1.2 MHz.
- D-06: the supplementary simulation is not available.
- E-03: independence is inferred from Q2 alone.
- G-01 (Supported; a caveat): no scale is given. In the model a π pulse 14 times shorter than h/J still has about 5e-3 infidelity.

## 6. References

[15], [19], [22], [24] and [25] support their use. [18] supports it in part. [30] (Supplemental Material) could not be read. Other references were checked only as records or not at all; [13] and [16] were not looked up successfully. The record of [2] carries a correction.

## 7. Methods

Sound: single-drive controls, continuous Rabi-difference sweep, correct two-spin Hamiltonian. Gaps: no off-resonant-drive control; Q1 not shown; J, drive-frequency and Rabi calibrations without data or uncertainties; fit function assumes a full node; no model overlay; no gate test; no data or code statement.

## 8. What would settle the open questions

Smallest set for the Major findings: (1) calibrated drive and Rabi frequencies of both qubits, under drive, at each J; (2) fits of Eq. (2) to the Fig. 1b and Fig. 2a traces with those values and the pulse shape; (3) simultaneous benchmarking against |Ω−|. Then: off-resonant second tone, Q1 and joint readout, J beyond 1.1 MHz, several J at strong coupling, the supplement, and released data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: beating under simultaneous drive | established |
| C-01: node moves earlier with J | established |
| C-02: beat frequency proportional to J | established |
| D-03: two split chevrons | established |
| E-02: suppression by Rabi difference | established |
| F-04: model reproduces main features | established (qualitatively) |
| G-01: fast gates make effects negligible | established as a limit of the model; no gate measured |
| G-02: unequal Rabi frequencies protect gates | established in part (continuous drive only; not for gates) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 10 kHz exchange in a record-fidelity experiment | 1 | Supported | none | High |
| A-02 | Source of drive-induced frequency shifts | 1 | Partially Supported | Minor | Medium |
| A-03 | Not thoroughly investigated | 2 | Partially Supported | Minor | Medium |
| A-04 | Drives set on resonance at every J | 1 | Cannot Evaluate | Major | Medium |
| B-01 | Rabi frequency 1.1 MHz | 1 | Supported | none | High |
| B-02 | Beating under simultaneous drive | 2 | Supported | none | High |
| B-03 | Node on the scale h/J | 2 | Supported | none | High |
| B-04 | Faster decay attributed to heating | 2 | Unsupported | Minor | High |
| B-05 | Frequency shifts excluded | 2 | Partially Supported | Minor | High |
| C-01 | Node moves earlier with J | 2 | Supported | none | High |
| C-02 | Beat frequency proportional to J | 2 | Supported | none | Medium |
| C-03 | Node rate closely equal to J/h | 2 | Partially Supported | Minor | Medium |
| C-04 | Sinusoid with a cosine envelope | 1 | Partially Supported | Minor | Medium |
| C-05 | Departure from linearity when J exceeds Ω | 2 | Partially Supported | Minor | High |
| C-06 | More complex dynamics at stronger coupling | 2 | Unsupported | Minor | High |
| D-01 | Chevron under simultaneous drive at weak coupling | 2 | Supported | none | High |
| D-02 | Strong-coupling setting | 1 | Partially Supported | Minor | High |
| D-03 | Two exchange-split chevrons | 2 | Supported | none | Medium |
| D-04 | Splitting equals J | 2 | Partially Supported | Minor | Medium |
| D-05 | Transitions behind the two resonances | 1 | Supported | none | High |
| D-06 | Strong-coupling simulation agrees with data | 2 | Cannot Evaluate | Minor | High |
| E-01 | No node at large Rabi difference | 2 | Supported | none | High |
| E-02 | Suppression when the difference exceeds J | 2 | Supported | none | Medium |
| E-03 | Independent rotations | 2 | Partially Supported | Minor | Medium |
| F-01 | Rotating-frame Hamiltonian | 1 | Supported | none | High |
| F-02 | Maximally entangled state at the node | 2 | Supported | none | High |
| F-03 | Three regimes | 2 | Supported | none | Medium |
| F-04 | Model reproduces the main features | 2 | Supported | none | Medium |
| G-01 | Fast gates make entangling effects negligible | 2 | Supported | none | Medium |
| G-02 | Unequal Rabi frequencies protect parallel gates | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Takeda et al., arXiv:2608.11072 | full_text | confirmed |
| C-002 | Xue et al., PRX 9, 021011 | full_text | confirmed |
| C-003 | Undseth et al., PRX 13, 041015 | full_text | confirmed |
| C-004 | Zajac et al., Science 359, 439 | full_text | confirmed |
| C-005 | Janda et al., arXiv:2603.08577 | full_text | confirmed |
| C-006 | Heinz and Burkard, arXiv:2105.10221 | full_text | confirmed |
| C-007 | Heinz et al., arXiv:2308.11308 | full_text | confirmed |
| C-008 | Watson et al., Nature 555, 633 | full_text | confirmed |

The checklist cards' own benchmark sources are listed in Appendix C.

## Appendix C: Limits of this review

- Supplemental Material [30] not available.
- Reanalysis uses marker positions from the figure files of the arXiv source, not raw data; no uncertainties propagated.
- Model calculations use square pulses; the paper uses raised-cosine pulses.
- Literature search was brief; an APS meeting abstract that appeared in it could not be opened (host blocked).
- The benchmark sources printed on the core checklist cards were not opened and no finding rests on them.
- Sources were read as arXiv versions where a journal version exists, and by searching for the relevant passages, not cover to cover.
