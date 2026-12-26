# Review of "Suppressing Cavity Frequency Noise Using a Kerr Nonlinearity"

| | |
|---|---|
| Paper | arXiv:2608.03440, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that pumping a noisy Kerr microwave cavity turns a resonance that jumps by tens of MHz into a dressed mode that is steady to a fraction of a MHz. That central observation holds: from the plotted points the standard deviation falls from 23.2 MHz to 0.297 MHz. The quantitative account around it is weaker. The noise model adds component deviations linearly where variances add, so its coefficients and the statements about which noise dominates are not reliable, and some contradict the paper's own fit figure. The 1/f floor, its instrumental origin, the 7.6 MHz "unperturbed" linewidth, the reproduction by simulation and the retained high-frequency sensitivity are each established only in part or not at all.

**In plain language.** A microwave resonator whose frequency shakes badly can be made to hold still by driving it hard with a second tone, and the paper shows this convincingly. How quiet it gets, and why the remaining noise looks as it does, is less firmly shown. Whether the trick keeps the device sensitive to fast signals was not measured.

## 2. What the paper establishes

- A pump produces the dressed signal/idler modes and the signal branch is far steadier than the bare resonance (B-01, B-02, C-01), with no active control loop (D-06).
- The reduction between the two records is 1.5 to 2 orders of magnitude, depending on the measure and averaging time (C-04).
- The mode follows the driven-Kerr model in frequency against pump power, and Kerr feedback is an established mechanism that must act (B-05). The simulated roll-off of the feedback near the linewidth is correct within the model (D-02).
- The bare cavity moves by much more than its linewidth (A-05); the low-branch red-pumped regime does not lock (A-03).
- The outlook is appropriately hedged (D-05).
- Done well: Fig. 3 shows the individual traces and fitted points, which allowed this review to recompute the standard deviations and Allan points and find that they agree with the plot; fabrication and set-up are described in detail.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The text on which noise dominates disagrees with the paper's own fit, which is itself summed incorrectly (C-08, C-09; C-10 is Minor)

The text says the unlocked cavity is dominated by phase and Brownian noise and that flicker noise is "overwhelmed", but in Fig. 13a the 1/f term is the largest component at every tau above about 3 s, well above the Brownian term. Separately, the green total in Fig. 13 equals the linear sum of the four component deviations to within 0.5% (locked at 2.1 s: total 0.115 MHz, linear sum 0.114, root-sum-square 0.070). Independent processes add in variance, as the paper's own Eq. 18 implies, so the coefficients in Table I are not valid estimates. A refit by this review with variances added (calculation, on the plotted points) still gives reductions of about 50 to 60-fold (1/f), 25 to 30-fold (Brownian) and 90 to 100-fold (phase-like), with the white term depending on the fit; "each contribution is reduced by one to two orders of magnitude" is therefore likely to survive (C-10, Minor). Table I's Brownian ratio is also wrong (25.8 printed, 11.5 from its own entries; C-11). Refitting and rewriting would resolve this. The total reduction (Fig. 3c) does not depend on it.

#### I-2: The short-time slope is put down to phase noise, but a periodic band explains it (C-07)

In the plotted unlocked series 66% of the variance lies between 1.45 and 1.95 Hz. That band alone gives Allan deviations of 23.9, 9.2, 1.2, 6.7 and 2.9 MHz at the first five tau, reproducing the zig-zag and 1/tau envelope of the data (26.2, 11.4, 4.7, 7.5, 4.6). This is what periodic motion (or its alias) produces; the paper shows no route by which output phase noise would move a fitted line centre this far. A spectrum of the series and a vibration record would settle it.

#### I-3: The 1/f floor is only partly shown, and "instrumental" not at all (C-05, C-06)

The locked curve is flat from about 0.6 to 4 s and rises after; it stops at 6 s although the 100 samples allow about 10 s, where the same estimator gives 0.196 MHz (very few independent intervals). The paper's decomposition makes 1/f a minor term, although a variance-sum refit does make it the largest at 1-2 s, so a flicker floor is plausible. No instrumental noise measurement supports the attribution to the instrument; established practice measures it [C-002]. A long record and the same analysis on the reference resonator would decide.

#### I-4: The 7.6 MHz "unperturbed" linewidth is half the value the paper gives elsewhere (B-03)

SM Sec. VIII obtains about 15 MHz from 500 fast traces and calls it the unperturbed linewidth; Fig. 2c gives 7.6 MHz. Linearized theory gives the dressed modes the cavity linewidth [C-001]. Motion broadening of the fast traces or narrowing or asymmetry of the peak with gain could each explain it; neither is tested.

#### I-5: The simulation is not at the measured operating point (D-01)

The simulation sits 24.5 MHz below the pump (6.668 GHz), where the model's sensitivity to the bare frequency nearly vanishes. The locked data are at 6.634-6.642 GHz, 50-58 MHz below the pump. There Eq. 3 (pump detuning -68 MHz) gives a quasi-static sensitivity of about 0.10 (0.064-0.078 if the linewidth is 15 MHz), independent of K_c, or about 2.2 MHz of residual noise from the measured 23 MHz, against 0.30 MHz observed (calculation). The gap may come from a smaller bare noise during the locked run, a mis-stated detuning or physics outside the model. It does not undo the observed suppression, but the data are not reproduced quantitatively. Measuring residual noise against pump power and comparing with the model would settle it.

#### I-6: Behaviour outside the feedback bandwidth is a model statement, partly from a formula used out of range (D-04, D-03)

Nothing faster than the 213 ms sampling was measured. Fig. 12e evaluates a steady-state mode frequency (Eq. 9) with instantaneous photon number and detuning; far above kappa it tends to the fixed-photon-number derivative, 3.1, which is not a measurable mode shift. That the feedback stops acting above about kappa follows from the model; that signals there keep their sensitivity or are amplified is not shown. A calibrated modulation applied with and without the lock would show it.

## 4. Minor and cosmetic points

- A-01: K_c is fixed only together with line attenuation (the 58.7 dB is an output of the same fit); give an independent calibration and an uncertainty.
- A-02: Eq. 1 with g = 1 MHz needs a detuning of about 10 MHz to give 24 kHz (assuming E_C/h = 200 MHz).
- A-04: the sign change of the feedback differs between branches; Delta/3K is not where the experiment sits.
- B-04: the gain reference level is undefined; "Reflection" is used for a transmission measurement.
- C-02: the Fig. 3b fit markers lie about 7 MHz above the colour maximum.
- C-10: refit the noise model in variances; the component coefficients are not valid as printed, though the reductions of one to two orders are likely to survive.
- C-03: that 213 ms snapshots resolve the dominant motion is not shown (possible aliasing).
- C-11: Table I Brownian ratio.
- D-07: Fig. 12 panels a-d do not match the red point of panel e.
- Eq. 8 (Delta_p should be squared), Eq. 14 (square placement), Eqs. 19-22 (factor sqrt(2) against Eq. 18), Eq. 23 (Cin, not Ci); pump detuning given as -68 and -67.3 MHz; reference [2] repeated as [60]; [20] prints a DOI in place of page numbers.
- No data or code availability statement.

## 6. References

[18] supports the mode expressions [C-001]. [26] supports random-walk noise in one regime, narrower than "commonly observed" [C-002]. Other references were not deep-dived. An uncited analogue a reader would expect is passive thermal self-locking of optical microcavities [C-003] (abstract only).

## 7. Methods

Spectroscopy identifies the branch well; linewidth, gain and powers are under-specified. The Allan estimator reproduces the plotted points but lacks error bars, a floor measurement and matched records. The noise model is summed incorrectly. There is no pumped, unlocked control. The power calibration is not independent and the simulation is at another operating point. Device fabrication and set-up are well documented.

## 8. What would settle the open questions

No Critical finding. In order of value:

1. Interleaved long records, pump on and off at matched probe power, with the reference resonator measured the same way (I-3, controls).
2. Refit the noise model in variances, with a spectrum of the frequency series (I-1, I-2).
3. Residual noise against pump power, compared with the model at the measured frequencies (I-5).
4. A calibrated modulation below and above the bandwidth, with and without the lock (I-6).
5. Complex two-mode fit at the locked point against a quiet bare-linewidth measurement (I-4).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: suppression by locking to a pump | established |
| B-05: due to Kerr feedback | established |
| D-06: passive, no active feedback | established |
| C-04: nearly two orders of magnitude | established |
| C-05: reaching the 1/f noise floor | established in part |
| D-04: sensitivity preserved outside bandwidth | established in part |
| D-05: may benefit a broad range of systems | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Fitted cavity Kerr coefficient | 2 | Partially Supported | Minor | High |
| A-02 | Kerr induced by the qubit with g = 1 MHz | 1 | Partially Supported | Minor | Medium |
| A-03 | Weak locking and anti-locking regimes | 1 | Supported | none | High |
| A-04 | Sign change of the feedback | 1 | Partially Supported | Minor | Medium |
| A-05 | Bare-cavity excursions exceed the linewidth | 1 | Supported | none | High |
| B-01 | Suppression by locking to a pump | 2 | Supported | none | High |
| B-02 | Bifurcation above -20 dBm | 1 | Supported | none | Medium |
| B-03 | Linewidth of the locked resonance | 2 | Partially Supported | Major | Medium |
| B-04 | Output gain of about 1 dB | 1 | Partially Supported | Minor | Low |
| B-05 | Attribution to Kerr feedback | 2 | Supported | none | Medium |
| C-01 | Standard deviations | 1 | Supported | none | High |
| C-02 | Fitted frequencies shown in Fig. 3 | 1 | Partially Supported | Minor | Medium |
| C-03 | Traces are snapshots | 1 | Unsupported | Minor | Medium |
| C-04 | Nearly two orders of magnitude | 2 | Supported | none | Medium |
| C-05 | Reaching the 1/f floor | 2 | Partially Supported | Major | Medium |
| C-06 | The floor is instrumental | 2 | Unsupported | Major | High |
| C-07 | Short-time behaviour is phase noise | 2 | Unsupported | Major | High |
| C-08 | Unlocked noise is phase and Brownian above flicker | 2 | Contradicted | Major | High |
| C-09 | Unlocked cavity does not reach the pink limit | 2 | Contradicted | Major | High |
| C-10 | Component-by-component reduction | 2 | Unsupported | Minor | Medium |
| C-11 | Brownian ratio in Table I | 1 | Contradicted | Minor | High |
| D-01 | Simulations reproduce the observation | 2 | Partially Supported | Major | Medium |
| D-02 | Feedback bandwidth about kappa | 1 | Supported | none | High |
| D-03 | Fast modulations are amplified | 2 | Unsupported | Major | Medium |
| D-04 | Sensitivity preserved outside the bandwidth | 2 | Partially Supported | Major | High |
| D-05 | Broad benefit | 1 | Supported | none | Medium |
| D-06 | Passive stabilization without active feedback | 1 | Supported | none | High |
| D-07 | Red point corresponds to panels a-d | 1 | Contradicted | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Fani Sani et al. 2021 (read as arXiv:2109.01400v1) | full_text | confirmed |
| C-002 | Burnett et al. 2013 (read as arXiv:1210.2351v5) | full_text | confirmed |
| C-003 | Carmon, Yang, Vahala 2004 | abstract | confirmed |

## Appendix C: Limits of this review

- Raw traces, fit code and powers for Fig. 3 are not available. Recomputations use points and curves read from the PDF's vector graphics and the embedded Fig. 3b raster.
- The model calculations use Delta_p/2pi = -68 MHz, kappa/2pi = 7.6 or 15 MHz and locked frequencies read from Fig. 3b.
- The E_C range used for A-02 is an assumption; the paper does not give it.
- Only three outside sources were opened; two as arXiv versions, one as an abstract. Novelty against the wider literature was not searched systematically.
- Most of the paper's 68 references were not checked for content, and many not for their record.
