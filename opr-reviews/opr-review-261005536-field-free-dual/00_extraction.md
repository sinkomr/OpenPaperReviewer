# Phase 0: Intake and extraction

Intake: standard review, stated in the request ("do a standard review, do not wait for answers"); no question asked, no concerns.

## 1. Bibliographic header

- **Title:** Field-free dual superconducting diode via photon-assisted interference
- **Authors (as printed):** Laura Borgongino, Rubén Seoane Souto, José Luis del Olmo, Ramón Aguado, Alessandro Crippa, Francesco Giazotto, Elia Strambini
- **Affiliations (as printed):** Istituto Nanoscienze-CNR, NEST-SNS, Pisa, Italy; Instituto de Ciencia de Materiales de Madrid (ICMM), CSIC, Madrid, Spain; Quantum Advanced Research Center (QuARC), CSIC, Madrid, Spain
- **Venue:** arXiv preprint, cond-mat.supr-con
- **Identifier:** arXiv:2610.05536
- **Version reviewed:** v1 (submitted 4 Oct 2026)
- **Public:** yes
- **Notices:** the arXiv abstract page (https://arxiv.org/abs/2610.05536, opened 2026-12-13) lists only v1, no ancillary files, and no correction, expression of concern or withdrawal.

## 2. Abstract (verbatim)

"Non-reciprocal transport underpins key functionalities in signal processing and logic; however, conventional semiconductor diodes exhibit markedly reduced performance at sub-Kelvin temperatures. As cryogenic electronics and quantum technologies continue to scale, there is increasing demand for diode operation compatible with low-temperature and low-dissipation conditions [1]. This need has driven the development of alternatives to p–n junctions that rely on nonreciprocal electron transport mechanisms efficient in the deep-cryogenic regime. Superconducting devices constitute a natural low-loss platform, yet most existing superconducting diodes are restricted to either Cooper-pair[2, 3] or quasiparticle transport [4]. Consequently, they often require complex material stacks, deliberately asymmetric device geometries, or external magnetic fields. No single, geometrically symmetric junction has yet integrated rectification across both transport channels to achieve vanishing resistance under forward bias alongside strongly suppressed conduction under reverse bias. Here, we demonstrate a dynamically reconfigurable dual-function superconducting diode based on a conventional Al/AlOx/Al tunnel junction. By breaking spatiotemporal symmetry via microwave biharmonic driving, we exploit multi-tone photon-assisted tunneling to independently control dissipationless (Cooper-pair) and dissipative (quasiparticle) transport channels within the same device. Varying the microwave drive amplitude induces a transition from a supercurrent diode to an ideal quasiparticle diode, achieving rectification efficiencies exceeding those of conventional Schottky diodes and contemporary superconducting diodes, while the relative phase between harmonics deterministically reverses the diode polarity. We further demonstrate AC signal rectification under both current-bias and voltage-bias configurations. Finally, we implement a proof-of-concept "absolute diode" that combines zero forward resistance with strongly suppressed reverse conduction. This tunable approach provides a versatile building block for low-power cryogenic electronic architectures."

## 3. Structure

| Section | Location | Content |
|---|---|---|
| Abstract | p. 1–2 | Motivation, device, results summary |
| Introduction (untitled) | p. 2 | Quasiparticle, supercurrent and "absolute" diode concepts; SIS junction as platform |
| Diode implementation and Operating Mechanism | p. 3–4 | Photon-assisted tunneling, biharmonic drive Eq. 1, device parameters |
| Quasiparticle biharmonic tunnel diode | p. 5–6 | QP diode at B = 17 mT, Schottky comparison, efficiency, extended Tien-Gordon model (Eqs. 2–4) |
| Superconducting biharmonic tunnel diode | p. 6–7 | Supercurrent diode at B = 0, ηS vs θ, intermediate dissipative branch, RSJ simulation |
| AC rectification and Absolute diode regimes | p. 7–9 | Low-frequency rectification in QP, supercurrent and hysteretic "absolute" regimes |
| Conclusions | p. 9 | Summary and applications |
| Methods | p. 9–10 | Fabrication, setup |
| Data/code availability, acknowledgments, contributions | p. 10 | |
| Extended Data Figs. 5–8 | p. 11–14 | Full I–V and Fraunhofer; single-tone I–V; QP rectifier at 101 Hz; Device 2 |
| Supplementary Information Sections 1–7 | p. 15–27 | Junction parameters; QP diode at B = 0; Vac calibration; waveform asymmetry; extended Tien-Gordon derivation; Von/VBD semiclassics; RSJ model |
| References | p. 28–31 | 31 entries (numbering irregular: [32] listed twice, no [26]) |

## 4. Figures, tables and numbered equations

- **Fig. 1** a–c concept sketches of QP, supercurrent and absolute diodes; d schematic biharmonic irradiation; e false-colour SEM and four-wire setup; f undriven I–V at B = 0 (Isw ≈ 1.6 µA, RN ≈ 160 Ω) and B = 17 mT (supercurrent suppressed). Basis of device characterisation.
- **Fig. 2** QP diode at B = 17 mT, f = 1.405 GHz + 2.810 GHz: a,b I–V at Vac = 0.03, 1.05, 2.10 Δ/e for θ = ±π/2 (polarity reversal); c ideal QP diode trace (θ = −π/2) vs Schottky-diode fit (n = 3.1, IS = 14.2 nA) and extended Tien-Gordon model; d ηQP(V) vs ηp-n and model, inset to 400 µV shows η falling to ~0 above ~120 µV; e energy diagrams. Basis of QP-diode, Schottky-comparison and model-agreement claims.
- **Fig. 3** supercurrent diode at B = 0: a,b current-biased I–V at Vac = 0.03, 0.07, 0.13 Δ/e for θ = ±π/2; c ηS vs θ at Vac ≈ 0.12 Δ/e (13 points, peaks of ±100% only at θ = ±π/2, ~±50% at neighbouring points; shape is peaked, not sinusoidal); d,e high-resolution I–V in the ideal regime (reverse branch with finite slope R ≈ 0.15 RN from I = 0); f modified RSJ simulation. Basis of supercurrent-diode claims.
- **Fig. 4** at T ≈ 100 mK: a QP half-wave current rectification of ±10 µV, 61 Hz voltage bias (θ = ±π/2); b supercurrent half-wave voltage rectification of ±0.45 µA, 10 Hz current bias; c hysteretic I–V (Isw ≈ 450 nA, Ir ≈ 50 nA) and square-wave output clipped at ~±380 µV. Basis of AC-rectification and "absolute diode" claims.
- **Ext. Fig. 5** a full I–V at B = 0 with switching/retrapping; b Fraunhofer pattern, minimum at 17 mT.
- **Ext. Fig. 6** single-tone (2.81 GHz) I–V at several Vac (reciprocal).
- **Ext. Fig. 7** QP rectification at 101 Hz.
- **Ext. Fig. 8** Device 2 (A ≈ 2 µm², RN ≈ 813 Ω): I–V, driven I–V (legend Vac = 0.002–0.012 Δ/e), QP diode at Vac = 2.1 Δ/e, rectification at 61 Hz. Basis of reproducibility claim.
- **Supp. Fig. 9** QP diode at B = 0, Vac = 2.10 Δ/e. Basis of "field-free" QP operation.
- **Supp. Fig. 10** Vac calibration: a dI/dV map vs √Pmw at 1.405 GHz (Device 1, B = 17 mT); b same at 2.81 GHz on Device 3 (not the main device); c,d photon-assisted steps at 2.81 GHz with ΔV ≈ hf/e = 11.62 µV.
- **Supp. Fig. 11** model densities of states (undriven, single-tone, biharmonic).
- **Supp. Fig. 12** extended Tien-Gordon I–V and η with Gaussian smoothing; parameters Δ = 190 µeV, T = 200 mK, RN = 155 Ω, f = 1.4 GHz, "V1 = 291 mV, and V2 = 58 mV"; axes labelled eV/Δ and I (Δ/eRN).
- **Supp. Fig. 13** pathway diagrams for n = ±1.
- **Supp. Fig. 14** modified RSJ circuit and simulated I–V for RN/RS = 1–20.
- **Table 1** junction parameters (A = 16 µm², RN = 160 Ω, RN·A = 2560 Ω·µm², Rsubgap = 0.5 MΩ, Δ = 189 µeV, Γ ≈ 0.02Δ, Isw = 1.6 µA, Ir = 50 nA, C ≈ 1.6 pF, βC ≈ 200, ωp/2π ≈ 23 GHz).
- **Equations:** (1) biharmonic drive; (2) ηQP; (3) Tien-Gordon sum; (4) biharmonic pn; (5) ηS; (6)–(8) RN·A, C, βC; (9)–(11) Vac calibration; (12)–(15) waveform asymmetry, optimum k = 0.5, |A| = 1/3; (16)–(21) tunnelling current, photon-dressed DOS; (22)–(32) derivation of Qn; (33)–(38) incoherent/interference decomposition; (39) Gaussian broadening; (40)–(42) lowest-order pathways at θ = −π/2; (43)–(46) semiclassical Von and VBD (VBD = Δ/e ≈ 190 µV at the ideal condition); (47)–(50) RSJ model.

## 5. Methods summary

- **Samples:** Device 1: Al/AlOx/Al junction on Si by double-angle shadow evaporation, two 30 nm Al electrodes at ±25°, 1 Å/s, overlap A ≈ 16 µm², in-situ thermal oxidation; Methods give "specific resistance R□ ≈ 10 kΩ·µm²" while SI Eq. 6 gives RN·A ≈ 2560 Ω·µm². Device 2 (A ≈ 2 µm², RN ≈ 813 Ω) and Device 3 (A = 11.6 µm², RN ≈ 700 Ω) appear only in Extended/Supplementary figures. Oxidation pressure/time not stated.
- **Measurement:** 4-wire DC transport at 80 mK (Fig. 4 at ~100 mK) in a Leiden Cryogenics dilution refrigerator with superconducting magnet; Keithley 2600 SMU; DL Instruments 1201 preamplifier (gain 10³); Agilent 34401A. Current- vs voltage-bias configuration for each figure is indicated only partly (Fig. 2 voltage bias implied; Fig. 3 current bias). Filtering and lead resistances not stated.
- **Microwave drive:** two synchronized signal generators combined by a "2–10 GHz power splitter" (the 1.405 GHz tone is below that band), attenuated, delivered by an open-ended coax near the sample. How the relative phase θ at the junction is determined or calibrated is not stated. Amplitude calibration (SI Sec. 3) from closing of the subgap window vs √Pmw; one threshold constant "P*mw = 0.23 W" quoted; the calibration at 2f is shown on Device 3, not Device 1. V1 = 2V2 fixed "to maximize waveform asymmetry".
- **AC rectification:** function generator inputs at 10, 61, 101 Hz; Femto current amplifier / DL 1201; Tektronix TDS 6604 oscilloscope, averaged over 500 traces.
- **Magnetic field:** QP diode main data at the first Fraunhofer minimum, B = 17 mT (in-plane); supercurrent and SI Fig. 9 at B = 0.
- **Statistics:** no repeated-sweep statistics, switching-current distributions or uncertainties are given for any quantity; single traces shown.
- **Modelling:** extended Tien-Gordon with Dynes broadening and Gaussian voltage smoothing σ = 3 µV (fit parameters in Supp. Fig. 12 differ from experimental settings: T = 200 mK, V2/V1 = 0.2); modified RSJ model with source resistance RS (Fig. 3f caption RS = 0.05, Supp. Fig. 14 caption Rs = 2).

## 6. Supplementary material

Extended Data and Supplementary Information Sections 1–7 are included in the PDF. No ancillary files on arXiv. All supplementary items referred to in the main text are present. Raw data are not supplied.

## 7. Data and code availability

"All data supporting the findings of this study are available from the corresponding authors upon request." "Codes are available from the corresponding authors upon request."

## 8. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | A conventional, geometrically symmetric Al/AlOx/Al junction under biharmonic drive operates as a dual (Cooper-pair and quasiparticle) diode | Abstract; p. 2; Conclusions | 2 |
| H2 | Operation is field-free | Title; Conclusions | 2 |
| H3 | Ideal quasiparticle diode (ηQP ≈ 1) in a finite voltage window | Abstract; p. 5; Fig. 2 | 2 |
| H4 | Ideal supercurrent diode, ηS ≈ 1 at Vac ≈ 0.13 Δ/e | Abstract; p. 6; Fig. 3 | 2 |
| H5 | Relative phase θ deterministically reverses polarity; QP and supercurrent polarities are opposite | Abstract; p. 5–6 | 2 |
| H6 | Rectification efficiencies exceed Schottky diodes and contemporary superconducting diodes | Abstract; p. 6; Conclusions | 3 |
| H7 | The mechanism is multi-photon quantum interference (photon-assisted interference), captured by an extended Tien-Gordon model | Title; p. 5–6; SI 5 | 2 |
| H8 | AC rectification under current and voltage bias | Abstract; Fig. 4 | 2 |
| H9 | Proof-of-concept "absolute diode": zero forward resistance with strongly suppressed reverse conduction | Abstract; Fig. 4c | 3 |
| H10 | No single symmetric junction has previously integrated rectification across both channels (novelty) | Abstract | 2 |
| H11 | Compatibility with transmon/RSFQ architectures; field-free operation eliminates flux-induced dephasing | Conclusions | 2 |

## 9. Open questions

- Q-1. How is the relative phase θ at the junction determined, given different line dispersion at f and 2f? Is θ = 0 defined from the device response itself?
- Q-2. The main text states the ideal QP diode occurs at max|Vdrive| = 2Δ/e, which with V1 = 2V2 implies V1 ≈ 1.33 Δ/e; the figures label the ideal condition Vac = 2.10 Δ/e; the model fit uses V1 = 291 µV ≈ 1.54 Δ/e and V2/V1 = 0.2. Which is the actual drive?
- Q-3. Main text gives VBD ≈ 100 µV; SI Eq. 46 predicts |VBD| = Δ/e ≈ 190 µV for the same condition. Which applies?
- Q-4. Is the amplitude calibration at 2f performed on Device 1? Supp. Fig. 10b is on Device 3. Is P*mw = 0.23 W consistent with Supp. Fig. 10a, where the subgap closes at √Pmw ≈ 0.23 √W?
- Q-5. Is ηS vs θ (Fig. 3c) sinusoidal as stated? The plotted points peak sharply at ±π/2.
- Q-6. The Schottky comparison uses a model p–n efficiency with n = 3.1 fitted to the SIS forward branch at 80 mK; no real semiconductor diode is measured. What does "exceeding Schottky diodes" mean quantitatively?
- Q-7. Where is the quantitative comparison with "contemporary superconducting diodes"?
- Q-8. In the "absolute diode" current-bias experiment, the source imposes the reverse current; in what sense is reverse conduction "strongly suppressed"?
- Q-9. With hf ≈ 5.8 µeV ≪ Δ and α1 = eV1/hf ≈ 40–50 in the QP regime, does the data distinguish quantum interference from classical adiabatic rectification of an asymmetric waveform (SI Sec. 6 itself gives the classical picture)?
- Q-10. Supp. Fig. 12 parameters "V1 = 291 mV, V2 = 58 mV" and axes (eV/Δ to ±0.15; I up to 300 Δ/eRN) seem mislabelled relative to the data in µV and µA.
- Q-11. Plasma frequency: sqrt(2eIc/ħC)/2π with Ic = 1.6 µA, C = 1.6 pF gives ≈ 8.8 GHz, not 23 GHz.
- Q-12. Predicted Ir ≈ 144 nA is called "consistent with" measured 50 nA (factor ~3).
- Q-13. Methods "R□ ≈ 10 kΩ·µm²" vs SI "RN A ≈ 2560 Ω·µm²".
- Q-14. RSJ parameters differ between Fig. 3f (RS = 0.05) and Supp. Fig. 14 (Rs = 2).
- Q-15. Frequency independence of rectification is inferred from two bias frequencies (61 and 101 Hz); reproducibility from one additional device.
- Q-16. No switching-current statistics, error bars or repeated sweeps are given for ηS ≈ 1 or ηQP ≈ 1.
- Q-17. Is microwave heating at the large drive powers used for the QP diode (Vac ≈ 2Δ/e) assessed? The model uses T = 200 mK vs 80 mK bath.
- Q-18. Reference list numbering is irregular (no [26]; [32] appears twice); refs [15] and [19] lack identifiers.
- No text addressed to reviewers or AI systems was found.

## 10. Summary

The paper reports that a single, ordinary aluminium tunnel junction, irradiated with two phase-locked microwave tones (f and 2f), behaves as a diode. At large drive and with the supercurrent suppressed by a magnetic field (and also at zero field), the quasiparticle current flows in one voltage direction and is suppressed in the other over a ~100 µV window, with near-unit efficiency. At weak drive and zero field, the switching supercurrent becomes one-directional (efficiency near 1). Changing the phase between the tones flips the direction. The authors show low-frequency AC rectification in both regimes and a hysteretic "absolute diode" mode producing square-wave output clipped at 2Δ/e. They attribute the effect to interference between multi-photon tunnelling pathways, modelled by an extended Tien-Gordon theory and an RSJ simulation, and propose uses in cryogenic electronics.
