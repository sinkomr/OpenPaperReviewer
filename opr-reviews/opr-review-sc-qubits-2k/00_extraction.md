# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Characterisation of Superconducting Qubits up to 2 K
- **Authors:** Songyuan Zhao, Valentino Seferai, Wridhdhisom Karar, Martin Weides
- **Affiliations as printed:** James Watt School of Engineering, University of Glasgow, United Kingdom; Quantcore Technologies Ltd., Glasgow, United Kingdom
- **Server:** arXiv, category quant-ph
- **Identifier:** arXiv:2611.40907
- **Version reviewed:** v1 (submitted 30 Nov 2026), the only version listed on the abstract page
- **Publicly available:** yes
- **Notices:** none found. The arXiv abstract page (https://arxiv.org/abs/2611.40907, opened 2026-12-12) lists one version, no comments field, no journal reference, no ancillary files and no withdrawal or correction notice.

## 2. Abstract (verbatim)

"Superconducting transmons are conventionally operated at millikelvin temperatures, motivating the development of Josephson-junction technologies with larger superconducting energy gaps. In this study, we fabricate Nb/Al/AlOx/Al/Nb multilayer transmons and investigate their microwave response between 50 mK and 2 K. Usadel-equation calculations using literature-based material parameters predict a proximity-enhanced gap in a 10 nm Al layer of approximately 85% of the bulk Nb value. At 50 mK, a device with an 8.755 GHz qubit transition exhibits energy-relaxation times of 1.5-2.5 µs and Ramsey dephasing times of 2.0-3.0 µs. Time-domain measurements track the evolution of these coherence times to 400 mK. Power-dependent resonator spectroscopy reveals an identifiable dispersive signature up to 2 K, albeit with substantial deterioration near the highest temperature. The dressed-resonance frequency shift and inverse quality-factor change exhibit Bose-Einstein-like temperature dependences, consistent with a driven open-system circuit-QED model. In contrast, an Al-based reference circuit measured in the same cryostat shows substantial degradation by 500 mK. These results establish the persistence of a coupled microwave response at elevated temperature."

(Sentences are numbered Abstract 1 to Abstract 9 in the registry's coverage table.)

## 3. Structure

| Section | Pages | Content |
|---|---|---|
| 1 Introduction | 2-4 | Motivation: hf/kBT, gap, dilution-refrigerator cooling power ∝ T²; prior Nb/Al multilayer qubits [5, 22, 23]; summary of results. |
| 2 Multilayer Qubit Design and Fabrication | 4-5 | In-situ Nb/Al/AlOx/Al/Nb stack, e-beam lithography, ICP etching, residual sidewall dielectric; nominal layer thicknesses; Fig. 1. |
| 3 Proximity Effect Modelling | 5-8 | Usadel equations, Kupriyanov-Lukichev boundary conditions, Table 1 parameters, Fig. 2; gap at 5 nm and 10 nm Al ≈ 92% and 85% of bulk Nb gap. |
| 4 Multilayer Qubit Characterisation | 9-11 | Setup, Table 2 (three qubits), Fig. 3 punchout, two-tone spectroscopy, T1, T2*; Fig. 4 T1 and T2* from 50 to 400 mK with model fits. |
| 5 Temperature Dependence of Dispersive Coupling | 12-17 | PID temperature control; Fig. 5 punchout at 50 mK, 1, 1.6, 2 K; Fig. 6 circle-fit frequency and 1/QL of decoupled (a) and dressed (b) resonances and QuTiP simulation (c); Bose-Einstein fit Eq. (7); third-order Hamiltonian Eqs. (8)-(9); Lindblad Eq. (10); QuTiP Hamiltonian Eq. (11). |
| 6 Comparison with Al Qubits | 17-18 | NPL-fabricated Al transmon; Fig. 7 punchout at 50, 100, 250, 500 mK. |
| 7 Conclusions | 18 | Restates results; thermal occupation at 2 K is substantial; need for higher-frequency circuits. |
| Supplementary Information S1-S5 | 19-23 | Cryostat wiring (Fig. S1), room-temperature setups (Fig. S2), QuTiP parameters (Table 3), pure-dephasing times (Fig. S3), Al reference qubit (Fig. S4). |
| References | 24-29 | 62 entries. |

## 4. Figures, tables and equations

- **Fig. 1:** optical and SEM micrographs of qubit island and junction (layers M1, M2, M3). Supports the device description only.
- **Table 1:** Usadel material parameters (Tc, σ, ξ0, ξ for Al and Nb), all from literature [25, 28, 31, 32]. Basis of the 85% gap prediction.
- **Fig. 2:** (a) Δ(x) and DOS at outer Al surface for Al thickness 1-40 nm; (b) DOS map vs Al thickness 1-100 nm with bulk gap lines (Δ_Nb = 1398 µeV, Δ_Al = 182 µeV) and 5 and 10 nm markers. Basis of the 92% / 85% values.
- **Fig. 3:** (a) punchout of Qubit 3's resonator at 50 mK (dressed 5.7717 GHz, bare 5.7735 GHz); (b) two-tone spectroscopy, peaks at 8.755, 8.690 (two-photon 0→2), 8.625 GHz; (c) T1 trace with fit 2.13 µs; (d) Ramsey trace with fit T2* = 2.79 µs. Basis of the 50 mK device parameters.
- **Table 2:** fr, fq, punchout shift, α, T1 and T2* ranges for three qubits at 50 mK, "observed ranges across five measurement runs".
- **Fig. 4:** T1 (a) and T2* (b) vs temperature, 50-450 mK for T1 and 50-400 mK for T2*, mean of five measurements with s.d. bars; two model curves each. Basis of the coherence-vs-temperature statements.
- **Fig. 5:** punchout maps at 50 mK, 1000, 1600 and 2000 mK. Sole evidence for a dispersive signature at 2 K.
- **Fig. 6:** (a) decoupled resonance Δf/f0 and Δ(1/QL), about 50 mK to 1.6 K; (b) dressed resonance Δf/f0 and Δ(1/QL), 50 mK to about 1.25 K, with Bose-Einstein fit (ffit = 9.3 GHz, R² = 0.991); (c) QuTiP simulation, 50 mK to about 1.3 K, ffit = 9.97 GHz, R² = 0.996. Basis of the Bose-Einstein and model-consistency claims.
- **Fig. 7:** Al reference resonator punchout at 50, 100, 250, 500 mK. Basis of the Al comparison.
- **Fig. S1, S2:** wiring and instrument schematics. **Table 3:** QuTiP parameters. **Fig. S3:** Tφ vs temperature with fits. **Fig. S4:** Al qubit punchout, spectroscopy, T1 = 14.8 µs, T2* = 6.3 µs.
- **Eqs. (1)-(6):** Usadel equation, Matsubara frequencies, self-consistency, DOS, boundary conditions. **Eq. (7):** fit function A/(exp(h ffit/kBT) − 1). **Eq. (8):** third-order dispersive Hamiltonian from [46]. **Eq. (9):** photon-number-dependent resonator frequency. **Eq. (10):** GKSL master equation and thermal collapse operators. **Eq. (11):** multilevel driven transmon-resonator Hamiltonian from [51].

## 5. Methods summary

- **Devices:** Nb/Al/AlOx/Al/Nb trilayer-junction transmons on sapphire, fabricated at the James Watt Nanofabrication Centre following Ref. [22]. Nominal thicknesses: 120 nm Nb (M1), 10 nm Al, AlOx 1-2 nm (static oxidation 2000 Pa, 60 min), 5 nm Al, 50 nm Nb (M2), 200 nm Nb wiring (M3). "All thicknesses in this section are nominal deposition values based on previous calibrations." No measured thickness, Tc, normal-state resistance or junction gap is reported. Resonator material is not stated explicitly. Residual sidewall dielectric was not fully removed.
- **Devices measured:** three resonator-qubit systems on a common feedline (Table 2); Qubit 1 tuneable. All temperature-dependent data are from Qubit 3. One chip, one cooldown is implied; the number of chips and cooldowns is not stated.
- **Al reference:** one Al/AlOx/Al transmon with Al resonator from NPL (fr ≈ 7.2885 GHz, fq ≈ 4.215 GHz).
- **Cryostat:** dilution refrigerator, mixing chamber held at 50 mK for "base"; 60 dB of input attenuation (20 dB at 3 K, 100 mK, 30 mK); isolator at 30 mK; HEMT at 3 K; no parametric amplifier; magnetic shield. No infrared filtering or sample-box details given. Temperature set by PID with a stage heater, plus 15 min settling. Thermometer type and calibration not stated.
- **Spectroscopy:** VNA S21, punchout vs probe power; powers quoted at the instrument output. Dressed resonance taken at −60 dBm (stated to correspond to 4-8 photons; derivation not given) and decoupled at 0 dBm.
- **Time domain:** AWG + IQ up/down-conversion, heterodyne readout, 4096 or 8192 shots per point; T1 from exponential decay after π pulse, T2* from Ramsey fringes. Ramsey detuning, π-pulse calibration and readout fidelity not stated. Five measurements per temperature point.
- **Analysis:** circle fit of Probst et al. [44] for fr and QL; Eq. (7) least-squares fits with R²; no parameter uncertainties given. Fig. 4 model fits: parameters not reported.
- **Simulation:** QuTiP steady state of Eq. (11) plus thermal collapse operators, Nq = 8, Nr = 12, drive 0.01 photons, parameters of Table 3; simulated S21 circle-fitted as for data.
- **Usadel:** single 120 nm Nb / variable Al bilayer, 50 mK, "clean" interface; the value of RB used is not stated.

## 6. Supplementary material

Supplementary Information S1-S5 is included at the end of the PDF (pp. 19-23). The arXiv page lists no ancillary files. Every supplementary item the text refers to (Figs. S1-S4, Table 3, Secs. S1-S5) is present. Nothing referred to is missing.

## 7. Data and code availability

No data-availability or code-availability statement. The circle-fit algorithm is said to be available in the open-source Qkit repository [60]. The Usadel solver is "the numerical Usadel-equation framework from Ref. [25]"; no code is linked. QuTiP script not provided.

## 8. Headline claims

| # | Claim (short) | Location | Tier |
|---|---|---|---|
| H1 | Usadel calculations predict a gap in 10 nm Al ≈ 85% of bulk Nb | Abstract; Sec. 3; Conclusions | 2 |
| H2 | At 50 mK, 8.755 GHz qubit with T1 1.5-2.5 µs and T2* 2.0-3.0 µs | Abstract; Sec. 4; Table 2 | 1 |
| H3 | Coherence times tracked to 400 mK | Abstract; Fig. 4 | 1 |
| H4 | Identifiable dispersive signature up to 2 K | Abstract; Fig. 5 | 2 |
| H5 | Dressed shift and Δ(1/QL) are Bose-Einstein-like | Abstract; Fig. 6b | 2 |
| H6 | Consistent with a driven open-system circuit-QED model | Abstract; Fig. 6c | 2 |
| H7 | Al reference degrades substantially by 500 mK | Abstract; Fig. 7 | 1 |
| H8 | Persistence of a coupled microwave response at elevated temperature | Abstract last sentence | 2 |
| H9 | Multilayer transmons sustain dispersive coupling far beyond Al devices, promising for scalable architectures | Sec. 1 end; Sec. 6 | 2 |
| H10 | Central novelty: quantitative characterisation of the dispersive response up to 2 K | Sec. 4 | 2 |

## 9. Open questions

- Q-1. Fig. 6b data stop at about 1.25 K; is any quantitative (circle-fit) dressed-resonance value reported between 1.25 K and 2 K?
- Q-2. What are the fitted parameters and their uncertainties for every curve in Fig. 4 (including the effective gap in the quasiparticle model)? With a gap near 85% of Nb's, the thermal quasiparticle density below 0.5 K should be negligible.
- Q-3. Can the analytic argument via the third-order term ζ (Eq. 9) account quantitatively for the measured shift, given Table 3 parameters?
- Q-4. Is the visual overlap of Δf/f0 and Δ(1/QL) in Figs. 6b and 6c a result of the choice of independent right-hand axes? Do simulated and measured Δ(1/QL)/(Δf/f0) ratios agree?
- Q-5. What is the uncertainty on ffit = 9.3 GHz, and how well does the fit discriminate between fq and fr, given R² = 0.985 with ffit fixed at fr?
- Q-6. How was the "4-8 photons" occupancy at −60 dBm derived? Why does the simulation use 0.01 photons?
- Q-7. Which thermometer reads the mixing-chamber temperature, calibrated over what range, and is the chip at that temperature up to 2 K?
- Q-8. The Al reference differs in qubit frequency (4.2 vs 8.8 GHz), resonator frequency and material (Al resonator), and fabricator. Which of these drives its degradation by 500 mK?
- Q-9. Fig. 4a shows T1 points to 450 mK, while the text says 50-400 mK.
- Q-10. Was the junction gap or Tc of the multilayer measured (for example an I-V or a resistive Tc)?
- Q-11. Reference [13] gives author "Waele, A.T.A.M.", JLTP 164, 179-204 (2011), but its DOI resolves to a different paper (Wikus and Niinikoski, JLTP 158, 901, 2010).
- Q-12. Is the qubit's residual excited-state population at 50 mK measured? It enters the baseline of the Bose-Einstein fit.
- No text addressed to a reviewer or an AI system was found.

## 10. Summary

The authors fabricate transmon qubits whose Josephson junctions are Nb/Al/AlOx/Al/Nb stacks, in which thin Al layers borrow superconductivity from thick Nb. Calculations predict that the 10 nm Al layer has a gap about 85% of niobium's. At 50 mK one qubit (8.755 GHz) has T1 ≈ 2 µs and T2* ≈ 2.5 µs, which decrease up to 400 mK. Power sweeps of the readout resonator still show a qubit-induced (dispersive) shift at 1, 1.6 and, faintly, 2 K. The dressed resonator's frequency shift and extra loss up to about 1.25 K follow a Bose-Einstein curve with a characteristic frequency near the qubit's, which an open-system circuit-QED simulation also reproduces. An aluminium reference qubit loses its dispersive response by 500 mK. The authors conclude that a coupled response persists to elevated temperatures.
