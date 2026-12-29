# Review of "Engineering multi-photon dissipation with a dc-voltage-biased Josephson junction"

| | |
|---|---|
| Paper | arXiv:2608.31154v2 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper couples a memory resonator to a lossy buffer through a dc-voltage-biased SQUID, shows absorption lines for one-, two- and four-photon swaps, and follows two-photon loss of the memory by Wigner tomography. The demonstration of an engineered two-photon loss channel stands. What is narrower than written: parasitic effects do not all average out (dephasing and one-photon loss grow with the coupling), and the self-Kerr trend with coupling is not measured; "state-of-the-art" rates are not supported against published devices; and cat stabilization is not yet within reach at the measured working point, where the fitted dephasing rate exceeds the two-photon rate. The main reason is that the measured dephasing, loss and Kerr evidence does not yet match the abstract's unqualified statement. In addition, the one-photon loss rate under drive is described as fitted with a formula that ignores two-photon loss, and two sets of one-photon swap values disagree with the paper's own equation and figure.

**In plain language.** The researchers built a superconducting circuit in which a tiny steady voltage makes light particles leave a storage cavity two at a time. That effect is convincingly shown. The side effects are larger than the summary wording suggests, and some of the numbers need to be re-derived.

## 2. What the paper establishes

- Multi-photon swaps activated purely by a dc bias, with lines at the predicted voltages for one, two and four photons (B-01, B-02, B-06).
- Two-photon loss of the memory, much faster than its off-state loss, followed by tomography, with a clean off-resonant decay as reference (E-02, E-03, C-01).
- Static first-order self-Kerr suppressed at one weak coupling: the bound of about 10 kHz is at least 25 times below the static value of about 246 kHz (review estimate; part of A-01 and D-07).
- A buffer filter with the stated linewidth and very small memory leakage into the buffer line (A-03, A-04), and a bias-line mode identified by two independent observations (D-08).
- Well-documented practice: in-situ voltage and noise calibration from Josephson emission, and a supplement that states the fixed parameters and a one-sided photon-axis systematic of the two-mode fit.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Parasitic effects do not average out in this device; the trend of self-Kerr with coupling is not measured (A-01, D-07)

The abstract says parasitic terms average out. Table S3 gives κφ/2π up to 12.1 MHz and κa/2π up to 0.82 MHz, and Fig. 4c shows MHz memory shifts. The paper notes second-order detuning and environment-induced loss and dephasing in the text, but the abstract does not carry that limit. The self-Kerr bound is taken at a single flux, |cos| = 0.036. The Wigner fits at higher flux hold K at 3 kHz without bounding it. Resolve with Kerr bounds at higher EJ and a narrower wording: first-order Kerr is suppressed, second-order environment-mediated effects are not.

#### I-2: The stated one-photon loss fit is not valid under two-photon loss, so the loss law and its attribution lack support (C-05, D-01)

S VII B fits parity to the coherent-state expression for one-photon loss alone. Applied by the review to a rate-equation simulation with two-photon loss, that formula returns about 1.4 to 2.7 times the true κa. The paper's own data limit how far this can be taken: at the Fig. 3 flux, the late photon number in Fig. 3c agrees with the quoted κa (and disfavours a much smaller one), so the fit performed may differ from the one described. The values at other fluxes are plotted in Fig. 4b, held fixed in the two-mode fits (Table S3) and used to infer Re Z. Idler swaps remain a plausible cause: the circuit model of Fig. S12 gives an impedance of the inferred order. Show the parity traces and the fit with κ2 included, then redo the impedance inference.

What would change this: a statement and fit showing that two-photon loss was included.

#### I-3: The growth of dephasing with coupling is not explained over the measured range (D-04)

The Stark-shift comparison covers EJ/h below about 1.5 GHz. Between |cos| = 0.088 and 0.243 the fitted κφ rises 58-fold while EJ² rises 7.6-fold. The supplement says the perturbative model does not hold over the whole range. Since dephasing is the main obstacle to coherent use, the mechanism at working couplings needs a direct test.

#### I-4: State-of-the-art rates are claimed without a comparison (E-01)

Published devices reach κ2/2π ≈ 2 MHz with κ1/2π ≈ 14 kHz [C-002], or about 0.9 MHz with 9.3 kHz [C-003, review calculation]. Here κ2/2π = 0.48 MHz at the working point (up to about 1.5 MHz at the highest coupling in Fig. 4b) with κa/2π of about 0.14 MHz under drive. The strong 1-to-1 coupling of Fig. 2a suggests a fast engineered one-photon channel, but no memory decay rate under it is measured or compared. The paper does exceed early parametric devices [C-004].

#### I-5: The route to cat-qubit stabilization is prospective (E-04)

At the working point κφ/2π = 0.87 MHz exceeds κ2/2π = 0.48 MHz and κ2/κa ≈ 3. The Conclusion names the dephasing and proposes a better bias line and source; the introduction says modest improvements in radiofrequency filtering suffice, which a longer filter (addressing loss, not noise-induced dephasing) does not show. None of the fixes is tested. The narrower statement that stands: the dissipative ingredient exists on a high-Q-compatible platform.

## 4. Minor and cosmetic points

- **A-02** (Partially Supported): Buffer frequency is consistent with this; no finite-bias memory flux sweep is shown and residual detunings grow with EJ.
- **A-05** (Partially Supported): The noise does not prevent observing two-photon loss, but it dephases the memory, as the paper itself says later. The introductory sentence needs that caveat.
- **A-06** (Unsupported): Ref. [53] does not set the noise tolerance by σJ ≪ κb. It gives a frequency-matching bandwidth 4|g2α|²/κb and κφ < 4|g2|²/κb [C-001]. At the working point σJ/2π = 1.5 MHz is comparable with κ2|α|²/2π ≈ 2 MHz, and κφ exceeds 4g2²/κb.
- **B-03** (Contradicted): Eq. (S7) with g1/2π = 4.8 MHz and σJ/2π = 1.5 MHz gives |r| ≈ 0.31 on resonance, while Fig. 2b shows about 0; a zero needs g1/2π ≈ 6.3 MHz.
- **B-04** (Partially Supported): The 5 MHz value is a small-coupling approximation; solving Eq. (S7) exactly gives 6.3 MHz.
- **B-05** (Contradicted): Fig. S8 gives g1/2π = 10 MHz at |cos| = 0.110, where Fig. 2a implies about 23 MHz.
- **B-07** (Cannot Evaluate): No data for the three-photon bias point are shown.
- **C-02** (Partially Supported): The reference bias activates no swap, but it sits at the 758-766 MHz bias-line resonance the paper itself models.
- **C-03** (Partially Supported): At 50 ns the mean photon number is still about 2; it takes 0.1-0.15 µs to reach about 1.
- **C-04** (Partially Supported): The fit follows the early decay but lies below the data by about a factor 2 after 1 µs; no uncertainty is given.
- **C-06** (Partially Supported): Dephasing comparable to κ2 can do this and the fitted model reproduces the rings, but its link to one spurious mode is not tested.
- **C-07** (Partially Supported): The ±0.5 MHz omits a one-sided +2.6 MHz calibration systematic stated in the supplement, and the fixed κa inputs rest on a fit whose stated model is not valid.
- **C-08** (Partially Supported): The extracted rates agree with 4g2²/κb only at the weakest couplings; from cos² ≈ 0.02 they fall 15 to 45 % below it (read from Fig. 4b).
- **D-02** (Partially Supported): 1.8 Ω agrees with the as-fabricated circuit model (Fig. S12) but is a few times the 0.5 Ω of the as-designed finite-element simulation.
- **D-03** (Partially Supported): Fig. S12 gives a factor of about 500-600 at the idler frequencies, slightly under 1000.
- **D-05** (Partially Supported): Positions and widths are reproduced with arbitrary amplitudes and one unidentified mode.
- **D-06** (Cannot Evaluate): No data or analysis is shown for this bound.
- **E-06** (Cannot Evaluate): The number is computed by the authors from ref. [50] and confirmed privately; the source states no g2 and the computation is not given.
- **E-07** (Partially Supported): The source quotes about 65 MHz for the two-photon rate, rising to about 100 MHz in a model with Lamb shift.
- **E-09** (Unsupported): Asserted without argument; this device needs a heavily filtered, µV-stable line.
- Cosmetic: "κa/2π = (1.1 µs)⁻¹" (p. 4) should be κa = (1.1 µs)⁻¹.
- Cosmetic: the bias-line mode is 758 MHz in the Fig. 4 caption and 766 MHz in S VII D.
- Table S3's caption says κ values at "Φ/Φ0 = 0.088 and 0.036" (evidently |cos|) are interpolated, but the table lists fitted-looking values with uncertainties there, linear interpolation would give a different κφ at 0.088, and Fig. S15 shows a fit at 0.088.
- Eq. (S15) has a prefactor 4 where the review's estimate with the paper's φa gives π (Medium confidence); Eq. (S16) is a further factor 4 from Eq. (S15).
- "Adding 3 periods" refers to 5 to 11 segments, while the main text calls the filter four-stage.

## 6. References

[53] supports the proposal but not the σJ ≪ κb criterion as the noise tolerance. [37], [25] and [54] support their use. [49] supports a somewhat weaker number. Réglade et al. and ref. [50] carry publisher corrections whose text was not opened. [50] with a private communication does not let a reader check the 70 MHz value. Sources were read as arXiv versions.

## 7. Methods

Energy-matching identification of the swaps and the emission-based bias calibration are sound. The Wigner fits separate dephasing from detuning and show model against data. Gaps: the parity fit model as described; an unexplained 13 % photon-axis factor degenerate with g2max; fit parameters and probe power of Fig. 2; no data or code statement.

## 8. What would settle the open questions

There are no Critical findings. Most decisive first:

1. Show the parity traces and refit them (with the populations) including two-photon loss; redo Fig. 4b, Table S3 and the Re Z inference if the values move.
2. Release the Fig. 2b and S8 data, code and flux calibration.
3. Self-Kerr and dephasing at the working point and above, compared with σJ times the measured sensitivity.
4. The two-photon dynamics at two voltage-noise levels.
5. A benchmark table of κ2, κ1, κφ.
6. A two-photon-driven steady state after the circuit fixes.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: parasitic terms average out | established in part |
| B-01: one-, two-, four-photon conversion | established |
| E-01: state-of-the-art loss rates | established in part |
| E-02: two-photon dissipation characterized by tomography | established |
| E-03: resource for reservoir engineering | established |
| E-04: viable route to cat-qubit stabilization | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Parasitic terms average out under dc bias | 2 | Partially Supported | Major | High |
| A-02 | Mode frequencies pinned at bare values | 2 | Partially Supported | Minor | Medium |
| A-03 | Buffer filter and linewidth | 1 | Supported | none | High |
| A-04 | Memory leakage into buffer line | 1 | Supported | none | High |
| A-05 | Voltage noise does not affect dissipation engineering | 2 | Partially Supported | Minor | High |
| A-06 | Noise condition attributed to ref. [53] | 2 | Unsupported | Minor | High |
| B-01 | One-, two- and four-photon conversion | 2 | Supported | none | Medium |
| B-02 | One-photon splitting reaches 85 MHz | 1 | Supported | none | High |
| B-03 | Critical-coupling fit values | 2 | Contradicted | Minor | Medium |
| B-04 | Agreement with two independent estimates | 1 | Partially Supported | Minor | High |
| B-05 | Supplementary swap-rate fits | 2 | Contradicted | Minor | High |
| B-06 | Probe photons converted into 2 and 4 memory photons | 2 | Supported | none | Medium |
| B-07 | Three-photon swap masked | 1 | Cannot Evaluate | Minor | High |
| C-01 | Reference single-photon decay | 1 | Supported | none | High |
| C-02 | Reference bias is off resonance | 1 | Partially Supported | Minor | Medium |
| C-03 | Collapse to the 0/1 manifold in 50 ns | 1 | Partially Supported | Minor | Medium |
| C-04 | Semiclassical fit gives κ2 | 2 | Partially Supported | Minor | High |
| C-05 | Single-photon loss under two-photon drive | 2 | Unsupported | Major | Medium |
| C-06 | Why no Wigner negativity appears | 2 | Partially Supported | Minor | Medium |
| C-07 | Maximum two-to-one coupling rate | 2 | Partially Supported | Minor | High |
| C-08 | Rates coincide and match 4g2²/κb | 2 | Partially Supported | Minor | Medium |
| D-01 | Extra loss attributed to idler swaps | 2 | Partially Supported | Major | Medium |
| D-02 | Inferred impedance consistent with simulation | 1 | Partially Supported | Minor | Medium |
| D-03 | Filter extension removes the loss | 2 | Partially Supported | Minor | Medium |
| D-04 | Dephasing explained by Stark shifts | 2 | Partially Supported | Major | Medium |
| D-05 | Perturbative model reproduces spectroscopy | 1 | Partially Supported | Minor | High |
| D-06 | Bare self-Kerr bound | 2 | Cannot Evaluate | Minor | High |
| D-07 | Self-Kerr does not increase with EJ | 2 | Partially Supported | Major | High |
| D-08 | Splittings identified with a bias-line mode | 2 | Supported | none | High |
| E-01 | State-of-the-art loss rates | 3 | Partially Supported | Major | High |
| E-02 | Two-photon dissipation characterized by tomography | 2 | Supported | none | High |
| E-03 | A resource for reservoir engineering | 2 | Supported | none | Medium |
| E-04 | A viable route to cat-qubit stabilization | 3 | Partially Supported | Major | Medium |
| E-05 | Four-to-one swap hard for pumped couplers | 1 | Supported | none | Medium |
| E-06 | 70 MHz two-to-one rate elsewhere | 1 | Cannot Evaluate | Minor | High |
| E-07 | Quasiparticle multiphoton dissipation beyond 100 MHz | 1 | Partially Supported | Minor | Medium |
| E-08 | Theory identified the Cooper-pair route | 1 | Supported | none | High |
| E-09 | dc bias scales better than microwave drive | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | T. Aissaoui, A. Murani, R. Lescanne, A. Sarlette, A cat qubit stabilization scheme using a voltage biased Josephson junction, Phys. Rev. Applied 25, 044046 (2026) | full_text | confirmed |
| C-002 | A. Marquet et al., Autoparametric resonance extending the bit-flip time of a cat qubit up to 0.3 s, Phys. Rev. X 14, 021019 (2024) | full_text | confirmed |
| C-003 | U. Réglade et al., Quantum control of a cat qubit with bit-flip times exceeding ten seconds, Nature 629, 778 (2024) | full_text | confirmed |
| C-004 | R. Lescanne et al., Exponential suppression of bit-flips in a qubit encoded in an oscillator, Nat. Phys. 16, 509 (2020) | full_text | confirmed |
| C-005 | A. Vanselow et al., Dissipating quartets of excitations in a superconducting circuit, Phys. Rev. X 16, 011032 (2026) | full_text | confirmed |
| C-006 | R. Albert, J. Griesmar, F. Blanchet, U. Martel, N. Bourlet, M. Hofheinz, Microwave photon-number amplification, Phys. Rev. X 14, 011011 (2024) | full_text | confirmed |
| C-007 | G. Aiello, M. Féchant, A. Morvan, J. Basset, M. Aprili, J. Gabelli, J. Estève, Quantum bath engineering of a high impedance microwave mode through quasiparticle tunneling, Nat. Commun. 13, 7146 (2022) | full_text | confirmed |
| C-008 | I. Rojkov, M. Simoni, E. Zapusek, F. Reiter, J. Home, Stabilization of cat-state manifolds using nonlinear reservoir engineering, Phys. Rev. X 16, 011056 (2026) | full_text | confirmed |

## Appendix C: Limits of this review

- Raw data and code are not available; values were read from plots with the stated uncertainties.
- Review simulations (parity, Eq. (S7), filter ratios) use the paper's quoted parameters and simplified models: no buffer dynamics in the rate equations, no tomography decay.
- Sources were read only as arXiv versions, searched for the relevant passages; published versions were not opened (their records were confirmed on Crossref, and two publisher corrections found there were not read). Background references were not checked. Ref. [52] is a private communication.
- No human has checked this review.
