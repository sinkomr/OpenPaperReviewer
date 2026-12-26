# Review of "Dark matter search over a 1 GHz band with a continuously tuned high-Q superconducting cavity"

| | |
|---|---|
| Paper | arXiv:2612.21163, v1 (13 December 2026) |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a dark-photon search between 7.74 and 8.75 GHz with a Nb3Sn cavity tuned continuously by opening, its resonance tracked through injected noise. The tracking works, no excess is reported, and the limits are of the order stated: a rough independent estimate gives εrand ≈ 1.8 × 10^−13 against the quoted 2.1 × 10^−13. Three things need work. The limits are labelled 95% confidence without any test that the pipeline recovers a signal, and carry no uncertainty (I-1). The statement that Q0 stays at or above 10^6 over the whole band is not shown below about 7.9 GHz and sits uneasily with the quoted linewidths (I-2). The stated 23% time cost of the injected noise does not follow from the paper's own spectrum, which implies about 80–125% (I-3). No finding is Critical.

**In plain language.** The experiment listened across a band of microwave frequencies for a faint signal from a hypothetical dark-matter particle and reports none. The exclusion it draws is about the right size, but the authors have not shown how well their analysis would have caught a real signal. Two statements about how good the cavity is and how fast the method scans are stronger than what is shown.

## 2. What the paper establishes

- Continuous tuning of the TM010 mode from about 8.77 to 7.74 GHz with no visible mode crossings (A-08), and real-time tracking of the resonance with injected noise, seen directly in the spectra (B-01, D-03).
- A campaign spanning 1.004 GHz in 42 days, with 94% analysed (D-01), and no bin above the stated threshold (C-02).
- Calibration of gain and noise temperature by a described method; the 14 K noise temperature agrees with the plotted noise floor (B-06, B-07).
- An earlier demonstration of Q0 ≳ 10^6 over about 7.9–9.0 GHz, correctly cited (A-03).
- The other routine statements on temperature, pulse-tube broadening, coupling, mechanics and background (A-05, A-06, A-07, B-02, D-05, D-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Limits without a tested signal efficiency (C-03, C-04)

The 95% limit takes the power detectable above 5σR and assumes a real signal would show up in full. No injected or simulated signal is run through the pipeline. In a simple linear model built for this review, subtracting the mean of neighbouring bins removes about 30% of a signal at the smallest M and narrowest linewidth (1–9% for M = 12–30), and a signal at a bin edge rather than its centre weakens the limit on ε by up to about 20–35% (linewidths of 20–35 kHz). These are model estimates, not measurements of the authors' pipeline; they suggest corrections of tens of per cent, not of orders of magnitude. No uncertainty from gain, noise temperature, effective volume, Q or coupling is given. An injection study and an error budget would settle it.

#### I-2: Quality factor over the band (A-01, A-02)

No Q0 measured in this campaign is shown. The cited cavity paper (arXiv:2603.08175) reports, for its sliding mechanism, about 7.9–9.0 GHz, with ring-down points only over about 8.2–8.8 GHz and Q0 about 1.1 × 10^6 at the low end and falling. The search goes down to 7.74 GHz. (A copper-spacer test and simulations in the same paper give higher values there, but not with a sliding mechanism.) The paper's own linewidths reach 35 kHz; with coupling at most 1, a linewidth that large corresponds to Q0 of about 6–7 × 10^5 (the paper does not say at which frequencies it occurs). A curve of Q0 (or loaded Q and coupling) against frequency for this run would settle it, and would also feed the limit.

#### I-3: Time cost of the injected noise (B-03, B-04)

In Fig. 3 the noise on resonance is about 1.5 times the floor. Since integration time at fixed sensitivity grows as the square of the noise temperature (the paper's own scan-rate relation), the cost is a factor of about 1.8 when averaged over the resonance and 2.25 at its peak. The quoted 23% equals the square root of 1.5. The statement that the scheme is as fast as stepping therefore is not shown. This does not alter the limits, which come from the measured scatter. Continuous scanning may still be the practical choice, given the reported mechanical behaviour.

## 4. Minor and cosmetic points

- TM010 is said to tune from 7.7 to 9.0 GHz; Fig. 2 shows 7.74–8.77 GHz (A-04).
- Motor speed (~10 steps/s) and step size (~20 Hz) give about half the stated 23.9 MHz/day; the 24 MHz span of the "10 h" dataset in Fig. 4 implies a faster rate again (B-05).
- cos²θ = 0.019 is the source's value for 90% confidence; for 95% it gives 0.025. The choice makes the fixed-polarization limit slightly conservative (C-05).
- The Fig. 5 caption states 8.7 × 10^−13 as a bound over the whole range; it is a mean, the inset reaches about 1.2 × 10^−12, and 6% is uncovered (C-06).
- "All limits ... are taken from Ref. [5]" cannot hold for results published after 2021 (C-07).
- Gaussianity is shown for one dataset, pooling bins of unequal noise (C-01).
- "Reliable ... across the full frequency range" should carry the reported frequency jumps (D-02); use in multi-tesla axion searches is a prospect, not a result (D-04).
- Wording: "of TM010 mode the from" (p. 1); "which temperature is monitored" (p. 1).

## 6. References

[17] supports the earlier 1 GHz demonstration but only part of what is attributed to it for this band. [5] contains the 0.019 value, for 90% confidence, and cannot be the source of later limits. [2], [13]–[15] support their background use. Records of the reference list were looked up; see Phase 1.

## 7. Methods

Tracking and calibration are sound in outline. The gaps are in the limit-setting chain: no recovery test, one noise level for bins with different averaging, signal assumed at bin centre, no error budget, and no release of data, gap list or limit curve.

## 8. What would settle the open questions

1. Inject synthetic dark-photon signals and report recovered power and detection fraction (I-1). There is a published method for generating such signals (arXiv:2609.28538).
2. Publish Q0, coupling and Veff against frequency for this run (I-2).
3. Give an uncertainty budget on ε.
4. Give the time budget with and without injected noise (I-3).
5. Release the limit curve and the list of uncovered intervals.

No finding is Critical. Items 1 to 4 address the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Q0 ≥ 10^6 from 7.74 to 8.75 GHz | established in part |
| B-01: real-time tracking with injected noise | established |
| C-02: no candidate observed | established |
| C-04: 95% CL limits on ε | established in part |
| D-01: 1 GHz scanned in 42 days | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Q0 ≥ 10^6 over band | 2 | Partially Supported | Major | Medium |
| A-02 | Ring-down Q0 over full range | 2 | Partially Supported | Major | High |
| A-03 | Earlier 1 GHz tuning | 1 | Supported | none | High |
| A-04 | TM010 7.7–9.0 GHz | 1 | Partially Supported | Minor | High |
| A-05 | 40 mK | 1 | Supported | none | Medium |
| A-06 | Qeff 0.7 QL | 1 | Supported | none | Medium |
| A-07 | β1 near 1 | 1 | Supported | none | Medium |
| A-08 | No mode crossings | 1 | Supported | none | High |
| B-01 | Real-time tracking | 2 | Supported | none | High |
| B-02 | Stepping impractical | 1 | Supported | none | Medium |
| B-03 | 23% time cost | 2 | Contradicted | Major | Medium |
| B-04 | As fast as stepping | 2 | Unsupported | Major | Medium |
| B-05 | Speed and scan rate | 1 | Contradicted | Minor | Medium |
| B-06 | Gain 68.6 dB | 1 | Supported | none | Medium |
| B-07 | Tsys 14 K | 1 | Supported | none | High |
| C-01 | Gaussian residuals | 1 | Partially Supported | Minor | Medium |
| C-02 | No candidate | 2 | Supported | none | Medium |
| C-03 | 95% detectable power | 2 | Unsupported | Major | Medium |
| C-04 | Limits on ε | 2 | Partially Supported | Major | Medium |
| C-05 | cos²θ 0.019 | 1 | Contradicted | Minor | High |
| C-06 | Bound over full range | 2 | Contradicted | Minor | High |
| C-07 | Limits from [5] | 1 | Contradicted | Cosmetic | High |
| D-01 | 1 GHz in 42 days | 1 | Supported | none | Medium |
| D-02 | Reliable tuning | 2 | Partially Supported | Minor | High |
| D-03 | No characterization stops | 2 | Supported | none | High |
| D-04 | Tools for future searches | 2 | Partially Supported | Minor | Medium |
| D-05 | Squeezing, photon counting | 1 | Supported | none | Medium |
| D-06 | Local density | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | D. Maiello et al., Nb3Sn cavity tunable over 1 GHz, Phys. Rev. Applied 26, 054032 (2026), arXiv:2603.08175 | full_text | confirmed |
| C-002 | A. Caputo et al., Dark photon limits: A handbook, Phys. Rev. D 104, 095029 (2021), arXiv:2105.04565 | full_text | confirmed |
| C-003 | B. M. Brubaker et al., The HAYSTAC axion search analysis procedure, arXiv:1706.08388 | full_text | confirmed |
| C-004 | D. Vattolo et al., Spectral shaping of Gaussian white noise for synthetic axion signal generation, arXiv:2609.28538 | abstract | confirmed |
| C-005 | J. I. Read, The local dark matter density, arXiv:1404.1938 | full_text | confirmed |
| C-006 | M. Malnou et al., Phys. Rev. X 9, 021023 (2019), arXiv:1809.06470 | abstract | confirmed |
| C-007 | K. M. Backes et al., Nature 590, 238 (2021), arXiv:2008.01853 | abstract | confirmed |
| C-008 | C. Braggio et al., Phys. Rev. X 15, 021031 (2025), arXiv:2403.02321 | abstract | confirmed |
| C-010 | M. S. Turner, Phys. Rev. D 42, 3572 (1990), doi:10.1103/PhysRevD.42.3572 | abstract | confirmed |

Sources marked "abstract" were checked against their abstracts only. The quotations are in `citations.json`. The checklist cards' own benchmark sources were not opened; no finding rests on them.

## Appendix C: Limits of this review

- No supplementary material exists; the underlying data and code are not available, so the limits could not be recomputed bin by bin.
- The signal-loss figures in I-1 come from the reviewer's simplified model (Lorentzian plus constant fit, signal at fixed offsets), not the authors' code.
- Effective volume for the independent estimate was read from a simulation plot in [17].
- Values from figures carry the reading uncertainties given.
- Sources [2]–[57] other than those in Appendix B were checked, at most, as bibliographic records; identifiers for that check were supplied by the reviewer.
- [6], [8], [16], [20], [22] were seen as abstracts or records only and no verdict rests on them.
- "full_text" for C-002, C-003 and C-005 means the full text was opened and the passages bearing on this review were read, not every page.
- No text addressed to a reviewer or AI system was found in the paper.
