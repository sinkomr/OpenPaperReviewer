# Review of "Characterisation of Superconducting Qubits up to 2 K"

| | |
|---|---|
| Paper | arXiv:2611.40907, v1 (30 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper makes transmons with Nb/Al/AlOx/Al/Nb trilayer junctions and follows their microwave response from 50 mK to 2 K. The central observations hold. One device (8.755 GHz) has T1 ≈ 2 µs and T2* ≈ 2.5 µs at 50 mK, and these fall smoothly to 400-450 mK. A qubit-induced (dispersive) shift of the readout resonator is clear at 1 and 1.6 K and still identifiable at 2 K. The dressed resonance's frequency shift and added loss follow a Bose-Einstein-like curve to about 1.25 K, of the same form and size as an open-system simulation with the device's own parameters. An Al reference device loses its dispersive response by 500 mK. Three things do not hold. The "quantitative characterisation … up to 2 K" stops at about 1.25 K (H-06, Major). The analytic explanation through the third-order Jaynes-Cummings term is about ten times too small and of the wrong sign for this device (F-02, Major). The attribution of the T1 decrease to quasiparticles is not distinguished from plain thermal heating of the qubit (C-03). The 85% gap is a calculation, not a measurement of these junctions.

**In plain language.** The authors built quantum bits from niobium-based junctions, which should tolerate heat better than the usual aluminium ones. They show that the bit's signature on its readout circuit survives up to 2 kelvin, about forty times warmer than such devices usually run, while an aluminium device loses it by half a kelvin. How that signature changes with temperature matches a standard computer model, although the simple formula offered to explain it does not fit the numbers. The qubit's own memory times were measured only up to about 0.45 K, so working qubits at 2 K are not yet shown.

## 2. What the paper establishes

- **Device characterisation at 50 mK (B-01 to B-05).** The punchout shift of 1.8 MHz (Fig. 3a) equals g²/Δ = 1.80 MHz from the simulation parameters. The spectroscopy lines give a self-consistent α = −130 MHz with the two-photon line exactly midway. T1 = 2.13 µs and T2* = 2.79 µs traces are clean, with ranges over five runs (Table 2).
- **Coherence versus temperature (C-01, C-02).** Five repeats per point with error bars from 50 to 450 mK. The T1 model of [5] fits [C-001].
- **A dispersive signature persists to 2 K (D-02 to D-04, H-09).** At every temperature the high-power response returns to the same bare frequency (≈5.7735 GHz), and the low-power response sits ≈1.8-2 MHz below it at 1 and 1.6 K. The step goes upward in frequency with power. That excludes kinetic-inductance nonlinearity, TLS saturation and probe heating as explanations and shows that the junction is still superconducting above the Tc of Al.
- **The dressed-resonance changes come from the qubit coupling (E-03, E-04).** The decoupled resonance, measured in the same sweeps, changes 15-50 times less than the dressed one. TLS loss in the low-power data would have the opposite sign.
- **Bose-Einstein-like dependence and model consistency (E-07, E-10, F-03, F-05).** Frequency shift and inverse-Q change share one thermally activated dependence (R² = 0.991 and 0.976). A QuTiP model with parameters fixed by the device and analysed with the same circle-fit pipeline gives the same form and a frequency shift of similar size (≈−1.3 × 10⁻⁵ at ≈1.07 K vs ≈−1.0 × 10⁻⁵ measured at 1 K). Its truncation is checked (F-07).
- **Al comparison (G-01, G-02, H-07).** Measured in the same cryostat, the Al device degrades by 500 mK. Qubit thermal population does not explain the difference: the Nb qubit at 2 K is more thermally populated (n ≈ 4.3) than the Al qubit at 500 mK (n ≈ 2.0).
- **The Usadel calculation (A-02 to A-04)** uses standard equations and boundary conditions, with parameters correctly taken from [25], [28] and [31] [C-006, C-007, C-009]. The bulk Nb gap label (1.398 meV) checks.
- **Context (H-02 to H-05)** is accurately cited [C-001, C-002, C-003].

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**Quantitative characterisation ends at about 1.25 K, not 2 K (H-06).** Sec. 4 names "the experimental demonstration and quantitative characterisation of a temperature-dependent dispersive response … up to 2 K" as the central novelty. The demonstration to 2 K stands (D-04). The quantitative part does not reach 2 K: circle-fit values for the dressed resonance stop at ≈1.25 K (Fig. 6b), the decoupled control at ≈1.6 K (Fig. 6a) and the simulation at ≈1.3 K (Fig. 6c). At 2 K the low-power resonance is not fitted (Fig. 5). The simulation truncation is checked only at 1 K and would keep about 81% of the resonator's thermal population at 2 K (F-07). To resolve: extend Fig. 6b and 6c to 2 K, or explain why the fits fail above 1.25 K and restate the claim.

**The analytic mechanism, Eq. (9), does not fit this device (F-02).** The paper explains the Bose-Einstein dependence through the third-order term ζ(a†a)²σz of [46] and resonator thermal occupancy. With Table 3's parameters, ζ/2π = −g⁴/Δ³ = −1.09 kHz, so thermal photons (nr = 3.13 at 1 K) move the resonator by ≈6.8 kHz, about 12% of the measured ≈57 kHz. The term also has the wrong sign: for the ground state (σz = −1, qubit above resonator) it raises the frequency, while Fig. 6b shows it falling. The best-fit ffit ≈ fq, not fr, also points away from resonator photons. In addition, Eqs. (8)-(9) are for a two-level qubit [C-004]; for the transmon χ ≈ −82 kHz, not 1.8 MHz. The paper's own simulation check (modification 2, p. 17) finds the dependence without the third-order term. A mechanism with the right sign and size is thermal excitation of the transmon, which pulls the resonator down by ≈2|χ| ≈ 165 kHz per excitation. That mechanism is present in the QuTiP model. To resolve: run the simulation with only the resonator thermal (transmon bath at zero temperature) and with only the transmon thermal, and compare each with Fig. 6b.

## 4. Minor and cosmetic points

- C-03: T1(T) is said to be "dominated by the quasiparticle population". With the paper's own gap (≈1.19 meV), the thermal quasiparticle fraction at 450 mK is ≈10⁻¹⁴. Reference [5], whose model is used, concludes that Nb-trilayer qubits are unaffected by quasiparticles up to 1 K [C-001]. The heating-only term 2T1,0/[1 + coth(hfq/2kT)] reproduces the data (1.69, 1.45, 1.26, 1.17 µs vs ≈1.72, 1.30, 1.22, 1.05 µs at 200-450 mK). Fit parameters are not reported.
- C-04: the readout-dephasing model of [5] lies outside the T2* error bars at 50, 150 and 400 mK. The statement that the models describe the data "within the resolution" holds only for the Bose-Einstein fit.
- A-05: "strong proximitisation throughout the Al layers" of the devices rests on a clean-interface calculation. No gap, Tc or thickness of the fabricated stack is measured. Brammertz et al. needed a non-transparent interface (γBN = 2.7) to fit Nb-junction gaps [C-007].
- E-08, E-09: R² falls only from 0.991 to 0.985 when ffit is fixed at fr. The fit therefore does not single out a Bose-Einstein occupation of the qubit mode, and no uncertainty on ffit is given.
- F-01: Kramers-Kronig relations are not tested by two parameters sharing a temperature dependence.
- F-04: the "close correspondence" of detuning and loss is an effect of independent axes. The loss-to-shift ratio is ≈2.2 in the data and ≈4.4 in the simulation.
- F-06: the two modified simulations are described but not shown.
- E-02: "4-8 photons" at −60 dBm is not derived. It implies ≈80-83 dB of total line loss, about 20 dB more than the stated attenuators.
- E-05: the decoupled-Q step at 1-1.2 K coincides with Al's Tc. The bondwire attribution is untested.
- E-06: the TLS-plus-quasiparticle explanation of the decoupled turnover is not fitted. Thermal quasiparticles in Nb are too few below 1 K (e^(−Δ/kT) ≈ 10⁻⁷).
- G-03: the Al reference also differs in resonator material (Al), qubit frequency and fabricator. Its 3-4 MHz resonance shift at 500 mK points at the Al resonator as part of the degradation, so junction-electrode gaps are not isolated.
- H-08, H-10: "promising technologies for scalable quantum architectures" and "a quantitative foundation" go beyond what is shown. Coherence is measured only to 450 mK.
- B-06: "subsequent fabrication iterations have achieved improved coherence times" comes without data.
- Thermometry (Topic 4): the thermometer, its calibration to 2 K and the way the mixing chamber was held at 2 K are not described.
- Cosmetic: the text gives 400 mK for Fig. 4 while T1 is plotted to 450 mK. Reference [13] gives author, volume, pages and year ("Waele, A.T.A.M.", JLTP 164, 179-204, 2011) that do not match its DOI and title, which resolve to Wikus and Niinikoski, JLTP 158, 901 (2010). The T2* Bose-Einstein curve in Fig. 4b appears to be drawn through the data temperatures only (kink near 100-150 mK).
- No data or code availability statement (P-1, P-2). The RB used in the Usadel calculation is not stated.

## 6. References

- [5] Anferov et al. 2024 [C-001], full text. Supports its uses (H-03, the models in C-02 and C-04). Its conclusion that Nb-trilayer T1 is free of quasiparticle effects below about 1 K runs against C-03.
- [22] Anferov et al. 2024 [C-002], full text. Supports H-02 and the process; it measured the junction gap, which this paper does not.
- [23] Anferov et al. 2025 [C-003], full text. Supports H-04.
- [46] Boissonneault et al. 2009 [C-004], full text. Supports in part: Eq. (3.11) is reproduced correctly but derived for a two-level qubit.
- [25] Zhao et al. 2018 [C-006] and [28] Brammertz et al. 2001 [C-007], full text. Both support the parameters and the common-gap statement. [28] also shows a finite Nb/Al interface parameter in practice.
- Also read: [38] [C-005], [26] [C-008], [31] [C-009], [44] [C-011], [45] [C-012], all supporting their uses.
- Not opened: [32] (Nb ξ = 6.7 nm; publisher host not reachable) [C-010], [12] [C-013], [13] [C-014; record mismatch], and [39], [40], [51], [61] (triage only) [C-015 to C-018].

## 7. Methods

- Fabrication follows a published trilayer route, but the stack itself is not characterised (Topic 1, gap).
- The Usadel method is standard; the interface value and the sensitivity of the result to it are missing (Topic 2).
- Coherence data are well replicated; the models lack parameters and comparison (Topic 3).
- Thermometry to 2 K is not described (Topic 4, gap).
- The resonator analysis uses a sound circle fit and a well-chosen decoupled control; the photon number is not calibrated (Topic 5).
- The Bose-Einstein fits lack uncertainties and residuals, and dual axes hide a factor-of-two difference between data and simulation (Topic 6, gap).
- All temperature-dependent results come from one device (Topic 7).
- No data or code is available (Topic 8).

## 8. What would settle the open questions

1. **(Resolves both Major findings.)** Extend the circle-fit analysis of the dressed resonance and the simulation to 2 K, and show the simulation with only the resonator bath thermal and with only the transmon bath thermal, on axes shared with the data (H-06, F-02, F-04).
2. Report fit parameters with uncertainties for every curve in Fig. 4 and Fig. 6, with residuals and a comparison of the heating-only and quasiparticle T1 models (C-03, C-04, E-08, E-09).
3. Measure the gap or Tc of the actual junction stack (an I-V gap voltage of a test junction) and give the RB used in the Usadel calculation (A-05).
4. Calibrate the resonator photon number (ac Stark shift) and name the thermometer and its calibration (E-02, Topic 4).
5. Repeat the temperature sweep on Qubits 1 and 2, and on an Al-junction qubit with a Nb resonator (Topic 7, G-03).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: Usadel calculation gives ≈85% (10 nm) and 92% (5 nm) of the Nb gap | established |
| B-03: T1 1.5-2.5 µs, T2* 2.0-3.0 µs at 50 mK | established |
| C-01: coherence tracked to 400 mK | established |
| D-02: dressed-decoupled separation at 50 mK, 1 K, 1.6 K | established |
| D-03: power-dependent response identifiable at 2 K | established |
| D-04: identifiable dispersive signature up to 2 K | established |
| E-07: Bose-Einstein fit of the dressed shift, R² 0.991, ffit 9.3 GHz | established |
| E-10: inverse-Q change follows the same curve, R² 0.976 | established |
| F-05: consistent with a driven open-system circuit-QED model | established |
| G-01: Al reference degrades by 500 mK | established |
| G-02: Al degrades by 500 mK while the Nb device keeps a signature to 2 K | established |
| H-06: quantitative characterisation of the dispersive response up to 2 K | established in part |
| H-07: dispersive coupling far beyond Al-based devices | established |
| H-09: persistence of a coupled microwave response at elevated temperature | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | In-situ stack deposition | 1 | Supported | none | High |
| A-02 | Calculated gap 92% / 85% of Nb | 2 | Supported | none | Medium |
| A-03 | Common gap across layers (citation) | 1 | Supported | none | High |
| A-04 | Table 1 parameters from literature | 1 | Supported | none | Medium |
| A-05 | Strong proximitisation in the devices | 2 | Partially Supported | Minor | Medium |
| B-01 | Punchout 5.7717 → 5.7735 GHz, 1.8 MHz | 1 | Supported | none | High |
| B-02 | Spectroscopy lines, α = −130 MHz | 1 | Supported | none | High |
| B-03 | T1 1.5-2.5 µs, T2* 2.0-3.0 µs | 1 | Supported | none | High |
| B-04 | Three qubits characterised | 1 | Supported | none | Medium |
| B-05 | SNR by averaging | 1 | Supported | none | High |
| B-06 | Later iterations improved coherence | 1 | Unsupported | Minor | Medium |
| C-01 | Coherence tracked to 400 mK | 1 | Supported | none | High |
| C-02 | T1 fitted by model of [5] | 1 | Supported | none | Medium |
| C-03 | T1(T) dominated by quasiparticles | 2 | Unsupported | Minor | Medium |
| C-04 | T2* models describe data within resolution | 1 | Partially Supported | Minor | Medium |
| D-01 | PID control, 15 min settling | 1 | Supported | none | Medium |
| D-02 | Separation at 50 mK, 1 K, 1.6 K | 1 | Supported | none | High |
| D-03 | Power-dependent difference at 2 K | 2 | Supported | none | Medium |
| D-04 | Dispersive signature up to 2 K | 2 | Supported | none | Medium |
| E-01 | Circle fits at −60 and 0 dBm | 1 | Supported | none | High |
| E-02 | −60 dBm ≈ 4-8 photons | 1 | Unsupported | Minor | Medium |
| E-03 | Decoupled changes ≈10× smaller | 1 | Supported | none | High |
| E-04 | Interaction dominates dressed response | 2 | Supported | none | Medium |
| E-05 | Decoupled Q drop from Al bondwires | 1 | Partially Supported | Minor | Medium |
| E-06 | Decoupled turnover from TLS + QP | 1 | Unsupported | Minor | Medium |
| E-07 | BE fit R² 0.991, ffit 9.3 GHz | 2 | Supported | none | High |
| E-08 | Follows occupation of a bosonic mode | 2 | Partially Supported | Minor | Medium |
| E-09 | ffit close to fq | 2 | Partially Supported | Minor | Medium |
| E-10 | Δ(1/QL) follows BE, R² 0.976 | 2 | Supported | none | High |
| F-01 | Kramers-Kronig common causal response | 2 | Unsupported | Minor | Medium |
| F-02 | Shift ∝ thermal resonator n via ζ term | 2 | Contradicted | Major | Medium |
| F-03 | Simulation reproduces BE, ffit 9.97 GHz | 2 | Supported | none | Medium |
| F-04 | Simulation replicates detuning-loss correspondence | 2 | Partially Supported | Minor | Medium |
| F-05 | Consistent with open-system cQED model | 2 | Supported | none | Medium |
| F-06 | Modified models still give T dependence | 1 | Unsupported | Minor | Medium |
| F-07 | Truncation converged within 5% | 1 | Supported | none | Medium |
| G-01 | Al punchout degrades by 500 mK | 1 | Supported | none | High |
| G-02 | Al degrades by 500 mK, Nb signature to 2 K | 2 | Supported | none | Medium |
| G-03 | Difference reflects Nb-electrode gap | 2 | Partially Supported | Minor | Medium |
| G-04 | Al qubit T1 14.8 µs, T2* 6.3 µs | 1 | Supported | none | High |
| H-01 | Cooling power ∝ T² | 1 | Supported | none | Low |
| H-02 | [22]: 62 µs, reduced QP sensitivity | 1 | Supported | none | High |
| H-03 | [5]: 11-24 GHz, coherence above 200 mK | 1 | Supported | none | High |
| H-04 | [23]: 72 GHz at 0.87 K, 4He only | 1 | Supported | none | High |
| H-05 | Characterisation extended to 2 K | 2 | Supported | none | Medium |
| H-06 | Quantitative characterisation up to 2 K | 2 | Partially Supported | Major | High |
| H-07 | Dispersive coupling far beyond Al devices | 2 | Supported | none | Medium |
| H-08 | Promising for scalable architectures | 2 | Partially Supported | Minor | Medium |
| H-09 | Persistence of coupled response established | 2 | Supported | none | Medium |
| H-10 | Quantitative foundation | 1 | Unsupported | Minor | Medium |
| H-11 | Thermal occupation substantial at 2 K | 1 | Supported | none | High |

Totals: 34 Supported, 9 Partially Supported, 7 Unsupported, 1 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Anferov et al., PRX Quantum 5, 030347 (2024) [5] | full_text | confirmed |
| C-002 | Anferov et al., Phys. Rev. Appl. 21, 024047 (2024) [22] | full_text | confirmed |
| C-003 | Anferov et al., PRX Quantum 6, 020336 (2025) [23] | full_text | confirmed |
| C-004 | Boissonneault et al., Phys. Rev. A 79, 013819 (2009) [46] | full_text | confirmed |
| C-005 | Connolly et al., Phys. Rev. Lett. 132, 217001 (2024) [38] | full_text | confirmed |
| C-006 | Zhao et al., Supercond. Sci. Technol. 31, 015007 (2018) [25] | full_text | confirmed |
| C-007 | Brammertz et al., J. Appl. Phys. 90, 355 (2001) [28] | full_text | confirmed |
| C-008 | Zhao et al., Supercond. Sci. Technol. 31, 105004 (2018) [26] | full_text | confirmed |
| C-009 | Zhao et al., Supercond. Sci. Technol. 36, 105010 (2023) [31] | full_text | confirmed |
| C-010 | Kushnir et al., J. Appl. Phys. 106, 113917 (2009) [32] | metadata | unverified |
| C-011 | Probst et al., Rev. Sci. Instrum. 86, 024706 (2015) [44] | full_text | confirmed |
| C-012 | Crowley et al., Phys. Rev. X 13, 041005 (2023) [45] | full_text | confirmed |
| C-013 | Wheatley et al., Physics 4, 1 (1968) [12] | metadata | unverified |
| C-014 | Wikus and Niinikoski, JLTP 158, 901 (2010), the record behind the DOI of [13] | metadata | unverified |
| C-015 | Burnett et al., npj Quantum Inf. 5, 54 (2019) [61] | metadata | unverified |
| C-016 | Sears et al., Phys. Rev. B 86, 180504 (2012) [39] | metadata | unverified |
| C-017 | Clerk and Utami, Phys. Rev. A 75, 042302 (2007) [40] | metadata | unverified |
| C-018 | Blais et al., Rev. Mod. Phys. 93, 025005 (2021) [51] | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary material S1-S5 is part of the PDF; nothing the text refers to was missing. No raw data or code is available, so R² values, the Usadel result and the simulation could not be recomputed; values were read from figures (about ±5% of an axis span).
- Not opened: [32] (publisher host not reachable from this environment), [12] and [13] (the publisher's full text could not be fetched), and [39], [40], [51], [61], which appear only in the reference triage. H-01 (cooling power ∝ T²) therefore rests on recollection of standard knowledge and carries Low confidence. The value ξNb = 6.7 nm from [32] is unverified.
- The calculations in F-02 (ζ term size and sign) and C-03 (heating-only T1 model) use the paper's own parameters and standard formulas. They were checked in Phase 7 but not by a person.
- All phases were run by one agent; no sub-agent tool was available, so Phase 7 was not done in a fresh context.
