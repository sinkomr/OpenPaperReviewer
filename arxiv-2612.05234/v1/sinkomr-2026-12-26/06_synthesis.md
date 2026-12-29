# Review of "Degenerate Parametric Amplification in a Superconducting Millimeter-Wave Nanowire Resonator"

| | |
|---|---|
| Paper | arXiv:2612.05234, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a resonant NbTiN nanowire kinetic-inductance parametric amplifier near 91 GHz at 1.2 K: a Kerr coefficient of about -2 kHz per photon, two-pump gain approaching 18 dB with a 37 MHz gain-bandwidth product, 1 dB compression near -77 dBm, phase-sensitive gain and an SNR improvement that tracks gain. These headline results stand. The main problem is in the phase-sensitive measurement: the plotted theoretical curve does not follow the data between the maxima and minima, although the text presents the interference law as holding with only the phase drifting. Smaller problems are a Kerr uncertainty range that does not follow from the stated calibration error, a sentence about single-pump gain that its own figure contradicts, and several background citations that say less than, or something other than, what they are cited for.

**In plain language.** The authors built a tiny superconducting circuit that boosts very high frequency radio signals, and their data show that it does. It also boosts or suppresses a signal depending on its timing, as such amplifiers should. The curve they draw to explain that second effect does not match their points well. How much noise the amplifier itself adds has not been measured, and the paper says so.

## 2. What the paper establishes

- A resonant amplifier at 91 GHz and 1.2 K with pump-dependent gain (A-07, C-01), on one device (A-01, A-02).
- A Kerr shift of about -2 kHz per photon at the nominal calibration (B-01), with the expected line-shape evolution (B-03). The review's recomputation from Fig. 2a agrees.
- Gain spectra described well by the input-output model in fits (C-02), a gain-bandwidth product of 36 to 39 MHz (C-04) and compression near -77 dBm (C-05).
- Phase-dependent gain with a period near 1/(2δf), maxima and depth consistent with signal-idler interference (D-01, D-03).
- SNR improvement following gain (E-01, E-02), with the hanger noise penalty correctly described (E-03, E-04).
- Loss of gain with temperature recovered by retuning the pumps, a useful control (F-01); single-pump gain like earlier work (F-03).
- Supporting statements that stand: A-04, A-06, C-07, and the prospects and significance as worded (G-06, G-07).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The phase-sensitive curve does not follow the data (D-02)

Appendix D says the gain extrema are unevenly spaced because the phase drifts slowly, "while the phase-sensitive gain relation itself is unchanged", and Fig. 3(b) plots Eq. (D7). On both flanks of nearly every dip the measured points lie above the curve, by about 3 to 9 dB at the times read, and the time spent below 0 dB is about half what a cos² law with these maxima gives (about 2.7-4 s per dip against about 5.5-7.4 s). A slowly varying phase cannot change that fraction. The observation of phase-sensitive gain is not in doubt; the statement that the measured trace obeys the plotted law is not supported. Possible causes include compression of the amplified quadrature, a third coherent tone at Ω0, non-slow phase motion or a processing step; the paper tests none, and this review cannot choose among them. Showing the fitted parameters, residuals and raw complex trace, or stepping the phase, would settle it.

![Fig. 3(b) of the paper, cropped: measured points and fitted curve](figures/fig3b.png)

*Look at the flanks of each dip: the points sit above the curve. From Fig. 3(b) of Rawnak et al., arXiv:2612.05234v1; cropped and rescaled.*

## 4. Minor and cosmetic points

- B-02: ±3 dB gives |K|/2π of 1 to 4 kHz per photon, not 1 to 3.
- F-02: "At low pump powers, the response remains close to zero gain", but the weakest trace in Fig. 8 reaches about 7 dB. The Fig. 8 y axis has no unit.
- D-04: -25 dB rests on a single sample; other sampled minima are about -9 to -19.5 dB.
- D-05: the minima spacings alternate (about 18.4 and 23.6 s), which slow drift alone does not explain. A coherent tone at Ω0 is one hypothesis.
- C-06: the pump-mixer local oscillator sits at Ω0; its leakage is not reported.
- C-03: the -55 dBm pump power inherits the factor-2 uncertainty of K; Ω0 and the pump imbalance are not given.
- C-08, A-03: the 35 dB cross-check and the film Lk and Tc are stated without data.
- G-02: ref. [6] does not show the "limited operating bandwidth"; its +16 dB gain at 95 GHz is not mentioned.
- G-04: "one has to operate at ∼100 GHz" is too strong for amplification near 1 K.
- G-05: the cited CADEx design uses incoherent detectors, not a parametric amplifier.
- G-01, G-03, A-05 (cosmetic): the reason given in ref. [8] is broader than the amplifier alone; ref. [13] is not a Josephson amplifier; ref. [24] gives a BCS estimate, not an observed gap.
- Fig. 3(a) cites Eq. (5) for the fits, whereas Appendix C fits Eq. (C1) with an added phase. The κ and φ panels of Fig. 6 are constant by construction.

## 6. References

Refs. [23], [29] and [32] support their use. Refs. [6], [8], [18] and [24] support it in part, and [13] does not support the word Josephson. All of these were read in full text. Ref. [38] was opened for the second-port remark and for G-04. Ref. [7] was opened for the coupler design. Background references were not checked.

## 7. Methods

Power calibration is stated to ±3 dB but not itemised. The gain fits are clear about fixed values but not about the imbalance and operating frequency. The phase-sensitive analysis lacks parameters and residuals. The noise measurement supports what is claimed and no more. The temperature retuning is a sound control; probe-off and pump-off traces are missing. One device is reported and no data or code statement is given.

## 8. What would settle the open questions

No finding is Critical. In order of value:

1. The raw complex transmission against time for Fig. 3(b), with fit parameters and residuals, or a stepped-phase repeat (D-02).
2. Output spectra with pumps on and probe off, showing leakage at Ω0 (C-06, D-05).
3. A table of fitted parameters including Ω0 and imbalance, and an attenuation budget (C-03, B-02).
4. A calibrated noise source for added noise in quanta (G-07).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-07: resonant amplifier near 91 GHz at 1.2 K | established |
| B-01: K/2π about -2 kHz per photon | established |
| C-01: phase-insensitive gain approaching 18 dB | established |
| C-04: gain-bandwidth product 37 MHz | established |
| C-05: P1dB about -77 dBm | established |
| D-01: phase-sensitive amplification and deamplification | established |
| G-06: practical route to W-band resonant amplification | established |
| G-07: pathway toward low-noise amplification | established as a prospect; added noise not measured |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Single hanger-coupled resonator | 1 | Supported |  | High |
| A-02 | Nanowire dimensions | 1 | Supported |  | Medium |
| A-03 | Film sheet inductance and Tc | 1 | Cannot Evaluate | Minor | High |
| A-04 | Slotline coupling of both fields | 1 | Supported |  | Medium |
| A-05 | NbTiN gap frequency | 1 | Partially Supported | Cosmetic | High |
| A-06 | Aluminium gap limit | 1 | Supported |  | High |
| A-07 | Resonant amplifier at 91 GHz and 1.2 K | 2 | Supported |  | High |
| B-01 | Kerr coefficient | 2 | Supported |  | High |
| B-02 | Quoted uncertainty range of K | 1 | Contradicted | Minor | High |
| B-03 | Kerr line-shape evolution | 1 | Supported |  | High |
| C-01 | Phase-insensitive gain | 2 | Supported |  | High |
| C-02 | Gain model reproduces spectra | 1 | Supported |  | High |
| C-03 | Inferred on-chip pump power | 1 | Partially Supported | Minor | Medium |
| C-04 | Gain-bandwidth product | 2 | Supported |  | High |
| C-05 | 1 dB compression power | 2 | Supported |  | Medium |
| C-06 | No pump tone at the centre frequency | 1 | Partially Supported | Minor | Medium |
| C-07 | Advantages of the two-pump scheme | 1 | Supported |  | High |
| C-08 | Pump-power consistency check | 1 | Cannot Evaluate | Minor | High |
| D-01 | Phase-sensitive amplification observed | 2 | Supported |  | Medium |
| D-02 | Ideal interference law describes the trace | 2 | Contradicted | Major | High |
| D-03 | Maxima reach the signal-idler limit | 1 | Supported |  | High |
| D-04 | Depth of deamplification | 1 | Partially Supported | Minor | High |
| D-05 | Cause of the uneven spacing | 1 | Unsupported | Minor | Medium |
| E-01 | SNR improvement follows gain | 1 | Supported |  | High |
| E-02 | NKIPA output noise below system noise | 1 | Supported |  | Medium |
| E-03 | Unused port adds noise | 1 | Supported |  | High |
| E-04 | Single-sided coupling remedy | 1 | Supported |  | High |
| F-01 | Temperature loss of gain is detuning | 1 | Supported |  | High |
| F-02 | Low single-pump power gives no gain | 1 | Contradicted | Minor | High |
| F-03 | Single-pump behaviour matches literature | 1 | Supported |  | Medium |
| G-01 | Why the earlier readout used low transmon frequency | 1 | Partially Supported | Cosmetic | Medium |
| G-02 | Earlier 95 GHz devices | 2 | Partially Supported | Minor | Medium |
| G-03 | Sub-30 GHz Josephson amplifiers | 1 | Partially Supported | Cosmetic | High |
| G-04 | 1 K operation requires about 100 GHz | 1 | Partially Supported | Minor | Medium |
| G-05 | CADEx motivates quantum-limited amplifiers | 1 | Partially Supported | Minor | High |
| G-06 | Practical route to W-band amplification | 2 | Supported |  | Medium |
| G-07 | Pathway to low-noise applications | 2 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Anferov et al., Phys. Rev. Applied 13, 024056 (2020) | full_text | confirmed |
| C-002 | Anferov et al., low-loss mm-wave resonators, arXiv:2311.01670 | full_text | confirmed |
| C-003 | Popinciuc et al., arXiv:1202.4774 | full_text | confirmed |
| C-004 | Sellem et al., arXiv:2304.01425 | full_text | confirmed |
| C-005 | Xu et al., arXiv:2209.13652 | full_text | confirmed |
| C-006 | Khalifa and Salfi, arXiv:2209.14523 | full_text | confirmed |
| C-007 | Kurilovich et al., arXiv:2501.09161 | full_text | confirmed |
| C-008 | Wang et al., doi:10.1063/5.0332052 | full_text | confirmed |
| C-010 | Frasca et al., arXiv:2312.00748 | full_text | confirmed |
| C-011 | Aja et al. (CADEx), arXiv:2206.02980 | full_text | confirmed |
| C-012 | JCGM 100:2008 (GUM); dropped, not relied on | none | removed |
| C-013 | Caves, Phys. Rev. D 26, 1817 (1982); dropped, not relied on | none | removed |

## Appendix C: Limits of this review

No raw data were available; values from figures were read by eye from 300 dpi renders, with the stated uncertainties. The causes of the Fig. 3(b) misfit could not be tested. Ref. [12] and most background references were not opened. Statements of standard practice are the review's judgement; two sources recalled for them (JCGM 100 and a noise-limit paper) were not opened and were dropped. Phase 7 was run by a separate agent of the same model.
