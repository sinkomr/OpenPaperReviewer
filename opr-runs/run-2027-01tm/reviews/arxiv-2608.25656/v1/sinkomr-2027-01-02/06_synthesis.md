# Review of "Phase calibration of quantum oscillations in the magnetostrictive coefficient using the topological antiferromagnet YbMnBi2"

| | |
|---|---|
| Paper | arXiv:2608.25656v1 |
| Notices on the paper | none found on the arXiv listing (2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper sets out to calibrate the phase of quantum oscillations in the ac magnetostrictive coefficient (measured as a voltage V_ME on a piezoelectric substrate) against magnetization M on one YbMnBi2 crystal. It reports a single frequency near 160 T in both and a phase difference of about π/2, as the Maxwell relation predicts. The single oscillation frequency and the theoretical ±π/2 hold. The measured π/2 is not established. The two phases come from separate fits whose frequencies differ by 2.05 T, and the quoted 0.39π is their difference extrapolated to 1/B = 0. Inside the measured window the two plotted waveforms are offset by about 0.7π to 1.07π. The paper's explanation of the frequency mismatch (sample tilt) is contradicted by its own angle-dependence figure.

**In plain language.** Two signals from the same crystal should wiggle a quarter of a cycle apart. The paper says they do. Its own plotted curves are between about a third and half a cycle apart where they were measured; the figure near a quarter cycle is the difference between the two fits extrapolated to infinitely large field, across an unexplained mismatch between the two wiggle periods. The underlying theory is not in doubt; this experiment has not yet confirmed it.

## 2. What the paper establishes

- The Lifshitz–Kosevich and Maxwell-relation prediction that dε/dB is ±π/2 from M (A-01 to A-03, D-05). This rederives correctly, including the appendix expressions and the field powers in the fit functions.
- Both probes show one resolved oscillation frequency near 160 T up to 14 T, with no resolved harmonics (C-03, C-04), and a cyclotron mass of 0.22 m0 from the temperature dependence (C-06).
- The composite magnetoelectric channel records strong oscillations to lower field than the magnetometer in this setup (C-01).
- Each trace is well reproduced by its own LK fit (D-01). Refitting points digitised from Fig. 2 returns Table I for V_ME and gives 159.4 T and 0.54π for M (Table I: 159.10 T, 0.49π).
- Each probe shows one orbital frequency, so the comparison is not complicated by overlapping components (F-02).
- The thermopower frequency and fitted phase were mapped from −10° to 15° (E-01, E-02).
- Good practice shown: one crystal for all probes, raw traces plotted, direct LK fits instead of a long fan-diagram extrapolation, and no numerical Berry phase claimed.

## 3. Main problems

### 3.1 Critical

#### I-1: The π/2 shift and the calibration are not established (D-03, F-03)

*Calculation from Table I and Eqs. 6–7.* Phase(V_ME) − phase(M) at field B is −(0.39π + 2π × 2.05 T / B). The headline 0.39π is the 1/B = 0 value. Maximum-to-maximum offsets read from the vector data of Fig. 2c and 2f are −0.71π (12.7 T), −0.82π (10.3 T) and −1.07π (8.2 T).

![Measured V_ME and M oscillations and their phase difference](figures/phase_offset.png)

*What to look at: top, over most of the window the two signals are nearer to opposite than to a quarter cycle apart. Bottom, measured offsets (red) against quadrature (dashed); the paper's 0.39π is the square at 1/B = 0 (sign: V_ME minus M). From Fig. 2c,f and Table I of Deng et al., arXiv:2608.25656v1; redrawn from the figure's vector coordinates, each trace divided by its Table I LK envelope.*

*What the answer depends on.* The cause of the 2.05 T mismatch decides the phase difference, and the paper's data do not say which applies:

| Assumption | Δφ |
|---|---|
| F differs by a pure factor (field-scale error between magnets, or real strain shift of F in the bonded ME sample) | 0.39π (Table I); 0.34π with our refit of the M points |
| Additive field offset of 0.065–0.09 T in V_ME or M | about 0.54–0.58π |
| No field error; one common frequency (157.05–159.1 T) | 0.72–0.74π. At 157.05 T the M fit is only slightly worse (rms/std 0.18 to 0.21); at 159.1 T the V_ME residual doubles |

The first row is the authors' best case. S_xx measured in the ME cryostat gives 159.3 T at 0° (Fig. 3c), which counts against a simple magnet scale error; a strain shift is possible but untested.

So quadrature is possible, under an instrumental assumption nobody has tested. A calibration needs to pin the offset far more tightly than 0.35–0.75π. Falsifiable test: put both measurements on one calibrated field sensor. If the frequencies then agree and the shared-F difference is π/2, the claim stands; if it stays near 0.75π, the ME phase chain or the model is wrong.

Confidence High that the measurement does not establish π/2; this review does not claim that the true shift differs from π/2.

### 3.2 Major

#### I-2: The explanations offered for the mismatch and the deficit do not hold up (E-03, E-05, D-04)

Fig. 3c spans 159.3–161.1 T over −10° to 15°; V_ME gives 157.05 T, below every angle, and the 2.05 T mismatch exceeds the whole angular variation. A slight tilt therefore cannot explain it, and the stable thermopower phase does not validate the M–V_ME comparison. The 0.11π gap to π/2 is attributed partly to neglected slowly varying terms. From the paper's Eqs. 12–13 the field-derivative terms change the difference by only B/(2πF), 0.003–0.005π. The stress derivative of the amplitude, which the appendix also neglects, could close the gap only if ∂lnA/∂lnF were about 35; the paper gives no reason to expect that.

#### I-3: The phase uncertainties are far too small (D-02)

The quoted ±0.01–0.02π corresponds to about ±0.1 T in F, while the probes differ by 2.05 T. Refits over different field windows move φ_M between 0.43π and 0.95π and φ_V between 0.72π and 0.92π (short windows are noisier; the 0.95π window fits poorly). Report a window scan and the F–φ covariance.

#### I-4: Phase fidelity of the magnetoelectric channel is asserted (A-06)

No lock-in reference phase, ac frequency, quadrature channel, sweep-direction test, bonding-strain check or reference sample is shown. Each could move the phase or frequency. A lock-in time constant during a sweep, for example, acts like a field offset.

## 4. Minor and cosmetic points

- m* = 0.24 m0 is supported by ref. [30]; ref. [29] gives 0.26–0.27 and the main text of ref. [20] gives none (C-07).
- The assignment of the 162 T branch to the electron pocket at X is not in the text of ref. [30] read, and no DFT area is compared (C-05).
- The single frequency to 9 T could not be found in the main text of ref. [20]; the supplement was not reached (B-01).
- Bi p character is not shown by an atom-resolved plot (B-04).
- AHE/ANE "consistency": the computed uncanted state with doubly degenerate bands cannot itself give the Hall response (D-06).
- The sign calibration of V_ME is not shown (A-07), and the paper does not state which sign of ∂F/∂σ its data imply.
- Numerical-differentiation and onset-field sensitivity statements need a noise comparison (A-04, C-02). No sharp transition in S_xx is not a test for gradual canting (E-04).
- T_D differs by a factor 1.9 between probes on one crystal without comment.
- Eq. 5 omits the ac field amplitude and plate thickness, so its units do not balance. Refs. [38]–[40] are listed but not cited in the text. Table I writes φ_v for φ_V.

## 6. References

Refs. [28], [33], [34] support the magnetic-structure statements; ref. [15] (preprint) supports the ZrSiS comparison; ref. [7] supports the warning on the spin factor. Ref. [30] supports the two frequencies and m*, not the pocket assignment. Ref. [29] supports the 130 T value, not m* = 0.24. Ref. [20] could not be checked for the oscillation frequency and mass.

## 7. Methods

Sound: single crystal across probes, direct derivative detection, raw data shown, thermal-damping mass analysis. Gaps: common field scale, ME phase calibration, background and window description, uncertainty budget, T_D disagreement, data and code availability.

## 8. What would settle the open questions

The first two form the smallest set that would resolve the Critical finding.

1. One calibrated field reference for both magnets (or both probes in one magnet), up and down sweeps; then a shared-F fit.
2. Lock-in phase calibration: both channels, two ac frequencies, a reference sample with known magnetostrictive sign.
3. Window, background and covariance scan for Table I.
4. A joint fit with shared T_D, or an explanation of the difference.
5. V_ME against tilt and bonding condition.
6. DFT extremal areas and their stress derivative, which would also predict the sign of the shift.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: theory predicts ±π/2 | established |
| C-03: single frequency near 160 T | established |
| D-03: approximately π/2 observed | not established |
| F-01: not previously calibrated | established (limited search) |
| F-02: comparison free from ambiguities of multiple frequencies | established (one orbital frequency; the mismatch between probes is under D-03) |
| F-03: results establish the needed phase | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | In phase or antiphase | 1 | Supported | none | High |
| A-02 | Quadrature predicted by theory | 1 | Supported | none | High |
| A-03 | Amplitude gain factors | 1 | Supported | none | High |
| A-04 | Numerical differentiation | 1 | Partially Supported | Minor | Medium |
| A-05 | ZrSiS comparison | 1 | Supported | none | Medium |
| A-06 | V_ME preserves frequency and phase | 2 | Unsupported | Major | Medium |
| A-07 | Sign calibration | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | One frequency up to 9 T in ref. [20] | 1 | Cannot Evaluate | Minor | Medium |
| B-02 | Reported canting of about 10 degrees | 1 | Supported | none | Medium |
| B-03 | Dirac-like bands in DFT | 1 | Supported | none | Medium |
| B-04 | Bi p orbital character | 1 | Partially Supported | Minor | Medium |
| C-01 | Onset fields | 1 | Supported | none | Medium |
| C-02 | Lower onset as sensitivity | 1 | Partially Supported | Minor | Medium |
| C-03 | Single frequency near 160 T | 1 | Supported | none | High |
| C-04 | Agreement with the 162 T branch | 1 | Supported | none | High |
| C-05 | Assignment to the X electron pocket | 2 | Unsupported | Minor | Medium |
| C-06 | Mass 0.22 m0 | 1 | Supported | none | High |
| C-07 | Agreement with 0.24 m0 | 1 | Partially Supported | Minor | High |
| D-01 | Fits reproduce the traces | 1 | Supported | none | High |
| D-02 | Fitted phases and uncertainties | 2 | Partially Supported | Major | High |
| D-03 | Observed π/2 shift | 2 | Unsupported | Critical | High |
| D-04 | Slowly varying terms explain the deficit | 2 | Unsupported | Major | High |
| D-05 | A ±π/2 correction is needed | 1 | Supported | none | High |
| D-06 | Consistency with AHE and ANE | 1 | Unsupported | Minor | Medium |
| E-01 | Angle dependence of F | 1 | Supported | none | High |
| E-02 | Phase nearly constant | 1 | Supported | none | Medium |
| E-03 | Misalignment explains the frequency mismatch | 2 | Contradicted | Major | High |
| E-04 | No field-induced reconstruction | 1 | Partially Supported | Minor | Medium |
| E-05 | Misalignment negligible, comparison reliable | 2 | Unsupported | Major | High |
| F-01 | Not previously calibrated | 2 | Supported | none | Medium |
| F-02 | Free from multiple-frequency ambiguity | 2 | Supported | none | Medium |
| F-03 | Results establish the needed phase | 2 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Pan et al., Nat. Mater. 21, 203 (2022) | full_text (main article only) | confirmed |
| C-002 | Liu et al., Nat. Commun. 8, 646 (2017) | full_text | confirmed |
| C-003 | Wang et al., PRB 94, 165161 (2016), preprint read | full_text | confirmed |
| C-004 | Zhang et al., npj Quantum Mater. 9, 11 (2024), preprint read | full_text | confirmed |
| C-005 | Borisenko et al., Nat. Commun. 10, 3424 (2019), preprint read | full_text | confirmed |
| C-006 | Soh et al., PRB 100, 144431 (2019), preprint read | full_text | confirmed |
| C-007 | Xie et al., arXiv:2608.11776 | full_text | confirmed |
| C-008 | Fominykh et al., Phys. Lett. A 569, 131238 (2026), preprint read | full_text | confirmed |
| C-009 | Chinotti et al., PRB 94, 245101 (2016), preprint read | full_text | confirmed |
| C-010 | Guo et al., PRL 131, 246302 (2023), preprint read | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary Information of ref. [20] and of ref. [30] not read. For [20], the publisher file host is not permitted by this session's network and the PMC copy returned a challenge page.
- Refs. [1–6, 8–14, 16–19, 21–27, 31, 32, 35–40] were not deep-dived; most have no record check.
- Phase values quoted from refits use coordinates taken from the figure's vector graphics, not the authors' data; background subtraction is theirs.
- The P-14 to P-20 benchmarks are partly the reviewer's unverified judgement.
- The novelty check was a single arXiv search.
- No human has checked this review.
