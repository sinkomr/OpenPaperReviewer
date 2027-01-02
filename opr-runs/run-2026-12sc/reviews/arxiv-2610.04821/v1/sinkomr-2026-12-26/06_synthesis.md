# Review of "Epitaxial NbN-junction-based self-shunted superconducting flux qubit with high anharmonicity"

| | |
|---|---|
| Paper | arXiv:2610.04821v1 |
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

The paper reports one self-shunted flux qubit (three epitaxial NbN/AlN/NbN junctions, no shunt capacitor) with anharmonicity 797 MHz and T1 of 13–25 µs. The device demonstration stands: the spectra, the anharmonicity, the small footprint and the lifetime comparisons in T1 hold up, and this review reproduced the tabulated spectroscopic values from the paper's own Hamiltonian. One conclusion needs narrowing: that such junctions suit SSFQs and merged-element transmons rests on relaxation alone, while the echo time of 3.4 µs is unexplained and no transmon was made (E-02). Separately, the single-trace value of 24.7 µs comes from a decay that is not a single exponential (C-01).

**In plain language.** The authors built a very small superconducting quantum bit from niobium nitride and showed that it works and keeps its energy for around 16 millionths of a second. The bit loses its phase much faster, and the reason is not yet known. The best single number quoted, 25, depends on how the curve is fitted.

## 2. What the paper establishes

- A flux qubit made with the described epitaxial NbN process, coupled to a resonator, with clear flux-periodic anticrossings and two-tone spectra (A-01, B-01, B-03).
- The inner anticrossings come from the 0–2 transition (B-02), and the anharmonicity is about 0.8 GHz (B-05, B-06). Diagonalizing the Hamiltonian of Appendix A with the Table 1 values gives f01 = 3.231 GHz, A = 796 MHz, fr = 8.077 GHz, g/2π = 42 MHz and 2χ/2π = 0.30 MHz, matching Table 2; the design values are reproduced too. The resonator capacitance used (634 fF) was inferred from the design row.
- A loop a few micrometres across, far smaller than C-shunt pads (A-04, E-01).
- 188 repeated T1 fits over 25 h between about 13 and 25 µs, typically 16 µs (C-02), comparable as times with NbN C-shunt flux qubits (C-03).
- Coherence limited by pure dephasing (D-01, D-02).
- The process flow and wiring are described in useful detail, and the repeated T1 measurement gives a far better picture than a single trace.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Suitability for SSFQs and merged-element transmons (E-02)

With most of the capacitance in the junctions and a quality factor near 3.3e5, T1 shows that junction loss does not limit relaxation below that level. It says nothing about dephasing: T2E = 3.4 µs, against 21.5 µs for the C-shunt qubit with the same junction family [C-001]. That other circuit suggests the junctions need not be the cause, but the source here is not identified, and no merged-element transmon was made. The paper states that pure dephasing limits coherence (Sec. 3), but its conclusion on suitability does not carry this. The narrower statement established is that large NbN junctions allow an SSFQ with T1 near 16 µs. Flux-bias and readout-photon dependence of T2, more devices, and one transmon from the same trilayer would settle it.

## 4. Minor and cosmetic points

- C-01: the first points of Fig. 4a lie above the fitted curve. Points digitized from the figure give, for one exponential, 25 µs using all delays (the paper has 24.7 µs), 29–30 µs from 3 µs on, 21 µs up to 60 µs and 17 µs up to 40 µs. A fast component of about 2–2.5 µs (19 % of the amplitude) with a slow one of about 31 µs fits better (rms 0.041 against 0.070), as does one exponential without the first two points. So the departure rests on the first two or three points and does not show that the lifetime is overstated. The value, the largest of the 188, needs its fit window or an uncertainty. Quasiparticle fluctuations give this shape in flux qubits [C-010]; nothing here tests that or the alternatives. The abstract and conclusion rest on the range over 188 repeats (Fig. 4b) and stand.

![Digitized Fig. 4a with one- and two-exponential fits and the one-exponential residual](figures/t1_refit.png)

*Fig. 4a of Uchida et al., arXiv:2610.04821v1: points digitized from the figure and redrawn with this review's one- and two-exponential fits; below, the residual of the one-exponential fit.*

- A-03: ref [22] concerns Al film thickness and does not say that the gap of NbTiN is below that of NbN [C-004].
- A-05: 1/3100 agrees with the images; "1/200 including the coupling capacitor" does not follow from Fig. 1c, which suggests roughly 1/60 to 1/100 (outlines are not stated).
- B-07: 1/Qi at an unstated drive power is total resonator loss, not a substrate loss tangent.
- C-05: the absence of a shunt capacitor as the reason for T1 despite a lossy resonator is a hedged hypothesis, untested.
- C-06: the plotted log-normal puts about 20 of 188 values below 13 µs, where there are none; the sample median is about 16.1 µs against the quoted center of 15.5 µs. State any rejection of fits.
- E-03: scalability is not tested with one device.
- E-04: ref [13] was not reached.
- C-03 (caveat on a supported claim): [10] is at 6.61 GHz, so at similar T1 its quality factor is about twice that here.
- C-04 (caveat on a supported claim): quote the values compared. The longest T1 in [11] is 32 µs [C-002] and [12] has 12 µs [C-003], against 24.7 µs best and about 16 µs typical here.
- Table 2's "Measured" row contains model outputs (g, 2χ, A); say so for A, and give uncertainties.
- The Fig. 3 caption calls the second panel (c); it is (b).
- No Rabi oscillation or π-pulse calibration is shown; no data or code statement.

## 6. References

[10], [11], [12], [4], [8], [9], [20] and [24] were read as arXiv versions. [4], [8], [9], [10], [11], [12], [20] and [24] support their use. [22] does not support the gap ordering (A-03). [13] could not be accessed (E-04).

## 7. Methods

- **T1 fitting:** repeats are sound; exponentiality is not shown.
- **T1 statistics:** the log-normal does not follow the lower edge of the histogram.
- **Spectroscopy fit:** consistent with the paper's Hamiltonian; no uncertainties.
- **Comparisons:** made in T1, not at like frequency or as quality factor.
- **Dephasing and loss:** no flux, photon-number or power dependence.
- **Samples and availability:** one device; good process description; no data statement.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. T2 against flux bias and readout photon number (E-02).
2. More devices, and a merged-element transmon from the same trilayer (E-02, E-03).
3. Raw T1 traces with residuals, longer delays and a model for the fast component (C-01).
4. Typical and best T1 stated side by side with frequencies and quality factors (C-03, C-04).
5. Power dependence of Qi (B-07, C-05) and the rule for any rejected T1 fits (C-06).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: fully epitaxial NbN junctions | established |
| A-04: drastically reduced footprint | established |
| B-05: anharmonicity 797 MHz | established |
| C-02: T1 of 13–25 µs | established |
| C-03: comparable to NbN C-shunt qubits | established |
| C-04: comparable to Al flux qubits | established |
| E-01: compact, anharmonic, long-lived SSFQ | established |
| E-02: junctions suit SSFQ and MET | established in part |

Of 27 claims: 18 Supported, 6 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Epitaxial junctions | 1 | Supported | none | Medium |
| A-02 | Test-chip current density | 1 | Supported | none | Medium |
| A-03 | NbTiN gap ordering | 1 | Unsupported | Minor | High |
| A-04 | Smaller footprint | 1 | Supported | none | High |
| A-05 | Footprint ratios | 1 | Partially Supported | Minor | Medium |
| B-01 | Qubit–resonator coupling seen | 1 | Supported | none | High |
| B-02 | Origin of inner anticrossings | 2 | Supported | none | High |
| B-03 | Qubit frequency | 1 | Supported | none | High |
| B-04 | Fitted parameters against design | 1 | Supported | none | Medium |
| B-05 | Anharmonicity | 2 | Supported | none | High |
| B-06 | Against design and transmons | 1 | Supported | none | High |
| B-07 | Resonator loss tangent | 1 | Partially Supported | Minor | Medium |
| C-01 | Single-trace T1 | 2 | Partially Supported | Minor | Medium |
| C-02 | Range of T1 | 2 | Supported | none | Medium |
| C-03 | Against NbN C-shunt qubits | 2 | Supported | none | High |
| C-04 | Against Al flux qubits | 2 | Supported | none | Medium |
| C-05 | Why T1 matches despite a lossy resonator | 2 | Unsupported | Minor | Medium |
| C-06 | Log-normal description | 1 | Partially Supported | Minor | Medium |
| D-01 | Ramsey and echo times | 1 | Supported | none | Medium |
| D-02 | Dephasing limits coherence | 1 | Supported | none | High |
| E-01 | Compact, anharmonic, long-lived | 2 | Supported | none | Medium |
| E-02 | Junctions suited to SSFQ and MET | 2 | Partially Supported | Major | Medium |
| E-03 | New platform for scaling | 2 | Partially Supported | Minor | Medium |
| E-04 | Theory basis | 1 | Cannot Evaluate | Minor | Low |
| E-05 | MET lifetimes | 1 | Supported | none | High |
| E-06 | C-shunt flux qubit lifetimes | 1 | Supported | none | High |
| E-07 | NbN qubit lifetimes | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Kim et al., Enhanced coherence of all-nitride superconducting qubits epitaxially grown on silicon substrate, Commun. Mater. 2 (2021) | full_text | confirmed |
| C-002 | T. Chang et al., Reproducibility and gap control of superconducting flux qubits, Phys. Rev. Appl. 18 (2022) | full_text | confirmed |
| C-003 | J. Bylander et al., Noise spectroscopy through dynamical decoupling with a superconducting flux qubit, Nat. Phys. 7, 565 (2011) | full_text | confirmed |
| C-004 | P. Kamenov et al., Suppression of quasiparticle poisoning in transmon qubits by gap engineering (2023) | full_text | confirmed |
| C-005 | H. J. Mamin et al., Merged-element transmons: Design and qubit performance, Phys. Rev. Appl. 16 (2021) | full_text | confirmed |
| C-006 | F. Yan et al., The flux qubit revisited to enhance coherence and reproducibility, Nat. Commun. 7, 12964 (2016) | full_text | confirmed |
| C-007 | L. V. Abdurakhimov et al., A long-lived capacitively shunted flux qubit embedded in a 3D cavity, Appl. Phys. Lett. 115, 262601 (2019) | full_text | confirmed |
| C-008 | S. Kim et al., Superconducting flux qubit with ferromagnetic Josephson π-junction operating at zero magnetic field, Commun. Mater. 5 (2024) | full_text | confirmed |
| C-009 | Y. Tominaga et al., Intrinsic quality factors approaching 10 million in superconducting planar resonators enabled by spiral geometry, EPJ Quantum Technol. 12 (2025) | full_text | confirmed |
| C-010 | S. Gustavsson et al., Suppressing relaxation in superconducting qubits by quasiparticle pumping, Science 354, 1573 (2016) | full_text | confirmed |
| C-011 | P. V. Klimov et al., Fluctuations of Energy-Relaxation Times in Superconducting Qubits, Phys. Rev. Lett. 121, 090502 (2018) | full_text | confirmed |
| C-012 | T. Uchida, H. Kutsuma, T. Yamashita, Self-Shunted Superconducting Flux Qubit, IEEE Trans. Appl. Supercond. 34 (2024) | none | unverified |

## Appendix C: Limits of this review

- Cited works were read as arXiv versions; published versions were not opened.
- Ref [13] was not reached, so the design theory is unchecked (E-04). The 2026 review [21] and the junction papers [16], [17] were not read.
- Values from Figs. 3 and 4 were read or digitized from the images in the PDF; raw data are not available.
- The coupler outline behind A-05 is this review's reading of Fig. 1c.
- The Hamiltonian check infers the resonator capacitance from the design row.
- No supplementary material exists beyond the appendices.
