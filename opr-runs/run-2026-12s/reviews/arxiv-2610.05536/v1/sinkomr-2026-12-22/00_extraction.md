# Extraction

## 1. Bibliographic header

- Title: Field-free dual superconducting diode via photon-assisted interference
- Authors as printed: Laura Borgongino, Rubén Seoane Souto, José Luis del Olmo, Ramón Aguado, Alessandro Crippa, Francesco Giazotto, Elia Strambini
- Server: arXiv, cond-mat.supr-con; identifier arXiv:2610.05536, version v1 (4 Oct 2026); public. 31 pages.
- Notices: the abstract page (https://arxiv.org/abs/2610.05536v1) shows one version, no withdrawal or correction and no ancillary files.

## 2. Abstract (PDF, verbatim)

"Non-reciprocal transport underpins key functionalities in signal processing and logic; however, conventional semiconductor diodes exhibit markedly reduced performance at sub-Kelvin temperatures. As cryogenic electronics and quantum technologies continue to scale, there is increasing demand for diode operation compatible with low-temperature and low-dissipation conditions [1]. This need has driven the development of alternatives to p–n junctions that rely on non-reciprocal electron transport mechanisms efficient in the deep-cryogenic regime. Superconducting devices constitute a natural low-loss platform, yet most existing superconducting diodes are restricted to either Cooper-pair[2, 3] or quasiparticle transport [4]. Consequently, they often require complex material stacks, deliberately asymmetric device geometries, or external magnetic fields. No single, geometrically symmetric junction has yet integrated rectification across both transport channels to achieve vanishing resistance under forward bias alongside strongly suppressed conduction under reverse bias. Here, we demonstrate a dynamically reconfigurable dual-function superconducting diode based on a conventional Al/AlOx/Al tunnel junction. By breaking spatiotemporal symmetry via microwave biharmonic driving, we exploit multi-tone photon-assisted tunneling to independently control dissipationless (Cooper-pair) and dissipative (quasiparticle) transport channels within the same device. Varying the microwave drive amplitude induces a transition from a supercurrent diode to an ideal quasiparticle diode, achieving rectification efficiencies exceeding those of conventional Schottky diodes and contemporary superconducting diodes, while the relative phase between harmonics deterministically reverses the diode polarity. We further demonstrate AC signal rectification under both current-bias and voltage-bias configurations. Finally, we implement a proof-of-concept “absolute diode” that combines zero forward resistance with strongly suppressed reverse conduction. This tunable approach provides a versatile building block for low-power cryogenic electronic architectures."

The listing abstract differs in small ways: it says "reduced performance" (no "markedly"), "asymmetric geometries" without "deliberately", "Via microwave biharmonic driving" in place of "By breaking spatiotemporal symmetry via microwave biharmonic driving", and drops "(Cooper-pair)" and "(quasiparticle)".

## 3. Figures, tables, equations

- Fig. 1 (p.3): concepts, SEM of Device 1, undriven I–V at 0 and 17 mT. Isw ≈ 1.6 µA, RN ≈ 160 Ω.
- Fig. 2 (p.4): quasiparticle diode, B = 17 mT, T ≈ 80 mK, f = 1.405 GHz. a, b: I–V at Vac = 0.03, 1.05, 2.10 Δ/e, θ = ±π/2; at 2.10 the current is zero at V = 0 (within the line width). c: θ = −π/2 trace with "Schottky diode" curve (n = 3.1, IS = 14.2 nA) and "Numerical fit"; data reach −0.05 µA at V ≈ −150 ± 10 µV and +0.05 µA at V ≈ +35 ± 5 µV. d: η_QP ≈ 1 from about 17 µV; inset falls from 1 above about 130 µV. Legend of c: "Numerical fit".
- Fig. 3 (p.7): supercurrent diode, B = 0. a, b: I–V at Vac = 0.03, 0.07, 0.13 Δ/e. c: η_S vs θ; points (read ± 3%): 0 at −π, −40 at −5π/6, −52 at −2π/3, −100 at −π/2, −50 at −π/3, −5 at −π/6, 0 at 0, +6 at π/6, +46 at π/3, +100 at π/2, +32 at 2π/3, +6 at 5π/6, 0 at π. d, e: resistive branch from near zero current up to 0.44–0.48 µA, voltage up to about 12 µV. f: RSJ simulation, RS = 0.05.
- Fig. 4 (p.8): AC rectification, T ≈ 100 mK. a: ±10 µV, 61 Hz. b: ±0.43 µA, 10 Hz, output about 11 µV. c left: hysteretic I–V, θ = π/2: in reverse the current rises to −0.45 µA at V ≈ −7 µV, then the voltage jumps to about −365 µV. c right: ±0.47 µA, 10 Hz, pulses of about 370 µV occupying about a quarter of each period.
- Ext. Data Fig. 5 (p.11): switching/retrapping at 0 field; Fraunhofer pattern. Fig. 6 (p.12): single tone 2.81 GHz, symmetric. Fig. 7 (p.13): 101 Hz rectification. Fig. 8 (p.14): Device 2 (2 µm², RN ≈ 813 Ω, Isw ≈ 56 nA); in c the θ = π/2 (cyan) trace conducts for V < 0; in d the cyan output is positive when Vbias is negative.
- Suppl. Fig. 9 (p.16): quasiparticle diode at B = 0. Fig. 10 (p.17): dI/dV vs √Pmw: a at 1.405 GHz on Device 1, gap closes at √Pmw ≈ 0.235 √W; b at 2.81 GHz on Device 3, closes near 0.135 ± 0.01 √W. Fig. 11: dressed DOS. Fig. 12: model curves, "Parameters: ∆ = 190 µeV, T = 200 mK, RN = 155 Ω, f = 1.4 GHz, V1 = 291 mV, and V2 = 58 mV". Fig. 13: pathways. Fig. 14 (p.27): RSJ circuit and simulation, caption "V1 = 2V2 = Ic /3 ... Rs =2".
- Table 1 (p.15): A = 16 µm², RN A = 2560 Ω µm², Rsubgap 0.5 MΩ, Δ 189 µeV, Γ ≈ 0.02Δ, C ≈ 1.6 pF, βC ≈ 200, ωp/2π ≈ 23 GHz.
- Equations: (1) drive; (3)–(4) biharmonic Tien-Gordon; (9)–(11) calibration, P*mw stated as 0.23 W; (12)–(15) waveform asymmetry; (16)–(39) model; (43)–(46) turn-on/breakdown, giving V1 = 4Δ/3e ≈ 253 µV and |VBD| ≈ 190 µV; (47)–(50) RSJ with no capacitance.

## 4. Methods

- Samples: Device 1 (main text, 16 µm²), Device 2 (2 µm², Ext. Data Fig. 8), Device 3 (11.6 µm², RN ≈ 700 Ω, only Suppl. Fig. 10b). Methods describes one junction.
- Fabrication: double-angle shadow evaporation, 30 nm Al, ±25°, "R□ ≈ 10 kΩ · µm2" (p.9).
- Measurement: 4-wire, dilution fridge at 80 mK, Keithley 2600, DL 1201 preamplifier, two synchronized generators, 2–10 GHz splitter, open coax antenna. AC traces averaged over 500 traces.
- Unstated: how the relative phase θ at the junction was set or calibrated; how V2 at the junction was calibrated on Device 1; voltage criterion for switching current; number of switching events or repeats; uncertainties; sweep rates; whether the 2–10 GHz splitter's out-of-band response at 1.405 GHz was accounted for; fit procedure for the "Numerical fit".

## 5. Supplementary material

Supplied within the PDF (Extended Data Figs. 5–8, SI sections 1–7). Nothing referred to is missing.

## 6. Data and code

"available from the corresponding authors upon request" (p.10).

## 7. Headline claims

1. Dual-function diode in one Al/AlOx/Al junction (abstract; tier 2).
2. Mechanism: multi-photon quantum interference (title, conclusions; tier 2).
3. Independent control of the two channels (abstract; tier 2).
4. Amplitude induces supercurrent to quasiparticle diode transition (abstract; tier 2).
5. Efficiencies exceed Schottky and contemporary superconducting diodes (abstract; tier 3).
6. Phase reverses polarity (abstract; tier 1).
7. Ideal supercurrent diode, ηS ≈ 1 (conclusions; tier 2).
8. AC rectification in both bias configurations (abstract; tier 1).
9. Absolute diode (abstract; tier 3).
10. Building block for low-power cryogenic electronics (abstract; tier 2).

## 8. Open questions

- Q-1: Is Vac = V1 = 2V2 = 2.1Δ/e compatible with zero current at zero bias (peak 3.15Δ/e)? (p.4)
- Q-2: Which of VBD ≈ 100 µV (p.5), ≈ 190 µV (p.26) and the plotted ≈ 150 µV is right?
- Q-3: Do the SI model parameters (p.24) match the experiment's?
- Q-4: Do Eqs. (3)–(4) give the same polarity as the quasi-static waveform argument of SI 6?
- Q-5: Is quantum interference needed when hf/e ≈ 5.8 µV?
- Q-6: Is η_S vs θ sinusoidal (p.7)?
- Q-7: Is reverse conduction suppressed in Fig. 4c (p.8)?
- Q-8: R□ 10 kΩ µm² (p.9) vs RN A 2560 Ω µm² (p.15)?
- Q-9: Is Ir = 144 nA "consistent" with 50 nA (p.15)? Is ωp/2π = 23 GHz right?
- Q-10: How was θ calibrated, and V2 at the junction?
- Q-11: Why does Fig. 8d have the opposite sign to Fig. 8c?
- Q-12: Why is single-tone experimental Ext. Data Fig. 6 cited as an RSJ simulation (p.7)?
- Q-13: Which semiconductor diode was measured?
