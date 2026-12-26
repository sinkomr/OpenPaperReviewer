# Review of "Resonant filling for long-pulse operation of EuXFEL using iterative learning based feed forward"

| | |
|---|---|
| Paper | arXiv:2611.26223, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code (cloud session) 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper tests two forms of iterative learning control for filling superconducting cavities in resonance: adapting the RF drive phase for one cavity, and adapting the piezo tuner drive for seven cavities sharing one source. The main conclusions stand as worded: both were run on cryomodules, phase learning overcame the ponderomotive drop slowly and left errors of order 10°, and piezo learning brought the detuning RMSE of all seven cavities below 10 Hz within about 30 pulses. No Critical or Major problem was found. Two details do not match their figures: the phase curve of Fig. 1 does not follow from the detuning curve beside it, and the "more than 20°" residual error is reached only in brief spikes after 1000 pulses.

**In plain language.** The accelerator cavities change their tune when they are filled with radio-frequency power. The authors let the control system learn, pulse after pulse, how to compensate. It worked in the tests shown, under shorter and milder conditions than the future long-pulse mode, and each result comes from a single demonstration.

## 2. What the paper establishes

- Phase ILC, started from a flat drive phase, gets one cavity past the ponderomotive drop (C-01), after more than a hundred pulses (C-02), with errors near 10° left (C-03).
- Piezo ILC, started from empty tables, reduces the estimated detuning RMSE of seven cavities below 10 Hz (D-03, D-05), with typical levels of a few hertz once vector-sum RF feedback is also on (D-04), and runs stably with that feedback (D-06).
- The closed-form drive phase, Eq. (4), is correct for quasi-static detuning (A-03; re-derived).
- Methods done well: the full pulse-by-pulse history is shown for the detuning experiment, its first 53 pulses isolate the piezo learning from RF feedback, and the paper states the short learning horizon and the open items.

Scope: detuning results are at 10 MV, f1/2 of 31-50 Hz, a 10 ms fill and 20 ms flattop at 1 Hz. Nothing tests the 500 ms pulses of the motivating scenario.

## 3. Main problems

No Critical or Major problem was found.

## 4. Minor and cosmetic points

- **Fig. 1 (A-04, Contradicted, Minor).** The slope of Φref exceeds 360° × the plotted Δf by a constant 60 Hz. The unwrapped phase changes by about 533° where the plotted detuning gives 317°. The trace matches a pre-detuning of 240 Hz, -k(2a)², while the Δf trace uses 180 Hz. The kink at 10 ms follows from this, not from the amplitude step alone. Eq. (4) itself is right. It is worth confirming which Δf0 the experiment's setpoint code used.

![Digitised phase trace of Fig. 1 against the integral of its detuning trace](figures/fig1_phase_check.png)

*The green points should lie on the orange dashed curve; they lie on it only after a constant 60 Hz is added (black). Redrawn from Fig. 1 of Richter et al., arXiv:2611.26223v1: phase trace digitised and unwrapped; comparison curves computed by this review from Eqs. (1)-(3) with the figure's parameters.*

- **Phase error (C-04).** At i = 1000 the sustained error in Fig. 2 is at most about 13°; only spikes near 48.5 ms reach about 23°.
- **Not shown (C-05, C-06).** Neither the drive-phase discontinuities nor any run initialised with Eq. (4) is shown; the faster convergence from such a start is an expectation.
- **Unsourced or unchecked (A-01, A-07).** The range of k has no citation; the ILC content of [4] could not be checked.
- **Caveats on the detuning result.** RF feedback was enabled at pulse 53, so the flat vector sum of Fig. 3 (pulse 100) is not by itself an effect of the piezo learning. C2 and C3 improve sharply at that pulse. The RMSE window, observer settings, α and n are not given, and the estimate that drives the loop also scores it.
- **Phase convergence.** The i = 200 voltage dips further than i = 125 near 50 ms, which is not discussed. The cavity is not named, although "cavities of XM50.1" are mentioned.
- **Notation.** k denotes both the LFD constant and the sample index ("to minimize the error at k = 0").

## 6. References

[1] and [2] were read in full and support their use. [2] had already applied adaptive piezo feed-forward to filling on the same test bench, which readers may wish to compare. [5] was read as its arXiv preprint and provides the estimator; it states that it needs calibrated, offset-free RF signals. [4] could be read only as an abstract, which confirms a simulation of feed-forward resonance control but says nothing about ILC. [3] was not opened.

## 7. Methods

The learning law is standard and its results are shown on hardware. Gaps: one run per experiment, no uncertainties or data statement, no scalar phase-error history, and no independent check of the estimated detuning.

## 8. What would settle the open questions

1. The script and Δf0 behind Fig. 1, and the Δf0 used by the setpoint generator.
2. RMS and maximum phase error against pulse number for the phase experiment.
3. A detuning run with RF feedback off throughout, with time traces of detuning and forward power before and after learning.
4. A phase run initialised with Eq. (4).
5. RMSE window, observer bandwidth and calibration, α and n, and repeated runs.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: experimental evaluation of two approaches | established |
| E-02: both demonstrated experimentally | established |
| C-01: phase ILC overcame the drop | established |
| C-02: convergence was slow | established |
| C-03: substantial residual phase errors | established |
| D-05: all seven cavities below 10 Hz | established |
| D-06: feasibility for vector-sum regulation | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | range of k | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | filling envelope | 1 | Supported | - | High |
| A-03 | drive phase formula | 1 | Supported | - | High |
| A-04 | Fig. 1 phase trajectory | 1 | Contradicted | Minor | High |
| A-05 | transients need active control | 1 | Supported | - | High |
| A-06 | exponential phase in [1] | 1 | Supported | - | High |
| A-07 | ILC simulated in [4] | 1 | Cannot Evaluate | Minor | Medium |
| A-08 | ten times narrower bandwidth | 1 | Supported | - | Medium |
| A-09 | fill exceeds mode periods | 1 | Supported | - | Medium |
| B-01 | common setpoint | 1 | Supported | - | High |
| B-02 | delay compensation by n | 2 | Supported | - | Medium |
| C-01 | drop overcome | 2 | Supported | - | High |
| C-02 | slow convergence | 1 | Supported | - | High |
| C-03 | substantial residual errors | 2 | Supported | - | Medium |
| C-04 | more than 20° after 1000 | 2 | Partially Supported | Minor | High |
| C-05 | drive-phase discontinuities | 1 | Unsupported | Minor | High |
| C-06 | faster with Eq. (4) start | 2 | Unsupported | Minor | High |
| C-07 | SEL preferable | 1 | Supported | - | Medium |
| D-01 | voltage spread | 1 | Supported | - | High |
| D-02 | vector sum flat | 1 | Supported | - | High |
| D-03 | below 10 Hz after 30 pulses | 2 | Supported | - | High |
| D-04 | 3-6 Hz with feedback | 2 | Supported | - | Medium |
| D-05 | all seven below 10 Hz | 2 | Supported | - | Medium |
| D-06 | feasibility | 2 | Supported | - | Medium |
| E-01 | two approaches evaluated | 1 | Supported | - | High |
| E-02 | both demonstrated | 2 | Supported | - | High |
| E-03 | results and phase extension | 1 | Supported | - | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ayvazyan et al., IPAC'10 | full_text | confirmed |
| C-002 | Cichalewski and Sekutowicz, IPAC'22 | full_text | confirmed |
| C-003 | Bellandi et al., Front. Phys. 2023 | abstract | confirmed |
| C-004 | Richter et al., PRAB 2026 (read as preprint) | full_text | confirmed |
| C-005 | Wilkinson et al., FAIR principles | metadata | unverified |
| C-006 | JCGM 100:2008 | metadata | unverified |
| C-007 | Moore, Iterative Learning Control, 1993 ([3]) | metadata | unverified |

## Appendix C: Limits of this review

- [4] was read only as an abstract: publisher and repository hosts were refused by the network; no arXiv copy was found. [3] was not opened.
- [5] was read as arXiv:2506.21207v2; the published version was not opened.
- The benchmarks for the general checklist items (C-005, C-006) were not opened; the ILC-specific items rest on unverified judgement.
- Values from Figs. 1, 2 and 4 were digitised from rendered plots; overlapping traces in Fig. 4 hide some samples.
- No raw data or code is available, and no supplementary material exists.
