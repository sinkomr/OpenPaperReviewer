# Review of "Sub-MHz SWAP spectroscopy of two-level systems in superconducting qubits"

| | |
|---|---|
| Paper | arXiv:2610.11125, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper describes a fast-flux-assisted SWAP sequence and reports 118 qubit–TLS chevrons, mostly with sub-MHz coupling, with a median TLS T1 of about 10 µs. The sequence, the example fits, the sample bookkeeping and the median hold up. Three things are stated more strongly than shown. Sub-MHz coherent swaps had been reported before, by a reference the paper itself cites, so "an order of magnitude lower than previously reported" does not hold. The dressed-state description of all 118 rests on a lenient acceptance rule and two detuning studies that miss the predicted dispersion at several points. The comparison with the qubit T2*, which carries the protection conclusion, uses a predicted T2* anchored to Ramsey data the paper does not show.

**In plain language.** Tiny defects in superconducting chips can trade energy with a qubit, and this work watches that trade even when it is very slow. The method and the typical defect lifetime look reasonable. The work is less of a first than stated, and the evidence that the trade is shielded from noise relies on a noise figure that is not presented.

## 2. What the paper establishes

- A sequence that keeps the fast flux off during the delay and yields chevrons in 0.1 MHz steps out to 1 ms (A-03).
- Chevrons at swap rates down to 0.15 MHz shown in raw data, and fitted points down to about 0.11 MHz (B-01).
- A clear two-timescale decay at resonance with a well-fitting example: 0.32 ± 0.01 MHz, Tosc = 9 ± 3 µs, Trelax = 30 ± 3 µs (B-04, B-07).
- The resonance relation used to get T1TLS is correct (C-01), and the median of the accepted fits is about 10 µs (digitised: 9.5 µs) at couplings mostly reported before as incoherent (C-04). T1TLS and 2g each span two decades (C-03); 118 chevrons on 16 qubits and 5 chips (C-07).
- Coherent exchange here is far slower and longer lived than in the strongly coupled junction TLSs it is compared with (C-06).
- The residual quadratic-coupling formula is right (D-06), the implied flux noise if it explained everything is high (D-07), and Γv lies below the predicted linear rate for most chevrons (D-04).
- Selection of long-lived defects by the detection condition is stated in the paper (B-08), and the symmetry-point explanation is fairly reported (D-09).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Earlier sub-MHz coherent swaps are not accounted for (A-01, A-02, B-02)

The abstract says chevrons "have been observed only for the most strongly coupled defects", the introduction puts the earlier limit above several MHz and below 1 µs, and the conclusion claims a tenfold gain. The paper's ref. [12] reports, for surface TLSs, "coherent swap oscillations with frequencies g/2π = 150 - 520 kHz" with coherence of a few µs, in about 3% of more than 100 T1 minima [C-001; read as arXiv:1909.09749v2, published version not opened]. Its Fig. 4(c) plots one such oscillation, with a period of about 4.5 µs, or 0.22 MHz (fitted here to the digitised curve). The lowest earlier swap rate is therefore about 1.5–2 times the present 0.1 MHz (3 times on the most literal reading of "g/2π"), not ten. [12] shows time traces, not a chevron map, so the maps themselves may be new; the statements about coherent detection and swap rates are not limited to maps. The comparison does exceed ten against the junction-TLS studies [14], [18] and against [39] [C-002, C-003, C-004]. What stands: coherent detection is extended modestly in rate and greatly in number of defects. Resolve by stating the [12] result and rewording.

![A qubit decay trace with slow damped oscillations next to a purely exponential one](figures/lisenfeld2019_fig4c.png)

*Blue curve: oscillation with a period of about 4.5 µs. From Fig. 4(c) of Lisenfeld et al., arXiv:1909.09749v2; cropped.*

#### I-2: The population-level dressed-state description is not yet shown (B-03, B-05)

A fit is accepted when each standard error is below its value (about 1σ). No non-oscillatory alternative is tested for any chevron, and candidate selection is not described. From digitised figures, about one in five of the matched chevrons with a resolved Γv (14 of 69; 13–18 depending on the matching) completes less than one oscillation in Tosc; the paper notes this for one example (Fig. S2a) without saying how many there are. The detuning dependence is shown for two chevrons, and several points miss eq. S2: in panel (a), 0.32 against 0.38 MHz at −0.2 MHz (at least 4 error bars) and 0.38 against 0.44 MHz at +0.3 MHz (about 3); at +0.4 MHz in panel (b), 0.18 against 0.43 MHz (about 7).

![Oscillation frequency against detuning for two chevrons, with points off the dispersion curve](figures/figS1_dispersion.png)

*Look at the outer points and the flat stretch from −0.2 to +0.2 MHz on the left. From Fig. S1 of Minguzzi et al., arXiv:2610.11125; cropped to the frequency row and resized.*

What stands: many TLSs show oscillation plus slow tail near resonance, well fitted by eq. S1 in the examples. Resolve with ΔBIC against a non-oscillatory model for all 118, a false-positive rate from off-resonant windows, and a global dispersion fit.

#### I-3: The T2* comparison rests on an unshown calibration (D-01, D-02, D-03)

T2* is not measured at the chevrons. It is predicted from 1/f noise anchored to "T2* ≈ 1 µs" from Ramsey experiments for which no data, qubit or spread are given. The figure compares Γv, the excess over Γrelax, whereas the abstract speaks of swap coherence times. Digitised data suggest Tosc is still longer than the predicted T2* for most chevrons, with about 10–16 of 69 exceptions (about 26 at the 2 µs anchor, so still a majority across the anchors S3 tries). The margin scales with the anchor: from the paper's own medians (1.75, 3.5, 7.0 for 2, 1, 0.5 µs), a true T2* near 3.5 µs would put the median of (1/T2*)/Γv at 1, and one near 2.4 µs (digitised) would make the median Tosc equal to T2*. The vanishing of linear coupling at an avoided crossing is established [C-008, C-009]; its measured size here is not. Resolve with Ramsey T2* on the same qubits and biases.

## 4. Minor and cosmetic points

- A-04: residual noise on the fast-flux line during the delay is not measured.
- A-05: the gain attributed to the sequence is not isolated from dense time sampling and low qubit loss.
- A-06: ref. [22] (preprint) reports calibration to tens of µs at about 0.5 MHz, more than the paper credits.
- B-06: in Fig. S1(a), Γosc is lower at −0.1 and −0.2 MHz than on the selected resonance, contrary to the caption.
- C-01 (note, verdict Supported): a half-step error in picking the resonance can raise T1TLS by up to about 1.5 at the smallest couplings.
- C-02: the quoted inputs give T1TLS = 15.6 ± 1.6 µs, not ± 3; the Fig. 4 caption and S1 differ on what is propagated.
- C-05: about one defect in ten lies within the junction-TLS coupling ranges.
- D-05: "about half" holds only for an estimate S3 calls an upper bound, at twice the nominal noise amplitude.
- D-08: the off-resonance rise of Γosc is shown for two chevrons with large errors; Γϕ is not measured.
- Long-delay residuals in Fig. 3(a) are nearly identical, less scatter than the error bars imply.

## 6. References

All 38 references with identifiers match their records; ref. [26] carries a published correction that affects no claim here. Ten were read in full text, as arXiv versions, including ref. [25] on periodogram false-alarm probabilities. [19], [20], [17], [39] support their use. [14], [18], [22], [36] support a narrower statement. [12] supports the two uses made of it but also reports the sub-MHz swaps that the priority statements pass over.

## 7. Methods

The sequence design, weighted two-component fitting, residual plot, BIC check on the single-time refit, three-anchor comparison and explicit upper-bound label are sound. Gaps: acceptance and selection rules (Topic 2), global detuning fit (Topic 3), measured T2* (Topic 4), error model and scatter (Topic 5), no data or code statement (Topic 6).

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Ramsey T2* per qubit at the chevron frequencies, plotted against Tosc.
2. ΔBIC against a non-oscillatory model for all 118, and the false-positive rate on off-resonant windows.
3. Global fit of ωosc and rates against detuning, with repeated sweeps to bound TLS drift.
4. A statement of the [12] result and a corrected comparison.
5. A per-chevron data table, shot number and error formula.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: chevrons seen only for the strongest defects | established in part |
| A-03: FFA sequence gives finer, longer spectroscopy | established |
| B-01: chevrons down to 0.1 MHz | established |
| B-02: an order of magnitude below earlier reports | established in part |
| B-03: 118 coherent TLSs described by the dressed-state picture | established in part |
| C-01: TLS T1 from the swap fit | established |
| C-04: median TLS T1 of 10 µs at weak coupling | established |
| D-01: swap coherence exceeds flux-limited T2* | established in part |
| D-02: dressed gap protects from 1/f noise | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Coherent exchange previously seen only for the strongest defects | 2 | Partially Supported | Major | Medium |
| A-02 | Prior limits on interaction time and swap rate | 2 | Contradicted | Major | High |
| A-03 | FFA sequence and what it buys | 2 | Supported | none | Medium |
| A-04 | No long-pulse calibration; DC-limited noise | 1 | Partially Supported | Minor | Medium |
| A-05 | Attribution of sensitivity to FFA | 2 | Partially Supported | Minor | Medium |
| A-06 | State of flux-line calibration | 1 | Partially Supported | Minor | Medium |
| B-01 | Chevrons down to 0.1 MHz | 2 | Supported | none | Medium |
| B-02 | An order of magnitude below earlier reports | 2 | Partially Supported | Major | High |
| B-03 | 118 coherent TLSs described by the dressed-state picture | 2 | Partially Supported | Major | Medium |
| B-04 | Fit to the example chevron | 1 | Supported | none | High |
| B-05 | Oscillation frequency follows the dispersion relation | 2 | Contradicted | Major | High |
| B-06 | Decay rates at resonance | 1 | Partially Supported | Minor | High |
| B-07 | Non-exponential decay at resonance only | 1 | Supported | none | High |
| B-08 | Oscillation needs coupling above TLS loss | 1 | Supported | none | Medium |
| C-01 | TLS T1 from the swap fit | 2 | Supported | none | Medium |
| C-02 | Example T1TLS and its error | 1 | Partially Supported | Minor | High |
| C-03 | Range of 2g and T1TLS | 1 | Supported | none | High |
| C-04 | Median TLS T1 of 10 µs at weak coupling | 2 | Supported | none | Medium |
| C-05 | Couplings ten times weaker than junction TLSs | 1 | Partially Supported | Minor | High |
| C-06 | Slower and longer-lived than earlier swaps | 2 | Supported | none | Medium |
| C-07 | Sample: 16 qubits, 5 chips, 118 chevrons | 1 | Supported | none | High |
| D-01 | Swap coherence exceeds flux-limited T2* | 2 | Partially Supported | Major | Medium |
| D-02 | Dressed gap protects against 1/f noise | 2 | Partially Supported | Major | Medium |
| D-03 | Anchor from independent Ramsey measurements | 2 | Cannot Evaluate | Major | High |
| D-04 | 77 of 88 below the linear-coupling rate | 1 | Supported | none | High |
| D-05 | Quadratic coupling accounts for half | 2 | Partially Supported | Minor | High |
| D-06 | Residual dephasing scales as 1/2g | 1 | Supported | none | High |
| D-07 | Implied flux noise is high | 1 | Supported | none | Medium |
| D-08 | Off-resonance rise toward pure dephasing | 2 | Partially Supported | Minor | Medium |
| D-09 | Alternative to symmetry-point explanation | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. Lisenfeld et al., Electric field spectroscopy of material defects in transmon qubits, npj Quantum Information 5 (2019) | full_text | confirmed |
| C-002 | Y. Gao et al., Non-Local and Non-Markovian Effects of a Microscopic Two-Level Defect in Superconducting Quantum Circuits (2026) | full_text | confirmed |
| C-003 | Y. Shalibo et al., Lifetime and coherence of two-level defects in a Josephson junction, Phys. Rev. Lett. 105, 177001 (2010) | full_text | confirmed |
| C-004 | M. Chen et al., Phonon engineering of atomic-scale defects in superconducting quantum circuits, Science Advances 10 (2024) | full_text | confirmed |
| C-005 | R. Barends et al., Coherent Josephson qubit suitable for scalable quantum integrated circuits, Phys. Rev. Lett. 111, 080502 (2013) | full_text | confirmed |
| C-006 | C. Hellings et al., Calibrating magnetic flux control in superconducting circuits by compensating distortions on time scales from nanoseconds up to tens of microseconds, Phys. Rev. Research 7, 043142 (2025) | full_text | confirmed |
| C-007 | J. Lisenfeld et al., Decoherence spectroscopy with individual two-level tunneling defects, Scientific Reports 6, 23786 (2016) | full_text | confirmed |
| C-008 | C. Müller, A. Shnirman, Y. Makhlin, Relaxation of Josephson qubits due to strong coupling to two-level systems, Phys. Rev. B 80, 134517 (2009) | full_text | confirmed |
| C-009 | Y. Makhlin, A. Shnirman, Dephasing of solid-state qubits at optimal points, Phys. Rev. Lett. 92, 178301 (2004) | full_text | confirmed |
| C-010 | J. T. VanderPlas, Understanding the Lomb-Scargle periodogram, Astrophys. J. Suppl. Ser. 236, 16 (2018) | full_text | confirmed |

## Appendix C: Limits of this review

- Outside sources were read as arXiv versions; no published version was opened. The I-1 finding rests on arXiv:1909.09749v2.
- Numbers marked as digitised come from the embedded raster figures. Overlapping markers hide some points (107 of 118 in Fig. 4(a), 69 of 88 matched in Fig. S3), and matching between figures is by coupling strength; treat the counts as approximate.
- No data or code are available. The Ramsey data behind the T2* anchor could not be examined.
- No exhaustive search for prior sub-MHz reports was made beyond the paper's references and a few web searches.
