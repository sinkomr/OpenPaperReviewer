# Review of "Superconducting circuits host two-level systems with lifetimes exceeding one second"

| | |
|---|---|
| Paper | arXiv:2610.21853v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports long-lived resonances near two tantalum transmons, coupled to the qubit at kilohertz strength, with relaxation times from 0.3 s to several seconds, found by quantum-jump correlations and measured by pumping through the qubit. The central result holds on the plotted data: at large detuning, two objects show lifetimes above 1 s, and each such point is a lower limit on the intrinsic lifetime. The decay curves behind those points are not shown. Two secondary arguments do not hold. The measured linewidth of about 100 kHz is several times what the qubit's decoherence would give (about 21 kHz), so it does not show that the qubit dominates dephasing or that the TLSs are unusually coherent. The case that these lifetimes follow from the standard tunneling model rests on an extrapolation that, with the cited source's own fitted law, gives only about 10 to 20 ms from a generous starting point, and on a "scaling" drawn from three points.

**In plain language.** Tiny defects near a quantum circuit can hold a packet of energy for seconds, thousands of times longer than the circuit itself can. The measurements support that. The paper's explanation of what these defects are, and how cleanly they keep quantum information, is not yet shown.

## 2. What the paper establishes

- A resonant, non-exponential and pumpable return of energy from long-lived objects (B-01, B-05), with lines that stay put while the qubit is tuned (B-02, B-03) and drive-induced lines separated from them (B-04, A-04).
- Lifetimes above 1 s for two objects (D-01), far longer than the qubit's (E-05), rising steeply with detuning (D-07) as expected when the qubit is the main loss channel near resonance (D-08).
- Coupling in the kHz range (D-03). This review's area estimate from the T1 dip on p. 11 gives about 7.5 kHz for the 3.948 GHz object, consistent with the fit.
- A linewidth near 0.1 MHz (D-04), polarization of the object by repeated pumping (C-02, C-03), and a working qubit-based probe (E-08, E-09).
- Compatibility with, though not a test of, standard-tunneling-model defects (E-01).
- T1 of order 100 µs (A-02).

Sound methods: post-selection on jumps without driving the qubit, flux-independence checks, repeating the scan at several Stark-tone distances, direct calibration of the Stark shift, and measuring lifetime against detuning rather than at one point.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The linewidth is not close to the qubit's decoherence width (D-05, D-06)

A Purcell resonance set by the qubit decoherence rate Γ2 has full width Γ2/π in Hz: 21 kHz for T2 = 15 µs, 16–32 kHz for the 10–20 µs in Table I for that cooldown. Fig. 4a and the T1 dip on p. 11 show about 100 kHz. The caption's comparison of 0.1 MHz with (15 µs)⁻¹ sets a width in Hz against a rate in s⁻¹; the two look close only if the detuning in Eq. (1) is entered in MHz rather than as 2π times it. The peak exchange rate says the same: g = 8 kHz with Γ = 1/(15 µs) would give 13 µs on resonance, against about 70 µs in the Fig. 3 fit and the p. 11 dip. So "the qubit as the dominant dephasing mechanism" and "a remarkably coherent TLS family" do not follow. A possible reading (this review's hypothesis, not shown) is slow frequency jitter of about 0.1 MHz, which would keep g ≈ 8 kHz and the far-detuned fits while broadening the resonance; pump saturation or calibration drift could also contribute to the width, though not by themselves explain the low peak rate. A low-power linewidth scan with interleaved T2, or a Ramsey and echo measurement on the TLS, would decide.

#### I-2: The link to the tunneling model is weaker than written (E-02, E-03)

The extrapolation from junction TLSs [C-001] is given without a law or numbers. Ref. [45] fitted T1 ∝ S^(−1.44 ± 0.15) over splittings of a few to 45 MHz. From a generous 1 µs at S = 10 MHz this gives about 11 ms at g = 8 kHz and 21 ms at 5 kHz; an ideal S⁻² law gives 0.4 to 1 s. The reported "scaling" uses three objects, whose g values depend on assumed T2 and carry no uncertainty; g⁻² predicts a lifetime ratio near 3 between the 5 and 8 kHz objects (at most about 6 with a frequency factor), against 13 reported. The model can still accommodate long lifetimes (E-01), since its tunnel splitting can be very small. An explicit estimate including field participation, and many objects in one device, would be needed.

## 4. Minor and cosmetic points

- A-01: the (E_J, E_c) pairs on p. 2 are swapped between Sample 1 and Sample 2.
- A-03: Eq. (S.1) is half the standard ac Stark shift [C-004]; calibration is empirical, so no result changes.
- A-05: 10 mK at 3.13 GHz gives 3e-7 excited population; 1 % corresponds to about 33 mK.
- C-01: qubit-mediated TLS pump–probe was used earlier [C-001, C-002]; say what is new.
- D-02: T2 = 7 µs for the 3.044 GHz fit against 20 µs in Table I (g would be about 8.5 kHz); no uncertainties on g or T_TLS.
- E-04: an earlier bound of at least 50 ms [C-002] puts the margin at up to about 80 times that bound, not clearly "orders of magnitude".
- E-06, E-07: the forecasts for better qubits are not derived; a skew in the number of weakly coupled TLSs does not make them dominate loss, which scales as g².
- Cosmetic: 3.819 GHz (Fig. 4, Table I) against 3.824 GHz (p. 12); "TLS 2" and "TLS 3" name different lines in Fig. 2 and Figs. 9–10; Refs. [32] and [40] are the same paper; Ref. [45] lacks its article number; Fig. 6 caption gives attenuation in dBm.

## 6. References

Refs. [25], [26], [35], [46] and [20] support the uses checked. Ref. [45] supports microsecond lifetimes at MHz coupling but not seconds at kHz coupling. Ref. [37] supports its use and contradicts the paper's Stark prefactor. The record lookup on all 47 entries found one year mismatch ([37]) and a correction notice on [4], which no claim leans on. Refs. [43] and [44] (tunneling model) were not opened; no open copy of [43] was found.

## 7. Methods

Line finding and artefact rejection are sound. The pump–probe design is sound, but decay curves, a no-pump reference at long delays and several sequence parameters are missing for the headline values. The Purcell analysis fixes a linewidth that the data do not show. Device parameters and some values disagree between sections. No data or code statement.

## 8. What would settle the open questions

1. Decay curves and no-pump references for the lifetimes above 1 s, with delays, repetition period and background removal (would firm up D-01).
2. A low-power TLS linewidth with interleaved qubit T2, and TLS Ramsey or echo (I-1).
3. Field or strain tuning, and g and lifetime for many objects in one device (I-2).
4. An explicit extrapolation with stated law, anchor and assumptions (I-2).
5. Corrected device parameters, Stark formula and temperature; data deposit.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: intrinsic lifetimes exceed one second | established |
| D-03: coupling in the kHz range | established |
| E-01: consistent with standard-tunneling-model defects | established |
| E-05: outlive the qubit by orders of magnitude | established |
| E-08: qubits are a sensitive probe | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | E_J, E_c per sample | 1 | Contradicted | Minor | High |
| A-02 | T1 about 100 µs | 1 | Supported | | Medium |
| A-03 | Stark-shift formula | 1 | Contradicted | Minor | High |
| A-04 | Drive lines identified | 1 | Supported | | Medium |
| A-05 | 10 mK, 1 % excited | 1 | Contradicted | Minor | High |
| B-01 | Energy returns from long-lived element | 2 | Supported | | High |
| B-02 | Three long-lived TLSs | 2 | Supported | | Medium |
| B-03 | No flux dependence | 1 | Supported | | High |
| B-04 | DUST lines | 1 | Supported | | Medium |
| B-05 | T1 lower on resonance | 1 | Supported | | High |
| C-01 | New pump–probe technique | 2 | Partially Supported | Minor | Medium |
| C-02 | Pumping polarizes TLS | 2 | Supported | | Medium |
| C-03 | More pumps, more polarization | 1 | Supported | | Medium |
| D-01 | Lifetimes above 1 s | 3 | Supported | | Medium |
| D-02 | Purcell fits with fixed T2 | 2 | Partially Supported | Minor | Medium |
| D-03 | kHz coupling | 2 | Supported | | High |
| D-04 | Linewidth about 100 kHz | 2 | Supported | | Medium |
| D-05 | Width close to qubit decoherence | 2 | Contradicted | Major | High |
| D-06 | Qubit-dominated dephasing, coherent TLSs | 2 | Unsupported | Major | High |
| D-07 | Lifetime grows with detuning | 2 | Supported | | High |
| D-08 | Qubit is main channel on resonance | 1 | Supported | | High |
| E-01 | Compatible with tunneling model | 1 | Supported | | Medium |
| E-02 | Extrapolation gives seconds | 2 | Unsupported | Major | High |
| E-03 | Coupling–lifetime scaling | 2 | Unsupported | Major | High |
| E-04 | Orders beyond earlier lifetimes | 2 | Partially Supported | Minor | Medium |
| E-05 | Outlive the qubit | 2 | Supported | | High |
| E-06 | Future qubits mostly long-lived TLSs | 2 | Unsupported | Minor | Medium |
| E-07 | Two orders per order | 2 | Unsupported | Minor | Medium |
| E-08 | Sensitive probe | 1 | Supported | | Medium |
| E-09 | Near strong coupling | 1 | Supported | | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Shalibo et al. 2010 | full_text | confirmed |
| C-002 | Spiecker et al. 2023 | full_text | confirmed |
| C-003 | Chen et al. 2024 | full_text | confirmed |
| C-004 | Carroll et al. 2021 | full_text | confirmed |
| C-005 | Bienfait et al. 2016 | full_text | confirmed |
| C-006 | Gosling et al. 2026 | full_text | confirmed |
| C-007 | Guimarães et al. 2026 | full_text | confirmed |
| C-008 | Chang et al. 2025 | full_text | confirmed |
| C-009 | Spiecker et al. 2024 (paper's Ref. [42]) | metadata | unverified |
| C-010 | Phillips 1987 (Ref. [43]) | metadata | unverified |
| C-011 | Anderson et al. 1972 (Ref. [44]) | metadata | unverified |
| C-012 | Burnett et al. 2019 (Ref. [4]; correction notice) | metadata | unverified |

## Appendix C: Limits of this review

- Published versions were not opened; sources were read as arXiv copies, several only in the passages relevant to the point.
- Refs. [4], [42], [43], [44] (C-009 to C-012) and the other background references were not read; only their records were checked, so verification is partial. No verdict rests on them.
- Donor-spin lifetimes in C-008 are quoted there from earlier work that was not opened.
- Values read from plots carry about ±10 % (lifetimes) to ±25 % (area estimate). The refits use digitised points without the authors' weights.
- No raw data or code were available.
