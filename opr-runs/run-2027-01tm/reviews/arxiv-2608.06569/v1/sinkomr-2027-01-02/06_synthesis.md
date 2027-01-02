# Review of "Observation of metastable chiral domain walls in a topological magnet"

| | |
|---|---|
| Paper | arXiv:2608.06569, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports pump-probe measurements on twisted MoTe2 at one hole per moiré cell and finds a magnetic signal that outlives the 10 µs delay window in a limited range of displacement field, temperature, filling and fluence, and persists in 200 mT. That observation is well supported. The identification as chiral domain walls stabilized by quantum geometry is not: no measurement is sensitive to winding, chirality or size, the derivation is in Supplementary Information that is not posted, and pinned or accumulating ordinary domains are not excluded. The signal before each pump pulse equals the late-time plateau, so the experiment runs in an accumulated steady state, contrary to a Methods statement that the field resets the system after each pulse.

**In plain language.** The authors flip some of the magnet's spins with laser pulses and see that part of the disturbance lasts a long time. That is a solid and interesting result. What the long-lasting object actually is has not been shown. The proposed answer, a special ring-shaped wall, is a hypothesis.

## 2. What the paper establishes

- A spin-valley (magnetic) signal with a lifetime far beyond 10 µs, and below roughly 0.3 ms (B-01, B-03). The polarizer-angle reversal and the parallel-polarizer charge channel separate it cleanly from charge dynamics (A-02, A-03).
- It exists for about -60 to 40 mV/nm, near ν = -1, below about 3.5 to 4 K, and survives 200 mT, with reduced amplitude (B-04, B-05, C-04, C-07, C-08). The onset-temperature slope is about 4.6 ± 0.5 K/T (D-04).
- Outside that window the decay rises with fluence from about 0.2 to 1.6 µs, as coarsening domains would (C-01).
- The main sweeps are thorough and raw data are shown; the chopper-frequency test of the upper lifetime bound is a good idea. The hysteresis range is mapped (A-01).
- The basic effect recurs in two further devices, more weakly in one (C-05).

## 3. Main problems

### 3.1 Critical

#### I-1: The long-lived state is not shown to be a chiral domain wall (D-01, C-09, C-10, E-01)

All data are spatially averaged out-of-plane magnetization. Nothing measures in-plane winding, chirality, wall radius or the proposed charge dipole; Fig. 4a,b are illustrations. The argument is elimination: magnons are plausibly excluded, but ordinary domains are not, since the paper's own Methods say pinning can give domains a double-well (metastable) landscape. "Unique to topological magnets" has no non-topological control, and Extended Data Fig. 8b shows what the paper calls ordinary domains living about 30 µs at ν = -2/3. Verdict for the title claim: Unsupported. What would resolve it: imaging of the long-lived state, or a signal that depends on winding number; local pinning measurements across the D and T window.

### 3.2 Major

#### I-2: The measurement is an accumulated steady state (A-04, A-05, A-06)

![Extended Data Fig. 9a](figures/ed9a_prepulse.png)

*What to look at: the level just before the pulse (about 0.165) is as high as the plateau at 2 to 9 µs. From Extended Data Fig. 9a of Xiong et al., arXiv:2608.06569, CC BY 4.0; cropped and resized.*

With τ ≥ 50 µs and a 10 µs period, each pulse meets a large population of walls, or whatever they are, left by earlier ones (steady-state factor 1/(1 − exp(−T/τ)) of 5.5 at 50 µs, 30 at 300 µs, if contributions add). So the field does not "reset the system", and the quoted 10% and 50% flipped fractions are per-pulse values. The regime is closer to single-pulse than the 78 MHz work it is compared with, but for the long-lived signal it is not in it. The Methods do note that amplitude accumulates over pulses; the spin-flip estimate and the switching argument do not use this. The fluence threshold (C-02) and the inference that each texture needs many flips should be re-examined in this light. What would resolve it: repetition-rate dependence down to well below 1/τ.

#### I-3: The quantum-geometry theory cannot be checked (D-02, D-03, D-05)

The Supplementary Information is only a title in the posted paper and ref. 58 is "To appear". As stated, p ∝ cG gives a local energy proportional to R, not Nw²cG²/R; a factor Nw/R in p is needed or missing from the text. The agreement with experiment is in a slope only, with the band's offset set by the data. Any magnetic texture whose barrier couples to a moment of about 80 to 135 µB would give 5 K/T (Arrhenius assumption, ln(τ/τ0) = 11 to 18). What would resolve it: the derivation, cG, parameters, and a prediction of T* itself.

#### I-4: The topological contrast between low and high D is assumed (D-07, D-08, D-09)

The D = 60 mV/nm state is treated as trivial, on theory. No Chern number is measured there. Transport on other 3.7° to 3.9° devices finds the quantized state up to about 120 to 150 mV/nm, with a continuous transition [C-002, C-003, C-004], so the window -60 to 40 mV/nm does not "match" the quantized-transport region. D calibrations and devices differ, and an optical switching study on the same device D1 sees switching only for -90 to 40 mV/nm [C-005], which favours the authors' upper edge; hence Medium confidence. What would resolve it: a Streda or transport measurement on D1 at 60 mV/nm.

#### I-5: The switching-efficiency explanation is not tested (E-02)

No switching threshold is compared with lifetime. The cited study reports D-limited switching and attributes it to the Chern gap and trion lifetime [C-005], and Extended Data Fig. 7g switches at every measured D. What would resolve it: threshold power and slow lifetime against D under one pulse train.

## 4. Minor and cosmetic points

- B-02: my fit to the plotted points gives τ ≈ 80 µs, about 40 µs to unbounded at two standard errors; "at least 50 µs" depends on the normalization.
- C-02: the onset lies between 0.7 and 1.4 µJ/cm², not above 1.4.
- C-03: "at least two orders of magnitude" is about 13 to 30 at high fluence with the shown bounds.
- C-05: D3 lacks a fluence test; D2 and D3 lack field and filling data.
- E-03: the FQAH switching text says switching fails at 1.8 to 2.2 K "but is reliable both below and above". Recovery is shown only at about 2.1 to 2.3 K; above that there is no switching, which the Extended Data Fig. 7 caption attributes to heating.

![Extended Data Fig. 7f](figures/ed7f_fqah.png)

*What to look at: with a σ+ pump, blue means switched; above about 2.3 K the signal is red. From Extended Data Fig. 7f of Xiong et al., arXiv:2608.06569, CC BY 4.0; cropped.*

- E-07: the suggestion that walls in the FQAH state become unstable near 2 K is hedged and rests on that pattern alone.
- A-05: 100 kHz is closer to single-pulse than 78 MHz, but the long-lived signal accumulates.
- A-06: the ~10% "perturbation" figure is per pulse, without carry-over.
- C-06: 3.5 K in the text, about 3.9 K at 100 mT in Fig. 4d; Fig. 3a states no field; no T* criterion.
- D-06: the doping-dependence explanation is qualitative.
- E-04: "only ... high disorder" conflicts with one cited device, which its authors report as markedly cleaner [C-004].
- E-05: the cited figure is a static dichroism map, not a record of time-dependent fluctuation.
- E-06: hedged speculation on quantization temperatures.
- Extended Data Fig. 7g labels D in volts.

## 6. References

Refs. 7, 16, 47 and 17 support their use. Refs. 4, 5, 6, 26, 42, 50 and 57 support it in part. Ref. 56 does not establish the "only" in the disorder sentence. All were read as arXiv versions. Refs. 43 to 45, the basis of the dipole theory, were not opened; no negative verdict rests on them. Ref. 58 is unpublished.

## 7. Methods

Polarization-selective detection and the broad control sweeps are sound. The gaps are: accumulation at 100 kHz, an unconstrained slow lifetime in a 9 µs window, unbounded laser heating, no spatial or texture-sensitive probe, no measured topology away from D = 0, and unposted theory. Data and code are on request only.

## 8. What would settle the open questions

1. (Critical) Imaging or another texture-sensitive probe of the long-lived state.
2. (Critical) Pinning and domain behaviour across the D and T window, to test ordinary domains.
3. Repetition-rate and fluence series.
4. Chern number at D = 60 mV/nm on D1.
5. Posted derivation with parameters and a predicted T*(Bz).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: long-lived spin-valley excitations, at least tens of µs | established |
| B-04: confined to a D window narrower than the SVP range | established |
| B-05: metastable below about 3.7 K, survives reverse field | established |
| C-09: new type of texture unique to topological magnets | established in part |
| D-01: metastable chiral domain walls observed | not established |
| D-02: metastability from quantum geometry | not established (cannot be evaluated) |
| E-01: walls govern dynamics and may govern stability | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | SVP range and saturation field | 1 | Supported | none | High |
| A-02 | Charge dynamics are short | 1 | Supported | none | High |
| A-03 | Late signal is magnetic | 1 | Supported | none | Medium |
| A-04 | Field reset between pulses | 1 | Contradicted | Major | High |
| A-05 | Single-pulse regime | 1 | Partially Supported | Minor | High |
| A-06 | Both perturbative and switching regimes | 2 | Partially Supported | Minor | High |
| B-01 | Long-lived excitation exists | 2 | Supported | none | High |
| B-02 | Lower bound 50 µs | 2 | Partially Supported | Minor | Medium |
| B-03 | Upper bound | 2 | Supported | none | Medium |
| B-04 | D window of the long-lived state | 2 | Supported | none | High |
| B-05 | Metastable below 3.7 K, survives reverse field | 2 | Supported | none | High |
| C-01 | Domain dynamics at D = 60 | 1 | Supported | none | Medium |
| C-02 | Threshold fluence | 2 | Partially Supported | Minor | Medium |
| C-03 | Two orders of magnitude slower | 2 | Partially Supported | Minor | High |
| C-04 | Vanishes at 4.5 K | 1 | Supported | none | High |
| C-05 | Reproduced in D2 and D3 | 2 | Partially Supported | Minor | Medium |
| C-06 | Cut-off temperature near 3.5 K | 2 | Partially Supported | Minor | Medium |
| C-07 | Survives 200 mT | 2 | Supported | none | High |
| C-08 | Narrow filling range | 2 | Supported | none | High |
| C-09 | A new type of texture unique to topological magnets | 3 | Partially Supported | Major | Medium |
| C-10 | Ordinary domains excluded | 3 | Unsupported | Major | Medium |
| D-01 | Identification as chiral domain walls | 3 | Unsupported | Critical | High |
| D-02 | Quantum-geometric origin of metastability | 3 | Cannot Evaluate | Major | Medium |
| D-03 | Dipole energy scaling | 3 | Cannot Evaluate | Major | Medium |
| D-04 | Measured T* slope | 2 | Supported | none | Medium |
| D-05 | Agreement with theory slope | 3 | Cannot Evaluate | Major | Medium |
| D-06 | Doping sensitivity explained | 2 | Unsupported | Minor | Medium |
| D-07 | Low and high D differ in topology | 2 | Unsupported | Major | Medium |
| D-08 | Window matches quantized transport | 2 | Contradicted | Major | Medium |
| D-09 | Match to first-order transition | 2 | Cannot Evaluate | Major | Medium |
| E-01 | Walls govern dynamics and may govern stability | 2 | Partially Supported | Major | Medium |
| E-02 | Explains switching efficiency | 2 | Unsupported | Major | Medium |
| E-03 | FQAH switching temperature window | 2 | Partially Supported | Minor | High |
| E-04 | Fluctuations only in disordered devices | 1 | Contradicted | Minor | Medium |
| E-05 | Reported fluctuation at 3 to 4 K | 1 | Partially Supported | Minor | High |
| E-06 | Explains low quantization temperatures | 2 | Unsupported | Minor | Medium |
| E-07 | FQAH walls unstable near 2 K | 3 | Unsupported | Minor | High |
| E-08 | Excitations were largely unexplored | 1 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Cai, J. et al., Signatures of fractional quantum anomalous Hall states in twisted MoTe2, Nature 622, 63-68 (2023) | full_text | confirmed |
| C-002 | Park, H. et al., Observation of fractionally quantized anomalous Hall effect, Nature 622, 74-79 (2023) | full_text | confirmed |
| C-003 | Xu, F. et al., Observation of Integer and Fractional Quantum Anomalous Hall Effects in Twisted Bilayer MoTe2, Phys. Rev. X 13, 031037 (2023) | full_text | confirmed |
| C-004 | Park, H. et al., Observation of high-temperature dissipationless fractional Chern insulator, arXiv:2503.10989 (2025); cited by the paper as Nat. Phys. 22, 389-395 (2026) | full_text | confirmed |
| C-005 | Holtzmann, W. et al., Optical Control of Integer and Fractional Chern Insulators, arXiv:2508.18639 (2025); cited by the paper as Nature 649, 1147-1152 (2026) | full_text | confirmed |
| C-006 | Qiu, W.-X. and Wu, F., Topological magnons and domain walls in twisted bilayer MoTe2, Phys. Rev. B 112, 085132 (2025) | full_text | confirmed |
| C-007 | Xie, M. and Das Sarma, S., Collective Spin Excitations in Correlated Moiré Chern Ferromagnets, arXiv:2603.20370 (2026) | full_text | confirmed |
| C-008 | Khalaf, E. and Vishwanath, A., From electrons to baby skyrmions in Chern ferromagnets, arXiv:2112.06935 (2021); cited by the paper as Nat. Commun. 13 (2022) | full_text | confirmed |
| C-009 | Redekop, E. et al., Direct magnetic imaging of fractional Chern insulators in twisted MoTe2, Nature 635, 584-589 (2024) | full_text | confirmed |
| C-010 | Li, W. et al., Universal Magnetic Phases in Twisted Bilayer MoTe2, arXiv:2507.22354 (2025); cited by the paper as Nano Lett. 25, 18044-18050 (2025) | full_text | confirmed |
| C-011 | Zeng, Y. et al., Thermodynamic evidence of fractional Chern insulator in moiré MoTe2, Nature 622, 69-73 (2023) | full_text | confirmed |
| C-012 | Li, B., Qiu, W.-X. and Wu, F., Electrically tuned topology and magnetism in twisted bilayer MoTe2 at νh = 1, Phys. Rev. B 109, L041106 (2024) | full_text | confirmed |

## Appendix C: Limits of this review

- The Supplementary Information and ref. 58 were not available; D-02, D-03, D-05 and D-09 are not judged.
- Outside sources were read as arXiv versions, in targeted passages and figures; published versions were not opened.
- Plot values were read by eye from 300 to 400 dpi renders; no underlying data were available.
- No literature search for competing mechanisms or prior work beyond the paper's references.
