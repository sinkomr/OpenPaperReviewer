# Review of "Manhattan-Style Josephson Junction Arrays for Compact Low-Loss Quantum Circuits"

| | |
|---|---|
| Paper | arXiv:2612.30957v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-25 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper builds 50-junction Manhattan-style arrays into lumped-element resonators and reports low loss, both on a transmission line and as bosonic modes read by transmons. The central result holds up best in the time domain: three devices average effective quality factors of 3.9 to 4.5 × 10^6 in a compact array. Narrower than written are the transmission-line Qi above 10^6 (strongly over-coupled fits with no bound on their systematic error, and not every resonator reaches it), the coherence time of about 100 µs (only one of three devices), and the robustness of the process (no yield data). The preference for quasiparticles over two-level systems, and the environmental explanation for the gap between the two configurations, are not shown.

**In plain language.** The authors made a small electrical "coil" out of a chain of tiny junctions and showed it stores microwave energy for a relatively long time. That main result looks sound for the devices measured in time. Some summary numbers are taken from the better devices, and the explanations for where the remaining energy goes are not yet established.

## 2. What the paper establishes

- The array is compact: about 15 nH in roughly 70 µm (A-01, A-02), made without suspended bridges (A-04).
- Three bosonic devices average Q above 3.5 × 10^6, with Q defined as ωJ × T1/e; the numbers recompute and are followed over 16 h for one device (C-02).
- Number-resolved readout and displacement calibration work as described (C-01, C-09).
- Energy relaxation is clearly non-exponential (C-03).
- The line-coupled resonance shifts linearly with photon number (B-03), the single-photon power recomputes (B-07), and Kerr broadening plausibly explains the fall of fitted Qi with power (B-06).
- The loss-tangent bound follows from the stated assumptions (C-11), and the arrays are fairly described as promising (D-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Transmission-line Qi rests on over-coupled fits with an unbounded systematic (B-01)

Qi/Qc is about 19. The quoted (1.65 ± 0.32) × 10^6 carries only the fit error. Background (Fano) interference makes over-coupled Qi values uncertain by an amount that grows with the coupling, even when line shapes look symmetric [C-001]; by my order-of-magnitude estimate a 5% leakage would be comparable to the whole internal loss. In Fig. 6 the 4.08 GHz resonator never reaches 10^6, and values near 10^6 occur only at <n> far below 1. The coplanar reference resonator is less over-coupled (Qc about 3 × 10^5) and does not calibrate the background at these resonators. A calibrated background or near-critical coupling would settle it.

#### I-2: Coherence time of about 100 µs holds for one device of three (C-07)

Table I gives 103 ± 19, 78 ± 9 and 64 ± 5 µs. The introduction and conclusion should quote 64-103 µs.

#### I-3: Robust fabrication is asserted, not measured (A-03)

No yield, resistance spread or count of arrays is given. What is shown is that a bridge-free process produced working arrays.

## 4. Minor and cosmetic points

- C-05: the data do not choose quasiparticles over two-level systems. Similar parameters across devices do not discriminate, no cooldown data appear, long-lived two-level systems also give non-exponential decay [C-005], and in my refit of points digitized from Fig. 3c two exponentials fit as well as Eq. (5). Secs. I and IV use hedged wording, which stands.
- D-01: the comparison of the two configurations changes devices, frequencies, analysis method and input attenuation at once (line-coupled devices had 20 dB more), so the suggested environmental cause is not shown. The fit systematic of I-1 may account for part of the gap.
- C-04: the solid curve and data in Fig. 3b level off near 0.91, but Eqs. (3)-(4) tend to 1; state the amplitude used, and apply it to the single-rate curve too.
- B-02: the match to the coplanar resonator holds only for the best low-power points.
- B-04: K_J rests on an uncalibrated photon number and one resonator.
- B-05: the stray capacitances named look far too small to turn -90 kHz into -18 kHz.
- B-08: the unshielded-setup data are not shown.
- A-05: earlier bridge-free junction-array superinductors, in the paper's own ref. [15], are not mentioned as such.
- A-06: the 4 junctions per 4 µm density is not demonstrated.
- C-08: relaxation explains less than half of the residual vacuum population.
- C-10: the stated inputs give C_J = 7.7 fF, not 8.8 fF; the loss-tangent bound already matches 7.7 fF.
- Ref. [44] concerns T1 fluctuations rather than non-exponential decay (C-06 still holds). Ref. [45] carries a publisher correction (a volume-wide notice by its title), not opened.
- Appendix figure references "E 1" and "E 4" point to Figs. 6 and 9; the text gives TR = 538 ± 30 µs, the figure ± 31. No data or code statement.

## 6. References

[37] supports the caveat it is cited for, more strongly than the paper conveys. [43] gives the fitted expression; [46] shows the two-level-system alternative is live. [38] and [44] support narrower statements than their use; [45] reports non-exponential decay profiles attributed to two-level systems. [10] and [12] were read as preprints and do not by themselves confirm that the 4 × 10^6 device is the 8 nH, 200 µm one. [40] was not opened.

## 7. Methods

Sound: two measurement configurations, a reference resonator on the same chip, two kinds of initial state, repeated runs, a described recipe. Gaps: no systematic on circle fits, no calibration uncertainty on photon number, an unstated fit amplitude, no model comparison, no fabrication statistics, no data availability.

## 8. What would settle the open questions

1. Line-coupled resonators re-measured near critical coupling or with a calibrated background (smallest set for I-1; there are no Critical findings).
2. Decay shape against temperature, quasiparticle pumping or preparation history.
3. Identical devices with varied isolation, analysed one way.
4. Yield and resistance statistics.
5. The full fit function for Fig. 3b, a calibrated K_J, and the raw data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: compact dimensions | established |
| A-03: robust fabrication | established in part |
| B-01: Qi above 1e6 at single-photon level | established in part |
| C-02: Q above 3.5e6 as bosonic qubits | established |
| C-07: T2 about 100 µs | established in part |
| D-02: promising compact low-loss elements | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 50 junctions, 15 nH | 1 | Supported |  | Medium |
| A-02 | compact | 1 | Supported |  | High |
| A-03 | robust process | 2 | Partially Supported | Major | High |
| A-04 | no suspended bridges | 1 | Supported |  | High |
| A-05 | usual JJA fabrication | 1 | Partially Supported | Minor | High |
| A-06 | junction density | 1 | Unsupported | Minor | High |
| B-01 | Qi > 1e6 | 2 | Partially Supported | Major | Medium |
| B-02 | matches CPW | 2 | Partially Supported | Minor | High |
| B-03 | linear shift | 1 | Supported |  | High |
| B-04 | K_J tens of kHz | 2 | Partially Supported | Minor | Medium |
| B-05 | K_J explanation | 2 | Unsupported | Minor | Medium |
| B-06 | Kerr broadening | 1 | Supported |  | Medium |
| B-07 | -153 dBm | 1 | Supported |  | High |
| B-08 | shielding | 2 | Unsupported | Minor | High |
| C-01 | number-resolved readout | 1 | Supported |  | High |
| C-02 | Q > 3.5e6 | 2 | Supported |  | High |
| C-03 | non-exponential | 2 | Supported |  | High |
| C-04 | QP model fits | 2 | Partially Supported | Minor | High |
| C-05 | QP over TLS | 2 | Unsupported | Minor | High |
| C-06 | prior attributions | 1 | Supported |  | Medium |
| C-07 | T2 ~100 µs | 2 | Partially Supported | Major | High |
| C-08 | residual vacuum | 1 | Partially Supported | Minor | Medium |
| C-09 | coherent states | 1 | Supported |  | High |
| C-10 | C_J = 8.8 fF | 1 | Contradicted | Minor | High |
| C-11 | tan δ bound | 1 | Supported |  | Medium |
| D-01 | environment explanation | 2 | Unsupported | Minor | High |
| D-02 | promising inductors | 2 | Supported |  | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Rieger et al. 2023, Fano interference | full_text | confirmed |
| C-002 | Probst et al. 2015, circle fit | abstract | confirmed |
| C-003 | Masluk et al. 2012, superinductances | full_text | confirmed |
| C-004 | Gustavsson et al. 2016, quasiparticle pumping | full_text | confirmed |
| C-005 | Spiecker et al. 2024, qubit-TLS relaxation | full_text | confirmed |
| C-006 | Weißl et al. 2015, Kerr coefficients | full_text | confirmed |
| C-007 | Klimov et al. 2018, T1 fluctuations | full_text | corrected |
| C-008 | Burnett et al. 2019, benchmarking | full_text | corrected |
| C-009 | Gupta et al., grAl inductors (arXiv v1) | full_text | confirmed |
| C-010 | Winkel et al. 2026, grAl (arXiv) | full_text | confirmed |
| C-011 | Pop et al. 2014, quasiparticle dissipation | metadata | unverified |
| C-012 | Publisher correction on the record of Burnett et al. | metadata | unverified |
| C-013 | Erratum to Peruzzo et al. (paper ref. [2]) | metadata | unverified |

Status as set in Phase 7. "full_text" here means the arXiv version was opened and the relevant sections read, not every page.

## Appendix C: Limits of this review

- No supplementary material is referred to. No raw data were available.
- Points refitted by the reviewer were digitized from the rendered Fig. 3b,c; the refits are indicative only and unweighted or log-weighted.
- Sources were read as arXiv versions, mostly in the relevant sections. [40] and the thesis [39] were not opened; most background references were checked only as records.
- The Fano and stray-capacitance estimates are order-of-magnitude reasoning, not circuit or scattering simulations.
