# Review of "Kerr nonlinearity and three-wave mixing in superconducting resonators hosting Al-InAs weak links"

| | |
|---|---|
| Paper | arXiv:2608.28428v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the Kerr (K) and cubic (g3) nonlinearities of a resonator coupled to two gate-tunable Al-InAs nanowire junctions. The headline results hold: a pump at twice the resonance frequency produces gain above the incident level (three-wave mixing), K changes sign with flux and with gate voltage while g3 stays finite, and an Andreev-bound-state model reproduces the trends qualitatively. No Critical or Major problem was found. The zero of K under gate control is inferred from a sign change between gate settings, not measured. The remaining findings are Minor: several formulas are misprinted or inconsistent, the photon-number formula contains an unexplained impedance ratio, and the stated amplifier bandwidth does not match the plotted trace.

**In plain language.** The authors built a tiny superconducting circuit whose behaviour can be tuned with a voltage or a magnetic field, and showed it can amplify microwave signals in a particular way. That demonstration is convincing. Some formulas and a few quoted numbers need correction.

## 2. What the paper establishes

- Three-wave mixing with gain in a superconductor–semiconductor device (C-01, C-02). The pumped reflection rises about 17 dB above the off-resonance level, and gain disappears away from δp = 0 (E-08). This excludes loss saturation.
- K changes sign with flux at fixed gate voltage (B-03), with finite g3 at the zeros (G-01).
- K changes sign with gate voltage at fixed phase near 0.75π, by 1–3 kHz, away from the resonance (B-04). No gate sweep locates the zero.
- The flux and gate dependence of the linear shift follows an Andreev-state model, with a second channel resolving one dataset (A-04, A-09), and the trends in K and g3 are reproduced qualitatively (D-01, B-02, B-06).
- Good practice shown: a pinched-off reference state (A-02), a bare-resonator power sweep (B-01, for NbTiN), a stated power uncertainty (F-04), modest gain used for g3 extraction, and a stated failure of the two-channel K model (D-03).
- The novelty statements are hedged and no counter-example was found in a limited search (G-02, G-03, G-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

None.

## 4. Minor and cosmetic points

- **Photon-number formula (F-01).** Eq. S2 lacks one power of frequency and carries Z0/Zr = 0.17, which input–output theory [C-002] and the pump formula S6 do not have; the cited source [C-011] adds it without derivation. The measured K nevertheless agrees with model curves whose parameters come from the linear shift, which a 5.8-fold rescaling would spoil, so the K values are not rejected. Please justify the factor.
- **Bandwidth (E-06).** Fig. S5c shows a 3 dB bandwidth of about 0.35 MHz, not "approximately 2 MHz". A gain–bandwidth estimate (about 0.2 MHz for the bare linewidth) is of the same order.
- **Gain reference (C-02, E-07).** On-off gain is measured against a pump-off trace that dips about 7 dB in Fig. 1f; gain over the incident level there is about 17 dB, not 24. The ΔSNR shares this reference.
- **g3 at the K zeros (B-05).** The Dataset II value (70 kHz) matches the data. Dataset I data reach about 29 kHz; the quoted 35 kHz is the model curve's peak.
- **Formulas (F-02, F-03, D-02).** Eq. S3's factor 2 and the sign of K′ do not reproduce Fig. S4a (δω = K n̄ − |K′| n̄² does). Eq. S5 has δp² where δp²/4 belongs, and assumes a lossless resonator; near critical coupling g3 could be overestimated by up to about 1.8. The c_n of Eqs. 2–3 must be derivatives of −U_ABS.
- **Fit description (A-08).** Δ is said to be fixed, but Table S1 lists different Δ for the same dataset.
- **Amplifier point (E-04).** K and g3 are not reported where the 25 dB was obtained; the trace peaks near 24.4 dB.
- **Additivity (E-02) and benefits (E-03).** Offsets add; the K line shape at φ1 = π misses by up to about 35 kHz. Wider range and lower pump power are not measured.
- **Smaller caveats.** Ref. [39] does not set a 100 nm limit (A-06). The bare-resonator control cannot test Al in series with the junctions (B-01). g3 peaks are not measured for Dataset III (C-03). Qi against flux is not shown (C-04).
- **Cosmetic.** "Gothemburg", "Plank", "piched-off"; Eq. S10 has c̃2 for c̃3²; Fig. S5b cited for S5c.

## 6. References

Sivak et al. [C-001]: supports the gain formula in part (detuning term altered). Cools et al. [C-011]: supports the photon-number formula in part (it adds Z0/Zr to the input–output result without deriving it). Abay et al. [C-007]: supports the length statement in part. Aspelmeyer et al., Schrade and Fatemi, Park et al., Metzger et al., Tosi et al., Hao et al., Phan et al., Rousset-Zenou et al. (C-002 to C-006, C-008 to C-010) support their uses. Most were read as arXiv preprints.

## 7. Methods

Sound: junction-off reference, bare-resonator power control, detuning dependence of gain, two junctions showing the same behaviour. Gaps: justification of the photon-number formula, notation of the fit and gain formulas, amplifier referencing and bandwidth, parameter uncertainties, a single device, and no data or code statement.

## 8. What would settle the open questions

There are no Critical or Major findings. The most useful additions, in order:

1. K (with error bars) against V1 at a fixed phase near 0.75π, through zero (B-04).
2. A derivation of Z0/Zr for this circuit or an in-situ photon-number calibration (F-01).
3. Fitted 3 dB bandwidth and pump-off reference level at the amplifier point, with K and g3 there.
4. Refit of g3 with measured κe/κ; corrected Eqs. S2, S3, S5 and the definition of c_n.
5. Data deposit and a table of fitted parameters with uncertainties.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: K tuned to zero with flux | established |
| B-04: K tuned to zero with gate | established |
| C-01: three-wave mixing, nonzero cubic nonlinearity | established |
| D-01: Andreev model captures trends qualitatively | established |
| G-01: operating point with negligible K and sizable g3 | established |
| G-02: first demonstration of cubic nonlinearity (hedged) | established, at low confidence |
| G-05: promising platform | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | bare resonator parameters | 1 | Supported |  | High |
| A-02 | pinched-off regime gives the bare resonator | 1 | Supported |  | High |
| A-03 | irregular gate dependence | 1 | Supported |  | Medium |
| A-04 | frequency shift consistent with Andreev transparency | 2 | Supported |  | High |
| A-05 | two-tone features | 1 | Supported |  | Medium |
| A-06 | what Ref. [39] reports about junction length | 1 | Partially Supported | Minor | Medium |
| A-07 | participation ratio | 1 | Supported |  | Medium |
| A-08 | Δ said to be fixed but differs within a dataset | 1 | Contradicted | Minor | High |
| A-09 | two-channel fit | 1 | Supported |  | High |
| B-01 | bare-resonator control | 2 | Partially Supported | Minor | High |
| B-02 | flux dependence of K | 2 | Supported |  | High |
| B-03 | K tuned to zero with flux | 2 | Supported |  | High |
| B-04 | K tuned to zero with gate alone | 2 | Supported |  | Medium |
| B-05 | g3 at the Kerr zeros | 2 | Partially Supported | Minor | High |
| B-06 | amplitude of K across datasets | 2 | Supported |  | High |
| C-01 | three-wave mixing gain | 2 | Supported |  | High |
| C-02 | on-off gain above 20 dB | 1 | Supported |  | High |
| C-03 | two peaks of g3 | 2 | Partially Supported | Minor | High |
| C-04 | why gain vanishes near π | 2 | Partially Supported | Minor | Medium |
| D-01 | qualitative Andreev model | 1 | Supported |  | High |
| D-02 | sign of the potential in the nonlinearity formulas | 1 | Contradicted | Minor | High |
| D-03 | two-channel K in Dataset III | 1 | Supported |  | High |
| E-01 | two-junction data at zero bias of the other junction | 1 | Supported |  | Medium |
| E-02 | additivity of the two junctions | 2 | Partially Supported | Minor | Medium |
| E-03 | benefits of the second junction | 1 | Partially Supported | Minor | Medium |
| E-04 | 25 dB at the optimized point | 2 | Partially Supported | Minor | High |
| E-05 | compression point | 1 | Supported |  | Medium |
| E-06 | amplifier bandwidth | 2 | Contradicted | Minor | High |
| E-07 | signal-to-noise improvement | 2 | Partially Supported | Minor | Medium |
| E-08 | two-level systems excluded | 1 | Supported |  | High |
| F-01 | photon-number scale behind the absolute Kerr values | 2 | Partially Supported | Minor | Medium |
| F-02 | Kerr convention in the fit | 1 | Contradicted | Minor | High |
| F-03 | gain formula used to extract g3 | 2 | Partially Supported | Minor | Medium |
| F-04 | stated power uncertainty | 1 | Supported |  | High |
| G-01 | operating point with K≈0 and finite g3 | 2 | Supported |  | High |
| G-02 | priority of the cubic nonlinearity | 2 | Supported |  | Low |
| G-03 | prior work | 1 | Supported |  | Low |
| G-04 | prior four-wave amplifiers | 1 | Supported |  | Medium |
| G-05 | promising platform | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | V. V. Sivak, N. E. Frattini, V. R. Joshi et al., Kerr-Free Three-Wave Mixing in Superconducting Quantum Circuits, Phys. Rev. Applied 11, 054060 (2019) | full_text | confirmed |
| C-002 | M. Aspelmeyer, T. J. Kippenberg, F. Marquardt, Cavity optomechanics, Rev. Mod. Phys. 86, 1391 (2014) | full_text | confirmed |
| C-003 | C. Schrade and V. Fatemi, Dissipationless nonlinearity in quantum material Josephson diodes, Phys. Rev. Applied 21, 064029 (2024) | full_text | confirmed |
| C-004 | S. Park, C. Metzger, L. Tosi et al., From Adiabatic to Dispersive Readout of Quantum Circuits, Phys. Rev. Lett. 125, 077701 (2020) | full_text | confirmed |
| C-005 | C. Metzger, S. Park, L. Tosi et al., Circuit-QED with phase-biased Josephson weak links, Phys. Rev. Research 3, 013036 (2021) | full_text | confirmed |
| C-006 | L. Tosi, I. Lobato, M. F. Goffman et al., Effects of measurement power on state discrimination and dynamics in a circuit-QED experiment, Phys. Rev. Research 6, 023299 (2024) | full_text | confirmed |
| C-007 | S. Abay, D. Persson, H. Nilsson et al., Charge transport in InAs nanowire Josephson junctions, Phys. Rev. B 89, 214508 (2014) | full_text | confirmed |
| C-008 | Z. Hao, T. Shaw, M. Hatefipour et al., Kerr nonlinearity and parametric amplification with an Al-InAs superconductor-semiconductor Josephson junction, Appl. Phys. Lett. 124, 254003 (2024) | full_text | confirmed |
| C-009 | D. Phan, P. Falthansl-Scheinecker, U. Mishra et al., Gate-Tunable Superconductor-Semiconductor Parametric Amplifier, Phys. Rev. Applied 19, 064032 (2023) | full_text | confirmed |
| C-010 | R. Rousset-Zenou, N. Aparicio, S. Messelot et al., Gate-tunable Josephson parametric amplifiers based on semiconductor nanowires, arXiv:2510.00305 (2025) | full_text | confirmed |
| C-011 | I. P. C. Cools, R. M. López-Báez, V. Buccheri et al., Losses in magnetic field resilient coplanar stripline resonators, J. Phys. D: Appl. Phys. 58, 255102 (2025) | full_text | confirmed |

## Appendix C: Limits of this review

- One paper version (v1); supplement is in the same PDF.
- Values read from plots carry the stated reading uncertainties; raw data are not available.
- Sources other than [C-011] and [C-010] were read as arXiv preprints.
- Records of background references were not looked up; the Frattini thesis was not opened.
- The novelty search was limited to web searches.
- The photon-number argument and the model recomputation at φ = π are derivations by this review, not measurements.
- The gate-voltage sign change (B-04) rests on marker positions of 1–3 kHz in Fig. 2d, without error bars.
