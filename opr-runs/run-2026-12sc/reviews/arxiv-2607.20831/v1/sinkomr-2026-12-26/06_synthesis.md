# Review of "SQUID Readout of a High-Q Superconducting LC Resonator"

| | |
|---|---|
| Paper | arXiv:2607.20831v1 |
| Notices on the paper | none found (arXiv listing) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper couples a dc SQUID and series-array chain to a superconducting lumped-element resonator near 248.55 kHz, sweeps the SQUID flux bias, converts the changes in Q and frequency into an effective SQUID resistance and inductance, and fits the thermal-like noise peak to get an effective temperature. The measurements of Q against flux bias are clear and are confirmed by a second method. The interpretations built on them are weaker. The attribution of the loss changes to the SQUID's input impedance is not tested and sits uneasily with the paper's own filter result. The temperature scale depends on a coupling constant that the cited source does not give. Most of the bias dependence of the temperature follows from the change of damping, so it does not by itself point to back-action. The main reason for concern is that the noise analysis does not separate a change in the noise source from a change in the damping.

**In plain language.** The device works: the sensitive magnetic sensor can read a very low-loss circuit without spoiling it much, and how much it does depends on how the sensor is tuned. The circuit is also much noisier than its temperature would suggest. Why it is noisier is not established, and the hint that the sensor itself causes part of it is weak.

## 2. What the paper establishes

- A SQUID-read resonator with Q of 1.5–2.0×10⁶ (A-01), seen in ringdown and noise-peak fits that agree within 4 % (A-05).
- A smooth, periodic flux-bias dependence of Q (B-01), consistent with earlier SQUID damping work (B-02).
- Resonance noise far above the 307 mK expectation (D-04).
- Consistent basic circuit values (A-02); the comparison resonator at 492 kHz and the unloaded Q without SQUID are correctly cited (F-04, F-05).
- The device is a working prototype with its noise problem stated (F-08). The novelty statement met no counter-example in a limited search, with low confidence (F-01).
- Q of 1.5–2.0×10⁶ exceeds the Q of about 10⁶ that [14] states for DMRadio-50L (F-07, C-001).
- Done well: the impedance algebra checks; Eq. (4) reproduces the plotted peaks and the 307 mK curve; the noise runs used battery-driven analog biasing and a Faraday enclosure.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The loss changes are not shown to be the SQUID's input impedance (C-01)

The model puts every bias-dependent change into a series RSQ and LSQ. RSQ is positive on the steep negative slope and negative on the positive slope, which is what feedback from SQUID output to input would do; a study the paper itself cites attributes Q variations to such feedback (C-008, abstract). The paper calls the impedance "effective", and the SQUIDs described in [28] have built-in self-feedback (C-002), so part of RSQ may be intrinsic to the chip; that does not explain the filter result. A rough intrinsic estimate, ω²Min²/Rd with an assumed Rd of 0.1–10 Ω, gives 0.1–12 µΩ against 7 mΩ. With the input filter (R = 1.21 mΩ) the Fig. 4 values would still predict a Q swing of about 14 %, but the paper reports that the flux dependence disappeared, without showing data. What stands is an effective, bias-dependent loop impedance. A sweep with a known added resistance, or with the filter and its data shown, would decide.

#### I-2: The noise-temperature scale has no verified source or uncertainty (D-01)

Teff scales as 1/Min². Table I gives Min = 690 pH with a caption citing [28]; the accepted manuscript of [28] gives 277 and 245 pH for its first-stage input coupling and no 690 pH (C-002). The chip used may be a different variant, and a smaller value would raise Teff, so the excess over 307 mK is safe; the values 7 K and 5 K are not. No uncertainty on Teff or count of retained traces is given. A measured Min with uncertainty would resolve it.

#### I-3: The bias dependence of Teff is mostly damping and does not identify back-action (D-02, D-03)

Teff = SV/(4 kB R). The SQUID changes R, so a fixed noise source already gives Teff proportional to Q: a factor 1.25 (2.0×10⁶/1.6×10⁶) of the observed 1.50. The noise-EMF power differs by only about 1.2 (Teff R = 4.22 against 3.51 K mΩ), from one run per point. Standard circulating-current noise, SJ ≈ 11 kB T/Rs (C-007), with assumed T = 0.3 K and Rs = 0.1–10 Ω, gives 7×10⁻³² to 7×10⁻³⁰ V²/Hz against 2.3×10⁻²⁵ V²/Hz measured. A small bias-dependent contribution is not excluded; its origin is not identified. Interleaved repeats reporting 4 kB Teff R would settle it.

## 4. Minor and cosmetic points

- A-03: the two axes of Fig. 2b have decades differing by 10 % (276 against 303 px), so the voltage axis is off by up to about 30 %.
- B-04: max |δQ|/Q0 is 0.16, not 0.3; |δfr|/fr,0 against Table I is 1.1–1.5×10⁻⁶, not 2×10⁻⁷. The approximation still holds.
- E-03: thermal transport in NbTi is electron-dominated above 0.3 Tc (C-006, abstract), not phonon-dominated below Tc.
- A-04: the clean wideband floor does not show a clean in-resonance noise.
- B-03, C-02, C-03: the zero of RSQ carries at least ±2.6 mΩ from Q0; R is +1 to +3 mΩ at one gain minimum.
- B-05, C-04: 111 mHz reads as 104 ± 4 mHz; 44 nH against 49 nH from the appendix extrema.
- C-05: the range of the average LSQ rests on a sign change not shown for this element.
- D-06, D-07: filter-run data are not shown; the noise EMF power falls by 1.45–1.75, less than Teff does.
- E-01, E-02: microphonics and thermalization are offered without evidence.
- D-05: thermometer location differs between text and Fig. 5 caption.
- F-02, F-03: [24] and the f² statement from [25] could not be checked.
- F-06: 2×10⁶ is the lowest scenario in [14].
- Not judged: by title, [5] and [6] are SQUID noise theory, cited for resonators in low-field MRI.
- Not explained: the flux-noise floor is higher at the higher-gain bias (Fig. 5); Q0 is below the unloaded Q of [27].

## 6. References

[14] supports in part; [28] does not give the Table I input couplings; [23], [22], [26], [27] support their use; [36] supports the low-temperature part and contradicts "phonon dominated below Tc"; [37] states no Q requirement in the version read; [14] gives about 10⁶ for DMRadio-50L. [15], [24], [34], [35] could not be read and [25] not beyond its abstract.

## 7. Methods

Ringdown and noise fits agree and the flux modulation is robust. Gaps: per-point and Teff uncertainties; the unbiased reference goes through a different chain; the impedance model is untested; the coupling constant Min is unsourced; trace rejection counts are missing; no control separates noise source from damping; no data statement.

## 8. What would settle the open questions

1. Measure Min in situ (flux injection through the input coil) and propagate its uncertainty. (Part of the smallest set.)
2. Interleave several runs at both bias points and report 4 kB Teff R with its spread, with EMI reduced. (Smallest set.)
3. Repeat the flux sweep with a known added resistance or the filter, showing data against the Fig. 4 prediction. (Smallest set.)
4. Measure Q0 and fr,0 through the biased-state chain.
5. State the target experiment's noise requirement, and quote the Q it assumes.
6. Correct Fig. 2b axes and the quoted fractional changes; deposit data.

There are no Critical findings; items 1–3 address the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: readout of a Q ≈ 2e6 resonator | established |
| B-01: Q depends on flux bias | established |
| C-01: SQUID input impedance inferred | established in part |
| D-01: effective temperatures 7 K and 5 K | established in part |
| D-02: Teff depends on flux bias | established in part |
| D-03: possible back-action contribution | established in part |
| F-01: no comparably high Q reported before | established |
| F-07: Q sufficient for an axion search | established |
| F-08: working prototype | established |

D-03 is "established in part" only in the sense that a small bias-dependent contribution is not excluded; back-action is not identified. F-01 is established at low confidence.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Readout of a resonator with Q near 2e6 | 2 | Supported | none | High |
| A-02 | SQUID-unbiased circuit parameters | 1 | Supported | none | Medium |
| A-03 | Two axes of the noise spectrum | 1 | Contradicted | Minor | Medium |
| A-04 | Readout without significant noise contamination | 1 | Partially Supported | Minor | High |
| A-05 | Ringdown and noise-fit Q agree | 1 | Supported | none | High |
| B-01 | Q depends on flux bias | 2 | Supported | none | High |
| B-02 | Consistency with earlier damping observations | 1 | Supported | none | Medium |
| B-03 | Range and reduction of net dissipation | 2 | Partially Supported | Minor | Medium |
| B-04 | Sizes of the fractional changes | 1 | Contradicted | Minor | High |
| B-05 | Resonance frequency variation | 1 | Partially Supported | Minor | Medium |
| C-01 | SQUID effective input impedance from the variation | 2 | Partially Supported | Major | Medium |
| C-02 | Resistance range and sign pattern | 2 | Partially Supported | Minor | High |
| C-03 | Zero crossing at zero gain | 1 | Partially Supported | Minor | Medium |
| C-04 | Inductance variation amplitude | 1 | Partially Supported | Minor | Medium |
| C-05 | Range of the average inductance | 2 | Unsupported | Minor | Medium |
| D-01 | Effective temperatures of about 7 K and 5 K | 2 | Partially Supported | Major | Medium |
| D-02 | Teff depends on flux bias | 2 | Partially Supported | Major | Medium |
| D-03 | Back-action suggested by the dependence | 2 | Partially Supported | Major | Medium |
| D-04 | Teff far above the bath temperature | 1 | Supported | none | High |
| D-05 | Thermometer location | 1 | Partially Supported | Cosmetic | High |
| D-06 | Filter run: lower Q, no flux dependence | 2 | Unsupported | Minor | High |
| D-07 | Filter result points to EMI | 2 | Partially Supported | Minor | Medium |
| E-01 | Microphonics | 1 | Unsupported | Minor | High |
| E-02 | Incomplete thermalization | 2 | Unsupported | Minor | Medium |
| E-03 | Phonon-dominated transport below Tc | 1 | Contradicted | Minor | Medium |
| F-01 | No comparably high Q previously reported | 2 | Supported | none | Low |
| F-02 | Low-frequency comparison resonator | 1 | Cannot Evaluate | Minor | Low |
| F-03 | Frequency dependence of dielectric loss | 1 | Cannot Evaluate | Minor | Low |
| F-04 | SQUID-read comparison near 492 kHz | 1 | Supported | none | High |
| F-05 | Q demonstrated without SQUID coupling | 1 | Supported | none | High |
| F-06 | Q requirement attributed to the GUT-scale search | 2 | Partially Supported | Minor | High |
| F-07 | Q sufficient for an axion search | 2 | Supported | none | Medium |
| F-08 | Working prototype | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | L. Brouwer et al., Proposal for a definitive search for GUT-scale QCD axions, Phys. Rev. D 106, 112003 (2022) | full_text | corrected |
| C-002 | W. B. Doriese et al., Developments in Time-Division Multiplexing of X-ray Transition-Edge Sensors, J. Low Temp. Phys. 184, 389 (2016) | full_text | confirmed |
| C-003 | E. C. van Assendelft et al., Measurements of dc SQUID damping effects on superconducting resonant circuits, IEEE Trans. Appl. Supercond. 33 (2023) | full_text | confirmed |
| C-004 | C. Hilbert and J. Clarke, Measurements of the dynamic input impedance of a dc SQUID, J. Low Temp. Phys. 61, 237 (1985) | metadata | unverified |
| C-005 | R. Kolevatov, S. Chaudhuri, L. Page, High-Q superconducting lumped-element resonators for low-mass axion searches, Rev. Sci. Instrum. 97, 024503 (2026) | full_text | confirmed |
| C-006 | K. Flachbart et al., Thermal conductivity of Nb-Ti alloy in the low-temperature range, Phys. Status Solidi B 85, 545 (1978) | abstract | confirmed |
| C-007 | V. Ankel et al., Noise limits for dc SQUID readout of high-Q resonators below 300 MHz, J. Appl. Phys. 138, 094505 (2025) | full_text | confirmed |
| C-008 | P. Falferi, R. Mezzena, S. Vitale, M. Cerdonio, Measurement of the dynamic input impedance of a dc SQUID at audio frequencies, Appl. Phys. Lett. 71, 956 (1997) | abstract | confirmed |
| C-009 | A. Phipps et al., Exclusion limits on hidden-photon dark matter near 2 neV from a fixed-frequency superconducting lumped-element resonator, Springer Proc. Phys. (2020) | full_text | confirmed |
| C-010 | P. Falferi et al., A high inductance kHz resonator with a quality factor larger than 10^6, Rev. Sci. Instrum. 65, 2916 (1994) | abstract | unverified |
| C-011 | A. Vinante et al., Stabilization and optimization of a two-stage dc SQUID coupled to a high Q resonator, Physica C 368, 176 (2002) | metadata | unverified |
| C-012 | N. M. Rapidis, Status of DMRadio-50L and DMRadio-m3 (2022) | full_text | confirmed |
| C-013 | C. D. Tesche and J. Clarke, dc SQUID: Current noise, J. Low Temp. Phys. 37, 397 (1979) | metadata | unverified |
| C-014 | J. Bardeen, G. Rickayzen, L. Tewordt, Theory of the thermal conductivity of superconductors, Phys. Rev. 113, 982 (1959) | metadata | unverified |

## Appendix C: Limits of this review

- No full text for [15], [24], [34], [35]; [25], [17], [36] read as abstracts only. eScholarship and the INFN repository were blocked by the network policy.
- [14], [26], [27] read as arXiv versions; [28] and [23] as repository manuscripts, [28] through a text-extraction tool. The correction notice on [28] was not read.
- Values read from figures carry the uncertainties given in the extraction. No raw data were available.
- A meeting abstract and a status report found by search while checking F-07 are on hosts blocked by the network policy and were not opened.
- The back-action and intrinsic-resistance estimates use assumed SQUID parameters.
