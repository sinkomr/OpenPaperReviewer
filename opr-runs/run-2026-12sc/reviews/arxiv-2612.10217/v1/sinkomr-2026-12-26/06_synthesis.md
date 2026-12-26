# Review of "High-fidelity single qubit gates enabled by high-coherence transmons in the charge sensitive regime"

| | |
|---|---|
| Paper | arXiv:2612.10217, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper thins the tantalum oxide on Ta-on-Si transmons, moves to lower qubit frequencies at the price of charge sensitivity, and reports long lifetimes, a broad noise spectrum and very low single-qubit gate errors. The device statistics hold: average Q of 1.6×10^7 over 14 qubits, T1 and echo times up to 4.6 ms, and errors in the 10^-5 range. Three things do not hold as written. No measurement shows that lowering dielectric loss reduced low-frequency noise. The headline error of 1.24×10^-5 depends on a fitted benchmarking asymptote of about 0.25 that the two deepest points largely set; other reasonable fits of the plotted data give 1.4–2.2×10^-5, which can also remove the margin for "lowest reported". "Without any penalty" to T2 holds as a net statement across devices, not for each noise channel.

**In plain language.** The team made superconducting quantum bits that keep their energy and phase for a few thousandths of a second, which is very good. They also report an extremely small error for basic operations. The size of that record error depends on how one curve is fitted, and the explanation that better surfaces also made the qubits quieter was not tested.

## 2. What the paper establishes

- Loss of evaporated Ta2O5 grows with thickness, and oxide TLS loss dominates for native-oxide devices (A-01).
- Thinned-oxide resonators have a surface loss tangent of (4.2±0.4)×10^-4, which recovers on re-exposure to air (A-06); the HF side effect on geometry is handled (A-08).
- Q_avg = 1.6×10^7 and Q_max = 3.9×10^7, 1.6–1.7 times the earlier 45-qubit mean (B-01, B-02); T1 and T2E reach 4.6 ms on a 1.33 GHz qubit (B-04, B-06); mean T2R and T2E are 0.36 and 0.90 ms (C-06).
- Junction deposition conditions strongly affect T2, and ion milling matters (C-07, C-09). The low-frequency design was built and works (C-02).
- The frequency-noise analysis is detailed: spectra over more than eight decades, parity switching and jumps resolved, a thermal-photon plateau identified, and echo times explained by photons and relaxation (D-01, D-03 to D-06, D-08 to D-10). Its assumptions and several sensitivity tests are written out.
- Low-frequency qubits have, on average, Ramsey and echo times no shorter than the higher-frequency ones (C-03).
- Both gate devices reach errors of order 10^-5, with repeats, leakage and purity benchmarking (E-07, E-11, F-03).

## 3. Main problems

### 3.1 Critical

#### I-1: The link from lower dielectric loss to lower noise is not tested (C-01, C-05)

No untreated device is measured for noise, so no reduction is shown. Ramsey times are offered as implying it, but there is no earlier Ramsey value to compare. Echo data cannot stand in: an echo filters out slow noise, and the comparison with Ref. [14] is mixed. Its UHV-junction qubits without drive lines dephase less under echo (median 5×10^2 s^-1) than the 175 MHz qubits here (2.6×10^3 s^-1), those with drive lines more (3.9×10^3 s^-1). In the paper's own second device set, similar Q goes with three times shorter echo T2 (Table 7), so junction conditions move coherence independently of dielectric loss. None of this proves that the treatment leaves noise unchanged. A same-run treated/untreated comparison would settle it.

### 3.2 Major

#### I-2: The record gate error depends on the fit (E-01, E-02, E-03)

Only one decay curve is shown. It falls from 0.985 to 0.75, so the asymptote B in A p^m + B is weakly constrained, and B is not reported. A refit of the 29 digitized points reproduces the quoted value with B = 0.25. With B = 0.5 the error is 2.0×10^-5; without the two deepest points it is 2.2×10^-5 and the fit residual halves. A leakage-shifted B near 1/3 would give 1.4×10^-5, so the data as shown support roughly 1.2–2.2×10^-5. A free fit of all points is the standard method and does return the quoted value; the concern is how weakly it fixes B. The lowest earlier value opened here is 1.9×10^-5 (fluxonium, Ref. [35]). The average of 1.54×10^-5 comes from the same procedure and cannot be checked. Fitted parameters for all runs, deeper sequences and a measured asymptote would resolve it.

![Return probability against Clifford number with three fits](figures/rb_refit.png)

*What to look at: the two circled points and how the three fits, all close to the data below m = 6000, give errors from 1.2 to 2.2×10^-5. Redrawn by the reviewer from points digitized from Fig. 4a of Bahrami et al., arXiv:2612.10217v1; fits and markings added.*

#### I-3: "Without any penalty" to coherence is too strong (C-03)

Across the devices no net penalty shows: low-frequency qubits average longer echo and Ramsey times than higher-frequency ones. The paper's own analysis, however, finds 2–2.5 times stronger jump noise on the more charge-sensitive of the two analysed qubits, and a shorter Ramsey time there. The abstract says this noise can be refocused. State the claim as no net penalty, with the added noise recovered by an echo, or compare matched devices differing only in E_J/E_C.

## 4. Minor and cosmetic points

- The Ramsey-envelope prediction uses the measured T2R to group levels (p. 34). The result is self-consistent, and moves by about ±35% with the window (disclosed); a threshold scan would make it an independent test (D-07).
- The 48 ns error budget implies 0.6×10^-5 incoherent error, below relaxation at the average T1 (0.8×10^-5) and the plotted decoherence line (1.75×10^-5). It needs T1 of at least 2.7 ms during those runs, within Q5's range but not reported (E-08).
- Abstract ties the 1.24×10^-5 error to 1.3 GHz; it was measured at 1.45 GHz (B-05).
- "4.8 times lower than the previous best" overlooks 6.4×10^-5 in Ref. [14]; at most 4.2 (E-04).
- The 7.3×10^-6 theoretical optimum lies below the plotted median model, though within its coherence band (E-10).
- Q12's "coherence-limited" error is half of what Table 1's T2E allows (E-05).
- Thickness scaling predicts a 1.9-fold, not 2.7-fold, loss reduction (A-07); intercept and point values in Fig. 1c (A-02, A-03); uncertainties of the Ta2O5 tangents (A-04); 1.3 nm thickness not measured on devices (A-05); anneal recovery not shown (A-09).
- Frequency independence of Q and T2 is only loosely constrained (B-03, C-04); "mostly reach T2E = T1" is half (C-08); "several ms for the first time" refers to echo maxima (B-07).
- Spectra do not fully agree where they overlap (D-02).
- Loss budget not reproducible (C-10); one-qubit stability and TLS-location statements (C-11, C-12).
- "For all pulse lengths" contradicts the short-gate data (E-06); pulse distortion untested (E-09); radiative loss and crosstalk asserted (F-02).
- Charge-parity detuning is absent from the gate error budget; the reviewer's estimate is about 4×10^-6 on average for Q5 at 48 ns (methods Topic 4).
- Cosmetic: the 20 ns uncertainty ±0.93×10^-4 does not match the plotted bar (about ±0.09×10^-4); Refs. [29] and [38] are the same article; [6] has no authors; Eqs. (11)–(14) contain algebra and sign slips; [40] is unpublished.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Ref. [14] supports its uses. Its gate error bears against E-04; its echo data give no clear baseline for C-01 either way. Ref. [35] supports its use as the benchmark. Ref. [34] supports its number but not "previous best". Ref. [19] supports hydrogen uptake from HF and its removal at 500 °C, not at the 250 °C used here. Other references were checked for their records only, or not at all.

## 7. Methods

Sound: long time series on many devices, an openly reported second device set, a re-exposure control for loss, a detailed noise analysis with sensitivity tests, leakage and purity benchmarking. Gaps: no noise baseline, unreported benchmarking fit parameters, coherence not reported for the gate sessions, charge detuning missing from the budget, data only on request.

## 8. What would settle the open questions

1. Treated and untreated chips through the same junction run, with noise spectra and Ramsey series. (Resolves I-1.)
2. All RB curves with fitted A, B, p, deeper sequences and a measured asymptote; T1 and T2 from the same session. (Resolves I-2 and the 48 ns budget.)
3. Matched devices differing only in E_J/E_C. (Resolves I-3.)
4. Envelope prediction with trajectory-only parameters (D-07).
5. A public data deposit.

Item 1 alone resolves the Critical finding.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: lower dielectric loss reduces low-frequency noise | not established |
| C-03: T1 extended without T2 penalty | established in part |
| B-01: Q_avg 1.6×10^7, Q_max 3.9×10^7 | established |
| D-01: noise characterized over eight decades | established |
| D-10: added noise is refocusable | established |
| B-04: T1 4.58 ms, T2E 4.60 ms | established |
| E-01: error down to 1.24×10^-5 | established in part |
| E-02: lowest across superconducting platforms | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Oxide TLSs dominate remaining loss | 2 | Supported | none | Medium |
| A-02 | Loss linear in oxide thickness, no other source | 2 | Partially Supported | Minor | Medium |
| A-03 | TLSs distributed through oxide volume | 2 | Partially Supported | Minor | Medium |
| A-04 | Evaporated-oxide loss tangents | 1 | Partially Supported | Minor | Medium |
| A-05 | Oxide reduced to 1.3 nm | 2 | Partially Supported | Minor | Medium |
| A-06 | Reduced-oxide loss tangent | 2 | Supported | none | Medium |
| A-07 | Reduction matches thickness scaling | 2 | Partially Supported | Minor | Medium |
| A-08 | HF etching raises participation; KOH mitigates | 1 | Supported | none | Medium |
| A-09 | 250 °C anneal removes hydrogen; hotter adds loss | 2 | Partially Supported | Minor | Medium |
| B-01 | Average and peak quality factor | 2 | Supported | none | High |
| B-02 | 1.7-fold improvement over earlier Ta-on-Si | 2 | Supported | none | Medium |
| B-03 | Q independent of frequency | 2 | Partially Supported | Minor | Medium |
| B-04 | Best T1 and T2E at 1.3 GHz | 2 | Supported | none | High |
| B-05 | The 1.3 GHz coherence enables the gate error | 2 | Partially Supported | Minor | High |
| B-06 | Longest Ramsey time | 2 | Supported | none | High |
| B-07 | Several-millisecond coherence for the first time | 3 | Partially Supported | Minor | Low |
| C-01 | Lower dielectric loss reduces low-frequency noise | 2 | Unsupported | Critical | Medium |
| C-02 | Low-frequency, charge-sensitive design | 2 | Supported | none | High |
| C-03 | T1 extended with no T2 penalty | 2 | Partially Supported | Major | Medium |
| C-04 | T2 independent of frequency and EJ/EC | 2 | Partially Supported | Minor | Medium |
| C-05 | Long T2R implies reduced low-frequency noise | 2 | Unsupported | Major | Medium |
| C-06 | Mean Ramsey and echo times | 1 | Supported | none | High |
| C-07 | Higher junction pressure shortens coherence | 2 | Supported | none | Medium |
| C-08 | Stable-condition qubits mostly reach T2E = T1 | 1 | Partially Supported | Minor | High |
| C-09 | Ion milling is needed | 1 | Supported | none | Medium |
| C-10 | Loss budget of the reduced-oxide qubits | 2 | Cannot Evaluate | Minor | Medium |
| C-11 | Thinner Al oxide gives temporal stability | 2 | Unsupported | Minor | High |
| C-12 | Excursion-causing TLSs sit near the junction | 2 | Unsupported | Minor | Medium |
| D-01 | Noise characterized over eight decades | 1 | Supported | none | Medium |
| D-02 | Spectra agree where they overlap | 1 | Partially Supported | Minor | Medium |
| D-03 | High-frequency white floor | 1 | Supported | none | Medium |
| D-04 | Plateau is thermal photon shot noise | 2 | Supported | none | Medium |
| D-05 | Echo time predicted from photons and relaxation | 2 | Supported | none | High |
| D-06 | Two kinds of jumps | 2 | Supported | none | High |
| D-07 | Ramsey envelope predicted from trajectory | 2 | Partially Supported | Minor | Medium |
| D-08 | Differential noise follows charge dispersion | 2 | Supported | none | Medium |
| D-09 | Drift from a common weak-TLS bath | 1 | Supported | none | Medium |
| D-10 | Added noise is refocusable | 2 | Supported | none | Medium |
| E-01 | Best single-qubit gate error | 3 | Partially Supported | Major | Medium |
| E-02 | Lowest across superconducting platforms | 3 | Partially Supported | Major | Medium |
| E-03 | Time-averaged gate infidelity | 3 | Partially Supported | Major | Low |
| E-04 | 4.8 times below previous transmon best | 2 | Contradicted | Minor | High |
| E-05 | Q12 coherence-limited error | 2 | Partially Supported | Minor | Medium |
| E-06 | Low frequency allows higher fidelity at all lengths | 2 | Partially Supported | Minor | High |
| E-07 | Leakage dominates at 20 ns | 1 | Supported | none | Medium |
| E-08 | Error budget at 48 ns | 2 | Unsupported | Minor | Medium |
| E-09 | Short-gate excess from pulse distortion | 1 | Unsupported | Minor | High |
| E-10 | Theoretical optimum for Q5 | 1 | Partially Supported | Minor | Medium |
| E-11 | Optimum error independent of anharmonicity | 1 | Supported | none | High |
| F-01 | Accepted design wisdom | 1 | Supported | none | Low |
| F-02 | Costs of very low EC | 1 | Partially Supported | Minor | Medium |
| F-03 | Gate errors at the 1e-5 level | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Bland et al. 2025 (arXiv:2503.14798) | full_text | confirmed |
| C-002 | Rower et al. 2024 (arXiv:2406.08295) | full_text | confirmed |
| C-003 | Li et al. 2023 (arXiv:2302.08690) | full_text | confirmed |
| C-004 | Magesan et al. 2011 (arXiv:1109.6887) | full_text | confirmed |
| C-005 | Wood and Gambetta 2018 (arXiv:1704.03081) | full_text | confirmed |
| C-006 | Somoroff et al. (arXiv:2103.08578) | abstract | confirmed |
| C-007 | Lozano et al. 2025 (arXiv:2503.12889; Adv. Sci. 12, e09244) | full_text | confirmed |
| C-008 | Crowley et al. 2023 (doi:10.1103/PhysRevX.13.041005) | metadata | unverified |
| C-009 | Bylander et al. 2011 (doi:10.1038/nphys1994) | metadata | unverified |
| C-010 | Yan et al. 2013 (doi:10.1038/ncomms3337) | metadata | unverified |
| C-011 | Ristè et al. 2013 (doi:10.1038/ncomms2936) | metadata | unverified |

## Appendix C: Limits of this review

- No raw data; values from figures were digitized or read by eye. The RB refit is unweighted or coarsely weighted and uses one curve.
- Only the records of the method references (C-008 to C-011) were checked, not their text; no verdict rests on them. Ref. [19] was read as its preprint.
- The search for lower gate errors and longer coherence times was not exhaustive.
- Sources were read as arXiv versions, not journal versions.
- The dispersion formula and the parity-detuning estimate are reviewer calculations from recall.
