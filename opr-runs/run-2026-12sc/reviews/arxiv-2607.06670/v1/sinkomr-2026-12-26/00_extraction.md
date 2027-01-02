# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Localized Thermometry via Dayem Bridges Integrated on Superconducting Qubit Chips
- **Authors (as printed):** Ella O. Lachman, Dave P. Pappas, Jayss Marshall, Josh Y. Mutus
- **Venue:** arXiv preprint (quant-ph; also cond-mat.mes-hall, cond-mat.supr-con)
- **Identifier:** arXiv:2607.06670
- **Version reviewed:** v1, submitted 7 July 2026 (the PDF is dated 9 July 2026)
- **Public:** yes
- **Notices:** none on the arXiv abstract page (https://arxiv.org/abs/2607.06670v1, opened in this run): no withdrawal or erratum, no ancillary files listed. The listing comment reads "18 pages, 5 figures"; the PDF reviewed has 7 pages.

## 2. Abstract (verbatim, from the PDF)

"Accurate knowledge of the on-chip temperature is essential for understanding and optimizing the performance of superconducting qubits, yet direct thermometry at millikelvin temperatures remains challenging. While qubits themselves are sensitive to the temperature of their environment, other factors may affect the qubits' effective temperature, and using them as thermometers with any accuracy requires specialized measurement protocols and qubit designs, limiting their practicality for routine diagnostics and adding complex infrastructure to any hardware testing apparatus. Here we demonstrate a complementary on-chip thermometry method based on superconducting Dayem bridges that are integrated on the same chip as transmon qubits. By extracting the critical current of the Dayem bridge from I-V measurements, we obtain a local, quantitative measure of the chip temperature without the need for microwave calibration or qubit-specific control sequences. To demonstrate the utility of the Dayem bridges as thermometers, we fabricate them in-situ with qubits on the same chip, calibrate the Dayem bridge critical current as a function of temperature, and characterize its resolution and stability at cryogenic temperatures. We additionally perform simultaneous measurements of the Dayem bridge thermometer and qubit excited-state population, and show agreement over the relevant temperature range, validating the method against established qubit thermometry. Furthermore, we correlate the independently measured chip temperature with qubit energy relaxation and dephasing times, demonstrating the utility of this approach for diagnosing temperature-dependent decoherence mechanisms. These results establish integrated Dayem bridges as a simple, non-invasive, and scalable tool for cryogenic hardware development, and on-chip thermometry in superconducting quantum circuits."

The listing abstract differs only typographically ("on chip", "qubits`").

## 3. Figures, tables, equations

No tables. One numbered equation.

- **Eq. 1 (p. 2):** Ic(T) = Ic(0)[1 − (T/Tc)^2]^(3/2), called "the Bardeen relation" for "a short superconducting weak link".
- **Fig. 1 (p. 2):** (a) photograph of the fridge and package; (b) chip image, 3 bridges (teal) at the left edge, qubits (yellow); (c) Eq. 1 and its derivative, maximum slope at T/Tc = 0.707.
- **Fig. 2 (p. 4):** (a) ΔI_SSAA vs I_in at 60, 75, 85, 90 mK with Ic = 19.7, 17.7, 15.4, 14.1 µA. Sweeps end at 22.48 µA with 89–90 points; all four Ic values are multiples of 25/99 = 0.2525 µA (from the vector coordinates). (b) Ic vs T_MXC with Eq. 1 at Tc = 166 mK, Ic(0) = 23.34 µA (not a fit). Points (vector coordinates, ±0.02 µA), three nearly coincident per temperature: 15 and 30 mK 20.96 µA; 45 mK 20.71; 60 mK 19.70; 75 mK 17.4–17.7; 85 mK 15.40; 90 mK 14.1–14.4; 95 mK 13.13; 100 mK 11.87; 105 mK 10.61; 120 mK 7.68. Which of the three thermometers is shown is not stated; inverting Eq. 1 on these points gives the Thermometer 3 values of Figs. 3 and 4. Inset: resistance of a "similar device" at 10 nA; plateau about 170 Ω, midpoint 166 mK, 10–90 % from about 115 to 225 mK (read ±10 mK); R ≈ 20 ± 10 Ω at 120 mK.
- **Fig. 2c (p. 4):** Ic over 28 min, 25 readings, "~80 mK" in the panel title. 23 readings at 16.667 µA and 2 at 16.919 µA (one sweep step apart; 74.44 and 72.93 mK by Eq. 1). One thermometer of three, not named.
- **Fig. 3 (p. 5):** box plots of T1 and T2 Ramsey (10 qubits) and T_inferred (3 thermometers) vs T_MXC. T2 medians: about 11.0 µs at 15 mK and 1.8 µs at 150 mK (text: 11.5 and 1.8), about 8.6, 8.1, 6.5, 6.3, 5.3, 4.4, 4.0, 4.2, 3.0, 2.2, 1.9 µs at 30–135 mK (±0.2). T1 medians roughly 27, 24, 24, 29, 24, 20, 12, 22, 25, 21, 19, 26, 15 µs (±1) at 15–150 mK, with wide overlapping boxes.
- **Fig. 4 (p. 5):** T_inferred (3 thermometers) and qubit T_eff (2 qubits, box plots) vs T_MXC, dashed identity line. Values from vector coordinates (mK, ±0.3):

| T_MXC | Th.1 | Th.2 | Th.3 | Qubit T_eff median |
|---|---|---|---|---|
| 15 | 48.9 | 48.2 | 43.7 | 16.1 |
| 30 | 46.7 | 48.2 | 43.7 | 14.5 |
| 45 | 48.2 | 48.2 | 46.0 | 46.9 |
| 60 | 51.0 | 52.3 | 54.3 | 61.4 |
| 75 | 58.7 | 60.4 | 69.3 | 77.1 |
| 85 | 68.3 | 68.3 | 81.7 | 86.5 |
| 90 | 72.9 | 74.4 | 88.0 | 92.6 |
| 95 | 79.3 | 80.2 | 93.7 | 101.7 |
| 100 | 85.8 | 88.5 | 100.0 | 104.0 |
| 105 | 94.1 | 97.5 | 106.2 | 105.3 |
| 120 | — | 118.0 | 120.1 | 123.5 |
| 135 | 138.7 | 123.0 | 115.5 | — |
| 150 | 128.3 | 130.3 | 129.9 | — |

- **Fig. 5 (p. 6):** T2 Ramsey of one qubit at 80 mK, baseline (n = 15; median ≈ 4.0 µs, quartiles ≈ 3.65–4.9 µs, range 2.9–6.1) and with thermometry (n = 8; median ≈ 3.9 µs, quartiles ≈ 3.0–4.75, range 2.45–4.9). p-values "well above 0.05", not given.

## 4. Methods

As stated:
- Chip: planar, high-resistivity Si; 16 fixed-frequency and tunable transmons, gates calibrated on 10; Al shadow-evaporated junctions (p. 2–3).
- Three nominally identical Pd/Ti bilayer bridges, e-beam lithography and liftoff after the qubit base metal; thickness ratio 1/10; Tc = 166 mK; thermalization pads (200 µm)^2; room-temperature resistances 608.86, 608.98, 609.57 Ω (p. 3–5).
- Package: PCB in gold-plated Cu box on the MXC; superconducting and cryoperm shields; 66 dB input attenuation; 7.65 GHz low-pass; HEMT at 4 K (p. 2–3).
- Ic readout: shunted bridge, SQUID series array; current bias via twisted pair with RC filter at 4 K; Ic from intersection of linear fits to the two branches (p. 3).
- Calibration: Eq. 1 with Tc from an ADR measurement (10 nA) on a similar device and Ic(0) from a fit of Eq. 1 to data from a similar device mounted directly on the MXC (p. 3).
- Procedure: MXC PID-stabilized, > 15 min wait; bridge sweeps, then qubit sequences (p. 3).
- Qubit thermometry: Pe/Pg = exp(−ħω/kB T_eff); 10,000 shots; only 2 of 10 qubits had readout fidelity > 75 % up to 120 mK (p. 3–4).

Samples each time they are listed: abstract: "Dayem bridges … on the same chip as transmon qubits", no number. Methods: 16 transmons, 10 calibrated, 3 bridges, one Pd/Ti composition. Results: 10 qubits for T1/T2, 2 for T_eff, 3 bridges (Figs. 3, 4), one bridge of unstated identity (Fig. 2). Discussion: one qubit (Fig. 5). Conclusion: "Dayem bridges", no number. Figures show one chip (as far as stated), 3 bridges, plus two "similar devices" used for calibration.

Not stated: bridge length, width and film thicknesses; coherence length; ramp rate, step and repetition of the current sweep; number of switching events per point; shunt resistance; uncertainties on Tc, Ic(0) and T_inferred; qubit frequencies; how excited-state population is separated from readout error; what the boxes of Fig. 4 are a distribution of; whether calibration devices share wafer and geometry; thermometer whose data are in Fig. 2.

## 5. Supplementary material

None supplied, none referred to, no ancillary files.

## 6. Data and code availability

No statement.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | Method demonstrated: integrated bridges give a local, quantitative chip temperature | abstract, conclusion | 2 |
| H2 | Tc engineered so the sensitive range lies in the sub-100 mK qubit regime | conclusion | 2 |
| H3 | Ic follows the Bardeen relation down to about 50 mK | conclusion | 2 |
| H4 | Agreement with qubit excited-state thermometry over the relevant range validates the method | abstract | 2 |
| H5 | Readings are stable over time | p. 4, conclusion | 1 |
| H6 | Temperature correlates with qubit coherence; useful for diagnosing temperature-dependent decoherence | abstract | 2 |
| H7 | Non-invasive: operation does not degrade adjacent qubit coherence | abstract, conclusion | 2 |
| H8 | Simple and scalable tool | abstract | 2 |

## 8. Open questions

- Q-1: Do Thermometers 1 and 2 agree with the qubits and MXC above 50 mK, as p. 4 says? (p. 4–5)
- Q-2: Can a 0.1 % spread in room-temperature resistance explain Thermometer 3's 13–15 mK offset from 1 and 2? (p. 5)
- Q-3: Can 10,000 shots with about 75 % readout fidelity resolve T_eff of 15 mK? (p. 4–5)
- Q-4: Does the Bardeen (1 − t²)^(3/2) form apply to a "short" weak link? (p. 2)
- Q-5: Is the calibration independent of the MXC thermometer? (p. 3)
- Q-6: How broad is the resistive transition used to define Tc? (p. 4)
- Q-7: Is the time stability limited by the current step? (p. 4)
- Q-8: Were bridge and qubit measurements simultaneous (abstract) or sequential (p. 3)?
- Q-9: What effect size could the n = 15 vs 8 comparison have detected? (p. 6)
- Q-10: Is "no dissipative elements" consistent with self-heating in the normal state? (p. 5–6)
- Q-11: Do the T2 medians in the text match Fig. 3? (p. 4–5)
- Q-12: Does T1 show a temperature trend? (p. 4–5)
- Q-13: Is reference [13] (a GaAs photocathode paper) about Coulomb blockade thermometry? (p. 1)
- Q-14: Resolution is said to be characterized (abstract); where is it given?
