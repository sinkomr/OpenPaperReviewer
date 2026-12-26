# Review of "Experimental Demonstration of a Balanced Travelling Wave Parametric Amplifier"

| | |
|---|---|
| Paper | arXiv:2610.23810, v1 |
| Notices on the paper | none found (arXiv listing checked 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper puts two kinetic-inductance travelling-wave amplifiers between two 180-degree hybrids and measures gain and port leakage. The core demonstration holds: the signal comes out of one port, with about 19 dB gain over 1.8-3.2 GHz, and the pump (21 dB down) and most of the idler go to the other. Several statements built on this go further than the data. The plotted rejection trace does not match either of the two traces in the broadband figure, the proposed explanation for lower gain ripple is quantitatively weak, "eliminating" filtering is not shown, and no noise measurement supports "low-noise".

**In plain language.** The authors built an amplifier that sends the wanted signal and its unwanted "mirror image" to different outlets, and it does this reasonably well. About a few percent of the mirror image still gets through, sometimes much more. The paper does not measure how much noise the amplifier adds. Some of its explanations need further tests.

## 2. What the paper establishes

- Signal, pump and idler are routed to different ports in a working two-amplifier assembly (A-01), with about 20 dB gain across 0.83 octave (C-01) and pump leakage of about -21 dB at the operating point (C-02).
- The ideal-case theory is correct: phase relations, coherent recombination, leakage from imbalance, and the reflection series (A-03, A-04, A-05, D-01).
- The exception at half the pump frequency is derived and seen (A-06, C-06).
- The two devices have closely similar gain (B-02) and a phase imbalance within the stated bound (B-05). Measured ripple is lower than for the single devices in part of the band (D-03).
- The background attribution of the architecture is correct (F-02), as is the TWPA background statement (F-01).
- Measuring the bare back-to-back hybrids as a reference is a good control, and the DC-offset phase matching (Fig. 6) is a direct way to compare the two lines.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Which quantity the -15 dB image rejection is (C-03)

Digitised from Fig. 4 over 1.8-3.2 GHz, the trace averages -14.4 dB (mean of dB) or -13.2 dB (mean power), with peaks to about -4 dB. Fig. 7, at the same stated pump and current, shows separate "signal leakage" and "idler image rejection" traces. The Fig. 4 trace lies about 0.9 dB above the first and 1.2 dB below the second, peak by peak (about 1.8 dB above 3 GHz), although the gain traces of the two figures coincide. Fig. 4's caption says "signal/idler rejection". If the idler trace is the right one, image rejection is somewhat worse than the headline figure suggests; the size cannot be read reliably because the traces overlap. Releasing the port spectra and stating what was plotted and how it was averaged would settle it.

#### I-2: "Doubles" and "eliminating filtering" go further than the measurement (A-02, E-04)

No bandwidth comparison is measured. Within 1.8-3.2 GHz and a 4.75 GHz pump, a single amplifier can use at most 0.825 GHz without images, so 1.4 GHz is a factor of about 1.7 (2 only for a band centred on 2.375 GHz). And -14 dB leaves 4% of an image in power (-4 dB leaves 40%), while -21 dB leaves 0.8% of the pump. The layout reduces contamination and filtering demands; it does not remove them. A stated rejection threshold and downstream budget would make both claims testable.

#### I-3: The explanation of the lower gain ripple (D-04)

Eq. 33 gives the first reflected term a factor 2cos δ − 1: 0.94 to 0.88 for the imbalance Fig. 3 allows over 2.4-3.0 GHz (about 14° to 20°). Digitised ripple there falls by about a third, from 5.4 dB (mean of the single devices) to 3.6 dB peak-to-peak, and it is also lower at 2.0-2.2 GHz, where the imbalance is smallest. The paper's 35° bound would allow a larger effect (0.64), but its own Fig. 3 does not reach it in band. The two devices' different ripple patterns partly averaging out, and changed cabling, bias and pump, are other explanations. The reduction itself is visible (D-03); its cause is not established. Ripple measured with the arms deliberately matched and mismatched by DC trim would test it.

#### I-4: Readiness and low noise are not measured (E-02, E-03)

There is no noise temperature, saturation power, stability or repeat measurement, and no statement of operating temperature. Low noise measured on single devices [C-005] does not transfer to a new passive network: the first hybrid's loss precedes the gain, and in the ideal model noise entering the pump port at idler frequencies is amplified into the signal output (derived here from Eqs. 8 and 39). Earlier work by an overlapping group proposed this layout and left experiment to later [C-004]; this paper supplies the port-separation part.

## 4. Minor and cosmetic points

- The -15 dB floor is attributed to film mismatch. Fig. 3 supports arm mismatch as the main cause (the TWPAs add leakage that rises with frequency), and Eq. 34 allows the ripple in rejection to follow from it. The hybrids' share and film versus wiring are not separated; trimming one arm's DC, or swapping the devices, would do it (C-05).
- Sec. 3.3 says the rejection corresponds to the bare-hybrid imbalance; the bare trace is -17 to -23 dB, and -15 dB matches the with-TWPA trace, as Sec. 4.1 implies (C-04).
- A 0.9995 inductance ratio gives a 0.025%, not 0.05%, electrical-length difference (B-06).
- I* is not stated; Fig. 6 fixes only (ΔL/L)·I*², and the quoted ratio implies I* ≈ 4.5 mA (B-07).
- The residual pump "well below" HEMT saturation rests on an unexplained 25 dB offset (C-07). The implied device-level pump (about -54 dBm) looks low for a KITWPA; please check the reference planes (speculative).
- "At least 15 dB" holds only for ripple-averaged gain; troughs reach about 12 dB (B-01).
- Bare-hybrid leakage is about -11 dB at the 1.8 GHz band edge (B-03), and the hybrid floor is an estimate, not a bound (B-04).
- The band shrinks from 1.5-3.2 to 1.8-3.2 GHz, so bandwidth is not fully retained (E-01). "Approximately 2:1" is 1.78:1, and pump rejection is one frequency (E-05).
- The ripple trade-off buys little for small imbalance (D-02, D-05).
- Adjacent fabrication is reasonable but "identical" is not shown by the cited film study (F-03) [C-007].
- Pump leakage of -21 dB at 4.75 GHz differs from the roughly -10 dB that Fig. 3 shows there with the TWPAs; state the bias and pump conditions of Fig. 3.
- References [1]-[3], cited for travelling-wave amplifier attributes, are a Josephson detector, an LC photon-pressure experiment and a resonant kinetic-inductance amplifier [C-001, C-002, C-003].
- Reference [20] is about critical slowing down in circuit QED, not idler separation [C-008]; [32] is about pump efficiency, not pump cancellation or filtering [C-011].
- Reference [29] prints an author list that does not match PRX 3, 031001 [C-010].
- Typos: "mixoers"; "still present"; a garbled sentence on cable-loss calibration in Sec. 3.3; "Leackage" on the Fig. 7 axis; "c.c." terms in Eqs. 4-5.

## 6. References

Ref. [16] supports the architecture as cited [C-004]. Ref. [31] supports balanced layouts in part: it uses quadrature hybrids to cancel reflections and needs a more complex circuit for idler separation [C-006]. Refs [4] and [14] support their use [C-005, C-009]. Ref. [34] supports the remedy in part [C-007]. Refs [1], [2], [3], [20] and [32] do not support the sentences they are attached to, as far as their abstracts and a keyword search show [C-001, C-002, C-003, C-008, C-011]. Ref. [29] has a wrong author list [C-010]. Ref. [33] could not be read [C-012].

## 7. Methods

Sound: the bare-hybrid control, the direct two-port pump measurement, the DC-offset phase comparison, the degenerate-point check, and the reflection algebra. Gaps: no definition of the gain reference; no description of how idler power was measured; unstated DC and pump state for Fig. 3; no I*; no ripple comparison at matched conditions; no noise, compression, temperature, repeats, uncertainties or data release.

## 8. What would settle the open questions

No finding is Critical. In order of value:

1. Port spectra at signal and idler frequencies with a stated averaging rule (I-1).
2. Rejection and ripple with per-arm DC trim, and with the two devices swapped (C-05, I-3).
3. Y-factor or shot-noise-thermometer noise and 1 dB compression of the assembly (I-4).
4. A rejection threshold and downstream budget for the bandwidth and filtering claims (I-2).
5. I*, loss corrections, gain budget, temperature, and the data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: separation of signal from pump and idler demonstrated | established |
| A-02: doubles the image-rejected bandwidth | established in part |
| C-01: about 20 dB gain over nearly an octave | established |
| C-02: pump rejection below -20 dB | established |
| C-03: average image rejection about -15 dB | established in part |
| E-02: practical approach to broadband amplification | established in part |
| E-04: no need for complex filtering | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Port separation is demonstrated | 2 | Supported | none | Medium |
| A-02 | Doubling of image-rejected bandwidth | 2 | Partially Supported | Major | Medium |
| A-03 | Ideal phase relations | 1 | Supported | none | High |
| A-04 | Balanced gain equals single-TWPA gain | 1 | Supported | none | High |
| A-05 | Leakage from imbalance | 1 | Supported | none | High |
| A-06 | Degenerate point | 1 | Supported | none | High |
| B-01 | Individual TWPA gain floor | 1 | Partially Supported | Minor | High |
| B-02 | Similarity of the two TWPAs | 1 | Supported | none | High |
| B-03 | Working range | 1 | Partially Supported | Minor | Medium |
| B-04 | Hybrid floor bounds the rejection | 1 | Partially Supported | Minor | Medium |
| B-05 | Phase imbalance bound | 1 | Supported | none | Medium |
| B-06 | Electrical-length difference | 1 | Contradicted | Minor | High |
| B-07 | Sheet-resistance variation | 2 | Partially Supported | Minor | Medium |
| C-01 | Balanced gain | 2 | Supported | none | Medium |
| C-02 | Pump rejection | 2 | Supported | none | Medium |
| C-03 | Average image rejection | 2 | Partially Supported | Major | Medium |
| C-04 | Rejection matches the bare hybrids | 1 | Contradicted | Minor | High |
| C-05 | What limits the rejection | 2 | Partially Supported | Minor | Medium |
| C-06 | Degenerate-frequency exception | 1 | Supported | none | High |
| C-07 | Residual pump and the HEMT | 1 | Unsupported | Minor | Medium |
| D-01 | Reflection series in the balanced amplifier | 1 | Supported | none | High |
| D-02 | Small imbalance suppresses ripple | 2 | Partially Supported | Minor | High |
| D-03 | Observed ripple reduction | 1 | Supported | none | Medium |
| D-04 | Ripple reduction explained by imbalance | 2 | Unsupported | Major | Medium |
| D-05 | Imbalance trade-off | 2 | Partially Supported | Minor | Medium |
| E-01 | No loss of gain-bandwidth | 2 | Partially Supported | Minor | High |
| E-02 | Practical approach | 2 | Partially Supported | Major | Medium |
| E-03 | Low-noise amplification | 2 | Unsupported | Major | Medium |
| E-04 | No complex filtering needed | 2 | Partially Supported | Major | Medium |
| E-05 | Rejection over a 2:1 band | 1 | Partially Supported | Minor | High |
| F-01 | TWPA attributes | 1 | Supported | none | High |
| F-02 | Proposal of the balanced layout | 1 | Supported | none | High |
| F-03 | Adjacent fabrication | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Petrovnin K, doi:10.1103/prxquantum.5.020342 | abstract | confirmed |
| C-002 | Rodrigues I C, doi:10.1103/physrevlett.132.203603 | abstract | confirmed |
| C-003 | Frasca S, doi:10.1103/physrevapplied.21.024011 | abstract | confirmed |
| C-004 | Longden J C, doi:10.1088/1402-4896/ad492a | full_text | confirmed |
| C-005 | Eom B H, doi:10.1038/nphys2356 | full_text | confirmed |
| C-006 | Renberg Nilsson H, doi:10.1103/physrevapplied.21.064062 | full_text | confirmed |
| C-007 | Mantegazzini F et al., doi:10.1088/1402-4896/ad070d | full_text | confirmed |
| C-008 | Brookes P et al., doi:10.1126/sciadv.abe9492 | abstract | confirmed |
| C-009 | Tan B K, doi:10.1088/1361-6668/ad20fd | full_text | confirmed |
| C-010 | Abdo B, doi:10.1103/PhysRevX.3.031001 | abstract | confirmed |
| C-011 | Hougland N M et al., doi:10.1103/physreva.111.022611 | abstract | confirmed |
| C-012 | Klimovich N, doi:10.1063/5.0192030 | metadata | unverified |

## Appendix C: Limits of this review

- Values from figures were digitised from the embedded images or read by eye, with about 0.5-1 dB uncertainty; no raw data are available.
- Ref. [33] could not be opened; [1], [2], [3], [20], [29] and [32] were read at abstract level with a keyword search, from preprints.
- Corrections noted on the records of refs [3] and [11] were not opened.
- Cited record identifiers were found by bibliographic search, since the paper prints no DOIs.
- The search for earlier experimental balanced TWPAs was brief and found none; novelty was not otherwise assessed.
