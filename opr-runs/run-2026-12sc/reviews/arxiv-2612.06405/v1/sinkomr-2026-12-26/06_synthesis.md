# Review of "Searching for electron-coupled dark matter with an ultrasensitive superconducting magnetometer"

| | |
|---|---|
| Paper | arXiv:2612.06405, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a search for axion-like dark matter using the mu-metal wall of a shielded room to turn a spin-coupled pseudomagnetic field into a real field read by a SQUID. The measurement (11 runs, a noise floor of about 105 aT Hz^-1/2), the statistical treatment of a stochastic signal and the model mathematics of the transduction hold up under recomputation, and the quoted 1.0×10^-10 is reached at individual frequencies (typical best about 2×10^-10). Three points need narrowing. "Up to two orders of magnitude below previous laboratory limits" holds against the torsion-pendulum limit but not against the XENONnT line in the paper's own figure. The null result relies on a width cut that would also reject a strong signal. The projection to astrophysical bounds does not account for noise that sensor upgrades leave unchanged.

**In plain language.** The experiment looked for a faint oscillating magnetic signal that certain dark-matter particles would produce inside a metal-shielded room, and reports none. It sets upper limits on how strongly such particles could interact with electrons. Those limits are real progress, though the headline number is the best value rather than the typical one, the comparison with earlier experiments holds only for some of them, and one of the filters used to discard false signals could also have discarded a real strong one.

## 2. What the paper establishes

- The data set and its timing are as described (B-02, E-01), and the noise floor is consistent with an independent reading of the single-minute spectra (B-01).
- The spherical-shell transfer function follows from the stated boundary conditions; an independent numerical solution reproduces it (A-05, A-06, A-09). It is a calculation, not a measurement of this room.
- The stochastic nature of the signal, its daily change and the noise–signal cross term are treated explicitly and checked by injection (C-01, E-04). The limits do not depend on the candidate search (C-08).
- The seven candidates that reach the last test are far narrower than a standard-halo axion line (D-04).
- The pseudomagnetic-field amplitude and the physical basis for the shield's response are sound (A-01, A-03, A-04).
- 95% limits typically about 2×10^-10, and 1.0×10^-10 at the best frequencies, near 10^-12–3×10^-11 eV, under the stated halo and shield assumptions (E-02). They are a large improvement on dark-matter-independent torsion-pendulum limits and comparable to within a small factor with a recent magnetometer search (E-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: "Two orders of magnitude below previous laboratory limits" depends on which limits are meant (E-03)

Against the torsion-pendulum dipole–dipole limit (Terrano et al. 2015, C-004; about 7.5×10^-9) the factor is 75 at the best 1.0×10^-10 and about 40 at the typical 2×10^-10. The paper's Fig. 4 also draws XENONnT (C-005), classed as laboratory by line style, near 1.9×10^-12, roughly 50 to 100 times stronger than the new limit. In 5–60 kHz a spin-sensor SQUID search (Kang et al., C-003) comes within a factor of about 1–3 of the new limit. The Outlook (p.7) restricts the comparison to "current experimental limits [11, 37]" (torsion pendulum and electron g−2), and XENONnT concerns solar axions, so the authors evidently mean to leave both out; the abstract does not say so. **Resolve:** name the class of limits in the abstract and give the factor band by band.

![Fig. 4 of the paper](figures/fig4_cropped.png)

*Fig. 4 of arXiv:2612.06405v1, cropped and resized; no other changes. Left: the new limits (dark line "mean", light band undefined). Right: other limits, with XENONnT below the new result.*

#### I-2: The width cut can remove a strong axion signal, and cut efficiency is unknown (D-02, D-05)

Candidates are rejected if more than twelve consecutive trial frequencies exceed threshold (p.5). The trial statistic is a lineshape-matched filter, so a strong narrow line exceeds threshold over a range that grows with its strength. The review computed the overlap of the paper's lineshape, Eqs. (A25)–(A27), with itself at the 0.217 Hz spacing of Fig. 17: it is about 2% at twelve steps (the paper says less than about 1%), and noise-free signals whose excess power is above about four times the threshold excess (3.7 to 4.8 with orientation) produce more than twelve consecutive candidates (13 at 5×, 17 at 10×, 23 at 30×). The cut removes 8,547 of 10,098 candidates. No injection through the cuts is reported, and the criterion for persistence in all 11 runs is not given (D-03). The limits are unaffected, but "no evidence for dark matter" is shown only for signals the cuts would keep. Most rejected clusters are probably interference; that has not been shown.

The paper's text could be read against this: p.5 and App. A 3 b give the spacing as 10^-5 of the frequency, with which a signal would give a single candidate. That cannot be the search grid: Fig. 17 lists candidates 2.2×10^-7 apart, and the threshold in Fig. 3 (1 − p about 1.2×10^-9) points to tens of millions of trials, not 1.3 million. The finding depends on the finer grid and on no further, unstated check of strong peaks. **Resolve:** state the trial grid, and inject signals over a range of strengths through all cuts, or replace the width cut with a fit of each cluster to the expected filtered response.

#### I-3: The projected reach to astrophysical bounds is not supported by the noise budget given (F-05)

From the typical limit, the solar-neutrino bound (2.8×10^-11, C-011) needs a factor of about 7 and the red-giant bound (1.3×10^-13, C-010) about 1,500 (800 from the best value). The paper's combined estimate is 10^2 to 10^3 (p.7). It also says noise rises below about 20 kHz from the mu-metal's Johnson noise and below 100 Hz from external fields (p.11), which is where the limits are best or are limited. A colder or larger pick-up coil does not change those, and a flux concentrator amplifies wall noise along with the wall-induced signal and adds its own (the cited design study, C-008, assumes a superconducting enclosure). The projection band is also flat toward low mass where the measured limit rises by more than a decade. **Resolve:** a noise budget by band, with each upgrade applied to the term it changes.

## 4. Minor and cosmetic points

- E-02: "down to 1.0×10^-10" is the best value, the lower edge of the band in Fig. 4; the line of mean limits is near 2×10^-10, over a narrow mass range, and the limit is about 3×10^-9 below 10^-13 eV. The abstract would be clearer with the typical value and its mass, and the figure with a definition of the band (judged Supported as written).
- p.5 and App. A 3 b give a trial spacing of 10^-5 of the frequency, which does not match the candidates in Fig. 17 (I-2).
- A-02: Centers et al. (C-006) report that one listed example (the CASPEr-ZULF sideband analysis, [30]) did account for stochasticity, approximately.
- A-07: the μ and σ values come from a different, larger room, and their source says σ may be overestimated and σ and μ could be lower (C-002). Above a few kHz |T| goes roughly as sqrt(μ/σ).
- A-08: "conservative" holds against constant μ only; there is no uncertainty on T.
- A-10 (cosmetic): 2π×2.5 m/75 km = 2.1×10^-4, not ≲10^-4; the conclusion is unchanged.
- B-03: calibration starts at 10 kHz, has no uncertainty, and the paper does not say the 20% roll-off at 4 MHz is corrected. Fig. 17 baselines suggest the plotted data are not; if the limits are not either, those near 4 MHz are about 25% too strong.
- C-02: at 10 Hz the coherence time (1.2×10^5 s) exceeds the one-day spacing of several runs.
- C-03: the gamma description is shown only at 20 Hz, where the histogram's skew implies a shape near 1.5 (read, ±30%) instead of the 11 or more expected for 11 comparable runs; either one run is shown or one run dominates.
- C-04: the weights are not similar across the bins of a line; only run-to-run variation was shown to be small.
- C-05: Eq. (A121) is an amplitude response that sums to zero; the squared modulus is needed. The code presumably uses it, since plotted powers are positive (inference).
- C-06: "coverage at least 95%" holds for the assumed distributions with no systematic uncertainty.
- C-07: injection tests one frequency and do not pass through the candidate cuts.
- D-03: "present in the 11 independent datasets" is not defined.
- F-01: |T| ≈ 0.1 at 1 MHz is the constant-μ value; the model used for limits gives 0.055.
- F-06: the caustic projection does not state the flow speed or direction.
- No data or code availability statement.

## 5. Concerns raised at intake

None: standard review.

## 6. References

Deep-dives in `04_references/`. The cited theory (Jackson Kimball et al. 2016) supports the shield mechanism and the measured linearity range. The lineshape (Gramolin et al.), previous torsion limit (Terrano et al.), magnetometer comparison (Kang et al.), flux-concentrator gain (Gao et al.) and astrophysical bounds support their use. Storm et al. supports the material values only in part, and Centers et al. supports the size of the stochasticity effect but not every listed example. The HAYSTAC procedure (C-009) describes simulated signals for efficiency and hardware injections as a check; an earlier wording here that it measures cut efficiency by injection was corrected. Every outside source the review relies on was opened. Most of the paper's background references, including [37] and [61], were not read; no finding rests on them. Text read was the arXiv version of each opened source.

## 7. Methods

SQUID measurement: sound in design; spectral density and calibration uncertainty missing. Transduction: mathematics verified; response of this room not measured and no uncertainty carried. Statistics: unusually explicit and mostly correct; gamma approximation and window equation need attention. Candidate search: final shape test sound; width cut, stated trial spacing and missing efficiency are the main gap. Reporting: limits need a typical value beside the best one, and comparisons matched assumptions. Data and code: not stated.

## 8. What would settle the open questions

1. The trial-frequency grid, injection of stochastic signals over frequency and strength through the whole candidate pipeline, and shape fits to the rejected clusters (I-2).
2. A table of median limits with the band defined, and factors over each prior limit by band (I-1).
3. A band-by-band noise budget for the projections (I-3).
4. A measured response or wall-noise fit for this room, propagated into the limits (A-07, A-08).
5. Calibration curve with uncertainty and a statement on the roll-off (B-03).

No Critical findings were made, so no minimal set for them is marked.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-09: transduction near unity at low frequency, falling at high | established (as a model result) |
| B-01: noise floor down to 105 aT/√Hz | established |
| D-05: no evidence for dark matter | established in part |
| E-01: 10 Hz to 4 MHz analysed | established |
| E-02: excluded down to gae > 1.0×10^-10 | established (best value; typical about 2×10^-10) |
| E-03: up to two orders below previous laboratory limits | established in part |
| E-04: stochasticity and time dependence treated | established |
| F-05: upgrades could surpass astrophysical bounds | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | pseudomagnetic field amplitude | 1 | Supported |  | High |
| A-02 | earlier searches and stochasticity | 1 | Partially Supported | Minor | Medium |
| A-03 | shield response per Ref. [16] | 2 | Supported |  | High |
| A-04 | no threshold | 2 | Supported |  | Medium |
| A-05 | quasistatic transfer factor | 2 | Supported |  | High |
| A-06 | frequency dependence of T in the model | 2 | Supported |  | High |
| A-07 | source of the material parameters | 2 | Partially Supported | Minor | High |
| A-08 | conservatism of the transfer model | 2 | Partially Supported | Minor | High |
| A-09 | transduction efficiency (headline) | 2 | Supported |  | Medium |
| A-10 | phase across the room | 1 | Contradicted | Cosmetic | High |
| B-01 | noise floor | 1 | Supported |  | Medium |
| B-02 | data taken | 1 | Supported |  | High |
| B-03 | frequency calibration | 1 | Partially Supported | Minor | Medium |
| C-01 | stochastic treatment | 2 | Supported |  | High |
| C-02 | independence of runs | 1 | Partially Supported | Minor | High |
| C-03 | gamma description | 2 | Partially Supported | Minor | Medium |
| C-04 | similar weights assumption | 1 | Contradicted | Minor | High |
| C-05 | window correction as printed | 1 | Contradicted | Minor | Medium |
| C-06 | coverage | 2 | Partially Supported | Minor | High |
| C-07 | injection validation | 2 | Partially Supported | Minor | High |
| C-08 | limits independent of candidate search | 1 | Supported |  | High |
| D-01 | initial candidates | 1 | Supported |  | High |
| D-02 | width veto | 2 | Contradicted | Major | Medium |
| D-03 | persistence cut | 2 | Partially Supported | Minor | High |
| D-04 | final candidates are narrow | 1 | Supported |  | High |
| D-05 | null result (headline) | 2 | Partially Supported | Major | Medium |
| E-01 | frequency and mass range (headline) | 1 | Supported |  | High |
| E-02 | headline coupling limit | 2 | Supported |  | Medium |
| E-03 | comparison with laboratory limits (headline) | 2 | Partially Supported | Major | Medium |
| E-04 | stochastic treatment (headline) | 2 | Supported |  | High |
| E-05 | combined mass range | 1 | Supported |  | Medium |
| F-01 | transduction at 1 MHz | 1 | Partially Supported | Minor | High |
| F-02 | flux concentrator | 1 | Supported |  | High |
| F-03 | coil-size scaling | 1 | Supported |  | High |
| F-04 | cooling gain | 1 | Supported |  | Low |
| F-05 | projected reach (headline) | 2 | Partially Supported | Major | Medium |
| F-06 | caustic reanalysis | 2 | Partially Supported | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | D. F. Jackson Kimball et al., Magnetic shielding and exotic spin-dependent interactions, Phys. Rev. D 94, 082005 (2016) | full_text | confirmed |
| C-002 | J.-H. Storm, P. Hömmen, D. Drung, R. Körber, An ultra-sensitive and wideband magnetometer based on a superconducting quantum interference device, Appl. Phys. Lett. 110 (2017) | full_text | confirmed |
| C-003 | R. Kang, J. Zhang, L. Rong, X. Rong, Searching for Axion Dark Matter via Superconductor-Spin Hybrid Magnetometers, Phys. Rev. Lett. 137, 191001 (2026) | full_text | confirmed |
| C-004 | W. A. Terrano, E. G. Adelberger, J. G. Lee, B. R. Heckel, Short-range spin-dependent interactions of electrons, Phys. Rev. Lett. 115, 201801 (2015) | full_text | confirmed |
| C-005 | E. Aprile et al. (XENON), Search for New Physics in Electronic Recoil Data from XENONnT, Phys. Rev. Lett. 129, 161805 (2022) | full_text | confirmed |
| C-006 | G. P. Centers et al., Stochastic fluctuations of bosonic dark matter, Nature Comm. 12, 7321 (2021) | full_text | confirmed |
| C-007 | A. V. Gramolin et al., Spectral signatures of axionlike dark matter, Phys. Rev. D 105, 035029 (2022) | full_text | confirmed |
| C-008 | C. Gao, Y. He, Y. Mo, P. Yin, Focusing the Axion Wind with Ferrite Flux Concentrators (2025) | full_text | confirmed |
| C-009 | B. M. Brubaker et al., HAYSTAC axion search analysis procedure, Phys. Rev. D 96, 123008 (2017) | full_text | corrected |
| C-010 | F. Capozzi, G. Raffelt, Axion and neutrino bounds improved with new calibrations of the tip of the red-giant branch using geometric distance determinations, Phys. Rev. D 102, 083007 (2020) | full_text | confirmed |
| C-011 | P. Gondolo, G. G. Raffelt, Solar neutrino limit on axions and keV-mass bosons, Phys. Rev. D 79, 107301 (2009) | full_text | confirmed |

## Appendix C: Limits of this review

- No raw data or code is available; candidate and limit pipelines could not be rerun.
- Values from figures were read by eye or from pixels, with the uncertainties stated.
- Sources were read as arXiv versions, in the relevant parts. Most background references, and [37] and [61], were not checked.
- The width-cut finding assumes the trial-frequency spacing of Fig. 17 applies to the whole search, against the 10^-5 stated in the text; the threshold in Fig. 3 supports a fine grid if it is a simple trials correction.
- The noise floor was checked from Fig. 17, not from a spectral density, which the paper does not show.
